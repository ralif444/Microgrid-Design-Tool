# User acceptance test script (stage 1.7)

Acceptance test of App v1 by its intended user, a junior engineer checking an early islanded-microgrid design (Doc 1 §6), with the advisor as witness. It covers the key tasks K1–K10 (Doc 1 §7) and the extensions of Doc 12. Each case says what to do and what must be seen; the tester ticks PASS or FAIL and writes what differed. The UAT passes when every Must case passes; a failed Should case is recorded as a limitation or a fix. The signed sheet is evidence for the stage 1.7 exit gate (`docs/EVIDENCE_PACKAGE.md`).

Expected values come from a dry run on 2026-12-08, Real Engine mgengine 0.5.0, Windows 11, built-in Chromium at 1366 × 900 (column "Dry run"). A value that differs in the last printed digit is a PASS; any other difference is a FAIL to record, not to explain away.

## 0. Set up (once, by the developer)

```
git clone https://github.com/ralif444/Microgrid-Design-Tool
cd Microgrid-Design-Tool
cd backend && uv sync && cd ..
cd frontend && npm ci && cd ..
uv run --python 3.13 python tools/build_frontend.py
```

Start, in PowerShell:

```
$env:MGAPP_ENGINE = "REAL"; uv run --project backend mgapp
```

Open http://127.0.0.1:8000 in Google Chrome. The header must show **Engine: REAL**. For UAT-13 the tester needs the PUIL 2011 table file (`data/private/cable_tables.json`, not in git).

## 1. Cases

| ID | Task | Priority | Steps | Expected | Dry run 2026-12-08 | Result |
|---|---|---|---|---|---|---|
| UAT-01 | K1 Create a project | Must | On the start page type a name, 0.4 kV, keep 50 Hz, **Create project** | Workspace opens on the Model area with the name and "*unsaved"; constraints empty | E2E `test_key_flows.py` | |
| UAT-02 | K2, K4 Build a small network by hand | Must | Add one bus, one inverter, one load, then a second bus and a line; open **Design limits** and leave them empty | Elements appear in the list and the diagram; **Design issues** lists anything incomplete in words, not codes | E2E `test_network_m1_m2.py` | |
| UAT-03 | K3 Sizing advice | Should | **Sizing advice**: request advice, then accept, edit or skip | Advice shows its basis and assumptions; nothing enters the design until accepted | PASS (PS "Advice ready" in the whole-example run) | |
| UAT-04 | K5 Power flow and constraint check on a validated design | Must | Start page → **Open example D2-LR** → **Run the whole example** | The Report opens. M1: 49.891 Hz, INV1 16.37 kW, INV2 10.91 kW, B2 0.9842 p.u.; M2 "Meets the limits", 3 checks "not evaluated" (LN1, LN2 current, power balance), λ_c 2.275, λ_s 14.244; M4a Stable; M4b Recovered, RECOVERED_STABLE; r_τ 4.196, κ 8.302, "validity not yet calibrated"; design snapshot 2b2ef5fa | PASS | |
| UAT-05 | K7 Stability finding on the as-built design | Must | Start page → **Open example D2** → **Run the whole example** | M2 "Meets the limits" but M4a **Unstable**, dominant oscillation 11.302 Hz; M4b Unstable ("not settled, or the network solution was lost") | PASS | |
| UAT-06 | K7 Remedy: coupling reactors | Should | After UAT-05, **Studies** → **Small-signal** → Coupling reactors: damping target 0.05, ceiling 10 %, **Size coupling reactors** | "found and confirmed": 1.387 % of base impedance; INV1 0.114 mH (RCT-BLOCK-LR3-40-4-100), INV2 0.171 mH (RCT-BLOCK-LR3-40-4-70); check STABLE, ζ_min 0.218, 6.147 Hz, lowest bus 0.9842 p.u. Then **Apply to the design**, re-run M1 and M4a: Stable | PASS up to the sizing result; apply step E2E `test_reactor_advice.py` | |
| UAT-07 | K5 A design that fails a limit | Must | Start page → **Open example D2H** (4.0 × load) → **Run the whole example**, then open **Check** | The run stops at M2 and says so; **Limits violated**, 4 limiting constraints with a next step: frequency 49.557 Hz (violated by 0.193 Hz), B2 0.9321, B3 0.9448, B1 0.9486 p.u.; LR1 98.3 A and INV2 loading 0.973 marked **Near limit** | PASS | |
| UAT-08 | K6 Sensitivity, sweep, scenarios, envelope | Should | In UAT-04 the whole-example run fills them; open each from **Studies** | Each shows a result with its RunRecord id; Sweep: 16 points, first infeasible 2.4; Envelope: feasible fraction 0.357 of 112 points; Scenarios compares the base with D2S, D2H | PASS (Report "Other studies") | |
| UAT-09 | Battery adequacy | Should | Start page → **Open example D2-LR with battery** → **Run the whole example**; then **Studies** → **Battery adequacy** | The run lists **Battery adequacy (BA)** as its last step and the Report has the battery section; on the screen both banks power OK, "Not depleted", "lasts 24 h", end state of charge INV1 0.382, INV2 0.588; caveat "advice only, discharge only" | PASS (BA run by hand on 2026-12-08; added to the whole-example run on 2026-12-09, D-166) | |
| UAT-10 | K8 Report | Must | **Report** → **Print / Save as PDF** | Sections 1 Verdict to 7 Traceability; every chart fits the page, no chart split; RunRecord ids and hashes printed | PASS on screen; print E2E `test_keyboard_print.py` | |
| UAT-11 | K9 Save and reopen | Must | **Save** the project; reload the page; **Open project file** with the saved file | Same design, same results, "unsaved" mark gone; reload before saving offers the draft back; an example Project is never autosaved, so leaving it asks first (E2E `test_f3_example_is_not_autosaved_and_leaving_it_asks_first`) | E2E `test_report_runs.py`, `test_autosave.py` | |
| UAT-12 | K10 RunRecord export, import, re-run | Must | **Run history**: export a RunRecord; import it; **Re-run** | Import checks the hash; re-run says REPRODUCED; the imported record is unchanged and a new one is added | E2E `test_report_runs.py` | |
| UAT-13 | Cable and breaker sizing (experimental) | Could | Run M2 on D2-LR, open **Cable and breaker sizing**, load the PUIL 2011 table file, **Run** | Caveat above the results; each line and inverter feeder with a size and a breaker, or a named outcome (NO_SIZE_FITS, TABLE_GAP …); PUIL edition note | not hand-run (needs the table file); E2E `test_cable_sizing.py` on a FAKE table | |
| UAT-14 | Catalogue | Should | **Catalogue**: copy a base inverter entry, edit it, save the catalogue to a file | Base entries cannot be edited; the copy can; the file downloads | Page loads, base entries listed; E2E `test_catalogue.py` | |
| UAT-15 | Language and accessibility | Should | Switch **Bahasa Indonesia** and back; zoom the browser to 200 % on the Report | Labels change, kept-English terms stay English; no sideways page scroll at 200 % | PASS (language); zoom E2E `test_zoom.py` | |
| UAT-16 | Errors explain themselves | Must | In UAT-02 delete the line and run M1; run M2 before M1 | Each refusal says what is wrong and what to do next, in words (no raw code as the only text) | not hand-run; E2E `test_should_gaps.py`, `test_key_flows.py` | |
| UAT-17 | Fake Engine is never taken for real | Must | Restart without `MGAPP_ENGINE`; open any example and run M1 | Header **Engine: FAKE**; every result carries the FAKE note | E2E `test_m1_slice.py` | |

## 2. Questions for the tester (after the cases)

1. Could you tell from the screens alone whether D2 is acceptable, and why not? (PO-6)
2. Which message or label did you not understand?
3. What did you expect the app to do that it did not?

## 3. What not to claim during the UAT

Limits are study settings, not standard values; the validity indicators have no calibrated threshold; the engine is optimistic near weakly damped stability boundaries (`docs/LIMITATIONS.md`, `validation/REPORT.md`).

## 4. Sign-off

| | Name | Date | Signature |
|---|---|---|---|
| Tester | | | |
| Witness (advisor) | | | |

Must cases passed: ___ / 10. Should cases passed: ___ / 6. Could: ___ / 1. Defects found: ___ (record each in `.scratch/uat/` as an issue file).

Developer's checklist after the session: record the result in `docs/gate_log.md` (row "Exit 1.7 UAT") and Doc 9; fix or log each defect; then the evidence tag.
