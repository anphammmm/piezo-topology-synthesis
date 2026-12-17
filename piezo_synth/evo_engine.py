"""Island evolution with an LLM as the variation operator.

Each generation, every island: picks an operator (mutate, crossover, invent, repair, refine_timing)
and parents, asks the model for children under the lab head's research direction, validates them,
screens them (G at their best V_rect), sizes the best ones with CMA-ES, and sends would-be archive
entries through the audit and the robustness checks (Monte Carlo and an excitation sweep). The analyst
diagnoses the island's best children; every g_lab generations the lab head rewrites the directions,
adds lessons to the notebook and reseeds the most stagnant island.

A win: G >= win_margin x human bar, audit passed, Monte Carlo median >= bar, hardware within the
arena's class. The run goes on after a win. state.json is rewritten after every generation, so a
killed job resumes where it stopped."""
from __future__ import annotations

import csv
import json
import math
import random
import statistics
import threading
import time
import traceback
import zlib
from concurrent.futures import ThreadPoolExecutor
from dataclasses import asdict, dataclass
from typing import Dict, List, Optional

from .circuit import CircuitError
from .core_canon import motif_signature, reduced_core_hash
from .evo_archive import Archive, cell_key
from .evo_arena import Arena, with_tech
from .evo_eval import AVG_CYCLES, audit, evaluate_genome, port_vs_fbr
from .evo_genome import Genome, genome_hash, hardware, parse_genome, to_dict, validate_genome
from .evo_netlist import LEDGER_NAMES
from .evo_prompts import (OPERATORS, analyst_messages, direction_text, labhead_messages, novelty_retry_messages,
                          operator_messages, parse_children, parse_diagnoses, parse_directions, parse_notebook)
from .evo_sizing import size_genome

LLM_CALL_FIELDS = ("session", "generation", "role", "island", "seconds", "prompt_tokens", "completion_tokens",
                   "reasoning_tokens", "finish", "error")
# Monte Carlo tolerances: the parts (L, Cp: +-10 %), switch on-resistance, comparator delay, diode Is, temperature,
# and the phase timers' own spread (an on-chip one-shot trimmed at design: +-3 %; it does not follow L or Cp)
MC_TOL = {"l_scale": 0.10, "ron_scale": 0.20, "delay_scale": 0.50, "is_scale": 0.50, "dtemp": 5.0,
          "cp_scale": 0.10, "timer_scale": 0.03}


def mc_variations(key: str, n: int) -> List[dict]:
    """n Monte Carlo variations (uniform within MC_TOL) drawn from a seed derived from the circuit's hash."""
    rng = random.Random(zlib.crc32(key.encode()))   # not hash(): salted per process, so not reproducible
    return [{k: (rng.uniform(-t, t) if k == "dtemp" else 1 + rng.uniform(-t, t)) for k, t in MC_TOL.items()}
            for _ in range(n)]


@dataclass
class EvoConfig:
    n_islands: int = 8
    children_per_call: int = 4
    g_lab: int = 5
    size_budget: int = 200
    wall_s: float = 48 * 3600
    stagnation_cycles: int = 4
    llm_concurrency: int = 4
    mc_samples: int = 16
    win_margin: float = 1.10
    seed: int = 0
    max_generations: Optional[int] = None
    size_per_island: int = 2       # children sized per island and generation (best screened first)
    island_keep: int = 6           # members an island keeps as parents
    llm_max_tokens: int = 32768
    llm_fail_generations: int = 5  # generations in a row with no answered operator call -> stop
    llm_cooldown_s: float = 300.0  # wait after such a generation, doubling each time (gateway outage)
    notebook_max: int = 80
    max_attempts: int = 3          # evaluations of one structure that failed or scored G <= 0 before it is dropped
    max_novelty_retries: int = 2   # active in-turn follow-up calls when children collide with seen canonical motifs
    ban_reduced_duplicates: bool = True  # reject bloat-reduced canonical duplicates via reduced_core_hash
    fast_prescreen: bool = False   # optional millisecond Python/NumPy switched-MNA pre-screen before LTspice
    fast_prescreen_min_port: float = 0.08  # minimum port_vs_fbr required to pass fast_prescreen


class Engine:
    def __init__(self, cfg: EvoConfig, arena: Arena, llm, sim, rec, human: dict):
        self.cfg, self.a, self.llm, self.sim, self.rec, self.human = cfg, arena, llm, sim, rec, human
        self.archive = Archive()
        self.islands = [{"id": i, "directive": "", "members": [], "failures": [], "best_g": None,
                         "since_improve": 0, "reseed": False} for i in range(cfg.n_islands)]
        self.notebook: List[str] = []
        self.op_stats = {op: {"calls": 0, "archived": 0} for op in OPERATORS}
        self.generation = 0
        self.history: List[dict] = []
        self.seen: set = set()            # structures evaluated with G > 0: never evaluated again
        self.seen_reduced: Dict[str, str] = {}   # reduced_core_hash -> motif_signature
        self._human_entry = None           # the human circuit as a parent of the even islands
        if human.get("genome") and human.get("bar") is not None:
            hg = parse_genome(human["genome"])
            self.seen.add(genome_hash(hg))   # resubmitting it unchanged is a duplicate
            self.seen_reduced[reduced_core_hash(hg)] = motif_signature(hg)
            self._human_entry = {"name": f"HUMAN BASELINE ({human.get('best', 'human')}, re-sized)", "hash": "human",
                                 "op": "human", "g_net": human["bar"], "vrect": None, "genome": human["genome"],
                                 "notes": "the published circuit to beat; a parent to improve on, not to resubmit"}
        self.attempts: dict = {}           # structure hash -> failed or G <= 0 evaluations so far
        self.attempts_reduced: Dict[str, int] = {}
        self.wins: List[dict] = []
        self.session = 1                   # process number: 1 + the number of resumes
        self.clock = time.time
        self.sleep = time.sleep
        self.last_gen_s = 0.0
        self._answered: set = set()        # islands whose operator call was answered this generation
        self._inflight: set = set()        # structures being evaluated right now (by any island)
        self._inflight_reduced: set = set()
        self.stats = {k: 0 for k in ("evaluated", "sized", "audited", "archived", "llm_calls", "llm_errors",
                                     "invalid", "duplicates", "fast_rejected")}
        self.lab_best: Optional[float] = None
        self.stagnant_cycles = 0
        self.dead_llm_generations = 0
        self.elapsed_before = 0.0
        self._lock = threading.Lock()

    # ------------------------------------------------------------------ run loop
    def run(self, session_s: Optional[float] = None) -> dict:
        """session_s: stop this process after so many seconds (state kept, run resumable), e.g. before
        a job's time limit; wall_s is the budget of the whole run across resumes."""
        cfg = self.cfg
        t_start = self.clock()
        stop = None
        while stop is None:
            now = self.clock() - t_start
            if self.elapsed_before + now >= cfg.wall_s:
                stop = "wall_time"
                break
            # stop before a generation that would not finish within the session (state is saved only
            # between generations, so a job killed mid-generation loses that generation's work)
            if session_s is not None and now + 1.1 * self.last_gen_s >= session_s:
                stop = "session_time"
                break
            if cfg.max_generations is not None and self.generation >= cfg.max_generations:
                stop = "max_generations"
                break
            if self.generation % cfg.g_lab == 0:
                if self.generation > 0:
                    best = self._best_g()
                    improved = best is not None and (self.lab_best is None or best > self.lab_best + 1e-9)
                    self.stagnant_cycles = 0 if improved else self.stagnant_cycles + 1
                    if improved:
                        self.lab_best = best
                    if self.stagnant_cycles >= cfg.stagnation_cycles:
                        stop = "stagnation"
                        break
                self._lab_head()
            t_gen = self.clock()
            answered = self._generation()
            self.last_gen_s = self.clock() - t_gen
            self.dead_llm_generations = 0 if answered else self.dead_llm_generations + 1
            self.generation += 1
            self._checkpoint(self.elapsed_before + self.clock() - t_start)
            if self.dead_llm_generations >= cfg.llm_fail_generations:
                stop = "model_unavailable"
            elif self.dead_llm_generations:
                wait = cfg.llm_cooldown_s * 2 ** (self.dead_llm_generations - 1)
                self.rec.log("evo", f"no island got an answer from the model: waiting {wait:.0f} s")
                self.sleep(wait)
                self.last_gen_s = 0.0
        self.elapsed_before += self.clock() - t_start
        self._checkpoint(self.elapsed_before)
        best = self.archive.best()
        self.rec.event("stop", reason=stop, generations=self.generation, best_g=best and best["g_net"])
        self.rec.log("evo", f"stop: {stop} after {self.generation} generations; best G "
                            f"{best['g_net'] if best else None}; wins {len(self.wins)}")
        return {"stop_reason": stop, "best": best, "win": self.wins[0] if self.wins else None,
                "wins": list(self.wins), "generations": self.generation, "stats": dict(self.stats)}

    def seen_motifs_recent(self, limit: int = 30) -> List[str]:
        vals = list(self.seen_reduced.values())
        return vals[-limit:] if limit > 0 else []

    def _best_g(self) -> Optional[float]:
        b = self.archive.best()
        return b["g_net"] if b else None

    # ------------------------------------------------------------------ LLM calls
    def _ask(self, role: str, messages: List[dict], island: Optional[int]):
        reply = self.llm.ask(messages, think=True, max_tokens=self.cfg.llm_max_tokens)
        row = {"session": self.session, "generation": self.generation, "role": role, "island": "" if island is None else island,
               "seconds": reply.seconds, "prompt_tokens": reply.prompt_tokens,
               "completion_tokens": reply.completion_tokens, "reasoning_tokens": reply.reasoning_tokens,
               "finish": reply.finish, "error": (reply.error or "")[:200]}
        with self._lock:
            self.stats["llm_calls"] += 1
            if reply.error:
                self.stats["llm_errors"] += 1
            f = self.rec.out / "llm_calls.csv"
            new = not f.exists()
            with f.open("a", newline="", encoding="utf-8") as fh:
                w = csv.DictWriter(fh, fieldnames=LLM_CALL_FIELDS)
                if new:
                    w.writeheader()
                w.writerow(row)
        tag = f"i{island}" if island is not None else "lab"
        rel = f"llm/g{self.generation:03d}-s{self.session}-{role}-{tag}.json"
        if (self.rec.out / rel).exists():
            k = 2
            while (self.rec.out / f"llm/g{self.generation:03d}-s{self.session}-{role}-{tag}-{k}.json").exists():
                k += 1
            rel = f"llm/g{self.generation:03d}-s{self.session}-{role}-{tag}-{k}.json"
        self.rec.write_json(rel,
                            {"session": self.session, "generation": self.generation, "role": role, "island": island,
                             "messages": messages, "reply": asdict(reply)})
        if reply.error:
            self.rec.log("llm", f"{role} {tag}: {reply.error}")
        return reply

    def _lab_head(self) -> None:
        msgs = labhead_messages(self.a, [self._view(e) for e in self.archive.top(8)], self.human,
                                self.notebook[-self.cfg.notebook_max:], self.cfg.n_islands)
        reply = self._ask("labhead", msgs, None)
        if reply.error:
            return
        dirs = parse_directions(reply.answer)
        for i, isl in enumerate(self.islands):
            if dirs:
                isl["directive"] = direction_text(dirs[i % len(dirs)])
        self._note(parse_notebook(reply.answer))
        if self.generation > 0:
            worst = max(self.islands, key=lambda s: s["since_improve"])
            if worst["since_improve"] > 0:
                worst.update(members=[], failures=[], reseed=True, since_improve=0)
                self.rec.log("lab", f"reseeding island {worst['id']}")
        self.rec.event("labhead", generation=self.generation, directions=len(dirs))

    def _note(self, lines: List[str]) -> None:
        with self._lock:
            for ln in lines:
                if ln not in self.notebook:
                    self.notebook.append(ln)
            self.notebook = self.notebook[-self.cfg.notebook_max:]

    # ------------------------------------------------------------------ one generation
    def _generation(self) -> int:
        self._answered = set()
        with ThreadPoolExecutor(max(1, self.cfg.llm_concurrency)) as ex:
            answered = sum(ex.map(self._island_safe, self.islands))
        best = self.archive.best()
        self.rec.event("generation", generation=self.generation, answered=answered,
                       archive=len(self.archive), best_g=best and best["g_net"], wins=len(self.wins))
        self.rec.progress(phase="evo", generation=self.generation + 1, archive=len(self.archive),
                          best_g=best and best["g_net"], bar=self.human.get("bar"), wins=len(self.wins),
                          **{f"n_{k}": v for k, v in self.stats.items()})
        self.rec.log("evo", f"generation {self.generation}: {answered}/{len(self.islands)} islands answered, "
                            f"archive {len(self.archive)}, best G {best['g_net'] if best else None}, "
                            f"bar {self.human.get('bar')}")
        return answered

    def _pool(self, isl: dict) -> List[dict]:
        """Parents: the island's working members, the archive's best and, on even islands, the human
        circuit (odd islands start from nothing, so that half the search is not anchored to it)."""
        pool, hs = [], set()
        human = [self._human_entry] if self._human_entry and isl["id"] % 2 == 0 else []
        for e in isl["members"] + [self._view(x) for x in self.archive.top(5)] + human:
            if e.get("hash") not in hs:
                hs.add(e.get("hash"))
                pool.append(e)
        return pool

    def _pick_op(self, isl: dict, rng: random.Random) -> str:
        if isl.get("reseed"):
            isl["reseed"] = False
            return "invent"
        if not self._pool(isl):   # nothing that works to breed from: start over, or fix what failed
            return rng.choice(["invent", "repair"]) if isl["failures"] else "invent"
        ops = ["mutate", "invent", "refine_timing"]
        if len(self._pool(isl)) >= 2:
            ops.append("crossover")
        if isl["failures"]:
            ops.append("repair")
        w = [1 + self.op_stats[o]["archived"] for o in ops]
        return rng.choices(ops, weights=w)[0]

    def _pick_parents(self, isl: dict, op: str, rng: random.Random) -> List[dict]:
        if op == "repair" and isl["failures"]:
            return [isl["failures"][-1]]
        pool = self._pool(isl)
        if not pool:
            return []

        def tour() -> dict:
            c = rng.sample(pool, min(3, len(pool)))
            return max(c, key=lambda e: e.get("g_net") or -math.inf)
        if op == "crossover" and len(pool) >= 2:
            p1 = tour()
            rest = [e for e in pool if e is not p1]
            return [p1, max(rng.sample(rest, min(3, len(rest))), key=lambda e: e.get("g_net") or -math.inf)]
        return [tour()]

    def _island_safe(self, isl: dict) -> int:
        """One island's step; an unexpected error is logged and costs this island this generation only."""
        try:
            return self._island_step(isl)
        except Exception as ex:
            err = f"{type(ex).__name__}: {ex}"
            self.rec.event("island_error", island=isl["id"], generation=self.generation, error=err,
                           traceback=traceback.format_exc()[-3000:])
            self.rec.log("evo", f"island {isl['id']} failed this generation: {err}")
            with self._lock:
                return 1 if isl["id"] in self._answered else 0

    def _island_step(self, isl: dict) -> int:
        cfg, gen = self.cfg, self.generation
        rng = random.Random(cfg.seed * 7919 + gen * 101 + isl["id"])
        op = self._pick_op(isl, rng)
        parents = self._pick_parents(isl, op, rng)
        with self._lock:
            hist = list(self.history[-40:])
            tabu = self.seen_motifs_recent(30) if cfg.ban_reduced_duplicates else []
        msgs = operator_messages(op, self.a, parents, isl["directive"], cfg.children_per_call, hist, self.human,
                                 tabu_motifs=tabu or None)
        reply = self._ask(op, msgs, isl["id"])
        with self._lock:
            self.op_stats[op]["calls"] += 1
        if reply.error:
            return 0
        with self._lock:
            self._answered.add(isl["id"])

        genomes = []
        batch_h: set = set()
        batch_rh: set = set()
        cur_msgs = msgs
        cur_reply = reply
        retry = 0
        while True:
            kids = parse_children(cur_reply.answer)
            if not kids:
                if retry == 0:
                    with self._lock:
                        self.history.append({"name": "-", "op": op, "g_net": None,
                                             "note": f"no children parsed from the reply (finish={cur_reply.finish})"})
                break
            collisions: List[str] = []
            for k in kids[:4 * cfg.children_per_call]:   # keep up to children_per_call VALID new children
                if len(genomes) >= cfg.children_per_call:
                    break
                try:
                    g = parse_genome(k)
                except CircuitError as e:
                    self._failure(isl, op, k, "invalid: " + "; ".join(e.problems))
                    with self._lock:
                        self.stats["invalid"] += 1
                    continue
                h = genome_hash(g)
                rh = reduced_core_hash(g)
                motif = motif_signature(g)
                with self._lock:
                    same_batch = (h in batch_h) or (cfg.ban_reduced_duplicates and rh in batch_rh)
                    other_inflight = not same_batch and (
                        (h in self._inflight) or (cfg.ban_reduced_duplicates and rh in self._inflight_reduced)
                    )
                    exact_seen = (h in self.seen) or (self.attempts.get(h, 0) >= cfg.max_attempts)
                    red_seen = cfg.ban_reduced_duplicates and (
                        (rh in self.seen_reduced) or (self.attempts_reduced.get(rh, 0) >= cfg.max_attempts)
                    )
                    if same_batch or other_inflight or exact_seen or red_seen:
                        self.stats["duplicates"] += 1
                        if other_inflight:
                            note = "not evaluated: another island is evaluating this structure"
                        elif same_batch:
                            note = (f"not evaluated: duplicate of an earlier child in this reply "
                                    f"({motif}; the sizer already tunes values and durations, so change the structure)")
                        elif red_seen and not exact_seen:
                            note = (f"not evaluated: reduces to a duplicate of canonical motif {motif} already tried "
                                    f"(the sizer already tunes values and durations, so change the structure)")
                        else:
                            note = ("not evaluated: a duplicate of a structure already tried (same components, "
                                    "wiring and program; the sizer already tunes values and durations, so "
                                    "change the structure)")
                        self.history.append({"name": g.name, "op": op, "motif": motif, "g_net": None, "note": note})
                        collisions.append(f"{g.name!r} -> {motif}")
                        continue
                    self._inflight.add(h)
                    batch_h.add(h)
                    if cfg.ban_reduced_duplicates:
                        self._inflight_reduced.add(rh)
                        batch_rh.add(rh)
                genomes.append((g, h, rh, motif))

            n_needed = cfg.children_per_call - len(genomes)
            if n_needed <= 0 or not collisions or retry >= cfg.max_novelty_retries:
                break
            retry += 1
            with self._lock:
                tabu_now = list(dict.fromkeys(
                    (self.seen_motifs_recent(30) if cfg.ban_reduced_duplicates else [])
                    + [m for _g, _h, _rh, m in genomes]
                ))
            cur_msgs = novelty_retry_messages(cur_msgs, cur_reply.answer, collisions, tabu_now, n_needed)
            cur_reply = self._ask(f"{op}_retry", cur_msgs, isl["id"])
            if cur_reply.error:
                break

        label = f"g{gen}-i{isl['id']}"
        to_eval = genomes
        try:
            if cfg.fast_prescreen and genomes:
                from .fast_solver import fast_evaluate_genome
                kept = []
                for item in genomes:
                    g, h, rh, motif = item
                    fev = fast_evaluate_genome(g, self.a, n_cycles=6, avg_cycles=2)
                    if (fev.ok and (fev.p_out <= 0.0 or fev.port_vs_fbr < cfg.fast_prescreen_min_port)
                            and any(c.type == "C" for c in g.components)):
                        fev = fast_evaluate_genome(g, self.a, n_cycles=18, avg_cycles=4)
                    if (not fev.ok) or fev.p_out <= 0.0 or fev.port_vs_fbr < cfg.fast_prescreen_min_port:
                        reason = fev.diagnosis or fev.error or f"port_vs_fbr={fev.port_vs_fbr:.3f}"
                        with self._lock:
                            self.stats["fast_rejected"] += 1
                            self.attempts[h] = self.attempts.get(h, 0) + 1
                            if cfg.ban_reduced_duplicates:
                                self.attempts_reduced[rh] = self.attempts_reduced.get(rh, 0) + 1
                                if self.attempts_reduced[rh] >= cfg.max_attempts:
                                    self.seen_reduced.setdefault(rh, motif)
                            self.history.append({"name": g.name, "op": op, "motif": motif, "g_net": None,
                                                 "note": f"fast_prescreen: {reason}"})
                        self._failure(isl, op, to_dict(g), f"fast_prescreen: {reason}")
                    else:
                        kept.append(item)
                to_eval = kept
            with ThreadPoolExecutor(max(1, len(to_eval))) as ex:
                evs = list(ex.map(lambda gh: evaluate_genome(gh[0], self.a, self.sim, f"{label}-{gh[1]}"), to_eval))
            screened = [self._entry(g, h, ev, op, isl, motif=motif)
                        for (g, h, _rh, motif), ev in zip(to_eval, evs) if ev.ok]
            screened.sort(key=lambda e: -e["g_net"])
            to_size = [e for e in screened if e["g_net"] > 0][:cfg.size_per_island] if cfg.size_per_island > 0 else []
            sized_hashes = {e["hash"] for e in to_size}
            for (g, h, rh, motif), ev in zip(to_eval, evs):
                with self._lock:
                    self.stats["evaluated"] += 1
                    if ev.ok and ev.g_net > 0 and (h in sized_hashes or cfg.size_per_island <= 0):
                        self.seen.add(h)
                        self.seen_reduced[rh] = motif
                    else:   # bad starting values or unsized overflow can hide a good structure: allow a few more tries
                        self.attempts[h] = self.attempts.get(h, 0) + 1
                        if cfg.ban_reduced_duplicates:
                            self.attempts_reduced[rh] = self.attempts_reduced.get(rh, 0) + 1
                            if self.attempts_reduced[rh] >= cfg.max_attempts:
                                self.seen_reduced.setdefault(rh, motif)
                if not ev.ok:
                    self._failure(isl, op, to_dict(g), ev.error)
        finally:
            with self._lock:
                self._inflight.difference_update(h for _g, h, _rh, _m in genomes)
                self._inflight_reduced.difference_update(rh for _g, _h, rh, _m in genomes)
        with ThreadPoolExecutor(max(1, len(to_size))) as ex:
            sized = list(ex.map(lambda e: self._size_and_check(e, isl, op, label), to_size))
        fresh = sized + [e for e in screened if e not in to_size]
        for e in fresh:
            with self._lock:
                self.history.append({"name": e["name"], "op": op, "motif": e.get("motif"),
                                     "g_net": round(e["g_net"], 4),
                                     "note": "sized" if e.get("sized") else "screened"})
        self._update_island(isl, fresh)
        if fresh:
            self._analyse(isl, sorted(fresh, key=lambda e: -e["g_net"])[:3])
        return 1

    def _failure(self, isl: dict, op: str, genome: dict, error: str) -> None:
        name = str((genome or {}).get("name", "?"))
        with self._lock:
            isl["failures"] = (isl["failures"] + [{"name": name, "op": op, "error": error[:600], "genome": genome}])[-3:]
            self.history.append({"name": name, "op": op, "g_net": None, "note": error[:160]})

    def _entry(self, g: Genome, h: str, ev, op: str, isl: dict, motif: Optional[str] = None) -> dict:
        led = ev.ledger or {}
        e_port = led.get("e_port") or 0.0
        losses = {k: round(led[k] / e_port, 4) for k in LEDGER_NAMES if k != "e_port" and e_port and k in led}
        pv = port_vs_fbr(led, self.a)
        return {"name": g.name, "hash": h, "motif": motif or motif_signature(g), "genome": to_dict(g),
                "g_net": ev.g_net, "p_out_w": ev.p_out, "p_ctrl_w": ev.p_ctrl, "vrect": ev.vrect,
                "losses": losses, "hardware": hardware(g),
                "port_vs_fbr": None if pv is None else round(pv, 4),
                "switch_ons_per_cycle": round(led["nflip"] / AVG_CYCLES, 2) if led.get("nflip") is not None else None,
                "in_class": not validate_genome(g, self.a.limits), "op": op, "island": isl["id"],
                "gen": self.generation, "notes": g.notes, "audit": None, "mc": None, "sized": False}

    def _would_enter(self, e: dict) -> bool:
        with self._lock:
            cur = self.archive.cells.get(cell_key(e))
            return e["g_net"] > 0 and (cur is None or e["g_net"] > cur["g_net"])

    def _size_and_check(self, e: dict, isl: dict, op: str, label: str) -> dict:
        g = parse_genome(e["genome"])
        g2, ev2, _used = size_genome(g, self.a, self.sim, self.cfg.size_budget,
                                     self.cfg.seed + self.generation, f"{label}-{e['hash']}-size",
                                     limits=self.a.limits if e["in_class"] else None, init_vrect=e.get("vrect"))
        with self._lock:
            self.stats["sized"] += 1
        from_sizing = ev2.ok and ev2.g_net >= e["g_net"]
        entry = dict(self._entry(g2, e["hash"], ev2, op, isl) if from_sizing else e, sized=True)
        if not self._would_enter(entry):
            return entry
        g2 = parse_genome(entry["genome"])
        from .evo_eval import ArenaEval
        ev = ArenaEval(True, entry["g_net"], entry["p_out_w"], entry["p_ctrl_w"], entry["vrect"],
                       ev2.ledger if from_sizing else {})
        if not ev.ledger:   # the screened point: evaluate again at its V_rect for the ledger
            ev = evaluate_genome(g2, self.a, self.sim, f"{label}-{e['hash']}", vrect=entry["vrect"])
        au = audit(g2, self.a, self.sim, ev, f"{label}-{e['hash']}-audit")
        with self._lock:
            self.stats["audited"] += 1
        entry["audit"] = asdict(au)
        if not au.passed:
            self.rec.event("audit_failed", name=entry["name"], hash=entry["hash"], audit=entry["audit"])
            return entry
        entry["mc"] = self._robustness(g2, entry, f"{label}-{e['hash']}-mc")
        with self._lock:
            added = self.archive.add(entry)
            if added:
                self.stats["archived"] += 1
                self.op_stats[op]["archived"] += 1
        if added:
            self.rec.event("archive", name=entry["name"], hash=entry["hash"], g_net=entry["g_net"],
                           in_class=entry["in_class"], mc_median=entry["mc"]["median"], island=isl["id"],
                           generation=self.generation)
            self._check_win(entry)
        return entry

    def _robustness(self, g: Genome, entry: dict, label: str) -> dict:
        vars_ = mc_variations(entry["hash"], self.cfg.mc_samples)
        with ThreadPoolExecutor(max(1, len(vars_) + 3)) as ex:
            mc = list(ex.map(lambda v: evaluate_genome(g, self.a, self.sim, label, vrect=entry["vrect"], variation=v),
                             vars_))
            sweep_jobs = {"voc1.5": (with_tech(self.a, voc_v=1.5), None), "f0.95": (self.a, {"f_scale": 0.95}),
                          "f1.05": (self.a, {"f_scale": 1.05})}
            sw = dict(zip(sweep_jobs, ex.map(
                lambda k: evaluate_genome(g, sweep_jobs[k][0], self.sim, f"{label}-{k}", variation=sweep_jobs[k][1]),
                sweep_jobs)))
        gs = [r.g_net if r.ok else 0.0 for r in mc]
        return {"n": len(gs), "median": statistics.median(gs) if gs else None,
                "p10": sorted(gs)[max(0, math.ceil(0.1 * len(gs)) - 1)] if gs else None, "g": [round(x, 4) for x in gs],
                "sweep": {k: (r.g_net if r.ok else None) for k, r in sw.items()}}

    def _check_win(self, e: dict) -> None:
        bar = self.human.get("bar")
        if not isinstance(bar, (int, float)) or bar <= 0:
            return
        med = (e.get("mc") or {}).get("median")
        if (e["in_class"] and (e.get("audit") or {}).get("passed") and e["g_net"] >= self.cfg.win_margin * bar
                and med is not None and med >= bar):
            w = {"name": e["name"], "hash": e["hash"], "g_net": e["g_net"], "bar": bar,
                 "ratio": e["g_net"] / bar, "mc_median": med, "generation": self.generation, "island": e["island"]}
            with self._lock:
                self.wins.append(w)
            self.rec.event("win", **w)
            self.rec.write_json(f"wins/{e['hash']}.json", e)
            self.rec.log("WIN", f"{e['name']} G={e['g_net']:.3f} = {w['ratio']:.3f} x bar {bar:.3f} "
                                f"(MC median {med:.3f}); the run continues")

    def _update_island(self, isl: dict, fresh: List[dict]) -> None:
        dead = [e for e in fresh if not e["g_net"] > 0]
        for e in dead:   # not a parent: breeding from it repeats its fault; the repair operator gets it
            pv = e.get("port_vs_fbr")
            self._failure(isl, e.get("op", "?"), e.get("genome"), f"harvests nothing: G = {e['g_net']:.4g}"
                          + (f", port_vs_fbr = {pv:.3g}" if pv is not None else "")
                          + (f", switch_ons_per_cycle = {e['switch_ons_per_cycle']:g}"
                             if e.get("switch_ons_per_cycle") is not None else "")
                          + (f". Diagnosis: {e['diagnosis']}" if e.get("diagnosis") else ""))
        fresh = [e for e in fresh if e["g_net"] > 0]
        with self._lock:
            pool = {e["hash"]: e for e in isl["members"]}
            for e in fresh:
                if e["hash"] not in pool or e["g_net"] > pool[e["hash"]]["g_net"]:
                    pool[e["hash"]] = e
            isl["members"] = sorted(pool.values(), key=lambda e: -e["g_net"])[:self.cfg.island_keep]
            top = isl["members"][0]["g_net"] if isl["members"] else None
            if top is not None and (isl["best_g"] is None or top > isl["best_g"] + 1e-9):
                isl["best_g"], isl["since_improve"] = top, 0
            else:
                isl["since_improve"] += 1

    def _analyse(self, isl: dict, entries: List[dict]) -> None:
        reply = self._ask("analyst", analyst_messages(self.a, [self._view(e) for e in entries], self.human),
                          isl["id"])
        if reply.error:
            return
        diags = parse_diagnoses(reply.answer)
        with self._lock:
            for e in isl["members"] + entries:
                d = diags.get(e["name"])
                if d:
                    e["diagnosis"] = f"{d.get('diagnosis', '')} Lever: {d.get('lever', '')}".strip()
        self._note(parse_notebook(reply.answer, key="lessons"))

    @staticmethod
    def _view(e: dict) -> dict:
        return {k: e.get(k) for k in ("name", "hash", "op", "g_net", "p_out_w", "p_ctrl_w", "vrect",
                                      "port_vs_fbr", "switch_ons_per_cycle", "losses", "error", "diagnosis", "notes",
                                      "genome", "in_class")}

    # ------------------------------------------------------------------ checkpoint
    def _checkpoint(self, elapsed: float) -> None:
        state = {"generation": self.generation, "archive": self.archive.to_json(), "islands": self.islands,
                 "notebook": self.notebook, "op_stats": self.op_stats, "history": self.history[-400:],
                 "seen": sorted(self.seen), "seen_reduced": self.seen_reduced,
                 "attempts": self.attempts, "attempts_reduced": self.attempts_reduced,
                 "session": self.session, "wins": self.wins, "stats": self.stats, "lab_best": self.lab_best,
                 "stagnant_cycles": self.stagnant_cycles, "dead_llm_generations": self.dead_llm_generations,
                 "elapsed_s": elapsed, "human": self.human, "config": asdict(self.cfg), "arena": self.a.id}
        self.rec.write_json("state.json", state)
        self.rec.write_json("archive.json", {"entries": self.archive.top(len(self.archive)),
                                             "pareto": [self._view(e) | {"hardware": e["hardware"]}
                                                        for e in self.archive.pareto()]})

    def resume(self) -> bool:
        f = self.rec.out / "state.json"
        if not f.exists():
            return False
        s = json.loads(f.read_text(encoding="utf-8"))
        self.generation = s["generation"]
        self.archive = Archive.from_json(s["archive"])
        islands = s.get("islands") or []
        for isl, saved in zip(self.islands, islands):
            isl.update(saved)
        self.notebook = s.get("notebook", [])
        for op, st in (s.get("op_stats") or {}).items():
            if op in self.op_stats:
                self.op_stats[op].update(st)
        self.history = s.get("history", [])
        self.seen.update(s.get("seen") or [])
        saved_red = s.get("seen_reduced")
        if isinstance(saved_red, dict):
            self.seen_reduced.update({str(k): str(v) for k, v in saved_red.items()})
        else:
            backfill_entries = list(self.archive.entries()) + [
                m for isl in self.islands for m in (isl.get("members") or []) if isinstance(m, dict)
            ]
            for e in backfill_entries:
                if e.get("genome"):
                    try:
                        eg = parse_genome(e["genome"])
                        self.seen_reduced[reduced_core_hash(eg)] = motif_signature(eg)
                    except CircuitError:
                        pass
        self.attempts = dict(s.get("attempts") or {})
        self.attempts_reduced = dict(s.get("attempts_reduced") or {})
        self.session = s.get("session", 1) + 1
        self.wins = s.get("wins", [])
        self.stats.update(s.get("stats") or {})
        self.lab_best = s.get("lab_best")
        self.stagnant_cycles = s.get("stagnant_cycles", 0)
        self.dead_llm_generations = s.get("dead_llm_generations", 0)
        self.elapsed_before = s.get("elapsed_s", 0.0)
        self.rec.log("evo", f"resumed at generation {self.generation}: archive {len(self.archive)}, "
                            f"wins {len(self.wins)}, {self.elapsed_before / 3600:.2f} h used")
        return True
