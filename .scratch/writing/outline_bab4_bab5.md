# Outline: Bab 4 (Hasil dan Pembahasan) and Bab 5 (Kesimpulan dan Saran)

Status: needs-info (structure review by the author before drafting)

Drafted 2026-12-09 from `structure.md` (2026-12-08) and `figures-app.md`, aligned with what was done up to D-167. The skripsi draft v3 is not on disk, so the section numbers here are proposed; the objectives T1–T6 are those of `docs/11_traceability.md` §4. Every number comes from the source named; no new results.

## What changed against `structure.md`

| Change | Why |
|---|---|
| New 4.1 "Hasil implementasi" with the D2-LR walkthrough | The app screenshots 4.b–4.i (`figures-app.md`) had no home in the old skeleton; T1 needs the built app shown, not only tested |
| 4.2 gains the full regression of 2026-12-09, the UAT result and the D-162 hash match | Done after 2026-12-08 (D-162 K530, D-165, D-166) |
| 4.8 parametric study gets its 1D table from `validation/parametric/oned.json` | 1D sweeps ran (D-141 K463) |
| Layer-2 run without $L_c$ (D-163) placed in 4.6 | As `structure.md` D.2 said |
| Old "4.7 Limitations" becomes 4.9.3, inside a new 4.9 Pembahasan that answers T1–T6 one by one | Bab 4 needs a discussion that closes each objective; Bab 5 then only states the answers |
| New Bab 5 | Not outlined before |
| Bab 3 diagrams 3.a–3.j are drawn now (`docs/figures/*.png`) | `figures-app.md` still says "not done"; they stay in Bab 3 |

## Findings to state (the "contributions" of Bab 4)

Each is a checkable result; every one maps to a table or figure below.

- **H1 (T1).** The app runs the whole design chain M1 → M2 → M3 → M4 plus cable, battery and reactor checks on a real catalogue design (D2-LR) on the REAL engine, and its results carry the same snapshot and result hashes as the cited validation records (D-162 K530).
- **H2 (T1).** Verification: 140 of 145 requirements have a test, 5 have a recorded exception; the regression of 2026-12-09 passes (engine 61, Python 652 + 1 skipped, client 168, E2E 88 on Chromium and 88 on Chrome); 7 of 8 injected faults are refused through the app, I3 at engine level; 935 archived and 563 cited records are REPRODUCED on replay.
- **H3 (T2, T3).** Engine: hand checks pass; 3 of 3 literature cases within their pass rule (largest voltage error 0.00008 p.u.). M2 on the reference designs: D2-LR meets every set limit with λ_c 2.275 and λ_s 14.244; D2H violates four (frequency 49.557 Hz, B2, B3, B1 voltage), each with the limiting element named.
- **H4 (T6, T2–T5).** PSIM layer 1: 17 PASS, 1 reported only, 2 FAIL out of 20 case–design verdicts, each FAIL with its cause; layer 2 per tier: SS-02 and TS-01 PASS, the rest FAIL with causes (3) ripple and (4) $L_c$.
- **H5 (T5).** Boundary test held out from calibration: 4 of 4 FAIL, the engine is optimistic (critical k_X +25.6 %, +40.6 %, ≥ +70 %, +136 %), cause A1.
- **H6 (T5).** Indicators r_τ and κ: 2 PASS, 4 FAIL in six calibration cases, no threshold separates them, so the app keeps "validity not yet calibrated".
- **H7 (T4).** Parametric study on D2-LR: no small-signal boundary on the λ × k_m grid; ζ_min > 0 at every 1D point (0.093–0.66); FREQUENCY_MIN limits most points; k_S changes nothing; engine critical k_X 0.13–0.53 over k_m 0.25–4.
- **H8 (T4).** Rule R1, stated before the sweeps, selects k_m 0.25 among 48 screened candidates (λ_c 3.019 against 2.275 for D2-LR, ζ_min 0.476 against 0.218, limit moves from frequency to bus voltage); runners-up k_m 0.35–0.7, then τ 0.01 s; inside the catalogue droop range (D-168).

## Bab 4 structure

Order: evidence chain (decided 2026-12-09). Tabel 3.1 maps each RM to these sections: RM1 → 4.1, 4.2; RM2 → 4.3 and the steady-state rows of 4.4/4.5; RM3 → 4.3; RM4 → 4.8; RM5 → 4.6, 4.7 and the dynamic rows of 4.4/4.5; RM6 → 4.4, 4.5; RM utama → 4.9. Tabel 4.16 walks back through RM1–RM6 in order.

| Section | Pages | Paragraph plan (point + evidence) |
|---|---|---|
| **4.1 Hasil implementasi aplikasi** | 5 | |
| 4.1.1 Aplikasi yang dibangun | 1 | What exists: four areas, the analysis types, Fake/REAL engine behind the port, version stack (Tabel 4.1). Source: `README.md`, `docs/07_ui_ia.md`, `.scratch/alignment-skripsi-v2/report.md` lock versions. |
| 4.1.2 Studi kasus D2-LR | 4 | Walk the design through the app: Model (Gb 4.1), Check M1 + M2 feasible, 16 pass, 3 not evaluated (Gb 4.2), Studies M4a + M3b (Gb 4.3), cable and breaker (Gb 4.4), battery SoC (Gb 4.5), report (Gb 4.6); key values in Tabel 4.2. Source: `docs/UAT_SCRIPT.md` dry-run column, `docs/figures/app/README.md`. |
| **4.2 Verifikasi aplikasi (T1)** | 4 | |
| 4.2.1 Pengujian otomatis | 1 | Suites and counts (Tabel 4.3) and the coverage matrix 145 / 140 / 5 (Tabel 4.4). Source: `docs/regression/2026-12-09/`, `docs/regression/coverage_matrix.md`. |
| 4.2.2 Injeksi kesalahan I1–I8 | 1.5 | Case → expected → result (Tabel 4.5); what the user sees: invalid input I1 (Gb 4.7), violated line limit I7 (Gb 4.8), stale result blocks M2 after an edit, I8 (Gb 4.9). Source: injection catalogue, D-145. |
| 4.2.3 Reproduksibilitas | 0.5 | 935 archived and 563 cited records REPRODUCED; guided run matches the evidence hashes (Tabel 4.6). Source: `docs/regression/2026-12-07/replay_evidence_563.json`, D-160 K524, D-162 K530. |
| 4.2.4 Uji penerimaan pengguna (UAT) | 1 | 17 cases, verdicts and tester remarks (Tabel 4.7). **Pending:** the session. Source: `docs/UAT_SCRIPT.md` sign-off. |
| **4.3 Verifikasi M1 dan M2** | 2.5 | M1: Level 1 hand checks with the worked D2 hand calculation (49.87736 Hz, 15.4113 kW, 9.6321 kW) and sanity tests (Tabel 4.8); Level 2 literature cases (Tabel 4.9). M2: constraint check, λ_c/λ_s and sizing on D2-LR and D2H (Tabel 4.9a), D2H limiting constraints named. Source: `validation/REPORT.md` §1–§2, D-130, D-64, `docs/UAT_SCRIPT.md` UAT-04/07. |
| **4.4 Validasi PSIM lapis 1** | 3 | Case × design matrix (Tabel 4.10); F1 the engine predicts the instability that stops PSIM (Gb 4.10); F2/F4 the PSIM one-step delay, errors halve with the step (Gb 4.11); F3 initial state at the trip. Source: `RESULTS_LAYER1.md`, REPORT §3, §7. |
| **4.5 Validasi PSIM lapis 2** | 3 | Tier table (Tabel 4.11); $L_c$ halves the growth rate of D2-AB, verdict unchanged (Gb 4.12); PWM ripple on V in DR-01 (Gb 4.13); TS-01 passes (Gb 4.14). Source: `RESULTS_LAYER2.md`, REPORT §4. |
| **4.6 Uji batas kestabilan** | 3 | Predicted before every run, held out from calibration; σ against k_X per k_m (Gb 4.15); critical k_X against k_m, shift grows with k_m (Gb 4.16); layer 2 with and without $L_c$: $L_c$ stabilises by about 8 s⁻¹, the rest destabilises by about 4 s⁻¹ (Gb 4.17); verdicts (Tabel 4.12); cause A1, both verdicts on attribution reported. Source: `RESULTS_BOUNDARY.md`, REPORT §5, D-163. |
| **4.7 Kalibrasi indikator validitas** | 1.5 | Six cases (Tabel 4.13); \|Δσ\| against r_τ and κ, no separating threshold (Gb 4.18); CAL_tau0p02 gap unexplained, time step ruled out; r_in at one value. Source: `RESULTS_CALIBRATION.md`, REPORT §6, D-161. |
| **4.8 Studi parametrik** | 2.5 | λ × k_m: no small-signal boundary, FEASIBLE λ range shrinks with k_m (Gb 4.19); seven 1D sweeps, variable → limiting constraint → ζ_min range (Tabel 4.14); k_X × k_m engine curve (refer to Gb 4.16); 4.8.x Pemilihan rancangan terbaik: R1 screen, ranking top five and screened-out points (Tabel 4.15), with its limits (one variable at a time, engine only, no PSIM run of the selected design); why R1 over R2 and R3 (R3 needs a rating sweep, and k_S changed nothing, D-141 K463). Read with 4.6: the engine is optimistic near the boundary. Source: `validation/parametric/{km_lambda,oned,km_kx,r1}.json`, D-136, D-137, D-141 K463, D-168. |
| **4.9 Pembahasan** | 3 | |
| 4.9.1 Jawaban tujuan penelitian | 1.5 | One row per T1–T6: what was asked, the answer, the evidence section (Tabel 4.16). |
| 4.9.2 Perubahan terhadap rancangan | 0.5 | Catalogue designs, tolerance policies v2/v3, tiered layer 2, comparison start, numerical aids, boundary test (Tabel 4.17). Source: REPORT §8. |
| 4.9.3 Keterbatasan | 1 | One sentence each: V1–V9 and the app limits that matter to a reader (A1, A2, A7, A8, A10, A11). Source: `docs/LIMITATIONS.md`. |

About 30 pages for Bab 4; adjust to the faculty template.

## Bab 5 structure

| Section | Pages | Plan |
|---|---|---|
| 5.1 Kesimpulan | 1.5 | One numbered conclusion per objective T1–T6, each a measured result from H1–H8, no new numbers. |
| 5.2 Saran | 1 | (1) More calibration cases to give r_τ and κ a threshold (V3). (2) A network-dynamics model beside the reduced-order model for designs near the stability limit, as a separate study, because A1–A6 stay fixed in this work (V2). (3) Boundary test on more designs and on layer 2 at k_m 2 and 4 (V6). (4) Cross-machine replay (V8). (5) Cable sizing on PUIL 2020 (A7). (6) Hardware or HIL test beyond PSIM (V1). (7) A PSIM run of the R1-selected design (D-168 K552). Then one sentence pointing to the out-of-scope list of 1.5. |

## Figure list (Bab 4)

All files exist. App screenshots: D2-LR, REAL engine, English UI.

| No. | Content | File | Section |
|---|---|---|---|
| Gb 4.1 | Workspace with INV1 in the inspector | `docs/figures/app/4b_workspace_inv1_inspector.png` | 4.1.2 |
| Gb 4.2 | Check area: results on the diagram, margins drawer | `docs/figures/app/4c_check_diagram.png` | 4.1.2 |
| Gb 4.3 | (a) small-signal result, (b) 1D sweep | `docs/figures/app/4d_small_signal.png`, `4d_sweep.png` | 4.1.2 |
| Gb 4.4 | Cable and breaker sizing | `docs/figures/app/4g_cable_sizing.png` | 4.1.2 |
| Gb 4.5 | Battery state of charge over the day | `docs/figures/app/4h_battery.png` | 4.1.2 |
| Gb 4.6 | Report after "Run the whole example" | `docs/figures/app/4i_report.png` | 4.1.2 |
| Gb 4.7 | I1 invalid input: (a) field error, (b) M1 refused | `4f_invalid_input_inspector.png`, `4f_invalid_input_run.png` | 4.2.2 |
| Gb 4.8 | I7 line limit violated, "Not feasible" | `4c_check_infeasible_I7.png` | 4.2.2 |
| Gb 4.9 | I8 edit after M1: (a) M1 stale, (b) M2 blocked | `4e_stale_model.png`, `4e_stale_check.png` | 4.2.2 |
| Gb 4.10 | Unstable growth, PSIM layer 1 against engine | `validation/figures/growth-layer1.emf` | 4.4 |
| Gb 4.11 | F2: steady error against PSIM time step | `validation/figures/delay-offset.emf` | 4.4 |
| Gb 4.12 | Unstable growth, layer 2 with and without $L_c$ | `validation/figures/growth-layer2.emf` | 4.5 |
| Gb 4.13 | DR-01 waveforms: engine, layer 1, layer 2 | `validation/figures/dr01-waveforms.emf` | 4.5 |
| Gb 4.14 | TS-01 layer 2, raw and one-cycle mean | `validation/figures/ts01-layer2.emf` | 4.5 |
| Gb 4.15 | σ against k_X per k_m: engine, A1A4, PSIM | `validation/figures/bt-sigma-kx.emf` | 4.6 |
| Gb 4.16 | Critical k_X against k_m, engine and PSIM | `validation/figures/bt-critical-km.emf` | 4.6, 4.8 |
| Gb 4.17 | Layer-2 boundary with and without $L_c$ | `validation/figures/bt-layer2.emf` | 4.6 |
| Gb 4.18 | \|Δσ\| against r_τ and κ, PASS/FAIL marked | `validation/figures/wp1-indicators.emf` | 4.7 |
| Gb 4.19 | ζ_min against λ per k_m | `validation/figures/km-lambda.emf` | 4.8 |

Left for the appendix (`figures-app.md` L.1–L.7): every screen, dark theme, run history with "Reproduced", restore offer, sequence diagram, repository tree. `4c_constraint_check*.png` and `4e_stale_studies.png` are spares.

## Table list (Bab 4)

| No. | Content | Source |
|---|---|---|
| Tabel 4.1 | Features and analysis types built, with their priority | Doc 2, `docs/07_ui_ia.md` |
| Tabel 4.2 | D2-LR key values in the app | `docs/UAT_SCRIPT.md` dry run |
| Tabel 4.3 | Test suites and counts, 2026-12-09 | `docs/regression/2026-12-09/` |
| Tabel 4.4 | Requirement coverage 145 / 140 / 5 | `docs/regression/coverage_matrix.md` |
| Tabel 4.5 | Injections I1–I8 | injection catalogue, D-145 |
| Tabel 4.6 | Reproducibility counts | D-160 K524, D-162 K530 |
| Tabel 4.7 | UAT results | sign-off sheet (pending) |
| Tabel 4.8 | Level 1 hand checks | REPORT §1 |
| Tabel 4.9 | Level 2 literature cases | REPORT §2 |
| Tabel 4.9a | M2 on D2-LR and D2H: verdict, limiting constraints, λ_c, λ_s | UAT dry run; evidence records |
| Tabel 4.10 | Layer-1 case × design matrix | REPORT §3 |
| Tabel 4.11 | Layer-2 tiers | REPORT §4 |
| Tabel 4.12 | Boundary-test verdicts | REPORT §5 |
| Tabel 4.13 | Calibration cases | REPORT §6 |
| Tabel 4.14 | 1D sweeps: variable, limiting constraint, ζ_min range | `validation/parametric/oned.json` |
| Tabel 4.15 | R1 selection: screen, top five, screened out | `validation/parametric/r1.json` |
| Tabel 4.16 | Objectives T1–T6 against answers and sections | this outline H1–H8 |
| Tabel 4.17 | Changes against the manuscript | REPORT §8 |

## Claim → evidence check

| Finding | Tables | Figures | Status |
|---|---|---|---|
| H1 | 4.1, 4.2 | 4.1–4.6 | have |
| H2 | 4.3–4.7 | 4.7–4.9 | have, UAT pending |
| H3 | 4.8, 4.9 | — | have |
| H4 | 4.10, 4.11 | 4.10–4.14 | have |
| H5 | 4.12 | 4.15–4.17 | have |
| H6 | 4.13 | 4.18 | have |
| H7 | 4.14 | 4.16, 4.19 | have |
| H8 | 4.15 | — | have; no PSIM run of the selected design (gap 1) |

No orphan figure: every figure supports one finding.

## Gaps for the author

1. **R1 applied (D-168).** Open: draft v2 step L9 plans a PSIM run of the selected design; none exists for k_m 0.25. Run SS + SM on it, or state it as a limit in 4.9.3.
2. **UAT** (Tabel 4.7) waits on the session.
3. **Objective numbering.** `docs/11_traceability.md` names T1–T6; D-141 K461 calls the parametric study "RM5". Take the numbering from draft v3 and map H1–H7 to it.
4. **Recount at the evidence tag** (coverage, test counts, record counts), as `structure.md` D.4.
5. Bab 3 edits of `structure.md` A still stand; not repeated here.
