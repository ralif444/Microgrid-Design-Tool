"""λ × k_m study on D2-LR (manuscript Tabel 4.7, 4.2.9; boundary-test plan step 2, D-135).

Usage: python tools/km_lambda_sweep.py [--kx]

--kx: the boundary-test study instead (D-137): k_X scales the reactance of the reactors LR1 and LR2
(R kept) over 0.05–2.00 in 40 steps at λ = 1, per k_m; each sign-change bracket is then refined
with a 21-point M3b inside it (resolution = bracket / 20). k_X is not a Tabel 4.7 axis.

k_m multiplies the P–f droop of both inverters over the Tabel 4.7 set; λ = 0.50–4.50 in 81 steps.
The k_m set is not evenly spaced, so the 729 points are 9 M3b LOAD_SCALE requests (one per k_m,
each on its own scaled snapshot and M1) through the full HTTP pipeline on the REAL engine.
The whole study runs twice and every result_hash must repeat.
RunRecords: validation/records/parametric/ (git-ignored). Summary with the ζ_min sign-change
bracket per λ: validation/parametric/km_lambda.json. No interpolation (manuscript 4.2.9).
"""

from __future__ import annotations

import itertools
import json
import subprocess
import sys
from pathlib import Path

from _common import BACKEND, ROOT, uv

K_M = [0.25, 0.35, 0.5, 0.7, 1, 1.4, 2, 2.8, 4]  # Tabel 4.7
AXIS = {"kind": "LOAD_SCALE", "range_min": 0.5, "range_max": 4.5, "step_count": 81}
METRICS = ["ZETA_MIN", "RE_LAMBDA_DOM"]
CASE = "d2-lr"  # D-127: P7 on D2-LR (catalogue D2 is small-signal unstable, D-118)
RECORDS = ROOT / "validation" / "records" / "parametric"
SUMMARY = ROOT / "validation" / "parametric" / "km_lambda.json"
REACTORS = ["lines/LR1", "lines/LR2"]


def kx_axis(lo: float, hi: float, n: int) -> dict:
    return {"kind": "SCALE_FACTOR", "element_set": REACTORS, "field": "x_ohm_per_km",
            "range_min": lo, "range_max": hi, "step_count": n}  # fmt: skip


def scaled(snap: dict, k: float) -> dict:
    invs = [
        inv | {"frequency_droop_hz_per_kw": inv["frequency_droop_hz_per_kw"] * k}
        for inv in snap["inverters"]
    ]
    return snap | {"inverters": invs}


def brackets(points: list[dict], by: str = "lambda", along: str = "k_m") -> list[dict]:
    """Per `by` value: the `along` grid pairs where ζ_min changes sign (none, one or several)."""
    out = []
    for v in sorted({p[by] for p in points}):
        row = sorted((p for p in points if p[by] == v), key=lambda p: p[along])
        z = [(p[along], p["zeta_min"]) for p in row if p["zeta_min"] is not None]
        sign = [[a[0], b[0]] for a, b in itertools.pairwise(z) if (a[1] > 0) != (b[1] > 0)]
        out.append({by: v, f"zeta_min_sign_change_{along}": sign, "points_with_zeta": len(z)})
    return out


def study(
    c, base_snap: dict, axis: dict = AXIS, key: str = "lambda", k_ms: list = K_M
) -> tuple[list[dict], list[dict]]:
    points, records = [], []
    for k in k_ms:
        snap = scaled(base_snap, k)
        body = {"project_snapshot": snap, "solver_config": {}}
        rec = c.post("/api/analyses/M1", json={**body, "parameters": {}}).json()["run_record"]
        ref = {
            "record_id": rec["record_id"], "analysis_type": "M1",
            "snapshot_hash": rec["snapshot_hash"], "status": rec["result"]["status"],
            "result_hash": rec["result_hash"], "result_payload": rec["result"]["payload"],
        }  # fmt: skip
        prm = {"axis": axis, "point_metrics": METRICS, "include_eigenvalues": False}
        r = c.post("/api/analyses/M3b", json={**body, "parameters": prm, "depends_on": ref}).json()[
            "run_record"
        ]
        assert r["result"]["status"] != "INPUT_INVALID", r["result"]["diagnostics"]
        records += [rec, r]
        for p in r["result"]["payload"]["points"]:
            km = p["key_metrics"] or {}
            points.append({
                "k_m": k, key: round(p["value"], 10), "status": p["status"],
                "zeta_min": km.get("zeta_min"), "re_lambda_dom_per_s": km.get("re_lambda_dom_per_s"),
            })  # fmt: skip
    return points, records


def inner() -> int:
    from fastapi.testclient import TestClient
    from measure_time import snapshot

    from mgapp.config import EngineChoice, Settings
    from mgapp.main import create_app

    # self-check: sign-change bracket on a hand-made row
    toy = [{"lambda": 1.0, "k_m": k, "zeta_min": z} for k, z in [(1, 0.2), (2, 0.05), (4, -0.1)]]
    assert brackets(toy)[0]["zeta_min_sign_change_k_m"] == [[2, 4]]

    c = TestClient(create_app(Settings(engine=EngineChoice.REAL), serve_static=False))
    engine = c.get("/api/meta").json()["engine"]
    base = snapshot(CASE)
    assert scaled(base, 1) == base
    points, records = study(c, base)
    again = study(c, base)[1]
    assert len(points) == len(K_M) * AXIS["step_count"] == 729, len(points)
    assert [r["result_hash"] for r in records] == [r["result_hash"] for r in again], (
        "result hashes differ on repeat"
    )

    RECORDS.mkdir(parents=True, exist_ok=True)
    for r in records:
        (RECORDS / f"{r['record_id']}.mgrun.json").write_text(
            json.dumps(r, indent=1), encoding="utf-8"
        )
    SUMMARY.parent.mkdir(parents=True, exist_ok=True)
    SUMMARY.write_text(json.dumps({
        "case": CASE, "engine": engine, "k_m": K_M, "axis": AXIS, "source": "manuscript Tabel 4.7; D-135",
        "records": [{"record_id": r["record_id"], "analysis_type": r["analysis_type"], "result_hash": r["result_hash"]} for r in records],
        "brackets": brackets(points), "points": points,
    }, indent=1), encoding="utf-8")  # fmt: skip
    print(f"engine {engine}: 729 points, hashes repeat; written {SUMMARY.relative_to(ROOT)}")
    for b in brackets(points)[::8]:
        print(
            f"lambda {b['lambda']:.2f}: zeta_min sign change between k_m {b['zeta_min_sign_change_k_m']}"
        )
    return 0


def critical_kx(
    c, base: dict, k_ms: list = K_M, lo: float = 0.05, hi: float = 2.0, n: int = 40
) -> tuple[list, list, list]:
    """Coarse k_X grid per k_m, then a 21-point grid inside each ζ_min sign-change bracket."""
    coarse, recs = study(c, base, kx_axis(lo, hi, n), "k_x", k_ms)
    fine, crit = [], []
    for b in brackets(coarse, by="k_m", along="k_x"):
        for a0, a1 in b["zeta_min_sign_change_k_x"]:
            pts, r = study(c, base, kx_axis(a0, a1, 21), "k_x", [b["k_m"]])
            fine += pts
            recs += r
            a = brackets(pts, by="k_m", along="k_x")[0]["zeta_min_sign_change_k_x"][0]
            crit.append(
                {"k_m": b["k_m"], "k_x_bracket": a, "resolution": round((a1 - a0) / 20, 10)}
            )
    return coarse + fine, recs, crit


def inner_kx() -> int:
    from fastapi.testclient import TestClient
    from measure_time import snapshot

    from mgapp.config import EngineChoice, Settings
    from mgapp.main import create_app

    c = TestClient(create_app(Settings(engine=EngineChoice.REAL), serve_static=False))
    engine = c.get("/api/meta").json()["engine"]
    base = snapshot(CASE)

    points, records, crit = critical_kx(c, base)
    assert [r["result_hash"] for r in records] == [
        r["result_hash"] for r in critical_kx(c, base)[1]
    ], "result hashes differ on repeat"
    x0 = {r: next(ln for ln in base["lines"] if ln["id"] == r.split("/")[1]) for r in REACTORS}
    w = 2 * 3.141592653589793 * base["nominal_frequency_hz"]
    for cr in crit:  # reactor inductance at the bracket ends, for the PSIM sheets
        cr["l_mh"] = {r.split("/")[1]: [round(k * ln["x_ohm_per_km"] * ln["length_km"] / w * 1e3, 5) for k in cr["k_x_bracket"]]
                      for r, ln in x0.items()}  # fmt: skip

    RECORDS.mkdir(parents=True, exist_ok=True)
    for r in records:
        (RECORDS / f"{r['record_id']}.mgrun.json").write_text(
            json.dumps(r, indent=1), encoding="utf-8"
        )
    out = SUMMARY.with_name("km_kx.json")
    out.write_text(json.dumps({
        "case": CASE, "engine": engine, "k_m": K_M, "lambda": 1.0, "reactors": REACTORS,
        "source": "k_m: manuscript Tabel 4.7; k_X: boundary test, D-137",
        "records": [{"record_id": r["record_id"], "analysis_type": r["analysis_type"], "result_hash": r["result_hash"]} for r in records],
        "critical_k_x": crit, "points": points,
    }, indent=1), encoding="utf-8")  # fmt: skip
    print(f"engine {engine}: {len(points)} points, hashes repeat; written {out.relative_to(ROOT)}")
    for cr in crit:
        print(
            f"k_m {cr['k_m']}: zeta_min = 0 for k_X in {cr['k_x_bracket']} (res {cr['resolution']}), L mH {cr['l_mh']}"
        )
    return 0


def main(argv: list[str]) -> int:
    if argv[:1] == ["--inner"]:
        return inner_kx() if argv[1:] == ["--kx"] else inner()
    cmd = [
        uv(),
        "run",
        "--project",
        str(BACKEND),
        "python",
        str(Path(__file__).resolve()),
        "--inner",
        *argv,
    ]
    return subprocess.call(cmd, cwd=BACKEND)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
