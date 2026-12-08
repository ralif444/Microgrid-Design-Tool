"""P2(a): evidence manifest, every cited validation result linked to its REAL RunRecord (D-145).

Usage: python tools/evidence_manifest.py
Sources: the run ids cited in validation/RESULTS_*.md, every PSIM export in
validation/out/results_boundary/ and results_calibration/, and the record lists of
validation/parametric/*.json. A run id resolves through its PSIM meta file
(validation/out/**/<id>.meta.json, field record_id) or, for boundary and calibration runs, to the
records named <id>_<analysis>.mgrun.json. Cited records are copied, gzipped, to
validation/evidence/records/ and listed in validation/evidence/manifest.json, which
validation/tests/test_evidence_manifest.py checks. Plain Python, no app import.
"""

from __future__ import annotations

import gzip
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VAL = ROOT / "validation"
EVID = VAL / "evidence"
VARIANT = re.compile(r"_(dt\w+|\d+uF\w*|NLC|aidchk)$")  # PSIM-side variants of one engine run


def git(*args: str) -> str:
    return subprocess.run(
        ["git", *args], cwd=ROOT, capture_output=True, text=True, check=True
    ).stdout.strip()


def records_by_id() -> dict[str, Path]:
    out = {}
    for p in (VAL / "records").rglob("*.mgrun.json"):
        out[json.loads(p.read_text(encoding="utf-8"))["record_id"]] = p
    return out


def cited_runs() -> dict[str, list[str]]:
    runs: dict[str, list[str]] = {}
    for f in sorted(VAL.glob("RESULTS_*.md")):
        for rid in re.findall(r"`([A-Za-z0-9][A-Za-z0-9_.-]*)`", f.read_text(encoding="utf-8")):
            runs.setdefault(rid, []).append(f.name)
    return runs


def resolve(run: str, metas: dict[str, Path]) -> list[str]:
    """Record ids behind one cited run id; [] if the token is not a run."""
    if run in metas:
        return [json.loads(metas[run].read_text(encoding="utf-8"))["record_id"]]
    base = VARIANT.sub("", run)
    names = sorted((VAL / "records").glob(f"{base}_*.mgrun.json"))
    if base != run and not names and base in metas:
        return [json.loads(metas[base].read_text(encoding="utf-8"))["record_id"]]
    return [json.loads(p.read_text(encoding="utf-8"))["record_id"] for p in names]


def main() -> int:
    by_id = records_by_id()
    metas = {p.name.removesuffix(".meta.json"): p for p in (VAL / "out").rglob("*.meta.json")}
    cites: dict[str, set[str]] = {}
    for run, files in cited_runs().items():
        for rid in resolve(run, metas):
            cites.setdefault(rid, set()).update(f"{f}: {run}" for f in files)
    # every boundary and calibration export has a verdict, even where the results file
    # abbreviates its run id (`…0p3846.txt`)
    for folder in ("results_boundary", "results_calibration"):
        for exp in sorted((VAL / "out" / folder).glob("*.txt")):
            for rid in resolve(exp.stem, metas):
                cites.setdefault(rid, set()).add(f"{folder}/{exp.name}")
    for f in sorted((VAL / "parametric").glob("*.json")):
        for r in json.loads(f.read_text(encoding="utf-8")).get("records", []):  # summaries only
            cites.setdefault(r["record_id"], set()).add(f"parametric/{f.name}")
    missing = sorted(r for r in cites if r not in by_id)
    if missing:
        print(f"{len(missing)} cited records are not in validation/records: {missing[:5]}")
        return 1
    (EVID / "records").mkdir(parents=True, exist_ok=True)
    entries = []
    for rid in sorted(cites):
        rec = json.loads(by_id[rid].read_text(encoding="utf-8"))
        name = f"{rid}.mgrun.json.gz"
        data = json.dumps(rec, sort_keys=True).encode("utf-8")
        (EVID / "records" / name).write_bytes(gzip.compress(data, mtime=0))
        entries.append({
            "record_id": rid, "analysis_type": rec["analysis_type"],
            "engine_kind": rec["engine_kind"],
            "engine_version": rec["engine_version"], "engine_git_commit": rec["engine_git_commit"],
            "result_hash": rec["result_hash"], "file": f"records/{name}",
            "source_file": by_id[rid].relative_to(VAL).as_posix(), "cited_by": sorted(cites[rid]),
        })  # fmt: skip
    for old in (EVID / "records").glob("*.gz"):  # drop records no longer cited
        if old.name not in {e["file"].removeprefix("records/") for e in entries}:
            old.unlink()
    commits = sorted({e["engine_git_commit"] for e in entries})
    trees = {c: git("rev-parse", f"{c}:engine/src") for c in commits}  # same tree = same engine
    doc = {
        "source": "tools/evidence_manifest.py (D-145)",
        "engine_src_tree": trees,
        "records": entries,
    }
    (EVID / "manifest.json").write_text(json.dumps(doc, indent=1), encoding="utf-8")
    print(f"{len(entries)} records cited; written validation/evidence/manifest.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
