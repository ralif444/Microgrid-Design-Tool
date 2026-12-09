# Outline: Bab 4 (Hasil dan Pembahasan) and Bab 5 (Kesimpulan dan Saran)

Status: needs-info (author decides the four open points at the end before drafting)

Re-based 2026-12-09 on the author's draft v3 (`Skripsi/naskah/01_draf_v3/`, 05–06-12-2026), which wins over draft v2 and over the earlier version of this file. Section numbers, research questions and terms follow v3:
- Bab 1 1.2–1.3 and 1.7;
- Catatan Draf C;
- `OUTLINE_skripsi_v1.md` §3–§4;
- `KAIDAH_penulisan.md`.

Every number comes from the file named; no new results. The draft text is written in Indonesian following KAIDAH, and the locked terms apply: "validasi antarmodel", "rentang keberlakuan", "saran kapasitas awal" (PS) as distinct from "penentuan kapasitas awal" (M2).

## Research questions (v3 1.2) and where Bab 4 answers them

| RM | Question, short | Bab 3 | Bab 4 | Bab 5 |
|---|---|---|---|---|
| 1 | Requirements and workflow with acceptance criteria, traced to tests | 3.5, 3.10.1 | 4.2 | K1 |
| 2 | Model and algorithms of the engine, with validity indicators | 3.6 | 4.1 | K2 |
| 3 | App with a pluggable engine; every result diagnostic and traceable | 3.4, 3.7, 3.8, 3.10.1 | 4.1, 4.2 | K3 |
| 4 | Agreement of the engine with analytic solutions, literature cases and PSIM | 3.9, 3.10.2–3.10.4 | 4.3, 4.4 | K4 |
| 5 | Effect of design parameters on feasibility and stability of the reference design | 3.11 | 4.5 | K5 |
| Main | — | 3.1–3.2 | 4.6 | K main |

The supporting checks (battery, cable and breaker, reactor) are outside the RM chain; their verification goes in 4.2 (v3 outline §4 note).

## Findings to state

- **H1 (RM2, RM3).** The engine and app as built: the analysis types, the Engine Port with Fake and REAL engines, RunRecords and diagnostic statuses. The guided D2-LR run carries the same snapshot and result hashes as the cited validation records (D-162 K530).
- **H2 (RM1, RM3).** Requirements and testing:
  - 140 of 145 requirements have a test and 5 have a recorded exception;
  - the regression of 2026-12-09 passes;
  - 7 of 8 injected faults are refused through the app, and I3 at engine level (D-145 K476–K477);
  - 935 archived and 563 cited records are REPRODUCED on replay;
  - cross-machine replay has not been run (D-145 K481).
- **H3 (RM4).** Calculation verification passes:
  - level-1 hand checks and sanity tests pass (D-129);
  - level 2 passes 3 of 3 literature cases ([20] Abdelaziz 2013, [45] Bayat, [22] Hameed), with a largest voltage error of 0.00008 p.u. (D-130).
  - **Disclosure required by the handoff:** the pass rule was set after the first [45] result (K413), the [22] reading was inferred (K414), and n_q on [20] needed interpretation (K411).
- **H4 (RM4).** Validation between models (*validasi antarmodel*):
  - PSIM layer 1: 17 PASS, 1 reported only, and 2 FAIL (F1, F3), each with its cause; F2/F4 are the PSIM step delay (D-131, D-132).
  - PSIM layer 2, tiers A–C: SS-02 and TS-01 PASS; the rest FAIL with causes (3) ripple and (4) $L_c$ (D-134).
  - The NRMSE floor of tolerance policy v3 conflicts with manuscript Eq. 4.25 (D-133). This is a KONFLIK to be named in the text.
- **H5 (RM4).** The boundary test is held out from calibration, with the prediction frozen before any run (D-138, D-161). All 4 verdicts FAIL: the engine is optimistic about the critical k_X (by +25.6 %, +40.6 %, ≥ +70 % and +136 %), and the cause is assumption A1 (D-146).
- **H6 (RM2, RM4).** Calibration of the indicators: of the six cases, 2 PASS and 4 FAIL, and no range of r_τ or κ separates them (D-159, D-161). The validity range (*rentang keberlakuan*) therefore stays uncalibrated, and the app keeps the label "keabsahan belum dikalibrasi". The ⟦HASIL⟧ sentences in 1.4 and 3.6.8 need changing to match.
- **H7 (RM5).** Parametric study on D2-LR over 861 points (132 one-dimensional + 729 λ × k_m; D-136, D-141 K463):
  - there is no small-signal boundary on the λ × k_m grid;
  - ζ_min > 0 at every 1D point (0.093–0.66);
  - FREQUENCY_MIN limits most points, and BUS_VOLTAGE_MIN or MAX the rest;
  - k_S changes nothing;
  - from the boundary-test axis, the engine's critical k_X is 0.13–0.53 over k_m 0.25–4.

## Bab 4 structure (v3: 4.1–4.7)

| Section | Pages | Paragraph plan (point + evidence) |
|---|---|---|
| **4.1 Hasil Implementasi** | 3 | Architecture as built; the four workspace areas; the analysis types; the Engine Port with the Fake and REAL engines; RunRecord fields; engine modules and numerical settings; measured execution limits. Fills the [PERBARUI] values of 3.4–3.7 from the code. Tabel 4.1 features built; Gb 4.1 workspace. Source: `README.md`, `docs/07_ui_ia.md`, lock files. |
| **4.2 Hasil Verifikasi Aplikasi dan Sifat Artefak** | 4 | |
| 4.2.1 Pengujian otomatis dan uji penerimaan | 1 | Suites and counts (Tabel 4.2); coverage matrix 145 / 140 / 5 (Tabel 4.3). Source: `docs/regression/2026-12-09/`, `docs/regression/coverage_matrix.md`. |
| 4.2.2 Daya beda diagnostik: katalog injeksi | 1 | I1–I8: case → expected status → result (Tabel 4.4); Gb 4.2 shows (a) I7, a violated line limit, and (b) I8, a stale M1 blocking M2. Source: `tests/fixtures/injection/catalogue.json`, D-145. |
| 4.2.3 Ketertelusuran dan *replay* | 0.5 | Provenance; stale-result block; replay after a version change, with 935 and 563 REPRODUCED (Tabel 4.5); cross-machine replay not run, reported as a limitation (D-145 K481). |
| 4.2.4 Waktu putaran desain | 0.5 | Engine on D2-LR: PS 0.009–0.013 s, M1 0.012–0.015 s, M2 0.22–0.28 s, M4a 0.016–0.022 s per request (10 repeats); 1D study 132 points 29.1 s, λ × k_m 729 points 3.4 s (Tabel 4.5a). Source: `docs/regression/2026-12-09/timing.json` (REAL 0.5.0). **[PERLU DATA]** PSIM layer-1 run time of D2-LR M1 and SM-01 for the order-of-magnitude comparison (PSIM not on this laptop). |
| 4.2.5 Verifikasi pemeriksaan pendukung | 1 | Battery V1–V6 pass on the D2 catalogue design (D-111, `tests/api/test_battery_cases.py`). Cable H1–H6 pass at first run against hand values committed before the run (f61d34f): sizes 6, 16, 16, 25 mm², MCCB 100 A in H4, TABLE_GAP in H5, LINE_R_MISMATCH δ_R 0.1397 in H6 (`tests/fixtures/cable_hand_cases.json`, `tests/project_file/test_cable_hand_cases.py`, user's PUIL 2011 tables). Reactor advice: no hand case (v3 F.6). |
| **4.3 Hasil Verifikasi Perhitungan** | 2 | Level 1: hand calculation of D2 (49.87736 Hz, 15.4113 kW, 9.6321 kW) and the sanity tests (Tabel 4.6). Level 2: three literature cases with the three disclosures of H3 (Tabel 4.7). Source: `validation/REPORT.md` §1–§2, D-129, D-130. |
| **4.4 Hasil Validasi Antarmodel terhadap PSIM** | 8 | |
| 4.4.1 Lapis 1 (model rata-rata) | 2.5 | Case × design matrix (Tabel 4.8). Gb 4.3: F1, where the engine predicts the instability that stops PSIM. Gb 4.4: F2/F4 step delay, errors halving with the step. F3: initial state at the trip. Source: `RESULTS_LAYER1.md`, REPORT §3. |
| 4.4.2 Lapis 2 (model pensakelaran, subset bertingkat) | 2 | Tier table (Tabel 4.9). Gb 4.5: $L_c$ halves the D2-AB growth rate. Gb 4.6: DR-01 ripple. Gb 4.7: TS-01 passes. Policy v3 floor as a KONFLIK with Eq. 4.25. One sentence that layer 2 runs on a tiered subset (handoff §7.5). Source: `RESULTS_LAYER2.md`, REPORT §4. |
| 4.4.3 Uji batas kestabilan | 2.5 | Prediction frozen and held out from calibration. Gb 4.8: σ against k_X per k_m. Gb 4.9: critical k_X against k_m. Gb 4.10: layer 2 with and without $L_c$ (D-163). Verdicts (Tabel 4.10), with cause A1 (D-146). Source: `RESULTS_BOUNDARY.md`, REPORT §5. |
| 4.4.4 Kalibrasi rentang keberlakuan indikator | 1 | The six cases (Tabel 4.11). Gb 4.11: \|Δσ\| against r_τ and κ, with no separating range. CAL_tau0p02 gap with the time step ruled out (D-161). r_in at one value. Source: `RESULTS_CALIBRATION.md`, REPORT §6. |
| **4.5 Demonstrasi Alur dan Studi Parametrik** | 5 | |
| 4.5.1 Demonstrasi alur pada D2-LR | 2 | Rating → M1 → M2 → M4 → report → replay in the app. Gb 4.12: Check results on the diagram. Gb 4.13: small-signal result. M2 on D2-LR (λ_c 2.275, λ_s 14.244) and D2H (four violated constraints, each with its limiting element) in Tabel 4.12. Source: D2-LR and D2H RunRecords (evidence manifest), `docs/figures/app/`. |
| 4.5.2 Sapuan λ × k_m | 1 | No small-signal boundary; the FEASIBLE λ range shrinks as k_m grows (Gb 4.14). Source: `validation/parametric/km_lambda.json`, D-136. |
| 4.5.3 Sapuan satu dimensi | 1.5 | Seven sweeps: variable → limiting constraint → ζ_min range (Tabel 4.13). Gb 4.15 is one 1D sweep from the app. The engine curve of critical k_X against k_m points back to Gb 4.9. Source: `oned.json`, `km_kx.json`, D-141 K463. |
| 4.5.4 Kontingensi N−1 | 0.5 | Static N−1 on D2-LR, one M3c request (Tabel 4.13a): base FEASIBLE 49.891 Hz; without INV1 (75 kVA) INFEASIBLE, frequency 49.726 Hz below the 49.75 Hz limit, loading 0.595; without INV2 FEASIBLE 49.817 Hz, loading 0.395; FREQUENCY_MIN limits all three. Steady state only, no stability per scenario. Source: `validation/parametric/n_minus_1.json`, `tools/n_minus_1.py`. |
| **4.6 Pembahasan** | 3 | One answer per RM1–RM5 and the main question (Tabel 4.14). Position against the tools reviewed in 2.3.3. How the gates ran. Read 4.5 together with 4.4.3: near the stability boundary the engine is optimistic. |
| **4.7 Keterbatasan** | 1.5 | Limits of the app, the engine and the validation (shared errors between models); the test designs are not real sites; no user evaluation with participants; cross-machine replay not run; PUIL 2011 used instead of 2020 (K-08). Source: `docs/LIMITATIONS.md`. |

About 27 pages.

## Bab 5 structure (v3 outline §3)

| Section | Plan |
|---|---|
| 5.1 Kesimpulan | One numbered conclusion per RM1–RM5 plus the main question, each a measured result from H1–H7. No new numbers. |
| 5.2 Saran | v3 list: application at a real site (e.g. communal PLTS), user evaluation with the target users, SoC-based droop and a battery model, CSV import, short-circuit and protection coordination, network dynamics, frequency-dependent reactance, ZIP loads, a current limiter, multi-voltage networks with transformers, and a tolerant replay comparator if cross-machine replay DIFFERS. Added from the results: more calibration cases to give r_τ and κ a validity range (H6); the boundary test on more designs (H5). |

## Figure list (Bab 4)

App figures are screenshots of D2-LR on the REAL engine. Use the Indonesian UI if the faculty asks for it; the existing screenshots use the English UI.

| No. | Content | File | Section |
|---|---|---|---|
| Gb 4.1 | Workspace, Model area with INV1 in the inspector | `docs/figures/app/4b_workspace_inv1_inspector.png` | 4.1 |
| Gb 4.2 | (a) I7 line limit violated, (b) I8 stale M1 blocks M2 | `4c_check_infeasible_I7.png`, `4e_stale_check.png` | 4.2.2 |
| Gb 4.3 | Unstable growth, layer 1 against the engine | `validation/figures/growth-layer1.emf` | 4.4.1 |
| Gb 4.4 | F2: steady error against PSIM time step | `validation/figures/delay-offset.emf` | 4.4.1 |
| Gb 4.5 | Unstable growth, layer 2 with and without $L_c$ | `validation/figures/growth-layer2.emf` | 4.4.2 |
| Gb 4.6 | DR-01 waveforms: engine, layer 1, layer 2 | `validation/figures/dr01-waveforms.emf` | 4.4.2 |
| Gb 4.7 | TS-01 layer 2, raw and one-cycle mean | `validation/figures/ts01-layer2.emf` | 4.4.2 |
| Gb 4.8 | σ against k_X per k_m | `validation/figures/bt-sigma-kx.emf` | 4.4.3 |
| Gb 4.9 | Critical k_X against k_m, engine and PSIM | `validation/figures/bt-critical-km.emf` | 4.4.3, 4.5.3 |
| Gb 4.10 | Layer-2 boundary with and without $L_c$ | `validation/figures/bt-layer2.emf` | 4.4.3 |
| Gb 4.11 | \|Δσ\| against r_τ and κ | `validation/figures/wp1-indicators.emf` | 4.4.4 |
| Gb 4.12 | Check results on the diagram | `docs/figures/app/4c_check_diagram.png` | 4.5.1 |
| Gb 4.13 | Small-signal result | `docs/figures/app/4d_small_signal.png` | 4.5.1 |
| Gb 4.14 | ζ_min against λ per k_m | `validation/figures/km-lambda.emf` | 4.5.2 |
| Gb 4.15 | One 1D sweep in the app | `docs/figures/app/4d_sweep.png` | 4.5.3 |

Appendix, only the screens the text refers to: cable and breaker sizing (Lampiran F), report page, I1 invalid input, run history with "Reproduced", sequence diagram, repository tree. The battery state-of-charge screen goes in Lampiran F with the battery check, because the battery is outside the RM chain.

## Table list (Bab 4)

| No. | Content | Source |
|---|---|---|
| Tabel 4.1 | Features and analysis types built | Doc 2, `docs/07_ui_ia.md` |
| Tabel 4.2 | Test suites and counts | `docs/regression/2026-12-09/` |
| Tabel 4.3 | Requirement coverage | `docs/regression/coverage_matrix.md` |
| Tabel 4.4 | Injections I1–I8 | injection catalogue, D-145 |
| Tabel 4.5 | Reproducibility | D-145 K475, D-160 K524, D-162 K530 |
| Tabel 4.6 | Level 1 | REPORT §1, D-129 |
| Tabel 4.7 | Level 2 | REPORT §2, D-130 |
| Tabel 4.8 | Layer-1 matrix | REPORT §3 |
| Tabel 4.9 | Layer-2 tiers | REPORT §4 |
| Tabel 4.10 | Boundary-test verdicts | REPORT §5 |
| Tabel 4.11 | Calibration cases | REPORT §6 |
| Tabel 4.12 | M2 on D2-LR and D2H | RunRecords |
| Tabel 4.13 | 1D sweeps | `validation/parametric/oned.json` |
| Tabel 4.14 | RM1–RM5 against answers | H1–H7 |

## Decisions for the author before drafting

1. ~~R1 selection~~ decided 2026-12-09 (D-169): left out of Bab 4 and Bab 5; v3 removed R1.
2. ~~Gaps~~ run 2026-12-09: engine turnaround, cable H1–H6, N−1 (battery V1–V6 already existed, D-111). Only the PSIM run time is still missing (author, on the PSIM machine). Bab 3 text to match: `review_structure_v3.md` findings 1–6.
3. **Disclosures in 3.10.2** (handoff §5): v3 3.10.2 still says [22] is excluded and level 2 is not built. Rewrite it with three cases and the K411/K413/K414 disclosures before Bab 4 refers to it.
4. **⟦HASIL⟧ triggers that fired:**
   - indicator calibration gave no range (1.4, 3.6.8);
   - layer 2 stopped at tier C (1.1.5);
   - level 2 ran (3.10.2).
   - Update those sentences when Bab 1–3 are next revised.
