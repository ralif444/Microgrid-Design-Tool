"""λ × k_m study on D2-LR (manuscript Tabel 4.7, 4.2.9; boundary-test plan step 2, D-135).

Usage: python tools/km_lambda_sweep.py

k_m multiplies the P–f droop of both inverters over the Tabel 4.7 set; λ = 0.50–4.50 in 81 steps.
The k_m set is not evenly spaced, so the 729 points are 9 M3b LOAD_SCALE requests (one per k_m,
each on its own scaled snapshot and M1) through the full HTTP pipeline on the REAL engine.
The whole study runs twice and every result_hash must repeat.
RunRecords: validation/records/parametric/ (git-ignored). Summary with the ζ_min sign-change
bracket per λ: validation/parametric/km_lambda.json. No interpolation (manuscript 4.2.9).
"""

from __future__ import annotations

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


def scaled(snap: dict, k: float) -> dict:
    invs = [inv | {"frequency_droop_hz_per_kw": inv["frequency_droop_hz_per_kw"] * k} for inv in snap["inverters"]]
    return snap | {"inverters": invs}


def brackets(points: list[dict]) -> list[dict]:
    """Per λ: the k_m grid pair where ζ_min changes sign (none, one or several)."""
    out = []
    for lam in sorted({p["lambda"] for p in points}):
        row = sorted((p for p in points if p["lambda"] == lam), key=lambda p: p["k_m"])
        z = [(p["k_m"], p["zeta_min"]) for p in row if p["zeta_min"] is not None]
        sign = [[a[0], b[0]] for a, b in zip(z, z[1:]) if (a[1] > 0) != (b[1] > 0)]
        out.append({"lambda": lam, "zeta_min_sign_change_k_m": sign, "points_with_zeta": len(z)})
    return out


def study(c, base_snap: dict) -> tuple[list[dict], list[dict]]:
    points, records = [], []
    for k in K_M:
        snap = scaled(base_snap, k)
        body = {"project_snapshot": snap, "solver_config": {}}
        rec = c.post("/api/analyses/M1", json={**body, "parameters": {}}).json()["run_record"]
        ref = {
            "record_id": rec["record_id"], "analysis_type": "M1",
            "snapshot_hash": rec["snapshot_hash"], "status": rec["result"]["status"],
            "result_hash": rec["result_hash"], "result_payload": rec["result"]["payload"],
        }  # fmt: skip
        prm = {"axis": AXIS, "point_metrics": METRICS, "include_eigenvalues": False}
        r = c.post("/api/analyses/M3b", json={**body, "parameters": prm, "depends_on": ref}).json()["run_record"]
        assert r["result"]["status"] != "INPUT_INVALID", r["result"]["diagnostics"]
        records += [rec, r]
        for p in r["result"]["payload"]["points"]:
            km = p["key_metrics"] or {}
            points.append({
                "k_m": k, "lambda": round(p["value"], 10), "status": p["status"],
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
    assert [r["result_hash"] for r in records] == [r["result_hash"] for r in again], "result hashes differ on repeat"

    RECORDS.mkdir(parents=True, exist_ok=True)
    for r in records:
        (RECORDS / f"{r['record_id']}.mgrun.json").write_text(json.dumps(r, indent=1), encoding="utf-8")
    SUMMARY.parent.mkdir(parents=True, exist_ok=True)
    SUMMARY.write_text(json.dumps({
        "case": CASE, "engine": engine, "k_m": K_M, "axis": AXIS, "source": "manuscript Tabel 4.7; D-135",
        "records": [{"record_id": r["record_id"], "analysis_type": r["analysis_type"], "result_hash": r["result_hash"]} for r in records],
        "brackets": brackets(points), "points": points,
    }, indent=1), encoding="utf-8")  # fmt: skip
    print(f"engine {engine}: 729 points, hashes repeat; written {SUMMARY.relative_to(ROOT)}")
    for b in brackets(points)[::8]:
        print(f"lambda {b['lambda']:.2f}: zeta_min sign change between k_m {b['zeta_min_sign_change_k_m']}")
    return 0


def main(argv: list[str]) -> int:
    if argv[:1] == ["--inner"]:
        return inner()
    return subprocess.call([uv(), "run", "--project", str(BACKEND), "python", str(Path(__file__).resolve()), "--inner"], cwd=BACKEND)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
