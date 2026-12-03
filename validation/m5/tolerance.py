"""Numeric comparison of two RunRecords (alignment P3). Offline only: the app stays exact (Doc 9 A-25).

When two records of the same input differ by hash (a replay on another computer or engine version),
`differences` gives the largest absolute and relative difference per payload quantity, so the author
can judge whether the change is numerical noise. It decides nothing.
"""

from __future__ import annotations

from typing import Any


def _leaves(x: Any, path: str = "") -> dict[str, float]:
    if isinstance(x, bool) or x is None:
        return {}
    if isinstance(x, (int, float)):
        return {path: float(x)}
    if isinstance(x, dict):
        return {k: v for key, val in x.items() for k, v in _leaves(val, f"{path}/{key}").items()}
    if isinstance(x, list):
        return {k: v for i, val in enumerate(x) for k, v in _leaves(val, f"{path}[{i}]").items()}
    return {}


def _quantity(path: str) -> str:
    """The top-level payload key a leaf belongs to, e.g. /bus_voltage_kv[3]/values[9] -> bus_voltage_kv."""
    return path.split("/")[1].split("[")[0]


def differences(a: dict[str, Any], b: dict[str, Any]) -> dict[str, Any]:
    """Per quantity: max |a-b|, max |a-b|/|a| (|a| > 0), and leaf paths present in only one record."""
    if a["result_hash"] == b["result_hash"]:
        return {"identical": True, "quantities": {}}
    la, lb = _leaves(a["result"]["payload"]), _leaves(b["result"]["payload"])
    out: dict[str, dict[str, float]] = {}
    for path in la.keys() & lb.keys():
        q = out.setdefault(_quantity(path), {"max_abs": 0.0, "max_rel": 0.0})
        d = abs(la[path] - lb[path])
        q["max_abs"] = max(q["max_abs"], d)
        if la[path] != 0:
            q["max_rel"] = max(q["max_rel"], d / abs(la[path]))
    return {
        "identical": False,
        "status": [a["result"]["status"], b["result"]["status"]],
        "quantities": dict(sorted(out.items())),
        "only_in_one": sorted(la.keys() ^ lb.keys()),
    }
