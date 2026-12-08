"""Seven 1D parametric sweeps on D2-LR (manuscript Tabel 4.7, 4.2.9; skripsi draft v2 3.11; D-141).

Usage: python tools/parametric_1d.py

λ 81, k_m 9, k_n 9, τ 8, k_R 6, V* 8, k_S 11 points (132). Four grids are uneven, which one M3b
axis cannot express, so every point is evaluated directly: M1, M2 (guided margins 0.2 / 0.2) and
M4a on its own snapshot, REAL engine through the HTTP pipeline. The study runs twice and every
result_hash must repeat. RunRecords: validation/records/parametric/ (git-ignored); summary:
validation/parametric/oned.json. No interpolation and no "best design" rule here.
Mapping (D-141): k_m, k_n scale the P–f and Q–V droops of both inverters; τ sets τ_p = τ_q;
k_R scales the cable R of LN1, LN2 (reactors fixed); V* scales both voltage setpoints;
k_S scales both inverter ratings; λ scales every load's P and Q.
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

from _common import BACKEND, ROOT, uv

CASE = "d2-lr"
M2_PARAMS = {"inverter_margin_ratio": 0.2, "line_margin_ratio": 0.2}  # guided example


def steps(lo: float, hi: float, n: int) -> list[float]:
    return [round(lo + k * (hi - lo) / (n - 1), 10) for k in range(n)]


GRIDS = {  # Tabel 4.7
    "lambda": steps(0.5, 4.5, 81),
    "k_m": [0.25, 0.35, 0.5, 0.7, 1, 1.4, 2, 2.8, 4],
    "k_n": [0.25, 0.35, 0.5, 0.7, 1, 1.4, 2, 2.8, 4],
    "tau_s": [0.01, 0.02, 0.03, 0.05, 0.07, 0.10, 0.15, 0.20],
    "k_R": [0.5, 1, 2, 4, 8, 16],
    "v_star": steps(0.98, 1.05, 8),
    "k_S": steps(0.6, 1.6, 11),
}


def apply(snap: dict, var: str, v: float) -> dict:
    def invs(**f) -> dict:
        return snap | {
            "inverters": [i | {k: fn(i) for k, fn in f.items()} for i in snap["inverters"]]
        }

    if var == "lambda":
        return snap | {
            "loads": [
                ld | {"p_kw": ld["p_kw"] * v, "q_kvar": ld["q_kvar"] * v} for ld in snap["loads"]
            ]
        }
    if var == "k_m":
        return invs(frequency_droop_hz_per_kw=lambda i: i["frequency_droop_hz_per_kw"] * v)
    if var == "k_n":
        return invs(voltage_droop_kv_per_kvar=lambda i: i["voltage_droop_kv_per_kvar"] * v)
    if var == "tau_s":
        return invs(tau_p_s=lambda i: v, tau_q_s=lambda i: v)
    if var == "k_R":
        lines = [
            ln | {"r_ohm_per_km": ln["r_ohm_per_km"] * v} if ln.get("kind") != "REACTOR" else ln
            for ln in snap["lines"]
        ]
        return snap | {"lines": lines}
    if var == "v_star":
        return invs(voltage_setpoint_kv=lambda i: i["voltage_setpoint_kv"] * v)
    if var == "k_S":
        return invs(rated_kva=lambda i: i["rated_kva"] * v)
    raise ValueError(var)


def point(c, snap: dict) -> tuple[dict, list[dict]]:
    def post(t: str, **body) -> dict:
        body = {"project_snapshot": snap, "parameters": {}, "solver_config": {}} | body
        return c.post(f"/api/analyses/{t}", json=body).json()["run_record"]

    m1 = post("M1")
    if m1["result"]["status"] in ("INPUT_INVALID", "UNAVAILABLE"):
        raise AssertionError(m1["result"])
    out = {"m1_status": m1["result"]["status"]}
    recs = [m1]
    if m1["result"]["status_code"] == "OK":
        ref = {k: m1[k] for k in ("record_id", "snapshot_hash", "result_hash")}
        ref |= {
            "analysis_type": "M1",
            "status": m1["result"]["status"],
            "result_payload": m1["result"]["payload"],
        }
        m2, m4a = post("M2", parameters=M2_PARAMS, depends_on=ref), post("M4a", depends_on=ref)
        recs += [m2, m4a]
        p2, p4 = m2["result"]["payload"] or {}, m4a["result"]["payload"] or {}
        out |= {
            "m2_status": m2["result"]["status"], "limiting": min(p2.get("constraint_margins") or [], key=lambda m: m["normalised_margin"], default=None),
            "loadability": p2.get("loadability"), "m4a_status": m4a["result"]["status"],
            "zeta_min": p4.get("zeta_min"), "stability_class": p4.get("stability_class"),
            "indicators": {k: v["value"] for k, v in (p4.get("indicators") or {}).items()},
        }  # fmt: skip
    return out, recs


def study(c, base: dict) -> tuple[list[dict], list[dict]]:
    points, records = [], []
    for var, grid in GRIDS.items():
        for v in grid:
            out, recs = point(c, apply(base, var, v))
            points.append({"variable": var, "value": v} | out)
            records += recs
    return points, records


def inner() -> int:
    from boundary_prediction import client
    from measure_time import snapshot

    base = snapshot(CASE)
    assert sum(len(g) for g in GRIDS.values()) == 132
    for var in GRIDS:  # self-check: the reference value leaves the snapshot unchanged
        ref = {
            "lambda": 1,
            "k_m": 1,
            "k_n": 1,
            "tau_s": base["inverters"][0]["tau_p_s"],
            "k_R": 1,
            "v_star": 1,
            "k_S": 1,
        }[var]
        assert apply(base, var, ref) == base, var
    c = client()
    points, records = study(c, base)
    again = study(c, base)[1]
    assert [r["result_hash"] for r in records] == [r["result_hash"] for r in again], (
        "result hashes differ on repeat"
    )
    rdir = ROOT / "validation" / "records" / "parametric"
    rdir.mkdir(parents=True, exist_ok=True)
    for r in records:
        (rdir / f"{r['record_id']}.mgrun.json").write_text(json.dumps(r), encoding="utf-8")
    out = ROOT / "validation" / "parametric" / "oned.json"
    out.write_text(json.dumps({
        "case": CASE, "engine": c.get("/api/meta").json()["engine"], "grids": GRIDS, "m2_parameters": M2_PARAMS,
        "source": "manuscript Tabel 4.7; draft v2 3.11; D-141",
        "records": [{"record_id": r["record_id"], "analysis_type": r["analysis_type"], "result_hash": r["result_hash"]} for r in records],
        "points": points,
    }, indent=1), encoding="utf-8")  # fmt: skip
    print(f"132 points, {len(records)} records, hashes repeat; written {out.relative_to(ROOT)}")
    for p in points:
        lam = (p.get("loadability") or {}).get("lambda_c")
        z = p.get("zeta_min")
        print(f"{p['variable']:7} {p['value']:<6} M1 {p['m1_status']:22} M2 {p.get('m2_status', '-'):17} "
              f"lambda_c {lam if lam is None else round(lam, 3)} zeta {z if z is None else round(z, 4)}")  # fmt: skip
    return 0


def main(argv: list[str]) -> int:
    if argv[:1] == ["--inner"]:
        return inner()
    cmd = [
        uv(),
        "run",
        "--project",
        str(BACKEND),
        "python",
        str(Path(__file__).resolve()),
        "--inner",
    ]
    return subprocess.call(cmd, cwd=BACKEND)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
