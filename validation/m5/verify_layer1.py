"""Layer-1 closing check: rerun every m5 comparison behind validation/RESULTS_LAYER1.md §1-§2.

Run from validation/: ../engine/.venv/Scripts/python -m m5.verify_layer1
Exit code 0 only if every comparison gives the verdict recorded in RESULTS_LAYER1.md.
"""

import json
import subprocess
import sys

R, E = "records/{}.mgrun.json", "out/results/{}.txt"


def steady(rec, run):
    return ["steady", R.format(rec), E.format(run), "1"]


def eig(rec, run, t0, t1):
    return ["eig", R.format(rec), E.format(run), "1", "f_INV1", t0, t1]


def mode(rec, run):
    return ["mode", R.format(rec), E.format(run), "1"]


def series(rec, run):
    return ["series", R.format(rec), E.format(run), "1"]


def klass(rec, run):
    return ["class", R.format(rec), E.format(run)]


def aid(rec, a, b):
    return ["aid", R.format(rec), E.format(a), E.format(b), "1"]


# (label, command, recorded verdict)
CHECKS = [
    ("SS-01 D1 steady", steady("d1_M1", "d1_M1"), True),
    ("SS-02 D2-LR steady", steady("d2-lr_M1", "d2-lr_M1"), True),
    ("SS-02 D2-AB growth fit (reported only)", eig("d2_M4a", "d2_M1", "0.05", "0.3"), True),
    ("SS-02 D2-LF steady (F1)", steady("d2-lf_M1", "d2-lf_M1"), False),
    ("SS-02 D2-LF growth fit", eig("d2-lf_M4a", "d2-lf_M1", "1", "5"), True),
    ("SS-03 D2S steady", steady("d2s_M1", "d2s_M1"), True),
    ("SS-04 D2H steady", steady("d2h_M1", "d2h_M1"), True),
    ("SM-01 D2-LR mode", mode("d2-lr_SM-01", "d2-lr_SM-01"), True),
    ("SM-01 D2-LR eig", eig("d2-lr_M4a", "d2-lr_SM-01", "1.0", "3.0"), True),
    ("SM-01 D2-AB growth fit", eig("d2_M4a", "d2_SM-01", "0.05", "0.3"), True),
    ("SM-02 D2-LR mode", mode("d2-lr_SM-02", "d2-lr_SM-02"), True),
    ("SM-02 D2-LR eig", eig("d2-lr_M4a", "d2-lr_SM-02", "1.0", "3.0"), True),
    ("SM-02 D2-AB growth fit", eig("d2_M4a", "d2_SM-02", "0.05", "0.3"), True),
    ("DR-01 D2-LR series 10 us (F2)", series("d2-lr_DR-01", "d2-lr_DR-01"), False),
    ("DR-01 D2-LR series 2.5 us", series("d2-lr_DR-01", "d2-lr_DR-01_dt2p5us"), True),
    ("DR-01 D2-LR class 2.5 us", klass("d2-lr_DR-01", "d2-lr_DR-01_dt2p5us"), True),
    ("DR-01 D2-AB class", klass("d2_DR-01", "d2_DR-01"), True),
    ("DR-02 D2-LR series 2.5 us (F4)", series("d2-lr_DR-02", "d2-lr_DR-02_dt2p5us"), False),
    ("DR-02 D2-LR series 1.25 us", series("d2-lr_DR-02", "d2-lr_DR-02_dt1p25us"), True),
    ("DR-02 D2-LR class 1.25 us", klass("d2-lr_DR-02", "d2-lr_DR-02_dt1p25us"), True),
    ("DR-02 D2-AB class", klass("d2_DR-02", "d2_DR-02"), True),
    ("TS-01 D2-LR class", klass("d2-lr_TS-01", "d2-lr_TS-01"), True),
    ("TS-01 D2-AB class", klass("d2_TS-01", "d2_TS-01"), True),
    ("TS-02 D2-LR class", klass("d2-lr_TS-02", "d2-lr_TS-02"), True),
    ("TS-02 D2-AB class (F3)", klass("d2_TS-02", "d2_TS-02"), False),
    ("TS-03 D2-LR class", klass("d2-lr_TS-03", "d2-lr_TS-03"), True),
    ("TS-03 D2-AB class", klass("d2_TS-03", "d2_TS-03"), True),
    ("aid D1 50/100 uF", aid("d1_M1", "d1_M1", "d1_M1_100uF"), True),
    ("aid D2-LR 50/100 uF", aid("d2-lr_M1", "d2-lr_M1", "d2-lr_M1_100uF"), True),
    ("aid D2S 200/400 uF", aid("d2s_M1", "d2s_M1", "d2s_M1_400uF"), True),
    ("aid D2H 200/400 uF", aid("d2h_M1", "d2h_M1", "d2h_M1_400uF"), True),
    ("aid D2-AB growth 50/100 uF", eig("d2_M4a", "d2_M1_100uF", "0.05", "0.3"), True),
    ("aid D2-LF growth 50/100 uF", eig("d2-lf_M4a", "d2-lf_M1_100uF", "1", "5"), True),
    ("F2 test D1 at 5 us steady", steady("d1_M1", "d1_M1_dt5us"), True),
    ("F2 test D2-LR at 5 us steady", steady("d2-lr_M1", "d2-lr_M1_dt5us"), True),
]


def passed(cmd: str, out: dict) -> bool:
    if cmd == "class":
        return out["match"]
    if cmd in ("steady", "aid"):
        return all(r["verdict"] in ("PASS", "REPORTED") for r in out["rows"])
    if cmd == "series":
        return all(
            r["nrmse_pass"] and r.get("settling_pass", True) and r.get("extreme_pass", True)
            for r in out["rows"]
        )
    return out["verdict"] == "PASS"  # mode, eig


def main() -> int:
    bad, policies = 0, set()
    for label, args, recorded in CHECKS:
        p = subprocess.run(
            [sys.executable, "-m", "m5", *args], capture_output=True, text=True, check=False
        )
        try:
            out = json.loads(p.stdout)
        except json.JSONDecodeError:
            print(f"ERROR  {label}: {p.stderr.strip().splitlines()[-1:]}")
            bad += 1
            continue
        policies.add(out.get("policy_sha256"))
        got = passed(args[0], out)
        ok = got == recorded
        bad += not ok
        print(f"{'ok' if ok else 'MISMATCH':8} {'PASS' if got else 'FAIL':4}  {label}")
    print(f"policy hashes: {sorted(map(str, policies))}")
    print(f"{len(CHECKS) - bad}/{len(CHECKS)} as recorded")
    return 1 if bad or len(policies) != 1 else 0


if __name__ == "__main__":
    sys.exit(main())
