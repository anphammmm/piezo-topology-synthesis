"""Prefix grammar of the 417-token v1 circuit language (core_tokens.VOCAB): the tokens allowed after any prefix, so
that a model's sampler can mask everything else. Note: Grammar constrains the 417-token v1 VOCAB only (pushing any
VOCAB_V2-only token raises TokenError). Every sequence it lets through to <eos> decodes into a genome that passes
parse_genome; with default max_len=None it accepts every sequence the v1 encoder writes (within any given ClassLimits).

Walk: after <bos> only VSS. From a pin: its partner pin, and its net, or (if it has none yet) any reserved hub,
an existing internal net or the next free N<k>, never the partner's net. From a hub: the pins on it, the pins
without a net (unless the partner sits on this hub), both pins of the next free number of each device type, and
the harness partner (PZP-PZN, OUT-VSS). <attr> only at VSS once every pin has a net, PZP, PZN and OUT each hold
a pin, every internal net holds two or more, and OUT reaches PZP through the devices and piezo (PZP-PZN).
Sections: each R/C/L/D device gets one attribute of its kind; detectors (only when a switch exists) before
phases; a phase is triggered by a detector or by the end of an EARLIER phase and closes distinct switches (none: a delay);
<eos> once every switch is in a phase and every detector triggers one.

Hardware-class constraints (optional ClassLimits) mask device starts, diode models, C/L value bins, detectors and
phases so decoded circuits satisfy validate_genome(g, limits) == [] by construction. Exact device-slot capacity
pruning and phase/detector forcing prevent unrecoverable deadlocks. Optional max_len is a sampling closure guard
(applying a conservative walk-closure margin so autoregressive decoding finishes within max_len; default None for
exact prefix validation)."""
from __future__ import annotations

import math
from collections import Counter, deque
from typing import Dict, Optional, Sequence, Set, Tuple

from .core_tokens import (ABS, ATTR, BOS, DET, DEV_TYPES, END, EOS, FALL, HYST, HUB_OF, LC, MAX_DEV, MAX_NETS,
                          MODELS, N_BINS, PH, RISE, TOKEN_ID, TOKEN_ID_V2, VALUED, VALUES, CP, TokenError, bin_value)
from .core_tokens import CORE_MAX_COMPONENTS as MAX_COMPONENTS
from .core_tokens import CORE_MAX_DETECTORS as MAX_DETECTORS
from .core_tokens import CORE_MAX_PHASES as MAX_PHASES
from .evo_arena import ClassLimits

DEFAULT_MAX_LEN = 256
_RESERVED = set(HUB_OF.values())
_PARTNER_HUB = {"PZP": "PZN", "PZN": "PZP", "OUT": "VSS", "VSS": "OUT"}
_HUBS = _RESERVED | {f"N{k}" for k in range(1, MAX_NETS + 1)}
_PASS_MODELS = frozenset(m for m in MODELS if m != "DACT")
_C_BINS = tuple(bin_value("C", k) for k in range(N_BINS))
_L_BINS = tuple(bin_value("L", k) for k in range(N_BINS))
_R_BINS = tuple(bin_value("R", k) for k in range(N_BINS))
_VAL_TOK_SET = frozenset(VALUES)
_MIN_BIN_C = _C_BINS[0]
_MIN_BIN_L = _L_BINS[0]
_LIM_TOL = 1.0 + 1e-9
_BRIDGE_PREF = ("R", "D", "C", "L", "S")
_DUMMY_R_THRESHOLD = 5e6
_V_ANY = "<v_any>"
_V_R_LO = "<v_r_lo>"
_V_DUMMY_R = "<v_dummy_r>"


def _partner(pin: str) -> str:
    d, p = pin.split(".")
    return f"{d}.{3 - int(p)}"


class Grammar:
    """Strict prefix grammar constraining the 417-token v1 core_tokens.VOCAB (rejects VOCAB_V2-only tokens)."""

    def __init__(self, limits: Optional[ClassLimits] = None, max_len: Optional[int] = None) -> None:
        self.limits = limits
        self.max_len = max_len
        self.n_tok = 0
        self.done = False
        self.sec = "start"            # start, walk, attr, det, ph, end
        self.last: Optional[str] = None
        self.count = {t: 0 for t in DEV_TYPES}
        self.devs: Set[str] = set()
        self.pin_net: Dict[str, str] = {}
        self.n_int = 0
        self.hubs_seen: Set[str] = set()
        self.pending: Optional[str] = None   # a device waiting for its attribute
        self.given: Set[str] = set()
        self.used_c = 0.0
        self.used_l = 0.0
        self.n_act_used = 0
        self.n_pass_used = 0
        self.n_dummy_r = 0
        self.expect: Optional[str] = None    # the next field of a detector or phase record
        self.rec: dict = {}
        self.n_det = 0
        self.n_ph = 0
        self.det_used: Set[str] = set()
        self.sw_used: Set[str] = set()
        self.max_phases = min(MAX_PHASES, max(0, limits.n_phase)) if limits is not None else MAX_PHASES
        lim_det = getattr(limits, "n_det", MAX_DETECTORS) if limits is not None else MAX_DETECTORS
        self.max_detectors = min(MAX_DETECTORS, self.max_phases, max(0, lim_det))
        self.max_of_type = {t: self._compute_type_cap(t) for t in DEV_TYPES}

    def _compute_type_cap(self, t: str) -> int:
        lim = self.limits
        if lim is None:
            return MAX_DEV
        if t == "R":
            return MAX_DEV
        if t == "S":
            return 0 if self.max_phases == 0 else min(MAX_DEV, max(0, lim.n_switch))
        if t == "C":
            if lim.n_cap <= 0 or lim.c_flying_f <= 0.0:
                return 0
            return min(MAX_DEV, lim.n_cap, int(math.floor(lim.c_flying_f * _LIM_TOL / _MIN_BIN_C)))
        if t == "L":
            if lim.n_ind <= 0 or lim.l_total_h <= 0.0:
                return 0
            return min(MAX_DEV, lim.n_ind, int(math.floor(lim.l_total_h * _LIM_TOL / _MIN_BIN_L)))
        if t == "D":
            return min(MAX_DEV, max(0, lim.n_act) + max(0, lim.n_pass_diode))
        return MAX_DEV

    # ------------------------------------------------------------ queries
    def _devices(self, t: str) -> Set[str]:
        return {f"{t}{k}" for k in range(1, self.count[t] + 1)}

    def _rem_tokens(self) -> int:
        return (self.max_len - self.n_tok) if self.max_len is not None else 10 ** 9

    def _min_post_attr(self, add_type: Optional[str] = None) -> int:
        """Exact minimum tokens needed from <attr> through <eos> (inclusive)."""
        n_attr = self.count["R"] + self.count["C"] + self.count["L"] + self.count["D"]
        n_sw = self.count["S"]
        if add_type in ("R", "C", "L", "D"):
            n_attr += 1
        elif add_type == "S":
            n_sw += 1
        return 2 + 2 * n_attr + (10 + n_sw if n_sw > 0 else 0)

    def _min_after_sections(self, n_det: int, n_unused_det: int, n_unused_sw: int) -> int:
        """Exact minimum tokens needed from a section boundary (<det>/<ph>/<eos>) through <eos>."""
        if self.count["S"] == 0:
            return 1
        if n_det == 0:
            return 5 + 5 + n_unused_sw + 1
        if n_unused_det == 0 and n_unused_sw == 0:
            return 1
        n_req_ph = max(n_unused_det, 1 if n_unused_sw > 0 else 0)
        return 5 * n_req_ph + n_unused_sw + 1

    def _components_uf(self) -> Tuple[Dict[str, str], Set[str], Set[str]]:
        """Union-find on hubs seen in placed pins plus internal PZP-PZN edge."""
        hubs = set(self.pin_net.values()) | {"PZP", "PZN", "OUT", "VSS"}
        root = {h: h for h in hubs}

        def find(h: str) -> str:
            while root[h] != h:
                root[h] = root[root[h]]
                h = root[h]
            return h

        root[find("PZP")] = find("PZN")
        for d in self.devs:
            p1, p2 = self.pin_net.get(f"{d}.1"), self.pin_net.get(f"{d}.2")
            if p1 is not None and p2 is not None:
                root[find(p1)] = find(p2)
        ro, rp = find("OUT"), find("PZP")
        out_comp = {h for h in hubs if find(h) == ro}
        pz_comp = {h for h in hubs if find(h) == rp}
        return root, out_comp, pz_comp

    def _can_close(self) -> bool:
        if any(f"{d}.{p}" not in self.pin_net for d in self.devs for p in (1, 2)):
            return False
        n = Counter(self.pin_net.values())
        if any(n[h] < 1 for h in ("PZP", "PZN", "OUT")):
            return False
        if any(n[f"N{k}"] < 2 for k in range(1, self.n_int + 1)):
            return False
        _, out_comp, pz_comp = self._components_uf()
        return "PZP" in out_comp and "OUT" in pz_comp

    def _walk_adj(self) -> Dict[str, Set[str]]:
        adj: Dict[str, Set[str]] = {}
        for h, p in _PARTNER_HUB.items():
            adj.setdefault(h, set()).add(p)
        for pin, hub in self.pin_net.items():
            adj.setdefault(pin, set()).add(hub)
            adj.setdefault(hub, set()).add(pin)
        for d in self.devs:
            p1, p2 = f"{d}.1", f"{d}.2"
            if p1 in self.pin_net or p2 in self.pin_net or p1 == self.last or p2 == self.last:
                adj.setdefault(p1, set()).add(p2)
                adj.setdefault(p2, set()).add(p1)
        return adj

    def _dist_from_vss(self) -> Dict[str, int]:
        adj = self._walk_adj()
        dist: Dict[str, int] = {"VSS": 0}
        q: deque = deque(["VSS"])
        while q:
            u = q.popleft()
            du = dist[u]
            for v in adj.get(u, ()):
                if v not in dist:
                    dist[v] = du + 1
                    q.append(v)
        return dist

    def _bfs_to_targets(self, targets: Set[str]) -> Tuple[int, Set[str]]:
        """Shortest distance and optimal next tokens from self.last to any vertex in targets over existing edges."""
        start = self.last
        if start is None:
            return (0, set()) if "VSS" in targets else (999999, set())
        if start in targets:
            return 0, set()
        adj = self._walk_adj()
        dist: Dict[str, int] = {start: 0}
        first: Dict[str, Set[str]] = {start: set()}
        q: deque = deque([start])
        best_d = 999999
        best_steps: Set[str] = set()
        while q:
            u = q.popleft()
            du = dist[u]
            if du >= best_d:
                break
            for v in adj.get(u, ()):
                dv = du + 1
                step = {v} if u == start else first[u]
                if v in targets:
                    if dv < best_d:
                        best_d = dv
                        best_steps = set(step)
                    elif dv == best_d:
                        best_steps |= step
                if v not in dist:
                    dist[v] = dv
                    first[v] = set(step)
                    q.append(v)
                elif dist[v] == dv:
                    first[v] |= step
        return best_d, best_steps

    def _walk_raw(self) -> Set[str]:
        last = self.last
        if last is None:
            return {"VSS"}
        if last not in _HUBS:   # a pin
            a = {_partner(last)}
            net = self.pin_net.get(last)
            if net is not None:
                return a | {net}
            hubs = _RESERVED | {f"N{k}" for k in range(1, self.n_int + 1)}
            if self.n_int < MAX_NETS:
                hubs.add(f"N{self.n_int + 1}")
            return a | (hubs - {self.pin_net.get(_partner(last))})
        a = {p for p, h in self.pin_net.items() if h == last}
        for d in self.devs:
            for p in (f"{d}.1", f"{d}.2"):
                if p not in self.pin_net and self.pin_net.get(_partner(p)) != last:
                    a.add(p)
        if len(self.devs) < MAX_COMPONENTS:
            for t in DEV_TYPES:
                k = self.count[t] + 1
                if k <= self.max_of_type[t]:
                    a |= {f"{t}{k}.1", f"{t}{k}.2"}
        if last in _PARTNER_HUB:
            a.add(_PARTNER_HUB[last])
        if last == "VSS" and self._can_close():
            a.add(ATTR)
        return a

    def _walk_deficiencies(self):
        pin_cnt = Counter(self.pin_net.values())
        unplaced = [f"{d}.{p}" for d in sorted(self.devs) for p in (1, 2) if f"{d}.{p}" not in self.pin_net]
        dangling = {f"N{k}" for k in range(1, self.n_int + 1) if pin_cnt[f"N{k}"] < 2}
        missing = {h for h in ("PZP", "PZN", "OUT") if pin_cnt[h] < 1}
        _, out_comp, pz_comp = self._components_uf()
        need_bridge = (not missing) and ("PZP" not in out_comp)
        return unplaced, dangling, missing, out_comp, pz_comp, need_bridge

    def _rem_devices(self) -> int:
        return min(
            MAX_COMPONENTS - len(self.devs),
            sum(max(0, self.max_of_type[t] - self.count[t]) for t in DEV_TYPES),
        )

    def _slots_needed(self, unplaced: Sequence[str], dangling: Set[str], missing: Set[str],
                      out_comp: Set[str], pz_comp: Set[str],
                      pin_net: Optional[Dict[str, str]] = None) -> int:
        """Exact lower bound on distinct future pin placements required to satisfy _can_close()."""
        pnet = self.pin_net if pin_net is None else pin_net
        slots = len(dangling) + len(missing)
        if "PZP" not in out_comp:
            unp_out = any(pnet.get(_partner(p)) in out_comp for p in unplaced)
            unp_pz = any(pnet.get(_partner(p)) in pz_comp for p in unplaced)
            if not ("OUT" in missing or (dangling & out_comp) or unp_out):
                slots += 1
            if not (({"PZP", "PZN"} & missing) or (dangling & pz_comp) or unp_pz):
                slots += 1
        return slots

    def _slots_after_pin(self, pin: str, hub: str) -> int:
        """Exact _slots_needed after placing pin on hub (sound one-step lookahead)."""
        pin_net = dict(self.pin_net)
        pin_net[pin] = hub
        devs = self.devs | {pin.split(".")[0]}
        pin_cnt = Counter(pin_net.values())
        n_int = self.n_int + (1 if hub == f"N{self.n_int + 1}" else 0)
        unplaced = [f"{d}.{p}" for d in devs for p in (1, 2) if f"{d}.{p}" not in pin_net]
        dangling = {f"N{k}" for k in range(1, n_int + 1) if pin_cnt[f"N{k}"] < 2}
        missing = {h for h in ("PZP", "PZN", "OUT") if pin_cnt[h] < 1}
        hubs = set(pin_cnt) | {"PZP", "PZN", "OUT", "VSS"}
        root = {h: h for h in hubs}

        def find(h: str) -> str:
            while root[h] != h:
                root[h] = root[root[h]]
                h = root[h]
            return h

        root[find("PZP")] = find("PZN")
        for d in devs:
            p1, p2 = pin_net.get(f"{d}.1"), pin_net.get(f"{d}.2")
            if p1 is not None and p2 is not None:
                root[find(p1)] = find(p2)
        ro, rp = find("OUT"), find("PZP")
        out_comp = {h for h in hubs if find(h) == ro}
        pz_comp = {h for h in hubs if find(h) == rp}
        return self._slots_needed(unplaced, dangling, missing, out_comp, pz_comp, pin_net=pin_net)

    def _prune_slot_deadlocks(self, raw: Set[str], u: int, slots: int, rem_dev: int) -> Set[str]:
        """100% sound one-step device-slot capacity guard: drop any token making cap_after < slots_after."""
        cap = u + 2 * rem_dev
        if cap > slots + 2 or self.last is None:
            return raw
        last = self.last
        pruned: Set[str] = set()
        if last not in _HUBS:
            if last in self.pin_net:
                return raw
            for tok in raw:
                if tok in _HUBS:
                    if cap - 1 < self._slots_after_pin(last, tok):
                        continue
                pruned.add(tok)
            return pruned or raw
        for tok in raw:
            if tok == ATTR or tok in _HUBS:
                pruned.add(tok)
                continue
            d = tok.split(".")[0]
            if d not in self.devs or tok not in self.pin_net:
                if cap - 1 < self._slots_after_pin(tok, last):
                    continue
            pruned.add(tok)
        return pruned or raw

    def _close_budget_est(self, unplaced, dangling, missing, out_comp, pz_comp) -> int:
        """Conservative token estimate to resolve all walk deficiencies and return to VSS."""
        u, d, m = len(unplaced), len(dangling), len(missing)
        slots = self._slots_needed(unplaced, dangling, missing, out_comp, pz_comp)
        need_dev = max(0, (slots - u + 1) // 2)
        d_here = self._dist_from_vss().get(self.last, 3 * self.n_int + 4) if self.last is not None else 0
        return d_here + 3 * u + 6 * need_dev + 4 * d + 2 * m + 10

    def _pick_bridge_device(self, raw: Set[str]) -> Set[str]:
        for t in _BRIDGE_PREF:
            tok = f"{t}{self.count[t] + 1}.1"
            if tok in raw:
                return {tok}
        return raw

    def _closing_walk_moves(self, raw: Set[str]) -> Set[str]:
        """Monotonic closing moves from any walk state toward VSS -> <attr>."""
        if self._can_close():
            if self.last == "VSS":
                return {ATTR} if ATTR in raw else raw
            _, steps = self._bfs_to_targets({"VSS"})
            return (steps & raw) or raw
        last = self.last
        unplaced, dangling, missing, out_comp, pz_comp, need_bridge = self._walk_deficiencies()
        # Case A: last is an unplaced pin -> attach immediately to an existing hub (never open new N<k>)
        if last not in _HUBS and last not in self.pin_net:
            new_n = f"N{self.n_int + 1}"
            hubs = {h for h in raw if h in _HUBS and h != new_n}
            if not hubs:
                return raw
            pnet = self.pin_net.get(_partner(last))
            if dangling & hubs:
                return dangling & hubs
            if missing & hubs:
                if pnet in pz_comp and "OUT" in (missing & hubs):
                    return {"OUT"}
                if pnet in out_comp and ({"PZP", "PZN"} & missing & hubs):
                    return {"PZP", "PZN"} & missing & hubs
                return missing & hubs
            if need_bridge:
                if pnet in out_comp and (pz_comp & hubs):
                    return pz_comp & hubs
                if pnet in pz_comp and (out_comp & hubs):
                    return out_comp & hubs
            dist_vss = self._dist_from_vss()
            best_d = min(dist_vss.get(h, 999999) for h in hubs)
            return {h for h in hubs if dist_vss.get(h, 999999) == best_d}
        # Case B: last is an already-placed pin (use exact same target priority as Case C to avoid 2-cycles)
        if last not in _HUBS:
            part = _partner(last)
            if part not in self.pin_net and part in raw:
                return {part}
            if dangling:
                d_t, steps = self._bfs_to_targets(dangling)
                if d_t < 999999 and (steps & raw):
                    return steps & raw
            if unplaced:
                if missing:
                    d_m, steps = self._bfs_to_targets(missing)
                    if d_m < 999999 and (steps & raw):
                        return steps & raw
                placed_partners = {_partner(p) for p in unplaced if _partner(p) in self.pin_net}
                if placed_partners:
                    d_p, steps = self._bfs_to_targets(placed_partners)
                    if d_p < 999999 and (steps & raw):
                        return steps & raw
            elif missing:
                d_m, steps = self._bfs_to_targets(missing)
                if d_m < 999999 and (steps & raw):
                    return steps & raw
            elif need_bridge:
                d_b, steps = self._bfs_to_targets(out_comp | pz_comp)
                if d_b < 999999 and (steps & raw):
                    return steps & raw
            net = self.pin_net[last]
            return {net} if net in raw else raw
        # Case C: last is a hub
        if dangling:
            if last in dangling:
                avail_u = {p for p in unplaced if p in raw}
                if avail_u:
                    return avail_u
                return self._pick_bridge_device(raw)
            d_t, steps = self._bfs_to_targets(dangling)
            if d_t < 999999 and (steps & raw):
                return steps & raw
        if unplaced:
            avail_u = {p for p in unplaced if p in raw}
            if last in missing and avail_u:
                return avail_u
            if missing:
                d_m, steps = self._bfs_to_targets(missing)
                if d_m < 999999 and (steps & raw):
                    return steps & raw
            # Prefer stepping to an already-placed partner so its unplaced pin can land directly on a needed hub
            placed_partners = {_partner(p) for p in unplaced if _partner(p) in self.pin_net}
            partners_here = placed_partners & raw
            if partners_here and (missing or need_bridge):
                return partners_here
            if not avail_u and placed_partners:
                d_p, steps = self._bfs_to_targets(placed_partners)
                if d_p < 999999 and (steps & raw):
                    return steps & raw
            if avail_u:
                return avail_u
            return partners_here or raw
        # No dangling nets and no unplaced pins, yet missing reserved hubs or OUT disconnected from PZP
        if last in missing:
            return self._pick_bridge_device(raw)
        if missing:
            d_m, steps = self._bfs_to_targets(missing)
            if d_m < 999999 and (steps & raw):
                return steps & raw
        if need_bridge and last not in (out_comp | pz_comp):
            d_b, steps = self._bfs_to_targets(out_comp | pz_comp)
            if d_b < 999999 and (steps & raw):
                return steps & raw
        return self._pick_bridge_device(raw)

    def _walk(self) -> Set[str]:
        raw = self._walk_raw()
        if self.last is None:
            return raw
        unplaced, dangling, missing, out_comp, pz_comp, need_bridge = self._walk_deficiencies()
        u = len(unplaced)
        slots = self._slots_needed(unplaced, dangling, missing, out_comp, pz_comp)
        rem_dev = self._rem_devices()
        raw = self._prune_slot_deadlocks(raw, u, slots, rem_dev)
        if self.max_len is None:
            return raw
        rem = self._rem_tokens()
        post = self._min_post_attr()
        slack = rem - post
        if self._can_close():
            dist_vss = self._dist_from_vss()
            d_here = dist_vss.get(self.last, 0)
            pruned: Set[str] = set()
            for tok in raw:
                if tok == ATTR:
                    pruned.add(tok)
                    continue
                if "." in tok and tok.split(".")[0] not in self.devs:
                    # New optional device: needs >= 4 walk tokens (pin1, pin2, hub!=VSS, return) + post + margin
                    if rem < self._min_post_attr(tok[0]) + 4 + d_here + 4:
                        continue
                    pruned.add(tok)
                    continue
                dv = dist_vss.get(tok, d_here + 1)
                if 1 + dv + post <= rem:
                    pruned.add(tok)
            return pruned or self._closing_walk_moves(raw)
        need_dev = max(0, (slots - u + 1) // 2)
        close_est = self._close_budget_est(unplaced, dangling, missing, out_comp, pz_comp)
        if slack <= close_est or rem_dev <= need_dev:
            return self._closing_walk_moves(raw)
        # Soft budget guard: stop opening optional new internal nets or extra devices when nearing limits
        if self.last not in _HUBS and self.last not in self.pin_net:
            new_n = f"N{self.n_int + 1}"
            if new_n in raw and (slack <= close_est + 10 or rem_dev <= need_dev + 1):
                raw = raw - {new_n}
            return raw
        if self.last in _HUBS:
            pruned = set()
            for tok in raw:
                if "." in tok:
                    d = tok.split(".")[0]
                    if d not in self.devs:
                        extra_cost = self._min_post_attr(d[0]) - post + 4
                        if slack - extra_cost <= close_est + 4:
                            continue
                pruned.add(tok)
            return pruned or raw
        return raw

    def _attr_allowed(self, dev: str) -> Set[str]:
        t = dev[0]
        lim = self.limits
        if t == "R":
            return set(VALUES)
        if t == "C":
            if lim is None:
                return set(VALUES)
            rem_other = sum(1 for d in self._devices("C") if d not in self.given and d != dev)
            budget = lim.c_flying_f * _LIM_TOL - self.used_c - rem_other * _MIN_BIN_C
            return {VALUES[k] for k in range(N_BINS) if _C_BINS[k] <= budget}
        if t == "L":
            if lim is None:
                return set(VALUES)
            rem_other = sum(1 for d in self._devices("L") if d not in self.given and d != dev)
            budget = lim.l_total_h * _LIM_TOL - self.used_l - rem_other * _MIN_BIN_L
            return {VALUES[k] for k in range(N_BINS) if _L_BINS[k] <= budget}
        if t == "D":
            if lim is None:
                return set(MODELS)
            out: Set[str] = set()
            if self.n_act_used < lim.n_act:
                out.add("DACT")
            if self.n_pass_used < lim.n_pass_diode:
                out |= _PASS_MODELS
            return out
        return set(VALUES) if t in VALUED else set(MODELS)

    def _next_sections(self) -> Set[str]:
        a = set()
        switches = self._devices("S")
        unused_det = {f"Z{k}" for k in range(1, self.n_det + 1)} - self.det_used
        unused_sw = switches - self.sw_used
        rem = self._rem_tokens()
        if self.sec in ("attr", "det") and switches and self.n_det < self.max_detectors:
            if self.n_det == 0 or rem >= 5 + 5 * (self.n_det + 1) + len(unused_sw) + 1:
                a.add(DET)
        if self.n_det >= 1 and self.n_ph < self.max_phases:
            if unused_det or unused_sw or rem >= 6:
                a.add(PH)
        if not unused_sw and not unused_det:
            a.add(EOS)
        return a

    def _record(self) -> Set[str]:
        e = self.expect
        if e is None:
            return self._next_sections()
        if e == "zid":
            return {f"Z{self.n_det}"}
        if e == "plus":
            return set(self.hubs_seen)
        if e == "minus":
            return self.hubs_seen - {self.rec["plus"]}
        if e == "edge":
            return {RISE, FALL}
        if e == "opt_hyst":
            rem = self._rem_tokens()
            unused_det = {f"Z{k}" for k in range(1, self.n_det + 1)} - self.det_used
            unused_sw = self._devices("S") - self.sw_used
            need_after = self._min_after_sections(self.n_det, len(unused_det), len(unused_sw))
            nxt = self._next_sections()
            return ({HYST} | nxt) if rem >= 2 + need_after else nxt
        if e in ("hyst_v", "abs_v", "lc_v"):
            return set(VALUES)
        if e == "pid":
            return {f"P{self.n_ph}"}
        if e == "trig":
            rem = self._rem_tokens()
            unused_det = {f"Z{k}" for k in range(1, self.n_det + 1)} - self.det_used
            unused_sw = self._devices("S") - self.sw_used
            max_extra_len = max(0, (rem - 4 - len(unused_sw)) // 5) if self.max_len is not None else self.max_phases
            phases_after = min(self.max_phases - self.n_ph, max_extra_len)
            if len(unused_det) > phases_after and unused_det:
                return set(unused_det)
            a = {f"Z{k}" for k in range(1, self.n_det + 1)}
            if self.n_ph > 1 and rem >= 2 + 2 + 5 * len(unused_det) + len(unused_sw) + 1:
                a.add(END)
            return a
        if e == "trig_p":
            return {f"P{k}" for k in range(1, self.n_ph)}
        if e == "sw":
            rem = self._rem_tokens()
            unused_det = {f"Z{k}" for k in range(1, self.n_det + 1)} - self.det_used
            unused_sw = self._devices("S") - self.sw_used
            avail_sw = self._devices("S") - self.rec["sw"]
            can_more_ph = (self.n_ph < self.max_phases) and (
                rem >= 2 + 5 * max(1, len(unused_det)) + len(unused_sw) + 1
            )
            can_add_extra_sw = rem >= 1 + len(unused_sw) + 2 + 5 * len(unused_det) + 1
            if unused_sw and not can_more_ph:
                return avail_sw if can_add_extra_sw else set(unused_sw)
            a = set(avail_sw) if can_add_extra_sw else (set(unused_sw) & avail_sw)
            a.add(ABS)
            if self.count["L"]:
                req_after = max(len(unused_det), 1 if (unused_sw and can_more_ph) else 0)
                if rem >= 4 + 5 * req_after + len(unused_sw) + 1:
                    a.add(LC)
            return a
        if e == "lc_l":
            return self._devices("L")
        if e == "lc_c":
            return self._devices("C") | {CP}
        raise AssertionError(e)

    def allowed(self) -> Set[str]:
        if self.done:
            return set()
        if self.sec == "start":
            return {BOS}
        if self.sec == "walk":
            return self._walk()
        if self.sec == "attr":
            if self.pending is not None:
                return self._attr_allowed(self.pending)
            need = {d for t in ("R", "C", "L", "D") for d in self._devices(t)} - self.given
            return need if need else self._next_sections()
        return self._record()

    # ------------------------------------------------------------ updates
    def push(self, tok: str) -> None:
        if tok not in TOKEN_ID and tok in TOKEN_ID_V2:
            raise TokenError([f"{tok!r} is a VOCAB_V2 token; Grammar constrains the 417-token v1 VOCAB only"])
        a = self.allowed()
        if tok not in a:
            shown = ", ".join(sorted(a)[:12]) + (" ..." if len(a) > 12 else "")
            raise TokenError([f"{tok} is not allowed here (allowed: {shown or 'nothing'})"])
        self.n_tok += 1
        if self.sec == "start":
            self.sec = "walk"
        elif self.sec == "walk":
            self._walk_push(tok)
        elif self.sec == "attr" and tok not in (DET, PH, EOS):
            if self.pending is None:
                self.pending = tok
            else:
                if self.pending[0] == "C":
                    self.used_c += _C_BINS[int(tok[1:])]
                elif self.pending[0] == "L":
                    self.used_l += _L_BINS[int(tok[1:])]
                elif self.pending[0] == "R":
                    if _R_BINS[int(tok[1:])] >= _DUMMY_R_THRESHOLD:
                        self.n_dummy_r += 1
                elif self.pending[0] == "D":
                    if tok == "DACT":
                        self.n_act_used += 1
                    else:
                        self.n_pass_used += 1
                self.given.add(self.pending)
                self.pending = None
        else:
            self._record_push(tok)

    def _walk_push(self, tok: str) -> None:
        if tok == ATTR:
            self.sec = "attr"
            return
        last = self.last
        if tok in _HUBS:
            if tok.startswith("N") and tok not in self.hubs_seen:
                self.n_int += 1
            if last is not None and last not in _HUBS and last not in self.pin_net:
                self.pin_net[last] = tok
            self.hubs_seen.add(tok)
        else:
            d = tok.split(".")[0]
            if d not in self.devs:
                self.devs.add(d)
                self.count[d[0]] += 1
            if last in _HUBS and tok not in self.pin_net:
                self.pin_net[tok] = last
        self.last = tok

    def _record_push(self, tok: str) -> None:
        e = self.expect
        if e == "opt_hyst" and tok != HYST:
            e = self.expect = None
        if e is None:
            if tok == DET:
                self.sec, self.expect, self.rec = "det", "zid", {}
                self.n_det += 1
            elif tok == PH:
                self.sec, self.expect, self.rec = "ph", "pid", {"sw": set()}
                self.n_ph += 1
            else:
                self.sec, self.done = "end", True
            return
        nxt = {"zid": "plus", "plus": "minus", "minus": "edge", "edge": "opt_hyst", "opt_hyst": "hyst_v",
               "hyst_v": None, "pid": "trig", "trig_p": "sw", "abs_v": None, "lc_v": "lc_l", "lc_l": "lc_c",
               "lc_c": None}
        if e == "plus":
            self.rec["plus"] = tok
        if e == "trig":
            if tok == END:
                self.expect = "trig_p"
                return
            self.det_used.add(tok)
            self.expect = "sw"
            return
        if e == "sw":
            if tok == ABS:
                self.expect = "abs_v"
            elif tok == LC:
                self.expect = "lc_v"
            else:
                self.rec["sw"].add(tok)
                self.sw_used.add(tok)
            return
        self.expect = nxt[e]

    def clone(self) -> Grammar:
        """Fast O(1) structural copy of the live grammar state for lookahead pruning."""
        g = object.__new__(Grammar)
        g.limits = self.limits
        g.max_len = self.max_len
        g.n_tok = self.n_tok
        g.done = self.done
        g.sec = self.sec
        g.last = self.last
        g.count = dict(self.count)
        g.devs = set(self.devs)
        g.pin_net = dict(self.pin_net)
        g.n_int = self.n_int
        g.hubs_seen = set(self.hubs_seen)
        g.pending = self.pending
        g.given = set(self.given)
        g.used_c = self.used_c
        g.used_l = self.used_l
        g.n_act_used = self.n_act_used
        g.n_pass_used = self.n_pass_used
        g.n_dummy_r = self.n_dummy_r
        g.expect = self.expect
        g.rec = {k: (set(v) if isinstance(v, set) else v) for k, v in self.rec.items()}
        g.n_det = self.n_det
        g.n_ph = self.n_ph
        g.det_used = set(self.det_used)
        g.sw_used = set(self.sw_used)
        g.max_phases = self.max_phases
        g.max_detectors = self.max_detectors
        g.max_of_type = self.max_of_type
        return g

    def accepts(self, tokens: Sequence[str]) -> bool:
        """True when tokens follow this grammar's limits and max_len from <bos> to <eos>."""
        return accepts(tokens, limits=self.limits, max_len=self.max_len)


def _any_r_can_merge(gram: Grammar) -> bool:
    """True when two R devices in gram could merge in series or parallel under canonical_reduce."""
    if gram.count["R"] <= 1:
        return False
    seen_pairs: Set[Tuple[str, str]] = set()
    seen_internal: Set[str] = set()
    for k in range(1, gram.count["R"] + 1):
        na = gram.pin_net.get(f"R{k}.1")
        nb = gram.pin_net.get(f"R{k}.2")
        if na is None or nb is None:
            return True
        pair = (na, nb) if na <= nb else (nb, na)
        if pair in seen_pairs:
            return True
        seen_pairs.add(pair)
        for n in (na, nb):
            if n not in _RESERVED:
                if n in seen_internal:
                    return True
                seen_internal.add(n)
    return False


class _TrieNode:
    __slots__ = ("children", "dead")

    def __init__(self) -> None:
        self.children: Dict[str, _TrieNode] = {}
        self.dead: bool = False


class PrefixTrieBan:
    """Exact prefix-trie token mask that forbids repeating already-banned token sequences and
    recursively prunes forced dead-end continuation paths before decoding enters them."""

    def __init__(self, sequences: Optional[Sequence[Sequence[str]]] = None,
                 limits: Optional[ClassLimits] = None, max_len: Optional[int] = None,
                 collapse_values: bool = False) -> None:
        self._root = _TrieNode()
        self.limits = limits
        self.max_len = max_len
        self.collapse_values = collapse_values
        self._count = 0
        if sequences:
            for seq in sequences:
                self.add(seq)

    def __len__(self) -> int:
        return self._count

    def _token_key(self, gram: Optional[Grammar], tok: str) -> str:
        if not self.collapse_values or gram is None or tok not in _VAL_TOK_SET:
            return tok
        if gram.sec == "attr" and gram.pending is not None:
            ptype = gram.pending[0]
            if ptype in ("C", "L"):
                return _V_ANY
            if ptype == "R":
                is_dummy = _R_BINS[int(tok[1:])] >= _DUMMY_R_THRESHOLD
                if gram.count["R"] == 1:
                    return _V_DUMMY_R if is_dummy else _V_R_LO
                if _any_r_can_merge(gram):
                    return tok
                if not is_dummy:
                    return _V_R_LO
                rem_r_after = gram.count["R"] - 1 - sum(1 for d in gram.given if d[0] == "R")
                if gram.n_dummy_r + 1 + rem_r_after <= 1:
                    return _V_DUMMY_R
                return tok
            return tok
        if gram.expect in ("hyst_v", "abs_v", "lc_v"):
            return _V_ANY
        return tok

    def add(self, seq: Sequence[str]) -> None:
        if not seq:
            return
        node = self._root
        gram: Optional[Grammar] = Grammar(limits=self.limits, max_len=self.max_len) if self.collapse_values else None
        for tok in seq:
            key = self._token_key(gram, tok)
            if gram is not None:
                try:
                    gram.push(tok)
                except TokenError:
                    gram = None
            nxt = node.children.get(key)
            if nxt is None:
                nxt = _TrieNode()
                node.children[key] = nxt
            node = nxt
        if not node.dead:
            node.dead = True
            self._count += 1

    def _walk(self, prefix: Sequence[str]) -> Tuple[Optional[_TrieNode], Optional[Grammar]]:
        node = self._root
        gram: Optional[Grammar] = Grammar(limits=self.limits, max_len=self.max_len) if self.collapse_values else None
        for tok in prefix:
            if node.dead:
                return node, None
            key = self._token_key(gram, tok)
            if gram is not None:
                try:
                    gram.push(tok)
                except TokenError:
                    gram = None
            node = node.children.get(key)
            if node is None:
                return None, None
        return node, gram

    def mark_dead_if_exhausted(self, prefix: Sequence[str], allowed: Set[str]) -> bool:
        node, gram = self._walk(prefix)
        if node is None:
            return False
        if node.dead:
            return True
        if allowed and all(
            (k := self._token_key(gram, t)) in node.children and node.children[k].dead
            for t in allowed
        ):
            node.dead = True
            return True
        return False

    def _is_exhausted(self, subnode: _TrieNode, gram: Grammar) -> bool:
        if subnode.dead:
            return True
        if not subnode.children:
            return False
        if gram.done:
            return subnode.dead
        nxt_allowed = gram.allowed()
        if not nxt_allowed:
            subnode.dead = True
            return True
        if not self.collapse_values:
            if len(subnode.children) < len(nxt_allowed) or not (nxt_allowed <= subnode.children.keys()):
                return False
            for u in nxt_allowed:
                g2 = gram.clone()
                g2.push(u)
                if not self._is_exhausted(subnode.children[u], g2):
                    return False
            subnode.dead = True
            return True
        reps: Dict[str, str] = {}
        for u in nxt_allowed:
            k = self._token_key(gram, u)
            if k not in subnode.children:
                return False
            if k not in reps or u < reps[k]:
                reps[k] = u
        for k, rep_u in reps.items():
            g2 = gram.clone()
            g2.push(rep_u)
            if not self._is_exhausted(subnode.children[k], g2):
                return False
        subnode.dead = True
        return True

    def banned_next(self, prefix: Sequence[str], grammar_allowed: Optional[Set[str]] = None,
                    grammar: Optional[Grammar] = None) -> Set[str]:
        node, walk_gram = self._walk(prefix)
        if node is None:
            return set()
        if node.dead:
            return set(grammar_allowed) if grammar_allowed is not None else set(node.children.keys())

        gram_here = grammar if grammar is not None else walk_gram
        if gram_here is None and any(not c.dead and c.children for c in node.children.values()):
            g_tmp = Grammar(limits=self.limits, max_len=self.max_len)
            try:
                for tok in prefix:
                    g_tmp.push(tok)
                gram_here = g_tmp
            except TokenError:
                gram_here = None

        banned: Set[str] = set()
        if not self.collapse_values:
            cand_keys = (grammar_allowed & node.children.keys()) if grammar_allowed is not None else set(node.children.keys())
            gram_allow_now = gram_here.allowed() if gram_here is not None else set()
            for t in cand_keys:
                child = node.children[t]
                if child.dead:
                    banned.add(t)
                elif child.children and gram_here is not None and t in gram_allow_now:
                    g2 = gram_here.clone()
                    g2.push(t)
                    if self._is_exhausted(child, g2):
                        banned.add(t)
        else:
            cands = grammar_allowed if grammar_allowed is not None else set(node.children.keys())
            by_key: Dict[str, Set[str]] = {}
            for t in cands:
                k = self._token_key(gram_here, t)
                if k in node.children:
                    by_key.setdefault(k, set()).add(t)
            gram_allow_now = gram_here.allowed() if gram_here is not None else set()
            for k, toks in by_key.items():
                child = node.children[k]
                if child.dead:
                    banned |= toks
                elif child.children and gram_here is not None:
                    valid_toks = toks & gram_allow_now
                    if valid_toks:
                        rep_t = min(valid_toks)
                        g2 = gram_here.clone()
                        g2.push(rep_t)
                        if self._is_exhausted(child, g2):
                            banned |= toks

        if grammar_allowed is not None and grammar_allowed and grammar_allowed <= banned:
            node.dead = True
        return banned


def accepts(tokens: Sequence[str], limits: Optional[ClassLimits] = None,
            max_len: Optional[int] = None) -> bool:
    """True when the whole sequence, and nothing after <eos>, follows the grammar."""
    gr = Grammar(limits=limits, max_len=max_len)
    try:
        for t in tokens:
            gr.push(t)
    except TokenError:
        return False
    return gr.done
