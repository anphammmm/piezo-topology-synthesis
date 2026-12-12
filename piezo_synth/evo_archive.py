"""MAP-Elites archive of audited circuits: one elite per cell of (inductance bin, switches, phases,
inside the hardware class or not), plus the Pareto front of G against hardware cost."""
from __future__ import annotations

import math
from typing import Dict, List, Optional, Tuple


def cell_of(hw: dict) -> Tuple[int, int, int]:
    l_total = hw.get("l_total_h", 0.0) or 0.0
    l_bin = math.floor(math.log2(l_total / 1e-6)) if l_total > 0 else -1
    return l_bin, int(hw.get("n_switch", 0)), int(hw.get("n_phase", 0))


def cell_key(entry: dict) -> Tuple[int, int, int, bool]:
    """The archive cell of an entry: the hardware cell, split by whether the circuit is inside the
    arena's hardware class, so an out-of-class circuit never evicts the best in-class one."""
    return cell_of(entry.get("hardware") or {}) + (bool(entry.get("in_class", True)),)


def hardware_cost(hw: dict) -> float:
    """One number for the Pareto front: every switch, comparator, timer and capacitor counts one,
    and 100 uH of inductance counts one."""
    return (hw.get("n_switch", 0) + hw.get("n_det", 0) + hw.get("n_act", 0) + hw.get("n_phase", 0)
            + hw.get("n_cap", 0) + (hw.get("l_total_h", 0.0) or 0.0) / 100e-6)


class Archive:
    def __init__(self):
        self.cells: Dict[tuple, dict] = {}

    def __len__(self) -> int:
        return len(self.cells)

    def entries(self) -> List[dict]:
        return list(self.cells.values())

    def add(self, entry: dict) -> bool:
        """Keep the entry if it passed the audit, has G > 0 and beats its cell's elite."""
        if not (entry.get("audit") or {}).get("passed") or not (entry.get("g_net") or 0) > 0:
            return False
        key = cell_key(entry)
        cur = self.cells.get(key)
        if cur is not None and cur["g_net"] >= entry["g_net"]:
            return False
        for k, e in list(self.cells.items()):   # one cell per circuit
            if e.get("hash") == entry.get("hash") and k != key:
                if e["g_net"] >= entry["g_net"]:
                    return False
                del self.cells[k]
        self.cells[key] = entry
        return True

    def best(self, in_class_only: bool = False) -> Optional[dict]:
        es = [e for e in self.cells.values() if e.get("in_class", True) or not in_class_only]
        return max(es, key=lambda e: e["g_net"]) if es else None

    def top(self, k: int) -> List[dict]:
        return sorted(self.cells.values(), key=lambda e: -e["g_net"])[:k]

    def pareto(self) -> List[dict]:
        es = self.entries()
        out = []
        for e in es:
            c, g = hardware_cost(e.get("hardware") or {}), e["g_net"]
            dominated = any(hardware_cost(o.get("hardware") or {}) <= c and o["g_net"] >= g
                            and (hardware_cost(o.get("hardware") or {}) < c or o["g_net"] > g) for o in es)
            if not dominated:
                out.append(e)
        return sorted(out, key=lambda e: hardware_cost(e.get("hardware") or {}))

    def to_json(self) -> dict:
        return {"entries": [dict(e, cell=list(k)) for k, e in self.cells.items()]}

    @classmethod
    def from_json(cls, d: dict) -> "Archive":
        ar = cls()
        for e in d.get("entries", []):
            e = dict(e)
            key = tuple(e.pop("cell", None) or cell_key(e))
            ar.cells[key] = e
        return ar
