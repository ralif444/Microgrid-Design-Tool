# Writing reference: M5 validation, PSIM layer 1

Source map for writing the PSIM validation part of the skripsi (results of the plan in manuscript 3.8 and 4.5.3). It says what to write, what changed against the manuscript, and where every number lives. It holds no new results: the numbers here are copied from `validation/RESULTS_LAYER1.md`, which wins on any difference. Written 2026-12-06, after commit 29a8ee5.

## 1. Where it sits in the manuscript

| Manuscript (`docs/ref/Seminar.pdf`) | Content | What the skripsi now reports |
|---|---|---|
| 3.8, Tabel 3.4 | V&V hierarchy: level 1 analytical oracle, level 2 literature cases, level 3 PSIM layer 1, level 4 PSIM layer 2; each level must pass before the next is analysed; error causes fixed before testing; retest after a fix, pattern of [6] | Level 3 done (this doc). Level 2: [20], [45] pass, [22] not run (D-130 K414). Level 4: not started |
| 4.5.3, Tabel 4.13 | Eleven cases in four families (Tunak, Sinyal kecil, Respons dinamik, Transien) | Every case run on every design it applies to (§3) |
| Eq. 4.24, 4.25 | Steady pass rule, NRMSE | Doc 13 Eq. 13.5, 13.6 (same formulas) |
| Eq. 4.26 | Improvement after a correction, ρ = e′/e | The time-step test gives ρ ≈ 0.50 on the steady errors (§5, F2) |
| Tabel 4.14 | Tolerance policy **v1** | Runs used **policy v2** (§2) |
| Gambar C.7a–C.7b | Nine-step procedure | Followed as Doc 13 §8 |

Bab 4 draft: `Downloads/DRAF_Bab4_v6.docx` (not read for this doc). The skripsi folder `Skripsi/` is gitignored.

## 2. Changes against the manuscript to state in the text

Each is a recorded decision; cite the reason, not the ID, in the skripsi.

| Manuscript says | Done instead | Why | Record |
|---|---|---|---|
| D2 with 70 kVA and 45 kVA inverters | Designs rebuilt from base-catalogue products: D2 INV1 75 kVA, INV2 50 kVA; N2XY 4×16 cable; loads as Doc 13 §4 | Realistic catalogue designs | D-116, Doc 14 D19 |
| One D2 design | D2-AB (as built, unstable, +25.3 ± j71.0 s⁻¹), D2-LR (line reactors, stable, ζ 0.218), D2-LF (benchmark feeder lengths, slowly unstable, +1.03 s⁻¹) | D2 with the catalogue cable is unstable; the instability is kept and validated; D2-LR gives the full numeric dynamic cases | D-118, D-119, D-120 |
| Tabel 4.14 (policy v1) | Policy v2, frozen and hash-locked before any PSIM run; same thresholds, adds S, losses, loading, P sharing, nadir/peak | v1 lacked rows | D-123; `validation/m5/policy_v2.json`, sha256 `4455…8764` |
| Mode comparison after the disturbance | On D2-AB the growing mode is fitted on the start-up growth window (0.05–0.3 s) against M4a; DR and TS on D2-AB are categorical | PSIM cannot hold an equilibrium that grows by about 10¹¹ per second | D-123 |
| Every case on both PSIM layers | Layer 2 runs a tiered subset only | Layer-2 run cost (about 29 min per simulated second) | D-128 |
| Comparison from t = 0 | From the first PSIM sample, 0.5 ms | SIMVIEW text export has no t = 0 row | D-131 K415 |
| (not in manuscript) | Declared numerical aids: B2 capacitor with its current cancelled in the load command; 1 Ω in series on D2-LR files; thyristor breaker for TS-02 | A bare controlled current source behind a line inductor is numerically unstable in PSIM | D-121, D-131 K416; Doc 13 §10 |

## 3. Results to report

Source of truth: `validation/RESULTS_LAYER1.md` §1 (verdicts), §2 (aids), §3 (findings).

| Family | Cases and designs | Outcome |
|---|---|---|
| Tunak | SS-01 D1; SS-02 D2-LR, D2-LF, D2-AB; SS-03 D2S; SS-04 D2H | PASS on D1, D2-LR, D2S, D2H; D2-LF FAIL (F1); D2-AB reported only (equilibrium not held, first 10 % exit 0.336 s) |
| Sinyal kecil | SM-01, SM-02 on D2-LR and D2-AB | All PASS. D2-LR f_INV1: σ −8.51 vs −9.18 s⁻¹, 6.29 vs 6.15 Hz (SM-01). D2-AB growth: σ +26.2 vs +25.3 s⁻¹, 11.23 vs 11.30 Hz |
| Respons dinamik | DR-01, DR-02 on D2-LR and D2-AB | D2-AB class match (PASS). D2-LR at 10 µs: NRMSE FAIL on Q and terminal voltage (F2, time-step delay); retest at 2.5 µs: DR-01 PASS, DR-02 FAIL on V_INV1T only (F4); DR-02 at 1.25 µs: PASS (F4 closed, cause (6)) |
| Transien | TS-01, TS-02, TS-03 on D2-LR and D2-AB | All class match except TS-02 D2-AB (F3) |
| Aid check (D-121) | Six reruns at double capacitance | All PASS: no case leaves layer 1 |

Count: 20 case–design verdicts after the F2 retest; 17 PASS, 1 reported only, 2 FAIL (F1, F3). F2 and F4 are findings with a measured cause and a retest, not open FAILs.

## 4. Findings (manuscript 3.8 causes)

Causes recorded before testing (manuscript 3.8; Doc 13 §9): (1) X not updated with frequency, A4; (2) line-inductor dynamics, A1; (3) measurement chain; (4) ideal inverter, A2; (5) engine defect; (6) PSIM set-up, including a declared aid. No finding is attributed to (5).

| Finding | What fails | Attribution | Write it as |
|---|---|---|---|
| F1 | SS-02 on D2-LF, steady FAIL | Growth of the mode the engine predicts (PSIM +1.098 s⁻¹, 3.755 Hz vs M4a +1.030 s⁻¹, 3.762 Hz, PASS) | The engine predicts the instability that stops PSIM holding the operating point; the operating point itself passes on a copy cut at 1.0 s (diagnostic only) |
| F2 | DR-01, DR-02 on D2-LR at 10 µs, NRMSE on Q_INV1, Q_INV2, V_INV1T, V_INV2T | Cause (6): PSIM's one-step control-to-power delay leaves a steady offset (Q about P_load·ω·Δt) that Eq. 4.25 divides by small excursions | Hypothesis and prediction recorded before the test; at half the time step every steady error halved (ρ = 0.500 on D1, 0.497 on D2-LR); retest at 2.5 µs per manuscript 3.8: DR-01 passes (ρ 0.25–0.60 on the failed NRMSE) |
| F4 | DR-02 on D2-LR at 2.5 µs, NRMSE V_INV1T 0.059 | Cause (6), the same time-step offset as F2: the 2.5 µs export still carried a quarter of the 10 µs offset (first misread as offset-free) | Prediction recorded before a 1.25 µs run; measured V_INV1T 0.038 vs predicted 0.037, every NRMSE within 0.001 of the prediction; DR-02 passes |
| F3 | TS-02 on D2-AB, class mismatch | Initial state at the trip differs: the engine sits unexcited on the unstable point, PSIM is already oscillating; final state matches | A limit of comparing an unstable design in time domain, not of the trip response |

## 5. Figures and tables worth making

Data for each is in `validation/out/results/` (the PSIM exports) and the engine records `validation/records/`; the numbers come from `python -m m5 …` (commands in `docs/PSIM_BUILD_GUIDE.md` §6). Make figures with the `paper-figure` skill.

| Item | Content | Data |
|---|---|---|
| Table: steady errors | Per quantity, engine vs PSIM, error and tolerance, SS-01 to SS-04 | `m5 steady` on `d1_M1`, `d2-lr_M1`, `d2s_M1`, `d2h_M1` |
| Table: modes | σ, f, ζ, PSIM vs engine (M4b ring-down, M4a eigenvalue) | `m5 mode`, `m5 eig` |
| Table: class matrix | 7 dynamic cases × 2 designs, engine class vs PSIM class | `m5 class` |
| Figure: D2-AB growth | P_INV1 or f_INV1 over 0–0.4 s with the fitted growing envelope | `d2_M1.txt`, window 0.05–0.3 s |
| Figure: D2-LF growth | P_INV1 over 0–5 s, swing growing from 0.3 kW to 37 kW | `d2-lf_M1.txt` |
| Figure: DR-01 D2-LR overlay | f, P, Q engine vs PSIM around the step, showing the Q offset before it | `d2-lr_DR-01.txt` + record |
| Table: F2 retest | NRMSE at 10 µs and 2.5 µs with ρ per signal, DR-01 and DR-02 | `RESULTS_LAYER1.md` F2 retest paragraphs |
| Figure: delay offset | Summed inverter Q offset vs P_load (D1, D2-LR, D2S, D2H) against the line P·ω·Δt; plus the 5 µs points | `RESULTS_LAYER1.md` F2 tables |
| Table: aid check | Largest steady shift per aid rerun against tolerance | `RESULTS_LAYER1.md` §2 |

## 6. Limitations to state

- PSIM is a comparator, not ground truth; a model-to-model comparison is weak validation [49]; an error common to both models cannot be seen (manuscript 3.8; Doc 13 §1).
- Layer 1 shares the engine's assumptions except A1 and A4, so it says nothing about A2; that is layer 2's job.
- Numerical aids were needed and are declared; their steady effect was measured below tolerance (D-121).
- Every run starts with a 2–10 ms transient (B2 capacitors start at 0 V).
- The D2-AB SM-02, DR and TS runs share the same data before the step, so they are not independent checks (`RESULTS_LAYER1.md` §1 SM-02 note; `runlog.txt`: 0 rows differ before 1 s).
- Settling time came out 0.0 s in both tools on the D2-LR DR and TS cases (the excursion stays inside the band): PASS but not informative.
- Runs were made by hand in the PSIM GUI (no scripted runs); each run has a preflight and a log line.
- The engine models the inverter without TRUMPF's undocumented virtual impedance, so results are conservative for that product (Doc 13 §4).

## 7. Where everything is

| What | Path | Tracked |
|---|---|---|
| Verdicts, aids, findings | `validation/RESULTS_LAYER1.md` | yes |
| Case definitions, rules, tolerance policy, causes | `docs/13_psim_modeling.md` §4–§10 | yes |
| Decisions | `docs/09_register.md` D-116 – D-131 | yes |
| How the PSIM models were built | `docs/PSIM_BUILD_GUIDE.md`, `docs/PSIM_STEP3_MODEL_BUILD.md` | yes |
| Compare script and policy | `validation/m5/`, `validation/m5/policy_v2.json` | yes |
| PSIM exports, sidecars, run log | `validation/out/results/` (`<run>.txt`, `<run>.meta.json`, `runlog.txt`) | no |
| Parameter files, sheets, schematics | `validation/out/layer1/<case>/` (`.psimsch` in `d1_M1`, `d2_M1`) | no |
| Engine records | `validation/records/*.mgrun.json` | no |
| Backup of the three untracked folders above (no `.smv`) | `Documents/PSIM/archive/m5_layer1_2026-12-06.zip` | — |
| Manuscript | `docs/ref/Seminar.pdf` | yes |

Manuscript references used by this part (numbers as in the manuscript): [6] retest after a fix, [41] per-case reporting, [49] model-to-model validation is weak, [73] oracle tolerance, [74] several reference designs, [85] matrix pencil.

## 8. Open before the chapter is final

1. **Done 2026-12-06:** F2 retest at 2.5 µs (DR-01 PASS, DR-02 F4); F4 check at 1.25 µs (DR-02 PASS, F4 reclassified to cause (6)). NRMSE resolution floor decided as policy v3 for layer 2 only (D-133); Bab 4 must state it as a deviation from Eq. 4.25 (Doc 14 D23); layer-1 numbers in this note stay under v2.
2. **Done 2026-12-06:** level 2, all three literature cases [20], [22], [45] pass (D-130).
   **Done 2026-12-06:** layer-1 closing check, 35/35 verdicts reproduced; archive `validation/archive_layer1.json` (D-132 K424–K425).
3. **Done 2026-12-07:** layer 2 (level 4), tiers A–D, `SKRIPSI_M5_LAYER2_REFERENCE.md`. Boundary test and calibration: `SKRIPSI_M5_BOUNDARY_REFERENCE.md`.
