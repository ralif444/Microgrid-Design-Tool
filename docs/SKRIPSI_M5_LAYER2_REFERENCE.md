# Writing reference: M5 validation, PSIM layer 2

Source map for writing the switching-model part of the PSIM validation (manuscript 3.8, level 4 of Tabel 3.4, and 4.5.3). Sibling of `SKRIPSI_M5_LAYER1_REFERENCE.md`. It holds no new results: every number is copied from `validation/RESULTS_LAYER2.md`, which wins on any difference. Written 2026-12-06 (D-134).

## 1. Where it sits in the manuscript

| Manuscript (`docs/ref/Seminar.pdf`) | Content | What the skripsi now reports |
|---|---|---|
| 3.8, Tabel 3.4 | Level 4: PSIM layer 2, the switching model, tests assumption A2 (ideal inverter) | Tiers A–C of the layer-2 subset run (§3) |
| 4.5.3 | Every case on both PSIM layers | Layer 2 runs a tiered subset only (D-128) |
| Eq. 4.24, 4.25 | Steady pass rule, NRMSE | Doc 13 Eq. 13.5, 13.6; layer 2 under policy v3, which adds an NRMSE resolution floor (D-133, Doc 14 D23) |
| Tabel 4.14 | Tolerance policy v1 | Layer-2 column of policy v3 = 3 × layer 1 |

## 2. Changes against the manuscript to state in the text

| Manuscript says | Done instead | Why | Record |
|---|---|---|---|
| Every case on both layers | Tiers: A SS-02 D2-LR, SM-01 D2-AB; B DR-01 D2-LR; C SM-01 D2-LR, SM-01-NLC D2-AB | Layer-2 run cost (about 29 min per simulated second) | D-128 |
| (not in manuscript) | Switching model starts from zero states with three declared start-up aids: load gated in at 0.1 s with a +1 guard in the load denominator, droop filters frozen until 0.3 s, disturbance at 1 s; B2 capacitor 50 µF + 1 Ω with its current cancelled | A switching model cannot start at the M1 point; without the aids the start-up diverged or excited the inter-inverter mode | Doc 13 §10 |
| Comparison from the first sample | Layer-2 time series compared from 0.55 s | The aids must be inactive in the compared window | D-134 K437 |
| NRMSE = RMSE / excursion | Layer 2: RMSE / max(excursion, steady tolerance) | Small excursions near the resolution of the model | D-133, Doc 14 D23 |
| (not in manuscript) | Diagnostic case SM-01-NLC: D2-AB with the coupling inductor $L_c$ removed | Measures the attribution of the SM-01 D2-AB difference | Doc 13 §5, D-134 K436 |

## 3. Results to report

PSIM 9.1.4.400, time step 1.25 µs, print step 0.5 ms, runs in parallel PSIM instances (D-134 K433).

| Tier | Case | Outcome |
|---|---|---|
| A | SS-02 D2-LR | PASS, 27 rows, 5 angles reported. PSIM − engine: f +0.00002 Hz, P +15.0/+10.7 W, Q +23.5/−2.0 VAR, V B1–B3 −0.50 V, share 60.00/40.00 % |
| A | SM-01 D2-AB | FAIL, cause (4). Still unstable, slower: σ +13.54 s⁻¹, 9.54 Hz, ζ −0.220 against M4a +25.31 s⁻¹, 11.30 Hz, −0.336 |
| C | SM-01-NLC D2-AB | Diagnostic. Without $L_c$: σ +30.88 s⁻¹, 9.82 Hz, ζ −0.447; σ back inside the M4a band |
| B | DR-01 D2-LR | f rows PASS (floored NRMSE ≤ 0.0021, nadir 49.8799 Hz in both); P, Q, I PASS (0.074–0.143, limit 0.15); V NRMSE 0.24–0.28 and V nadir/peak FAIL, cause (3); settling PASS |
| C | SM-01 D2-LR | `mode` FAIL, cause (3): the fit takes a ripple term |
| D | TS-01 D2-LR | PASS: class CRITERIA_VIOLATED in both; every series NRMSE passes; V nadir fails unfiltered (cause (3)), passes with the one-cycle mean; final V about −2.3 V from the engine |
| — | One-cycle mean diagnostic (DR-01, SM-01 D2-LR) | 20 ms mean on both tools: D2-LR `mode` PASS on both (DR-01 σ −7.20 vs −7.88 s⁻¹, 5.81 vs 6.14 Hz), f, P, Q, I, V_INV1T/2T pass; V_B1–B3 fail on the steady offset; diagnostic, verdicts stand (D-135 K441) |

Limiter: never engaged on D2-LR, as predicted; on D2-AB only through the growing oscillation (first at 0.8545 s, 0.534 s without $L_c$).

## 4. Findings (manuscript 3.8 causes)

- **$L_c$ damps the D2-AB instability (cause (4), A2).** The coupling inductor adds impedance between the inverter and its bus; with it the growth rate halves, without it the engine's value returns. The engine is conservative here: it predicts faster growth than the switching model, and the design verdict (D2-AB unstable, line reactors needed) does not change. The frequency gap (9.5–9.8 against 11.3 Hz) is not explained by $L_c$.
- **PWM ripple limits the layer-2 dynamic comparison (cause (3), measurement chain).** The compared PSIM V is an instantaneous RMS with switching harmonics (std 0.7 V); DR-01 moves V by only 0.54 V, and the D2-LR ring-down sinks into the frequency ripple by about 1.3 s. Harmonics are out of scope; the fundamental agrees where it can be resolved.

## 5. Figures and tables worth making

- TS-01 D2-LR: f_sys and V_B2 engine vs PSIM (raw and one-cycle mean), limits 49.75 Hz and 418 V marked.
- SM-01 D2-AB growth: f_INV1 with $L_c$ and without, against the M4a envelope, fit windows marked.
- DR-01 D2-LR: f_INV1 engine vs PSIM after the step (tracks within 0.03 mHz), and V_B1 showing the ripple against the engine move.
- Table: SS-02 D2-LR steady rows, layer 1 vs layer 2 against the engine.

## 6. Limitations to state

- Layer 2 is a subset (D-128), run in full (tiers A–D).
- The D2-LR ring-down mode passes at layer 2 only with the declared one-cycle mean (diagnostic, decided after the raw result was seen); the raw verdicts stay FAIL, cause (3).
- The steady A2 offset on the bus voltages grows with load (−0.5 V at M1, about −2.3 V at the TS-01 post-step point), inside the steady band.
- The direction of the engine error depends on the region. Deep in the unstable region (D2-AB) the engine is conservative (faster growth than PSIM). Near the stability boundary (D2-LR, small reactors; boundary test, `docs/SKRIPSI_M5_BOUNDARY_REFERENCE.md`) it is optimistic in both layers: layer-2 critical k_X 0.3012 against the engine-with-$L_c$ 0.1275. State both; do not write "conservative" without the region.
- Parallel runs accepted without the solo byte-identity check.
- The 0.55 s series start was decided after the first DR-01 result was seen (D-134 K437).

## 7. Where everything is

| What | Where |
|---|---|
| Predictions (written before runs), verdicts, attribution | `validation/RESULTS_LAYER2.md` |
| Exports, sidecars, run log | `validation/out/results_layer2/` (gitignored) |
| Case folders and schematics | `validation/out/layer2/` (gitignored; NLC subcircuits in `d1_M1`) |
| Decisions | `docs/09_register.md` D-128, D-133, D-134 |
| Rules | `docs/13_psim_modeling.md` §5, §6, §9, §10 |

## 8. Open before the chapter is final

- Back up `validation/out/results_layer2/` and `validation/out/layer2/` by hand (gitignored).
- Policy v3 accepted by the supervisor (D-135 K443). The 0.55 s series start (D-134 K437) is disclosed as decided after the first DR-01 result.
