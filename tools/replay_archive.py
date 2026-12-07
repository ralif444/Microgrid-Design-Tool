"""P2(c): replay archived RunRecords on this computer's REAL engine (alignment P2, Doc 9 A-25).

Usage: python tools/replay_archive.py [--time-budget S] DIR [OUT.json]
Every `*.mgrun.json` / `*.runrecord.json` / `*.mgrun.json.gz` in DIR and its subfolders goes through
`POST /api/run-records/rerun` (same pipeline as the app, exact comparison). Prints REPRODUCED /
DIFFERS per record and writes the report (default DIR/replay_<date>_<engine commit>.json). Run it
after an engine change and on a second computer; for DIFFERS, `python -m m5 diff` gives the size of
each difference. --time-budget replaces the app's 30 s limit (test-only setting): records made by an
offline tool with a larger limit (unstable M4b, D-141 K465) replay under that limit; the report
records the limit used.
"""

from __future__ import annotations

import datetime
import gzip
import json
import subprocess
import sys
from pathlib import Path

from _common import BACKEND, uv


def inner(folder: Path, out: Path | None, budget: float | None) -> int:
    from fastapi.testclient import TestClient

    from mgapp.config import EngineChoice, Settings
    from mgapp.main import create_app

    c = TestClient(
        create_app(
            Settings(engine=EngineChoice.REAL, time_budget_s_override=budget), serve_static=False
        )
    )
    meta = c.get("/api/meta").json()
    engine, limit = meta["engine"], meta["limits"]["time_budget_s"]
    rows = []
    pats = ("*.mgrun.json", "*.runrecord.json", "*.mgrun.json.gz")  # .gz: validation/evidence
    for p in sorted(f for pat in pats for f in folder.rglob(pat)):
        raw = p.read_bytes()
        rec = json.loads(gzip.decompress(raw) if p.suffix == ".gz" else raw)
        r = c.post("/api/run-records/rerun", json={"run_record": rec}).json()
        rep = r.get("reproduction") or {}
        outcome = (
            rep.get("outcome") or f"NOT RUN ({r['file_check'].get('status', 'file check failed')})"
        )
        name = p.relative_to(folder).as_posix()
        rows.append({
            "file": name, "record_id": rec.get("record_id"),
            "stored_engine": rec.get("engine_git_commit"),
            "outcome": outcome, "differences": len(rep.get("differences") or []),
            "new_record_id": ((r.get("analysis") or {}).get("run_record") or {}).get("record_id"),
        })  # fmt: skip
        print(f"{outcome:10} {name}  ({rows[-1]['differences']} differences)")
    commit = (engine.get("engine_git_commit") or "unknown")[:8]
    out = out or folder / f"replay_{datetime.date.today().isoformat()}_{commit}.json"
    out.write_text(
        json.dumps({"engine": engine, "time_budget_s": limit, "rows": rows}, indent=2),
        encoding="utf-8",
    )
    print(f"written {out}")
    return 0 if all(r["outcome"] == "REPRODUCED" for r in rows) else 1


def main(argv: list[str]) -> int:
    if argv[:1] == ["--inner"]:
        budget = float(argv[1]) if argv[1] != "-" else None
        return inner(Path(argv[2]), Path(argv[3]) if len(argv) > 3 else None, budget)
    budget = "-"
    if argv[:1] == ["--time-budget"]:
        budget, argv = str(float(argv[1])), argv[2:]
    if not argv:
        print(__doc__)
        return 2
    args = [str(Path(a).resolve()) for a in argv]
    return subprocess.call(
        [
            uv(),
            "run",
            "--project",
            str(BACKEND),
            "python",
            str(Path(__file__).resolve()),
            "--inner",
            budget,
            *args,
        ],
        cwd=BACKEND,
    )


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
