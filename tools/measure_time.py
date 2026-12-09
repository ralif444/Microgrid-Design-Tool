"""WP 1.4.3 / P4: measure request time on the Real Engine (NFR-04, Doc 9 A-01, alignment P4).

Usage: python tools/measure_time.py [repeats]   (default 10)

Cases are the catalogue reference designs shipped as examples (`frontend/public/examples/<id>.mgproj.json`,
D-118). Types: PS, M1, M2, M4a and one M3b sweep with the guided example's axis and point metrics
(D-125). Each request goes through the full HTTP pipeline; the largest and smallest wall time per
case and type are printed and archived in `docs/regression/<date>/timing.json` with the engine identity.
"""

from __future__ import annotations

import datetime
import json
import subprocess
import sys
import time
from pathlib import Path

from _common import BACKEND, ROOT, uv

EXAMPLES = ROOT / "frontend" / "public" / "examples"
CASES = ["d1", "d2", "d2-lr", "d2-lf", "d2s", "d2h"]
SNAPSHOT_KEYS = ["buses", "lines", "loads", "load_profile", "inverters", "design_constraints"]


def snapshot(case: str) -> dict:
    d = json.loads((EXAMPLES / f"guided-{case}.mgproj.json").read_text(encoding="utf-8"))
    p = d["project"]
    return {
        "nominal_voltage_kv": p["nominal_voltage_kv"],
        "nominal_frequency_hz": p["nominal_frequency_hz"],
        **{k: d[k] for k in SNAPSHOT_KEYS},
    }


def sweep_parameters(case: str) -> dict:
    f = json.loads((EXAMPLES / f"guided-{case}.example.json").read_text(encoding="utf-8"))
    fields = f["screens"]["sweep"]["fields"]
    return {k: v["value"] for k, v in fields.items()}


def inner(repeats: int) -> int:
    from fastapi.testclient import TestClient

    from mgapp.config import EngineChoice, Settings
    from mgapp.main import create_app

    c = TestClient(create_app(Settings(engine=EngineChoice.REAL), serve_static=False))
    engine = c.get("/api/meta").json()["engine"]
    print(f"engine {engine}, repeats {repeats}")
    rows: list[dict] = []
    for case in CASES:
        snap = snapshot(case)
        base = {"project_snapshot": snap, "solver_config": {}}  # contract defaults (Doc 3 §5.1)
        params = {
            "PS": {"inverter_margin_ratio": 0.2, "unit_count": 1, "redundancy": 0},
            "M1": {},
            "M2": {"inverter_margin_ratio": 0.2, "line_margin_ratio": 0.2},
            "M4a": {},
            "M3b": sweep_parameters(case),
        }  # margins only steer advisory sizing, not run time
        rec = c.post("/api/analyses/M1", json={**base, "parameters": {}}).json()["run_record"]
        ref = {
            "record_id": rec["record_id"], "analysis_type": "M1",
            "snapshot_hash": rec["snapshot_hash"], "status": rec["result"]["status"],
            "result_hash": rec["result_hash"], "result_payload": rec["result"]["payload"],
        }  # fmt: skip
        for t, prm in params.items():
            body = {**base, "parameters": prm}
            if t != "PS" and t != "M1":
                body["depends_on"] = ref
            times, status = [], ""
            for _ in range(repeats):
                t0 = time.perf_counter()
                r = c.post(f"/api/analyses/{t}", json=body).json()["result"]
                times.append(time.perf_counter() - t0)
                status = f"{r['status']}/{r['status_code']}"
                assert r["status"] != "INPUT_INVALID", r["diagnostics"]
            rows.append(
                {
                    "case": case,
                    "type": t,
                    "status": status,
                    "max_s": max(times),
                    "min_s": min(times),
                }
            )
            print(f"{case:6} {t:3} {status:28} max {max(times):.4f} s  min {min(times):.4f} s")
    # Design turnaround (skripsi v3 3.10.1): the two D2-LR parametric studies, each timed once.
    import km_lambda_sweep
    import parametric_1d

    studies = []
    for name, fn, n in [
        ("1D sweeps", parametric_1d.study, 132),
        ("lambda x k_m", km_lambda_sweep.study, 729),
    ]:
        t0 = time.perf_counter()
        pts, recs = fn(c, snapshot("d2-lr"))
        studies.append({"case": "d2-lr", "study": name, "points": len(pts), "records": len(recs),
                        "wall_s": time.perf_counter() - t0})  # fmt: skip
        assert len(pts) == n, (name, len(pts))
        print(
            f"d2-lr  {name}: {len(pts)} points, {len(recs)} records, {studies[-1]['wall_s']:.1f} s"
        )
    today = datetime.date.today().isoformat()
    out = ROOT / "docs" / "regression" / today / "timing.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(
        json.dumps(
            {"date": today, "engine": engine, "repeats": repeats, "rows": rows, "studies": studies},
            indent=2,
        ),  # fmt: skip
        encoding="utf-8",
    )
    print(f"written {out.relative_to(ROOT)}")
    return 0


def main(argv: list[str]) -> int:
    if argv[:1] == ["--inner"]:
        return inner(int(argv[1]))
    repeats = argv[0] if argv else "10"
    cmd = [
        uv(),
        "run",
        "--project",
        str(BACKEND),
        "python",
        str(Path(__file__).resolve()),
        "--inner",
        repeats,
    ]
    return subprocess.call(cmd, cwd=BACKEND)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
