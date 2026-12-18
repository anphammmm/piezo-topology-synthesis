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
import re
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
from .evo_eval import AVG_CYCLES, active_vrect_min, audit, evaluate_genome, port_vs_fbr
from .evo_genome import Genome, genome_hash, hardware, parse_genome, to_dict, validate_genome
from .evo_netlist import LEDGER_NAMES
from .evo_prompts import (OPERATORS, analyst_messages, direction_text, labhead_messages, novelty_retry_messages,
                          operator_messages, parse_children, parse_diagnoses, parse_directions, parse_notebook)
from .evo_sizing import (_margin_penalty, adaptive_sizing_budget, default_v_margin,
                         effective_sizing_dim, size_genome, widen_zcs_watchdogs)
from .evo_specialists import (SPECIALISTS, attach_coldstart_candidates, classify_bottlenecks, critic_analyse_messages,
                              critic_route_messages, parse_critic_diagnoses, parse_critic_routes, specialist_messages)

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
    specialist_team: bool = False          # 4-specialist agentic team (power_stage, timing_control, coldstart_startup, ledger_critic)
    require_coldstart: bool = False        # 2-phase cold-start verification (Phase-1 UVLO gate on Archive and Wins)
    auto_coldstart_repair: bool = False    # programmatic startup-grafting repair (attach_coldstart_candidates)
    fast_warmstart_evals: int = 0          # fast_solver CMA-ES warm-start evaluations before LTspice sizing
    eval_pareto_grid: bool = False         # evaluate uniform 6-point V_rect grid and Pareto A/B HV on archive entries
    no_stagnation: bool = False            # relentless mode: never stop on stagnation; escalate reseeding when stagnant
    fast_ratchet: bool = False             # micro-size in fast_solver and gate LTspice on parent fast_G or lower hw cost
    fast_ratchet_evals: int = 24           # fast_micro_size CMA-ES evaluation budget per child
    fast_ratchet_tol: float = 0.98         # fraction of parent fast_G required to pass fast_ratchet into LTspice
    strict_hill_climb: bool = False        # monotonically admit children to island members only on real LTspice improvement
    sizing_v_margin: Optional[float] = None  # nominal voltage margin below V_rating during CMA-ES (None -> default_v_margin)


class Engine:
    def __init__(self, cfg: EvoConfig, arena: Arena, llm, sim, rec, human: dict):
        self.cfg, self.a, self.llm, self.sim, self.rec, self.human = cfg, arena, llm, sim, rec, human
        self.archive = Archive()
        self.islands = [{"id": i, "directive": "", "specialist": "power_stage", "pareto_target": "peak_gain",
                         "members": [], "failures": [], "coldstart_pending": [], "best_g": None,
                         "since_improve": 0, "reseed": False} for i in range(cfg.n_islands)]
        self.notebook: List[str] = []
        self.op_stats = {op: {"calls": 0, "archived": 0} for op in OPERATORS}
        self.specialist_stats = {s: {"calls": 0, "archived": 0, "coldstart_rescues": 0} for s in SPECIALISTS}
        self.generation = 0
        self.history: List[dict] = []
        self.seen: set = set()            # structures evaluated with G > 0: never evaluated again
        self.seen_reduced: Dict[str, str] = {}   # reduced_core_hash -> motif_signature
        self._human_entry = None           # the human circuit as a parent of the even islands
        self._extra_human_entries: List[dict] = []
        if human.get("genome") and human.get("bar") is not None:
            hg = parse_genome(human["genome"])
            self.seen.add(genome_hash(hg))   # resubmitting it unchanged is a duplicate
            self.seen_reduced[reduced_core_hash(hg)] = motif_signature(hg)
            hg_parent = hg
            if cfg.require_coldstart and human.get("bar_coldstart") is None and hardware(hg)["n_pass_diode"] == 0:
                cs_cands = attach_coldstart_candidates(hg, self.a)
                if cs_cands:
                    _tag, hg_parent = cs_cands[0]
                    self.seen.add(genome_hash(hg_parent))
                    self.seen_reduced[reduced_core_hash(hg_parent)] = motif_signature(hg_parent)
            self._human_entry = {"name": f"HUMAN BASELINE ({human.get('best', 'human')}, re-sized)", "hash": "human",
                                 "op": "human", "g_net": human["bar"], "vrect": None, "genome": to_dict(hg_parent),
                                 "hardware": hardware(hg_parent),
                                 "notes": "the published circuit to beat; a parent to improve on, not to resubmit"}
            if human.get("bar_coldstart") is not None or (cfg.require_coldstart and hg_parent is not hg):
                self._human_entry["coldstart"] = {"passed": True}
            if self.a.limits is not None and (self.a.limits.n_ind == 0 or self.a.limits.n_switch >= 16):
                self._extra_human_entries = self._build_stepping_stone_humans(human, max_extra=2)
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
        self._fast_g_cache: Dict[str, float] = {}   # working parent hash -> fast_solver G_net (n_cycles=12, avg_cycles=4)
        self.stats = {k: 0 for k in ("evaluated", "sized", "audited", "archived", "llm_calls", "llm_errors",
                                     "invalid", "duplicates", "fast_rejected", "fast_ratchet_rejected",
                                     "hillclimb_rejected", "coldstart_evals",
                                     "coldstart_passed", "coldstart_failed", "coldstart_repaired")}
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
                    relentless = bool(cfg.no_stagnation or cfg.stagnation_cycles <= 0)
                    if (not relentless) and self.stagnant_cycles >= cfg.stagnation_cycles:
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
        out = {"stop_reason": stop, "best": best, "win": self.wins[0] if self.wins else None,
               "wins": list(self.wins), "generations": self.generation, "stats": dict(self.stats)}
        if self.cfg.specialist_team:
            out["specialist_stats"] = {k: dict(v) for k, v in self.specialist_stats.items()}
        if self.cfg.eval_pareto_grid:
            out["pareto"] = self.pareto_summary()
        return out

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
        safe_role = re.sub(r"[^A-Za-z0-9._-]+", "-", str(role))
        rel = f"llm/g{self.generation:03d}-s{self.session}-{safe_role}-{tag}.json"
        if (self.rec.out / rel).exists():
            k = 2
            while (self.rec.out / f"llm/g{self.generation:03d}-s{self.session}-{safe_role}-{tag}-{k}.json").exists():
                k += 1
            rel = f"llm/g{self.generation:03d}-s{self.session}-{safe_role}-{tag}-{k}.json"
        self.rec.write_json(rel,
                            {"session": self.session, "generation": self.generation, "role": role, "island": island,
                             "messages": messages, "reply": asdict(reply)})
        if reply.error:
            self.rec.log("llm", f"{role} {tag}: {reply.error}")
        return reply

    def _reseed_stagnant_islands(self) -> None:
        if self.generation <= 0:
            return
        relentless = bool(self.cfg.no_stagnation or self.cfg.stagnation_cycles <= 0)
        n_reseed = 2 if (relentless and self.stagnant_cycles >= 2) else 1
        stagnant = [s for s in self.islands if s["since_improve"] > 0]
        stagnant.sort(key=lambda s: (-s["since_improve"], s["id"]))
        for isl in stagnant[:n_reseed]:
            isl.update(members=[], failures=[], reseed=True, since_improve=0)
            self.rec.log("lab", f"reseeding island {isl['id']}")

    def _lab_head(self) -> None:
        if self.cfg.specialist_team:
            cs_pending = self._all_coldstart_pending(limit=6)
            msgs = critic_route_messages(self.a, [self._view(e) for e in self.archive.top(8)],
                                         [self._view(e) for e in cs_pending], self.human,
                                         self.notebook[-self.cfg.notebook_max:], self.cfg.n_islands,
                                         require_coldstart=self.cfg.require_coldstart)
            reply = self._ask("ledger_critic_router", msgs, None)
            with self._lock:
                self.specialist_stats["ledger_critic"]["calls"] += 1
            routes = parse_critic_routes(reply.answer if not reply.error else "", self.cfg.n_islands,
                                         has_coldstart_pending=bool(cs_pending),
                                         require_coldstart=self.cfg.require_coldstart, generation=self.generation)
            for isl, rt in zip(self.islands, routes):
                isl["specialist"] = rt["specialist"]
                isl["pareto_target"] = rt["pareto_target"]
                isl["directive"] = rt["directive"]
            if not reply.error:
                self._note(parse_notebook(reply.answer))
            self._reseed_stagnant_islands()
            self.rec.event("labhead", generation=self.generation, directions=len(routes),
                           routing=[(r["specialist"], r["pareto_target"]) for r in routes])
            return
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
        self._reseed_stagnant_islands()
        self.rec.event("labhead", generation=self.generation, directions=len(dirs))

    def _all_coldstart_pending(self, limit: int = 6) -> List[dict]:
        seen, out = set(), []
        with self._lock:
            cands = [e for isl in self.islands for e in (isl.get("coldstart_pending") or [])]
        for e in sorted(cands, key=lambda x: -(x.get("g_net") or 0.0)):
            if e.get("hash") not in seen:
                seen.add(e.get("hash"))
                out.append(e)
            if len(out) >= limit:
                break
        return out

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

    def _v_margin(self) -> float:
        if self.cfg.sizing_v_margin is not None:
            return max(0.0, float(self.cfg.sizing_v_margin))
        return default_v_margin(self.a)

    def _build_stepping_stone_humans(self, human: dict, max_extra: int = 2) -> List[dict]:
        """Seed additional top Cold-Start-ready human baselines (e.g. 8-cap/4-cap/2-cap SSHC or multi-stage IC
        champions) into even-island parent pools on switched-capacitor and Open-IC arenas, while registering
        their hashes in self.seen so resubmitting them unchanged is rejected as a duplicate."""
        src = human.get("coldstart_circuits") or human.get("circuits") or {}
        if not isinstance(src, dict) or not src:
            return []
        best_key = str(human.get("best") or "")
        ranked = sorted(
            ((k, c) for k, c in src.items()
             if isinstance(c, dict) and (c.get("g_resized") or 0) > 1.0 and c.get("genome") and k != best_key),
            key=lambda kv: -float(kv[1]["g_resized"]),
        )
        out: List[dict] = []
        for k, c in ranked:
            if len(out) >= max_extra:
                break
            try:
                cg = parse_genome(c["genome"])
            except CircuitError:
                continue
            self.seen.add(genome_hash(cg))
            self.seen_reduced[reduced_core_hash(cg)] = motif_signature(cg)
            cg_parent = cg
            cs_ready = bool((c.get("coldstart") or {}).get("passed") or human.get("coldstart_circuits"))
            if self.cfg.require_coldstart and not cs_ready:
                rep = c.get("coldstart_repaired")
                if isinstance(rep, dict) and rep.get("genome"):
                    try:
                        cg_parent = parse_genome(rep["genome"])
                        cs_ready = True
                    except CircuitError:
                        cg_parent = cg
                elif hardware(cg)["n_pass_diode"] == 0:
                    cs_cands = attach_coldstart_candidates(cg, self.a)
                    if cs_cands:
                        _tag, cg_parent = cs_cands[0]
                        cs_ready = True
                else:
                    cs_ready = True
                self.seen.add(genome_hash(cg_parent))
                self.seen_reduced[reduced_core_hash(cg_parent)] = motif_signature(cg_parent)
            if validate_genome(cg_parent, self.a.limits):
                continue
            ent = {
                "name": f"HUMAN STEPPING-STONE ({k}, re-sized)",
                "hash": f"human:{k}",
                "op": "human",
                "g_net": float((c.get("coldstart_repaired") or {}).get("g_resized") or c["g_resized"]),
                "vrect": c.get("vrect"),
                "genome": to_dict(cg_parent),
                "hardware": hardware(cg_parent),
                "notes": "published in-class human baseline; mutate or hybridize to surpass it",
            }
            if cs_ready or not self.cfg.require_coldstart:
                ent["coldstart"] = {"passed": True}
            out.append(ent)
        return out

    def _pool(self, isl: dict) -> List[dict]:
        """Parents: the island's working members, the archive's best and, on even islands, the human
        circuit (odd islands start from nothing, so that half the search is not anchored to it)."""
        pool, hs = [], set()
        human = ([self._human_entry] + self._extra_human_entries) if self._human_entry and isl["id"] % 2 == 0 else []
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

    def _parent_fast_g(self, p: dict) -> float:
        """Cached fast_solver G_net (n_cycles=12, avg_cycles=4) for a working parent entry."""
        p_hash = str(p.get("hash") or "")
        if not p_hash and p.get("genome"):
            p_hash = genome_hash(parse_genome(p["genome"]))
        with self._lock:
            if p_hash and p_hash in self._fast_g_cache:
                return self._fast_g_cache[p_hash]
        if not p.get("genome"):
            return 0.0
        from .fast_solver import fast_evaluate_genome
        fev = fast_evaluate_genome(parse_genome(p["genome"]), self.a, n_cycles=12, avg_cycles=4)
        val = float(fev.g_net) if (fev.ok and fev.g_net is not None and math.isfinite(fev.g_net) and fev.g_net > 0.0) else 0.0
        if p_hash:
            with self._lock:
                self._fast_g_cache[p_hash] = val
        return val

    def _island_step(self, isl: dict) -> int:
        cfg, gen = self.cfg, self.generation
        rng = random.Random(cfg.seed * 7919 + gen * 101 + isl["id"])
        was_reseed = bool(isl.get("reseed"))
        op = self._pick_op(isl, rng)
        spec_role = (isl.get("specialist") or "power_stage") if cfg.specialist_team else None
        if was_reseed and (cfg.fast_ratchet or cfg.strict_hill_climb):
            parents = []
        elif cfg.specialist_team and spec_role == "coldstart_startup":
            cs_pool = list(isl.get("coldstart_pending") or []) or self._all_coldstart_pending(limit=4)
            if cs_pool:
                op = "repair"
                parents = sorted(cs_pool, key=lambda x: -(x.get("g_net") or 0.0))[:2]
            else:
                parents = self._pick_parents(isl, op, rng)
        else:
            parents = self._pick_parents(isl, op, rng)
        with self._lock:
            hist = list(self.history[-40:])
            tabu = self.seen_motifs_recent(30) if cfg.ban_reduced_duplicates else []
        if cfg.specialist_team:
            msgs = specialist_messages(spec_role, op, self.a, parents, isl["directive"], cfg.children_per_call, hist,
                                       self.human, pareto_target=isl.get("pareto_target") or "peak_gain",
                                       tabu_motifs=tabu or None, require_coldstart=cfg.require_coldstart)
            reply = self._ask(f"{spec_role}-{op}", msgs, isl["id"])
            with self._lock:
                self.op_stats[op]["calls"] += 1
                self.specialist_stats[spec_role]["calls"] += 1
        else:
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
        working_parents = [p for p in parents if (p.get("g_net") or 0) > 0 and self._coldstart_ok(p)]
        parent_ltspice_g = max((float(p.get("g_net") or 0.0) for p in working_parents), default=0.0)
        parent_wide_v = max(
            (float(p.get("g_wide_v") or (p.get("pareto_b") or {}).get("g_wide_v") or 0.0) for p in working_parents),
            default=0.0,
        )
        min_parent_cost = math.inf
        if (cfg.fast_ratchet or cfg.strict_hill_climb) and working_parents:
            from .evo_pareto import pareto_a_cost
            min_parent_cost = min(
                (pareto_a_cost(p.get("hardware") or hardware(parse_genome(p["genome"])))
                 for p in working_parents if p.get("hardware") or p.get("genome")),
                default=math.inf,
            )
        parent_meta = {
            "parent_ltspice_g": parent_ltspice_g,
            "min_parent_cost": min_parent_cost,
            "parent_wide_v": parent_wide_v,
        }
        to_eval = genomes
        extra_inflight: set = set()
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
            if cfg.fast_ratchet and to_eval:
                from .evo_pareto import pareto_a_cost
                from .evo_sizing import fast_micro_size
                ref_fast_g = max((self._parent_fast_g(p) for p in working_parents), default=0.0)
                ratchet_kept = []
                for idx_c, (g, h, rh, motif) in enumerate(to_eval):
                    lim_g = self.a.limits if not validate_genome(g, self.a.limits) else None
                    eff_micro_evals = (
                        max(cfg.fast_ratchet_evals, min(160, 8 * effective_sizing_dim(g)))
                        if cfg.fast_ratchet_evals >= 16
                        else cfg.fast_ratchet_evals
                    )
                    g_warm, fev_warm = fast_micro_size(
                        g, self.a, evals=eff_micro_evals,
                        seed=cfg.seed + gen * 37 + isl["id"] + idx_c * 7,
                        limits=lim_g,
                        v_margin=self._v_margin(),
                    )
                    fast_g = float(fev_warm.g_net) if (
                        fev_warm.ok and fev_warm.g_net is not None and math.isfinite(fev_warm.g_net)
                    ) else 0.0
                    child_cost = pareto_a_cost(hardware(g_warm))
                    passes = (
                        ref_fast_g <= 0.0
                        or (child_cost < min_parent_cost - 1e-9 and fast_g > 0.0)
                        or fast_g >= cfg.fast_ratchet_tol * ref_fast_g
                    )
                    if passes:
                        h_warm = genome_hash(g_warm)
                        if h_warm != h:
                            with self._lock:
                                self._inflight.add(h_warm)
                            extra_inflight.add(h_warm)
                        ratchet_kept.append((g_warm, h_warm, rh, motif))
                    else:
                        msg = (f"fast_ratchet: micro-sized fast_G={fast_g:.3f} < "
                               f"parent fast_G={ref_fast_g:.3f} (tol={cfg.fast_ratchet_tol:g})")
                        with self._lock:
                            self.stats["fast_ratchet_rejected"] += 1
                            self.attempts[h] = self.attempts.get(h, 0) + 1
                            if cfg.ban_reduced_duplicates:
                                self.attempts_reduced[rh] = self.attempts_reduced.get(rh, 0) + 1
                                if self.attempts_reduced[rh] >= cfg.max_attempts:
                                    self.seen_reduced.setdefault(rh, motif)
                        self._failure(isl, op, to_dict(g_warm), msg)
                to_eval = ratchet_kept
            with ThreadPoolExecutor(max(1, len(to_eval))) as ex:
                evs = list(ex.map(lambda gh: evaluate_genome(gh[0], self.a, self.sim, f"{label}-{gh[1]}"), to_eval))
            screened = [self._entry(g, h, ev, op, isl, motif=motif, specialist=spec_role)
                        for (g, h, _rh, motif), ev in zip(to_eval, evs) if ev.ok]
            if cfg.require_coldstart and screened:
                screened = self._coldstart_screen_and_repair(screened, isl, op, label, spec_role=spec_role)
            screened.sort(key=lambda e: -e["g_net"])
            eligible = [
                e for e in screened
                if e["g_net"] > 0 and (not cfg.require_coldstart or self._coldstart_ok(e))
            ]
            to_size = eligible[:cfg.size_per_island] if cfg.size_per_island > 0 else []
            if cfg.size_per_island > 0 and len(eligible) > len(to_size):
                with self._lock:
                    known_cells = set(self.archive.cells.keys())
                queued_cells = {cell_key(e) for e in to_size}
                if known_cells and queued_cells <= known_cells:
                    for e_nov in eligible[len(to_size):]:
                        ck = cell_key(e_nov)
                        if ck not in known_cells and ck not in queued_cells:
                            to_size.append(e_nov)
                            break
            sized_hashes = {e["hash"] for e in to_size} | {e.get("repaired_from") for e in to_size if e.get("repaired_from")}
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
                self._inflight.difference_update(extra_inflight)
                self._inflight_reduced.difference_update(rh for _g, _h, rh, _m in genomes)
        with ThreadPoolExecutor(max(1, len(to_size))) as ex:
            sized = list(ex.map(lambda e: self._size_and_check(e, isl, op, label), to_size))
        fresh = sized + [e for e in screened if e not in to_size]
        for e in fresh:
            with self._lock:
                self.history.append({"name": e["name"], "op": op, "motif": e.get("motif"),
                                     "g_net": round(e["g_net"], 4),
                                     "note": "sized" if e.get("sized") else "screened"})
        self._update_island(isl, fresh, parent_meta=parent_meta)
        if fresh:
            self._analyse(isl, sorted(fresh, key=lambda e: -e["g_net"])[:3])
        return 1

    def _failure(self, isl: dict, op: str, genome: dict, error: str) -> None:
        name = str((genome or {}).get("name", "?"))
        with self._lock:
            isl["failures"] = (isl["failures"] + [{"name": name, "op": op, "error": error[:600], "genome": genome}])[-3:]
            self.history.append({"name": name, "op": op, "g_net": None, "note": error[:160]})

    def _entry(self, g: Genome, h: str, ev, op: str, isl: dict, motif: Optional[str] = None,
               specialist: Optional[str] = None) -> dict:
        led = ev.ledger or {}
        e_port = led.get("e_port") or 0.0
        losses = {k: round(led[k] / e_port, 4) for k in LEDGER_NAMES if k != "e_port" and e_port and k in led}
        pv = port_vs_fbr(led, self.a)
        d = {"name": g.name, "hash": h, "motif": motif or motif_signature(g), "genome": to_dict(g),
             "g_net": ev.g_net, "p_out_w": ev.p_out, "p_ctrl_w": ev.p_ctrl, "vrect": ev.vrect,
             "vmax_abs": ev.vmax_abs,
             "losses": losses, "hardware": hardware(g),
             "port_vs_fbr": None if pv is None else round(pv, 4),
             "switch_ons_per_cycle": round(led["nflip"] / AVG_CYCLES, 2) if led.get("nflip") is not None else None,
             "in_class": not validate_genome(g, self.a.limits), "op": op, "island": isl["id"],
             "gen": self.generation, "notes": g.notes, "audit": None, "mc": None, "sized": False}
        if specialist:
            d["specialist"] = specialist
        return d

    def _cs_config(self):
        from .evo_arena import ColdStartConfig
        return getattr(self.a, "coldstart", None) or ColdStartConfig()

    def _coldstart_ok(self, e: dict) -> bool:
        if not self.cfg.require_coldstart:
            return True
        return bool((e.get("coldstart") or {}).get("passed"))

    def _eval_coldstart(self, g: Genome, label: str) -> dict:
        from .evo_eval import evaluate_coldstart
        cfg = self._cs_config()
        cs = evaluate_coldstart(g, self.a, self.sim, label=label, cfg=cfg)
        passed = bool(cs.ok and cs.started and cs.feasible)
        fmode, freason = None, None
        try:
            from .fast_solver import fast_coldstart_check
            fcs = fast_coldstart_check(g, self.a, cfg=cfg)
            fmode, freason = fcs.get("mode"), fcs.get("reason")
        except Exception:
            pass
        with self._lock:
            self.stats["coldstart_evals"] += 1
            self.stats["coldstart_passed" if passed else "coldstart_failed"] += 1
        return {
            "ok": cs.ok, "started": cs.started, "feasible": cs.feasible, "passed": passed,
            "t_uvlo_s": cs.t_uvlo_s, "t_target_s": cs.t_target_s,
            "vout_max": cs.vout_max, "vout_end": cs.vout_end, "vmax_cs": cs.vmax_cs,
            "error": cs.error, "fast_mode": fmode, "fast_reason": freason,
        }

    def _record_coldstart_pending(self, isl: dict, e: dict) -> None:
        e["bottlenecks"] = classify_bottlenecks(e, self.a)
        with self._lock:
            cur = {x["hash"]: x for x in (isl.get("coldstart_pending") or [])}
            if e["hash"] not in cur or e["g_net"] > cur[e["hash"]]["g_net"]:
                cur[e["hash"]] = e
            isl["coldstart_pending"] = sorted(cur.values(), key=lambda x: -x["g_net"])[:6]

    def _try_auto_coldstart_repair(self, e: dict, isl: dict, op: str, label: str,
                                   spec_role: Optional[str] = None) -> Optional[dict]:
        g = parse_genome(e["genome"])
        cands = attach_coldstart_candidates(g, self.a)
        best_tuple = None
        for tag, g_cs in cands:
            cs_r = self._eval_coldstart(g_cs, f"{label}-{e['hash']}-{tag}-cs")
            if not cs_r["passed"]:
                continue
            ev_r = evaluate_genome(g_cs, self.a, self.sim, f"{label}-{e['hash']}-{tag}")
            if ev_r.ok and ev_r.g_net > 0:
                if best_tuple is None or ev_r.g_net > best_tuple[0]:
                    best_tuple = (ev_r.g_net, tag, g_cs, ev_r, cs_r)
        if best_tuple is None:
            return None
        _gn, tag, g_cs, ev_r, cs_r = best_tuple
        h_cs = genome_hash(g_cs)
        rh_cs = reduced_core_hash(g_cs)
        motif_cs = motif_signature(g_cs)
        rep = self._entry(g_cs, h_cs, ev_r, op, isl, motif=motif_cs, specialist=spec_role or "coldstart_startup")
        rep["coldstart"] = cs_r
        rep["coldstart_graft"] = tag
        rep["repaired_from"] = e["hash"]
        with self._lock:
            self.stats["coldstart_repaired"] += 1
            self.seen.add(h_cs)
            self.seen_reduced[rh_cs] = motif_cs
            if self.cfg.specialist_team:
                self.specialist_stats["coldstart_startup"]["coldstart_rescues"] += 1
        self.rec.event("coldstart_repaired", name=rep["name"], orig_name=e["name"], graft=tag,
                       g_orig=e["g_net"], g_repaired=rep["g_net"], t_uvlo_s=cs_r.get("t_uvlo_s"))
        return rep

    def _coldstart_screen_and_repair(self, screened: List[dict], isl: dict, op: str, label: str,
                                     spec_role: Optional[str] = None) -> List[dict]:
        out: List[dict] = []
        for e in screened:
            if e["g_net"] <= 0:
                out.append(e)
                continue
            g = parse_genome(e["genome"])
            cs = self._eval_coldstart(g, f"{label}-{e['hash']}-cs")
            e["coldstart"] = cs
            if cs["passed"]:
                if self.cfg.specialist_team and spec_role == "coldstart_startup":
                    with self._lock:
                        self.specialist_stats["coldstart_startup"]["coldstart_rescues"] += 1
                out.append(e)
                continue
            self._record_coldstart_pending(isl, e)
            repaired = self._try_auto_coldstart_repair(e, isl, op, label, spec_role=spec_role) \
                if self.cfg.auto_coldstart_repair else None
            out.append(repaired if repaired is not None else e)
        return out

    def _would_enter(self, e: dict) -> bool:
        with self._lock:
            cur = self.archive.cells.get(cell_key(e))
            return e["g_net"] > 0 and (cur is None or e["g_net"] > cur["g_net"])

    def _size_and_check(self, e: dict, isl: dict, op: str, label: str) -> dict:
        g = parse_genome(e["genome"])
        eff_budget, eff_warm, eff_pop = adaptive_sizing_budget(
            g, self.cfg.size_budget, self.cfg.fast_warmstart_evals, 8
        )
        v_marg = self._v_margin()
        extra_kw: dict = {"popsize": eff_pop, "v_margin": v_marg}
        if eff_warm > 0:
            extra_kw["fast_warmstart_evals"] = eff_warm
        g2, ev2, _used = size_genome(g, self.a, self.sim, eff_budget,
                                     self.cfg.seed + self.generation, f"{label}-{e['hash']}-size",
                                     limits=self.a.limits if e["in_class"] else None, init_vrect=e.get("vrect"),
                                     **extra_kw)
        with self._lock:
            self.stats["sized"] += 1
        e_vmax = float(e.get("vmax_abs") or 0.0)
        if e_vmax <= 0.0 and v_marg > 0.0 and e.get("vrect") is not None:
            ev0_c = evaluate_genome(g, self.a, self.sim, f"{label}-{e['hash']}-e0", vrect=e["vrect"])
            if ev0_c.ok:
                e_vmax = ev0_c.vmax_abs
        u2 = ev2.g_net - _margin_penalty(ev2.vmax_abs, self.a, v_marg) if ev2.ok else -math.inf
        u0 = float(e["g_net"]) - _margin_penalty(e_vmax, self.a, v_marg)
        from_sizing = bool(ev2.ok and (ev2.g_net >= e["g_net"] or (v_marg > 0.0 and u2 >= u0 - 1e-6)))
        entry = dict(self._entry(g2, e["hash"], ev2, op, isl, specialist=e.get("specialist")) if from_sizing else e,
                     sized=True)
        for k in ("coldstart", "coldstart_graft", "repaired_from"):
            if e.get(k) is not None and entry.get(k) is None:
                entry[k] = e[k]
        if not self._would_enter(entry):
            return entry
        g2 = parse_genome(entry["genome"])
        if self.cfg.require_coldstart:
            cs2 = self._eval_coldstart(g2, f"{label}-{entry['hash']}-cs-sized")
            entry["coldstart"] = cs2
            if not cs2["passed"]:
                if from_sizing and self._coldstart_ok(e) and self._would_enter(e):
                    self.rec.event("coldstart_sizing_fallback", name=e["name"], hash=e["hash"],
                                   g_sized=entry["g_net"], g_fallback=e["g_net"])
                    entry = dict(e, sized=True, sizing_cs_fallback=True)
                    g2 = parse_genome(entry["genome"])
                    from_sizing = False
                else:
                    self._record_coldstart_pending(isl, entry)
                    self.rec.event("coldstart_failed", name=entry["name"], hash=entry["hash"], coldstart=cs2)
                    return entry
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
        med0 = (entry["mc"] or {}).get("median")
        if med0 is not None and entry["g_net"] > 0 and med0 < 0.80 * entry["g_net"]:
            backed_off = self._try_mc_vrect_backoff(g2, entry, f"{label}-{e['hash']}")
            if backed_off and not self._would_enter(entry):
                return entry
        else:
            entry["mc_backoff_checked"] = True
        if self.cfg.eval_pareto_grid:
            from .evo_pareto import evaluate_vrect_grid, pareto_a_cost
            entry["pareto_b"] = evaluate_vrect_grid(g2, self.a, self.sim)
            entry["g_wide_v"] = entry["pareto_b"].get("g_wide_v")
            entry["pareto_a_cost"] = pareto_a_cost(entry["hardware"])
        if not self._coldstart_ok(entry):
            return entry
        with self._lock:
            added = self.archive.add(entry)
            if added:
                entry["archived_new_cell"] = True
                self.stats["archived"] += 1
                self.op_stats[op]["archived"] += 1
                sp_role = entry.get("specialist")
                if sp_role in self.specialist_stats:
                    self.specialist_stats[sp_role]["archived"] += 1
        if added:
            self.rec.event("archive", name=entry["name"], hash=entry["hash"], g_net=entry["g_net"],
                           in_class=entry["in_class"], mc_median=entry["mc"]["median"], island=isl["id"],
                           generation=self.generation)
            self._check_win(entry)
        return entry

    def _try_mc_vrect_backoff(self, g2: Genome, entry: dict, label: str) -> bool:
        """Probe ZCS watchdog widening (`dur >= 1.22` on `zcs:` LC phases) and backed-off single operating
        rails V_rect when cliff-hugging or nominal-timer truncation collapses MC median.

        Every adopted number (g_net, audit, mc_median) is evaluated on the exact adopted genome at the exact
        same single operating V_rect under the untouched physical 5.0 V device rating."""
        mc0 = entry.get("mc") or {}
        med0 = mc0.get("median")
        entry["mc_backoff_checked"] = True
        entry["mc_zcs_checked"] = True
        if med0 is None or entry.get("g_net", 0.0) <= 0.0 or med0 >= 0.80 * float(entry["g_net"]):
            return False
        v0 = float(entry.get("vrect") or 0.0)
        lo_v = active_vrect_min(g2, self.a)
        hi_v = float(self.a.vrect_range[1])
        if v0 <= lo_v + 1e-4:
            return False

        genome_variants: List[tuple] = [(g2, None)]
        g_zcs = widen_zcs_watchdogs(g2)
        if g_zcs is not None and (not entry.get("in_class", True) or not validate_genome(g_zcs, self.a.limits)):
            cs_zcs_ok = True
            cs_zcs = None
            if self.cfg.require_coldstart:
                cs_zcs = self._eval_coldstart(g_zcs, f"{label}-zcs-cs")
                cs_zcs_ok = bool(cs_zcs["passed"])
            if cs_zcs_ok:
                # Prioritize ZCS watchdog-widened variant first (including at raw cliff vrect if recorded!)
                genome_variants = [(g_zcs, cs_zcs), (g2, None)]

        v_anchor = float((entry.get("cliff_raw") or {}).get("vrect") or v0)
        cands_v: List[float] = []
        for base_v in ([v_anchor, v0] if abs(v_anchor - v0) > 1e-3 else [v0]):
            for f in (1.00, 0.95, 0.90, 0.85, 0.78, 0.70, 0.62):
                vt = round(min(hi_v, max(lo_v, base_v * f)), 4)
                if lo_v <= vt <= hi_v and vt not in cands_v:
                    cands_v.append(vt)

        cur_score = min(float(entry["g_net"]), float(med0))
        best_opt = None
        for g_cand, cs_cand in genome_variants:
            for vt in cands_v:
                if g_cand is g2 and abs(vt - v0) <= 1e-4:
                    continue
                ev_t = evaluate_genome(g_cand, self.a, self.sim, f"{label}-vbs@{vt:g}", vrect=vt)
                if not ev_t.ok or ev_t.g_net <= 0.0:
                    continue
                au_t = audit(g_cand, self.a, self.sim, ev_t, f"{label}-vbs-audit@{vt:g}")
                with self._lock:
                    self.stats["audited"] += 1
                if not au_t.passed:
                    continue
                tmp_e = dict(entry, vrect=ev_t.vrect)
                mc_t = self._robustness(g_cand, tmp_e, f"{label}-vbs-mc@{vt:g}")
                med_t = mc_t.get("median")
                if med_t is None:
                    continue
                sc = min(float(ev_t.g_net), float(med_t))
                if sc > cur_score + 1e-6:
                    cur_score = sc
                    best_opt = (g_cand, cs_cand, ev_t, au_t, mc_t)
                if med_t >= 0.88 * ev_t.g_net and sc >= 0.85 * float(entry["g_net"]):
                    break
            if best_opt is not None and best_opt[4]["median"] >= 0.88 * best_opt[2].g_net:
                break
        if best_opt is None:
            return False
        g_ad, cs_ad, ev_t, au_t, mc_t = best_opt
        if "cliff_raw" not in entry or entry["cliff_raw"] is None:
            entry["cliff_raw"] = {"vrect": v0, "g_net": entry["g_net"], "mc_median": med0}
        if g_ad is not g2:
            entry["genome"] = to_dict(g_ad)
            entry["zcs_watchdog_widened"] = True
            if cs_ad is not None:
                entry["coldstart"] = cs_ad
        led = ev_t.ledger or {}
        e_port = led.get("e_port") or 0.0
        losses = {k: round(led[k] / e_port, 4) for k in LEDGER_NAMES if k != "e_port" and e_port and k in led}
        pv = port_vs_fbr(led, self.a)
        entry["vrect"] = ev_t.vrect
        entry["vmax_abs"] = ev_t.vmax_abs
        entry["g_net"] = ev_t.g_net
        entry["p_out_w"] = ev_t.p_out
        entry["p_ctrl_w"] = ev_t.p_ctrl
        entry["losses"] = losses
        entry["port_vs_fbr"] = None if pv is None else round(pv, 4)
        if led.get("nflip") is not None:
            entry["switch_ons_per_cycle"] = round(led["nflip"] / AVG_CYCLES, 2)
        entry["audit"] = asdict(au_t)
        entry["mc"] = mc_t
        self.rec.event(
            "mc_vrect_backoff", name=entry["name"], hash=entry["hash"],
            v_old=v0, g_old=entry["cliff_raw"]["g_net"], mc_old=med0,
            v_new=ev_t.vrect, g_new=ev_t.g_net, mc_new=mc_t["median"],
            zcs_widened=bool(g_ad is not g2),
        )
        return True

    def rescue_cliff_archive(self) -> int:
        """Re-evaluate existing cliff-hugged archive entries (mc_median < 0.80 * g_net) at backed-off V_rect rails."""
        targets = [
            e for e in self.archive.entries()
            if e.get("in_class", True)
            and e.get("genome")
            and (not e.get("mc_backoff_checked") or not e.get("mc_zcs_checked"))
            and (e.get("mc") or {}).get("median") is not None
            and float(e.get("g_net") or 0.0) > 0.0
            and float((e.get("mc") or {}).get("median") or 0.0) < 0.80 * float(e["g_net"])
        ]
        if not targets:
            return 0
        rescued = 0
        win_hashes = {w.get("hash") for w in self.wins}
        for e in targets:
            try:
                g2 = parse_genome(e["genome"])
            except CircuitError:
                e["mc_backoff_checked"] = True
                continue
            if self._try_mc_vrect_backoff(g2, e, f"rescue-{e['hash']}"):
                rescued += 1
                for isl in self.islands:
                    for idx_m, m in enumerate(isl.get("members") or []):
                        if isinstance(m, dict) and m.get("hash") == e.get("hash"):
                            isl["members"][idx_m] = dict(e)
                if e.get("hash") not in win_hashes:
                    before_wins = len(self.wins)
                    self._check_win(e)
                    if len(self.wins) > before_wins:
                        win_hashes.add(e.get("hash"))
        self._checkpoint(self.elapsed_before)
        if rescued:
            self.rec.log("evo", f"rescued {rescued}/{len(targets)} cliff-hugged archive entries via MC-safe V_rect backoff")
        return rescued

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
        if (e["in_class"] and (e.get("audit") or {}).get("passed") and self._coldstart_ok(e)
                and e["g_net"] >= self.cfg.win_margin * bar and med is not None and med >= bar):
            w = {"name": e["name"], "hash": e["hash"], "g_net": e["g_net"], "bar": bar,
                 "ratio": e["g_net"] / bar, "mc_median": med, "generation": self.generation, "island": e["island"]}
            with self._lock:
                self.wins.append(w)
            self.rec.event("win", **w)
            self.rec.write_json(f"wins/{e['hash']}.json", e)
            self.rec.log("WIN", f"{e['name']} G={e['g_net']:.3f} = {w['ratio']:.3f} x bar {bar:.3f} "
                                f"(MC median {med:.3f}); the run continues")

    def _update_island(self, isl: dict, fresh: List[dict], parent_meta: Optional[dict] = None) -> None:
        dead = [e for e in fresh if not e["g_net"] > 0]
        for e in dead:   # not a parent: breeding from it repeats its fault; the repair operator gets it
            pv = e.get("port_vs_fbr")
            self._failure(isl, e.get("op", "?"), e.get("genome"), f"harvests nothing: G = {e['g_net']:.4g}"
                          + (f", port_vs_fbr = {pv:.3g}" if pv is not None else "")
                          + (f", switch_ons_per_cycle = {e['switch_ons_per_cycle']:g}"
                             if e.get("switch_ons_per_cycle") is not None else "")
                          + (f". Diagnosis: {e['diagnosis']}" if e.get("diagnosis") else ""))
        fresh = [e for e in fresh if e["g_net"] > 0]
        if self.cfg.require_coldstart:
            fresh = [e for e in fresh if self._coldstart_ok(e)]
        if self.cfg.strict_hill_climb and fresh:
            from .evo_pareto import pareto_a_cost
            meta = parent_meta or {}
            admitted = []
            for e in fresh:
                p_g = float(meta.get("parent_ltspice_g", e.get("parent_ltspice_g", 0.0)) or 0.0)
                p_cost = meta.get("min_parent_cost", e.get("min_parent_cost", math.inf))
                p_cost = math.inf if p_cost is None else float(p_cost)
                p_wv = float(meta.get("parent_wide_v", e.get("parent_wide_v", 0.0)) or 0.0)
                hw = e.get("hardware") or (hardware(parse_genome(e["genome"])) if e.get("genome") else {})
                e_cost = pareto_a_cost(hw)
                e_wv = float(e.get("g_wide_v") or (e.get("pareto_b") or {}).get("g_wide_v") or 0.0)
                beats_g = e["g_net"] > p_g + 1e-6
                beats_cost = (e_cost < p_cost - 1e-9) and bool(e.get("archived_new_cell"))
                beats_wide = (isl.get("pareto_target") == "wide_vrect") and (e_wv > p_wv + 1e-6)
                if beats_g or beats_cost or beats_wide:
                    admitted.append(e)
                else:
                    with self._lock:
                        self.stats["hillclimb_rejected"] += 1
                    self._failure(
                        isl, e.get("op", "?"), e.get("genome"),
                        f"strict_hill_climb: LTspice G={e['g_net']:.3f} <= parent G={p_g:.3f}",
                    )
            fresh = admitted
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
        if self.cfg.specialist_team:
            for e in entries:
                e["bottlenecks"] = classify_bottlenecks(e, self.a)
            reply = self._ask("ledger_critic",
                              critic_analyse_messages(self.a, [self._view(e) for e in entries], self.human,
                                                      require_coldstart=self.cfg.require_coldstart),
                              isl["id"])
            with self._lock:
                self.specialist_stats["ledger_critic"]["calls"] += 1
            if reply.error:
                return
            diags = parse_critic_diagnoses(reply.answer)
            with self._lock:
                for e in isl["members"] + (isl.get("coldstart_pending") or []) + entries:
                    d = diags.get(e["name"])
                    if d:
                        e["diagnosis"] = f"{d.get('diagnosis', '')} Lever: {d.get('lever', '')}".strip()
                        if d.get("bottlenecks"):
                            e["bottlenecks"] = list(dict.fromkeys((e.get("bottlenecks") or []) + d["bottlenecks"]))
                        if d.get("recommended_specialist"):
                            e["recommended_specialist"] = d["recommended_specialist"]
            self._note(parse_notebook(reply.answer, key="lessons"))
            return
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

    def pareto_summary(self) -> dict:
        """Compute Pareto-A (hardware cost vs G_net) and Pareto-B (V_rect grid envelope + 2D HV) over archive."""
        from .evo_pareto import VRECT_UNIFORM_GRID, envelope_auc, hypervolume_2d, pareto_a_cost, pareto_front_2d
        entries = self.archive.entries()
        pts_a = [(pareto_a_cost(e.get("hardware") or {}), float(e["g_net"])) for e in entries if e.get("g_net", 0) > 0]
        front_a = pareto_front_2d(pts_a, maximize=(False, True)) if pts_a else []
        max_cost_ref = max([p[0] for p in pts_a], default=0.0) + 10.0
        hv_a = hypervolume_2d(pts_a, (max_cost_ref, 0.0), maximize=(False, True)) if pts_a else 0.0

        pts_b = []
        grid_vecs = []
        for e in entries:
            pb = e.get("pareto_b")
            if isinstance(pb, dict) and pb.get("gains"):
                gs = [float(x) for x in pb["gains"]]
                grid_vecs.append(gs)
                g_pk = float(pb.get("g_peak") or max(gs, default=0.0))
                g_wv = float(pb.get("g_wide_v") or (sum(gs) / len(gs) if gs else 0.0))
                pts_b.append((g_pk, g_wv))
        front_b = pareto_front_2d(pts_b, maximize=(True, True)) if pts_b else []
        hv_b = hypervolume_2d(pts_b, (0.0, 0.0), maximize=(True, True)) if pts_b else 0.0
        env = [max(v[k] for v in grid_vecs) for k in range(len(VRECT_UNIFORM_GRID))] if grid_vecs else []
        env_mean = sum(env) / len(env) if env else 0.0
        env_auc = envelope_auc(grid_vecs, VRECT_UNIFORM_GRID) if grid_vecs else 0.0
        return {
            "pareto_a": {"n_points": len(pts_a), "front": [list(p) for p in front_a],
                         "hv": round(hv_a, 4), "ref": [round(max_cost_ref, 2), 0.0]},
            "pareto_b": {"n_points": len(pts_b), "front": [list(p) for p in front_b],
                         "hv": round(hv_b, 4), "ref": [0.0, 0.0],
                         "grid": list(VRECT_UNIFORM_GRID), "envelope": [round(x, 4) for x in env],
                         "envelope_mean": round(env_mean, 4), "envelope_auc": round(env_auc, 4)},
        }

    @staticmethod
    def _view(e: dict) -> dict:
        d = {k: e.get(k) for k in ("name", "hash", "op", "g_net", "p_out_w", "p_ctrl_w", "vrect",
                                   "port_vs_fbr", "switch_ons_per_cycle", "losses", "error", "diagnosis", "notes",
                                   "genome", "in_class")}
        for k in ("specialist", "coldstart", "bottlenecks", "pareto_a_cost", "g_wide_v"):
            if e.get(k) is not None:
                d[k] = e[k]
        return d

    # ------------------------------------------------------------------ checkpoint
    def _checkpoint(self, elapsed: float) -> None:
        state = {"generation": self.generation, "archive": self.archive.to_json(), "islands": self.islands,
                 "notebook": self.notebook, "op_stats": self.op_stats, "specialist_stats": self.specialist_stats,
                 "history": self.history[-400:],
                 "seen": sorted(self.seen), "seen_reduced": self.seen_reduced,
                 "attempts": self.attempts, "attempts_reduced": self.attempts_reduced,
                 "session": self.session, "wins": self.wins, "stats": self.stats, "lab_best": self.lab_best,
                 "stagnant_cycles": self.stagnant_cycles, "dead_llm_generations": self.dead_llm_generations,
                 "elapsed_s": elapsed, "human": self.human, "config": asdict(self.cfg), "arena": self.a.id}
        self.rec.write_json("state.json", state)
        arch_doc = {"entries": self.archive.top(len(self.archive)),
                    "pareto": [self._view(e) | {"hardware": e["hardware"]} for e in self.archive.pareto()]}
        if self.cfg.eval_pareto_grid:
            arch_doc["pareto_ab"] = self.pareto_summary()
        self.rec.write_json("archive.json", arch_doc)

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
            isl.setdefault("specialist", "power_stage")
            isl.setdefault("pareto_target", "peak_gain")
            isl.setdefault("coldstart_pending", [])
        self.notebook = s.get("notebook", [])
        for op, st in (s.get("op_stats") or {}).items():
            if op in self.op_stats:
                self.op_stats[op].update(st)
        for sp_role, st in (s.get("specialist_stats") or {}).items():
            if sp_role in self.specialist_stats:
                self.specialist_stats[sp_role].update(st)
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
        self.rescue_cliff_archive()
        return True
