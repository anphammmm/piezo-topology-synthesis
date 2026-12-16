"""Prefix grammar of the circuit language (core_tokens): the tokens allowed after any prefix, so that a model's
sampler can mask everything else. Every sequence it lets through to <eos> decodes into a genome that passes
parse_genome; it accepts every sequence the encoder writes.

Walk: after <bos> only VSS. From a pin: its partner pin, and its net, or (if it has none yet) any reserved hub,
an existing internal net or the next free N<k>, never the partner's net. From a hub: the pins on it, the pins
without a net (unless the partner sits on this hub), both pins of the next free number of each device type, and
the harness partner (PZP-PZN, OUT-VSS). <attr> only at VSS once every pin has a net, PZP, PZN and OUT each hold
a pin, every internal net holds two or more, and OUT reaches PZP through the devices.
Sections: each R/C/L/D device gets one attribute of its kind; detectors (only when a switch exists) before
phases; a phase is triggered by a detector or by the end of an EARLIER phase and closes distinct switches (none: a delay);
<eos> once every switch is in a phase and every detector triggers one."""
from __future__ import annotations

from collections import Counter
from typing import Dict, Optional, Sequence, Set

from .core_tokens import (ABS, ATTR, BOS, DET, DEV_TYPES, END, EOS, FALL, HYST, HUB_OF, LC, MAX_DEV, MAX_NETS,
                          MODELS, PH, RISE, VALUED, VALUES, CP, TokenError)
from .core_tokens import CORE_MAX_PHASES as MAX_PHASES
from .evo_genome import MAX_DETECTORS

_RESERVED = set(HUB_OF.values())
_PARTNER_HUB = {"PZP": "PZN", "PZN": "PZP", "OUT": "VSS", "VSS": "OUT"}
_HUBS = _RESERVED | {f"N{k}" for k in range(1, MAX_NETS + 1)}


def _partner(pin: str) -> str:
    d, p = pin.split(".")
    return f"{d}.{3 - int(p)}"


class Grammar:
    def __init__(self) -> None:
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
        self.expect: Optional[str] = None    # the next field of a detector or phase record
        self.rec: dict = {}
        self.n_det = 0
        self.n_ph = 0
        self.det_used: Set[str] = set()
        self.sw_used: Set[str] = set()

    # ------------------------------------------------------------ queries
    def _devices(self, t: str) -> Set[str]:
        return {f"{t}{k}" for k in range(1, self.count[t] + 1)}

    def _can_close(self) -> bool:
        if any(f"{d}.{p}" not in self.pin_net for d in self.devs for p in (1, 2)):
            return False
        n = Counter(self.pin_net.values())
        if any(n[h] < 1 for h in ("PZP", "PZN", "OUT")):
            return False
        if any(n[f"N{k}"] < 2 for k in range(1, self.n_int + 1)):
            return False
        root = {h: h for h in n}

        def find(h: str) -> str:
            while root[h] != h:
                h = root[h]
            return h
        for d in self.devs:
            root[find(self.pin_net[f"{d}.1"])] = find(self.pin_net[f"{d}.2"])
        return find("OUT") == find("PZP")

    def _walk(self) -> Set[str]:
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
        if len(self.devs) < MAX_DEV:
            for t in DEV_TYPES:
                k = self.count[t] + 1
                if k <= MAX_DEV:
                    a |= {f"{t}{k}.1", f"{t}{k}.2"}
        if last in _PARTNER_HUB:
            a.add(_PARTNER_HUB[last])
        if last == "VSS" and self._can_close():
            a.add(ATTR)
        return a

    def _next_sections(self) -> Set[str]:
        a = set()
        switches = self._devices("S")
        if self.sec in ("attr", "det") and switches and self.n_det < MAX_DETECTORS:
            a.add(DET)
        if self.n_det >= 1 and self.n_ph < MAX_PHASES:
            a.add(PH)
        if switches <= self.sw_used and {f"Z{k}" for k in range(1, self.n_det + 1)} <= self.det_used:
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
            return {HYST} | self._next_sections()
        if e in ("hyst_v", "abs_v", "lc_v"):
            return set(VALUES)
        if e == "pid":
            return {f"P{self.n_ph}"}
        if e == "trig":
            return {f"Z{k}" for k in range(1, self.n_det + 1)} | ({END} if self.n_ph > 1 else set())
        if e == "trig_p":
            return {f"P{k}" for k in range(1, self.n_ph)}
        if e == "sw":
            a = (self._devices("S") - self.rec["sw"]) | {ABS}    # no switch at all: a delay phase
            if self.count["L"]:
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
                return set(VALUES) if self.pending[0] in VALUED else set(MODELS)
            need = {d for t in ("R", "C", "L", "D") for d in self._devices(t)} - self.given
            return need if need else self._next_sections()
        return self._record()

    # ------------------------------------------------------------ updates
    def push(self, tok: str) -> None:
        a = self.allowed()
        if tok not in a:
            shown = ", ".join(sorted(a)[:12]) + (" ..." if len(a) > 12 else "")
            raise TokenError([f"{tok} is not allowed here (allowed: {shown or 'nothing'})"])
        if self.sec == "start":
            self.sec = "walk"
        elif self.sec == "walk":
            self._walk_push(tok)
        elif self.sec == "attr" and tok not in (DET, PH, EOS):
            if self.pending is None:
                self.pending = tok
            else:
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


def accepts(tokens: Sequence[str]) -> bool:
    """True when the whole sequence, and nothing after <eos>, follows the grammar."""
    gr = Grammar()
    try:
        for t in tokens:
            gr.push(t)
    except TokenError:
        return False
    return gr.done
