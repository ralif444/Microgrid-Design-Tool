"""Static N−1 check on D2-LR (Doc 12 P12, FR-80; skripsi v3 3.11, Lampiran C output 3).

Usage: python tools/n_minus_1.py

Builds the base design plus one snapshot per inverter with that inverter removed, as the app's
"Generate N−1 scenarios" action does (frontend/components/Further.tsx nMinus1), and sends them as
one M3c request on the REAL engine through the HTTP pipeline. Runs twice; result hashes must repeat.
Summary: validation/parametric/n_minus_1.json (RunRecords git-ignored under validation/records/).
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

from _common import BACKEND, ROOT, uv

CASE = "d2-lr"
OUT = ROOT / "validation" / "parametric" / "n_minus_1.json"


def scenarios(snap: dict) -> list[dict]:
    invs = snap["inverters"]
    return [{"scenario_id": "BASE", "label": "Base design", "project_snapshot": snap}] + [
        {"scenario_id": f"N-1 {x['id']}", "label": f"Without {x['id']}",
         "project_snapshot": snap | {"inverters": [y for y in invs if y is not x]}}
        for x in invs
    ]  # fmt: skip


def run(c, snap: dict) -> tuple[dict, dict]:
    body = {"project_snapshot": snap, "solver_config": {}}
    m1 = c.post("/api/analyses/M1", json={**body, "parameters": {}}).json()["run_record"]
    ref = {k: m1[k] for k in ("record_id", "snapshot_hash", "result_hash")} | {
        "analysis_type": "M1", "status": m1["result"]["status"], "result_payload": m1["result"]["payload"]}  # fmt: skip
    r = c.post("/api/analyses/M3c", json={**body, "parameters": {}, "depends_on": ref,
                                          "scenarios": scenarios(snap)}).json()["run_record"]  # fmt: skip
    return m1, r


def inner() -> int:
    from boundary_prediction import client
    from measure_time import snapshot

    base = snapshot(CASE)
    sc = scenarios(base)
    assert [len(s["project_snapshot"]["inverters"]) for s in sc] == [2, 1, 1]  # self-check
    c = client()
    m1, r = run(c, base)
    assert r["result"]["status"] != "INPUT_INVALID", r["result"]["diagnostics"]
    assert r["result_hash"] == run(c, base)[1]["result_hash"], "result hash differs on repeat"
    rdir = ROOT / "validation" / "records" / "n_minus_1"
    rdir.mkdir(parents=True, exist_ok=True)
    for rec in (m1, r):
        (rdir / f"{rec['record_id']}.mgrun.json").write_text(json.dumps(rec), encoding="utf-8")
    OUT.write_text(json.dumps({
        "case": CASE, "engine": c.get("/api/meta").json()["engine"], "source": "Doc 12 P12, FR-80",
        "records": [{"record_id": x["record_id"], "analysis_type": x["analysis_type"], "result_hash": x["result_hash"]} for x in (m1, r)],
        "status": r["result"]["status"], "payload": r["result"]["payload"],
    }, indent=1), encoding="utf-8")  # fmt: skip
    print(json.dumps(r["result"], indent=1)[:4000])
    print(f"written {OUT.relative_to(ROOT)}")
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
