# Writing reference: boundary test, A1 diagnostic and WP-1 calibration

Source map for the post-council validation (manuscript 3.10.3, 3.10.4, Bab 4). Sibling of `SKRIPSI_M5_LAYER1_REFERENCE.md` and `SKRIPSI_M5_LAYER2_REFERENCE.md`. No new results: every number is copied from `validation/RESULTS_BOUNDARY.md` and `validation/RESULTS_CALIBRATION.md`, which win on any difference. Written 2026-12-08.

## 1. Where it sits in the manuscript

| Manuscript | Content | What the skripsi now reports |
|---|---|---|
| 3.10.3, Tabel 3.12 | Boundary test, prediction first | Reactor k_X × k_m on D2-LR, λ = 1 (D-137); the λ × k_m axis has no boundary on D2-LR (D-136) |
| 3.10.4 | Indicator calibration (WP-1), held-out boundary | Six layer-1 cases; boundary points never used for calibration (`validation/tests/test_boundary_holdout.py`) |
| 4.2.7, Eq. 4.23 | Indicators r_τ, κ, r_in, ε_X | No r_τ / κ threshold follows from WP-1 (D-159); r_in at one value |
| 4.7 (limitations) | — | A1 near the stability boundary (§5) |

## 2. Method to state in the text

- Frozen prediction before any run: `validation/predictions/boundary_v1.json` (D-138). Per point: sign of the fitted σ on f_INV1, deadband 0.1 s⁻¹, trust R² ≥ 0.99 and SNR ≥ 10, STABLE also needs LIM = 0. Pass if the PSIM critical k_X lies within the §6 decay-rate tolerance mapped through the engine's dσ/dk_X.
- Bisection from 0.8 / 1.2 × the predicted critical value, widening × 1.5 up to the cap k_X 0.9, to 5 % (layer 1) or 10 % (layer 2). Layer 1 at 2.5 µs, final bracket ends rerun at 1.25 µs; layer 2 at 1.25 µs.
- Layer-2 prediction: the engine with $L_c$ added to the reactors, as a test-only snapshot change (engine unchanged).
- The A1 diagnostic (`tools/a1_network_dynamics.py`, D-146) is a test-only offline model. It adds RL line currents as dq states (Pogaku [26]) and does not change the engine. Its rule was frozen before the run (`predictions/a1_diagnostic_v1.json`).

## 3. Results to report

| Layer | k_m | Engine critical k_X | PSIM critical k_X | Shift | Pass width | Verdict |
|---|---|---|---|---|---|---|
| 1 | 1 | 0.3205 | 0.4026 [0.39663, 0.40865] | +25.6 % | ±4.0 % | FAIL |
| 1 | 2 | 0.4285 | 0.6026 [0.594544, 0.610613] | +40.6 % | ±3.4 % | FAIL |
| 1 | 4 | 0.5295 | 0.9, MARGINAL at the cap | ≥ +70 % | ±2.9 % | FAIL |
| 2 | 1 | 0.1275 (with $L_c$) | 0.3012 [0.286875, 0.315563] | +136 % | ±34 % | FAIL |

- **Direction:** the engine is optimistic in every case. It calls points STABLE that PSIM shows UNSTABLE.
- **Time step:** every layer-1 bracket end moves σ by at most 0.0003 s⁻¹ at 1.25 µs.
- **Cause (layer 1), A1.** The in-sample rule gave NOT ATTRIBUTED: the nominal point misses by 0.55 s⁻¹ against a 0.5 band. A fit bias was found after the run and is disclosed as post-hoc. The pre-registered out-of-sample check is BT-6/BT-7: A1A4 matches PSIM within |Δσ| 0.002 s⁻¹ and |Δf| 0.003 Hz, so the check is met (D-149) and the shift is attributed to A1. A1A4 then matched every k_m 2 and k_m 4 bracket point within 0.07 s⁻¹ (0.185 at the unneeded spare k_m 2, k_X 0.9), all predicted before the runs. A4 adds ≤ 0.03 s⁻¹.
- **Layer 2:** the boundary lies below the layer-1 one (0.301 against 0.403), the direction $L_c$ predicts. But $L_c$ moves it by about half of what the engine predicts (−0.10 against −0.19 in k_X).
- **Layer 2 without $L_c$ (BTL2NLC, D-163):** at k_X 0.3156 PSIM layer 2 without $L_c$ grows at σ +7.62 (9.57 Hz) against layer 1 / A1A4 +3.29 and layer 2 with $L_c$ −0.52. $L_c$ stabilizes by about 8.1 s⁻¹; the rest of layer 2 (inner loops, PWM delay, $C_f$) destabilizes by about 4.3 s⁻¹. The layer-2 boundary is the net of both; SM-01 D2-AB shows the same structure (+13.5 with, +30.9 without, engine +25.3).
- **WP-1 (six cases, D-159).**
  - Verdicts: 2 PASS (CAL_tau0p10, CAL_kR8) and 4 FAIL (CAL_tau0p01, CAL_tau0p02, CAL_kR2, CAL_km2).
  - Predictions: the original §1 and the A1A4 §1b each scored 4 of 6, on different cases.
  - A1A4 match: within 0.5 s⁻¹ at the slow-mode cases (CAL_tau0p10, CAL_kR8, CAL_km2; CAL_kR2 0.52), not at the τ cases. CAL_tau0p02 keeps a +2.8 s⁻¹ gap (the time step is ruled out by a 1.25 µs rerun, D-161; unexplained, cause (5), and of the same size as the spread between two fit orders); CAL_tau0p01 is fit-limited.
  - Threshold: neither r_τ nor κ alone separates PASS from FAIL (D2-LR κ 8.30 PASS, CAL_kR2 κ 7.45 FAIL), so **no validity threshold follows**. What decides is the size of the A1 error against the mode tolerance 0.5 + 0.1|σ|, which is tight on lightly damped slow modes.
- **r_in:** 0.00796, validated at this one value in layer 2. The rule (one-cycle mean) was fixed after the data were seen; disclose it.

## 4. Figures and tables worth making

- σ against k_X at k_m 1, three series: engine (M4a), A1A4, PSIM layer 1. Add the layer-2 points and the engine-with-$L_c$ line; mark the brackets and the predicted critical values.
- Table §3 above, and the per-point table of predicted against result (RESULTS_BOUNDARY §2), trimmed to the bracket points.
- Critical k_X against k_m: engine (`parametric/km_kx.json`) and PSIM, showing the shift growing with k_m.
- WP-1: model error |Δσ| against r_τ and κ, six cases plus D2-LR, PASS/FAIL marked, showing that no single threshold separates them.

## 5. Limitations to state

- **A1:** near weakly damped boundaries with small reactors the engine is optimistic by 1.5–13 s⁻¹ in σ, so a design close to its stability limit needs margin. Deep in the unstable region (D2-AB) the error has the other sign (`SKRIPSI_M5_LAYER2_REFERENCE.md` §4).
- **Scope:** one design (D2-LR), one axis family (reactor k_X × k_m); layer 2 at k_m 1 only.
- **k_m 4:** closed at the protocol cap as MARGINAL, so the shift is a lower bound.
- **Post-hoc readings,** each disclosed: the fit-bias note in the A1 diagnostic; the one-cycle mean for layer-2 `mode` and r_in.
- **Indicator thresholds:** six cases give no threshold on r_τ or κ, so the app keeps "validity not yet calibrated". A combined criterion (A1 error against the mode tolerance) is future work. The CAL_tau0p02 gap is unexplained (cause (5)).

## 6. Where everything is

| What | Where |
|---|---|
| Predictions, run log, verdicts, A1 diagnostic | `validation/RESULTS_BOUNDARY.md` (§0 summary) |
| WP-1 cases, predictions, verdicts, r_in | `validation/RESULTS_CALIBRATION.md` |
| Frozen predictions | `validation/predictions/` |
| Engine studies | `validation/parametric/km_kx.json`, `km_lambda.json`, `oned.json`, `a1_diagnostic.json` |
| Exports (gitignored) | `validation/out/results_boundary/`, `validation/out/results_calibration/` |
| Figure and table data (CSV) | `validation/figdata/` (made by `python tools/validation_figdata.py`, see its README) |
| Decisions | `docs/09_register.md` D-135–D-163 |
| Cited RunRecords | `validation/evidence/manifest.json` |

## 7. Open before the chapter is final

1. **Done (D-163):** BTL2NLC, the no-$L_c$ copy at k_X 0.3156: UNSTABLE, σ +7.62, 9.57 Hz, above the predicted band [+0.80, +5.78] around A1A4 +3.29.
2. **Done (D-161):** CAL_tau0p02 at 1.25 µs unchanged; the gap is reported as unexplained.
3. **Backup:** back up `validation/out/results_boundary/`, `results_calibration/`, `boundary/` and `calibration/` by hand (gitignored).
