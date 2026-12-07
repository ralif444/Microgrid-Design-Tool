"""P2(c): replay archived RunRecords on this computer's REAL engine (alignment P2, Doc 9 A-25).

Usage: python tools/replay_archive.py DIR [OUT.json]
Every `*.mgrun.json` / `*.runrecord.json` in DIR goes through `POST /api/run-records/rerun` (same
pipeline as the app, exact comparison). Prints REPRODUCED / DIFFERS per record and writes the report
(default DIR/replay_<date>_<engine commit>.json). Run it after an engine change and on a second
computer; for DIFFERS, `python -m m5 diff` gives the size of each difference.
"""

from __future__ import annotations

import datetime
import json
import subprocess
import sys
from pathlib import Path

from _common import BACKEND, uv


def inner(folder: Path, out: Path | None) -> int:
    from fastapi.testclient import TestClient

    from mgapp.config import EngineChoice, Settings
    from mgapp.main import create_app

    c = TestClient(create_app(Settings(engine=EngineChoice.REAL), serve_static=False))
    engine = c.get("/api/meta").json()["engine"]
    rows = []
    for p in sorted([*folder.glob("*.mgrun.json"), *folder.glob("*.runrecord.json")]):
        rec = json.loads(p.read_text(encoding="utf-8"))
        r = c.post("/api/run-records/rerun", json={"run_record": rec}).json()
        rep = r.get("reproduction") or {}
        outcome = rep.get("outcome") or f"NOT RUN ({r['file_check'].get('status', 'file check failed')})"
        rows.append({
            "file": p.name, "record_id": rec.get("record_id"), "stored_engine": rec.get("engine_git_commit"),
            "outcome": outcome, "differences": len(rep.get("differences") or []),
            "new_record_id": ((r.get("analysis") or {}).get("run_record") or {}).get("record_id"),
        })  # fmt: skip
        print(f"{outcome:10} {p.name}  ({rows[-1]['differences']} differences)")
    commit = (engine.get("engine_git_commit") or "unknown")[:8]
    out = out or folder / f"replay_{datetime.date.today().isoformat()}_{commit}.json"
    out.write_text(json.dumps({"engine": engine, "rows": rows}, indent=2), encoding="utf-8")
    print(f"written {out}")
    return 0 if all(r["outcome"] == "REPRODUCED" for r in rows) else 1


def main(argv: list[str]) -> int:
    if argv[:1] == ["--inner"]:
        return inner(Path(argv[1]), Path(argv[2]) if len(argv) > 2 else None)
    if not argv:
        print(__doc__)
        return 2
    args = [str(Path(a).resolve()) for a in argv]
    return subprocess.call([uv(), "run", "--project", str(BACKEND), "python", str(Path(__file__).resolve()), "--inner", *args], cwd=BACKEND)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
