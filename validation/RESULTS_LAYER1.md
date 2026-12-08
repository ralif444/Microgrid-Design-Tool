# M5 layer-1 results (PSIM averaged model)

Basis: Doc 13 (cases §5, tolerance policy v2 §6, error causes §9, aids §10). Engine 0.5.0 records in `validation/records`, PSIM 9.1.4.400 exports in `validation/out/results` (not tracked; per-run log `runlog.txt` there). Comparisons by `python -m m5` at commit fa984ec or later; policy v2 sha256 `4455808075cf3857d8f0e7e0a68dbfbc742fad715fb303040d54a3d9d0d38764`. Runs of 2026-12-06, time step 10 µs, print step 0.5 ms; the SIMVIEW text export has no t = 0 row, so every comparison starts at 0.5 ms (fa984ec).

## 1. Verdicts

| Case | Design | Run | Verdict | Note |
|---|---|---|---|---|
| SS-01 | D1 | `d1_M1` | PASS | all rows; Q_INV1 +62.6 VAR |
| SS-02 | D2-LR | `d2-lr_M1` | PASS | Q_INV1 +50.4, Q_INV2 +33.9 VAR |
| SS-02 | D2-AB | `d2_M1` | reported only (D-123) | equilibrium not held: first 10 % exit 0.336 s (V_B3); growth fit 0.05–0.3 s σ +26.2 s⁻¹, 11.23 Hz vs M4a +25.3 s⁻¹, 11.30 Hz |
| SS-02 | D2-LF | `d2-lf_M1` | FAIL, §9 finding F1 | growth of the predicted mode; eig PASS (σ +1.098 vs +1.030 s⁻¹, 3.755 vs 3.762 Hz) |
| SS-03 | D2S | `d2s_M1` | PASS | aid 200 µF + 1 Ω (50 µF unstable); Q_INV1 +115 VAR |
| SS-04 | D2H | `d2h_M1` | PASS | aid 200 µF + 1 Ω; Q_INV1 +176 VAR |
| SM-01 | D2-LR | `d2-lr_SM-01` | PASS | mode on f_INV1: σ −8.51 vs −9.18 s⁻¹, 6.29 vs 6.15 Hz, ζ 0.211 vs 0.231 |
| SM-01 | D2-AB | `d2_SM-01` | PASS | eig on the growth window (D-123), as SS-02 D2-AB |
| SM-02 | D2-LR | `d2-lr_SM-02` | PASS | f_INV1 and P_INV1: σ −7.98 vs −8.64 s⁻¹, 6.30 vs 6.15 Hz |
| SM-02 | D2-AB | `d2_SM-02` | PASS | same fit window and data as SM-01 D2-AB, not an independent check of the step |
| DR-01 | D2-LR | `d2-lr_DR-01`, retest `d2-lr_DR-01_dt2p5us` | PASS after the F2 retest (manuscript 3.8) | 10 µs: NRMSE FAIL Q_INV1 0.086, Q_INV2 0.063, V_INV1T 0.080, V_INV2T 0.075 (F2, cause (6)); 2.5 µs: every NRMSE ≤ 0.038, class and mode PASS |
| DR-01 | D2-AB | `d2_DR-01` | PASS | class UNSTABLE = UNSTABLE |
| DR-02 | D2-LR | `d2-lr_DR-02`, retests `d2-lr_DR-02_dt2p5us`, `d2-lr_DR-02_dt1p25us` | PASS after the F4 check (manuscript 3.8) | 10 µs: NRMSE FAIL Q_INV1 0.127, Q_INV2 0.061, V_INV1T 0.221, V_INV2T 0.148 (F2, cause (6)); 2.5 µs: V_INV1T 0.059 FAIL (F4); 1.25 µs: every NRMSE ≤ 0.043, class and mode PASS |
| DR-02 | D2-AB | `d2_DR-02` | PASS | class UNSTABLE = UNSTABLE |
| TS-01 | D2-LR | `d2-lr_TS-01` | PASS | class CRITERIA_VIOLATED match; aid 200 µF + 1 Ω (post-step load as D2H); all NRMSE ≤ 0.023 (reported) |
| TS-01 | D2-AB | `d2_TS-01` | PASS | class UNSTABLE = UNSTABLE |
| TS-02 | D2-LR | `d2-lr_TS-02` | PASS | class RECOVERED_STABLE match; breaker out at 1.007 s; NRMSE ≤ 0.046 (reported; f_INV2 not applicable after the trip) |
| TS-02 | D2-AB | `d2_TS-02` | FAIL (class), §9 finding F3 | engine RECOVERED_STABLE, PSIM CRITERIA_VIOLATED; final state matches |
| TS-03 | D2-LR | `d2-lr_TS-03` | PASS | class RECOVERED_STABLE match; all NRMSE ≤ 0.037 (reported) |
| TS-03 | D2-AB | `d2_TS-03` | PASS | class UNSTABLE = UNSTABLE |

Settling time is 0.0 s in both tools on every D2-LR DR and TS case where it was computed (the excursion stays inside the band): PASS but not informative.

## 2. Declared numerical aids (Doc 13 §10, D-121)

| Aid | Used on | Form |
|---|---|---|
| Load-bus capacitor at B2, 50 µF per phase to ground, its 50 Hz current cancelled in the load command (`x5*50e-6*(x2-x3)/sqrt(3)`) | D1, D2-AB, D2-LF (D2 schematic) | `unmodelled_elements` |
| The same with 1 Ω in series per phase, RC current cancelled (`(x5*C*(x2-x3)/sqrt(3)-x5²C²R x1)/(1+x5²C²R)`) | D2-LR at 50 µF; D2S, D2H and d2-lr_TS-01 at 200 µF | `unmodelled_elements` |
| INV2 breaker: anti-parallel thyristor pair per phase, gates from an on-off controller on `1-trip_INV2*u_dist` | TS-02 (`D2_TS02`, `D2LR_TS02`) | `unmodelled_elements` (Doc 13 §10 row "Inverter trip") |

50 µF + 1 Ω on D2S at 65.2 kW gave a kV-level oscillation (run kept as `d2s_M1_50uF_unstable`, not an engine result); 200 µF + 1 Ω was stable on D2S and D2H. No aid is active in the engine.

**Aid steady-effect check (D-121): all six PASS (2026-12-06); every layer-1 case stays layer 1.** Each case stays layer 1 only if the aid's steady effect is below the layer-1 tolerance. Measured by rerunning the steady case with a second aid size and `python -m m5 aid M1_RECORD.json RUN_A RUN_B 1`:

| Run pair | Covers | Result |
|---|---|---|
| `d1_M1` 50 µF vs 100 µF | SS-01 | PASS: largest shift P_INV1 −9.2 W, Q_INV1 −0.02 VAR, I_LN1 −0.011 A; the Q_INV1 +62.5 VAR residual does not change with C |
| `d2-lr_M1` 50 µF vs 100 µF (+ 1 Ω) | SS-02, SM, DR, TS-02, TS-03 on D2-LR | PASS: largest shift P_INV1 −5.6 W, Q −0.3 VAR, V ≤ 0.001 V; Q_INV1 residual +50.4 → +50.1 VAR, does not follow C (first export was a copy of `d2-lr_TS-03`, rejected) |
| `d2s_M1` 200 µF vs 400 µF (+ 1 Ω) | SS-03 | PASS: largest shift P_INV1 −20.8 W (tolerance about 207 W), Q_INV1 −4.6 VAR, V ≤ 0.006 V; Q_INV1 residual +115 → +110 VAR |
| `d2h_M1` 200 µF vs 400 µF (+ 1 Ω) | SS-04; d2-lr_TS-01 post-step point | PASS: largest shift P_INV1 −19.8 W (tolerance about 342 W), Q_INV1 −4.9 VAR, V ≤ 0.006 V; Q_INV1 residual +176 → +171 VAR |
| `d2_M1` 50 µF vs 100 µF, growth fit 0.05–0.3 s | SM, DR, TS on D2-AB | PASS: σ +26.20 → +26.44 s⁻¹ (tolerance 3.1), 11.230 → 11.232 Hz, ζ −0.348 → −0.351 (P_INV1); the 100 µF fit also passes against M4a |
| `d2-lf_M1` 50 µF vs 100 µF, growth fit 1–5 s | SS-02 D2-LF | PASS: σ +1.098 → +1.097 s⁻¹, 3.7549 → 3.7548 Hz; `m5 aid` on copies cut at 1.0 s: largest shift P_INV2 −5.9 W, Q ±1.8 VAR; Q_INV1 residual +52.7 → +54.5 VAR, does not follow C |

## 3. Findings under Doc 13 §9

Causes as recorded before testing (Doc 13 §9): (1) reactance at nominal ω (A4); (2) line-inductor dynamics (A1); (3) measurement chain; (4) ideal inverter (A2); (5) engine defect; (6) PSIM set-up error, including a declared numerical aid.

**F1 — SS-02 on D2-LF: steady FAIL from the predicted growing mode (user decision 2026-12-06).** D2-LF is slowly unstable in the engine (M4a +1.030 s⁻¹, 3.762 Hz, ζ −0.0435). PSIM grows from its start-up transient at the same mode: P_INV1 swing 0.3 kW peak to peak at 0.5 s, 1.2 kW at 2 s, 10 kW at 4 s, 37 kW at 4.9 s; matrix pencil on 1–5 s gives +1.098 s⁻¹, 3.755 Hz, ζ −0.0465 (PASS, trusted, r² 0.9999995). The final-window mean therefore misses the M1 point (P_INV1 +1.35 kW, I_LN1 +8.9 A, Q_INV2 +119 VAR) and the full-file steady verdict stays FAIL; no window was cut for the verdict. Attribution: not an error of the operating point; the model predicts the instability that prevents PSIM from holding it (Doc 13 §5 D2-LF rule). Diagnostic only: on a copy ending at 1.0 s every steady row passes (Q_INV1 +52.7 of 55.2 VAR).

**F2 — DR-01 and DR-02 on D2-LR: NRMSE FAIL on Q and inverter-terminal voltage (user decision 2026-12-06).** Frequency, P, I and B1–B3 voltages pass (NRMSE ≤ 0.037), class and mode pass. Q_INV1, Q_INV2, V_INV1T and V_INV2T fail the 0.05 limit (DR-01 0.063–0.086; DR-02 0.061–0.221). Before the step PSIM sits at a small steady offset from M1 that passes SS-02 (Q_INV1 +50 VAR, V_INV1T −0.03 V); Eq. 13.6 divides it by the step's own excursion, which is small on these signals (DR-01: Q_INV1 673 VAR, V_INV1T 0.39 V; DR-02: Q_INV1 423 VAR, V_INV1T 0.13 V, V_INV2T 0.20 V). With the pre-step offset removed every DR-01 NRMSE is ≤ 0.027 and DR-02 is ≤ 0.044 except V_INV1T 0.062 on its 0.13 V move. Attribution: **cause (6), PSIM set-up: the one-step control-to-power delay of the PSIM time step** (user decision 2026-12-06, after the time-step test below); verdicts stand, no policy change. History: first recorded as cause (6) via the declared load-bus aid; the D-121 reruns refuted the aid as the source, and F2 was held as an anomaly with the cause open until the time-step test. The aid reruns: doubling the capacitor leaves the offset in place on D2-LR (Q_INV1 +50.38 → +50.08 VAR, Q_INV2 +33.90 → +33.61 VAR, V_INV1T −0.0296 → −0.0294 V), D1 (Q_INV1 +62.5 VAR in both) and D2-LF (Q_INV1 +52.7 → +54.5 VAR, cut at 1.0 s). The time-step test below identifies the source.

*F2 test, recorded before the run (2026-12-06).* Hypothesis: the load command is computed from the bus voltage of the previous time step (PSIM control-to-power delay), so the load current lags by ω·Δt and the load draws extra reactive power ΔQ ≈ P_load·ω·Δt (cause (6), a PSIM set-up effect, not the aid). The existing 10 µs runs already fit it: summed inverter Q offset D1 +62.6 VAR vs P·ω·Δt +62.6; D2-LR +84.3 vs +85.2; D2S +192.3 vs +203.8; D2H +295.1 vs +338.5 (the two 200 µF + 1 Ω runs fit less well). Test: rerun `d1_M1` (50 µF) and `d2-lr_M1` (50 µF + 1 Ω) at Δt = 5 µs, print step 100 (0.5 ms kept), same parameter files; runs `d1_M1_dt5us`, `d2-lr_M1_dt5us`. Prediction: the summed Q offset falls to 0.4–0.6 of its 10 µs value (D1 about +31 VAR, D2-LR about +43 VAR). Above 0.8 refutes the hypothesis; between 0.6 and 0.8 is inconclusive. P offsets are not predicted.

*F2 test result (2026-12-06): prediction confirmed on both runs.* Error against the engine at 10 µs → 5 µs (steady, layer 1 all PASS at 5 µs):

| Quantity | `d1_M1` 10 → 5 µs | ratio | `d2-lr_M1` 10 → 5 µs | ratio |
|---|---|---|---|---|
| Summed inverter Q | +62.55 → +31.28 VAR | 0.500 | +84.29 → +41.88 VAR | 0.497 |
| Q_INV1 / Q_INV2 | — | — | +50.38 → +25.02 / +33.90 → +16.86 VAR | 0.497 / 0.497 |
| P_INV1 | −34.31 → −17.13 W | 0.499 | −26.08 → −13.02 W | 0.499 |
| V_INV1T / V_INV2T | — | — | −0.0296 → −0.0147 / −0.0299 → −0.0149 V | 0.497 / 0.498 |
| Bus voltages | −0.054 → −0.027 V (V_B1) | 0.50 | V_B1–B3 | 0.45–0.46 |
| Line currents | −0.0079 → −0.0039 A | 0.50 | I_LN1, I_LN2 | 0.52 |

Every steady error halves with the time step, P included (not predicted), so the pre-step offset behind the F2 NRMSE failures is the PSIM one-step control-to-power delay, a property of the PSIM set-up (cause (6)), not the declared aid and not the engine. Verdicts unchanged; F2 reclassified to cause (6) by the user on 2026-12-06. Runs `d1_M1_dt5us`, `d2-lr_M1_dt5us` in `validation/out/results` with sidecars.

*F2 retest after the fix (manuscript 3.8; Eq. 4.26), prediction recorded before the runs (2026-12-06).* DR-01 and DR-02 on D2-LR rerun at a smaller time step, same schematic, aid and parameter files; ρ = NRMSE_new / NRMSE_10µs per signal. Prediction: the 10 µs DR exports shifted by the measured steady shift of `d2-lr_M1` (5 µs minus 10 µs, scaled by Δt; e.g. Q_INV1 −25.4 VAR, V_INV1T +0.0149 V at 5 µs), then `m5 series`. This assumes the offset is the same before and after the step.

| Signal (limit 0.05) | DR-01 10 µs | DR-01 pred. 5 µs | DR-01 pred. 2.5 µs | DR-02 10 µs | DR-02 pred. 5 µs | DR-02 pred. 2.5 µs | DR-02 offset fully removed |
|---|---|---|---|---|---|---|---|
| Q_INV1 | 0.086 | 0.052 FAIL | 0.039 | 0.127 | 0.074 FAIL | 0.053 FAIL | 0.044 |
| Q_INV2 | 0.063 | 0.044 | 0.037 | 0.061 | 0.043 | 0.037 | 0.034 |
| V_INV1T | 0.080 | 0.045 | 0.029 | 0.221 | 0.118 FAIL | 0.076 FAIL | 0.062 FAIL |
| V_INV2T | 0.075 | 0.041 | 0.025 | 0.148 | 0.079 FAIL | 0.049 | 0.038 |

Chosen run: 2.5 µs (print step 200), runs `d2-lr_DR-01_dt2p5us`, `d2-lr_DR-02_dt2p5us`. Expected: DR-01 passes every NRMSE; DR-02 still fails V_INV1T (and Q_INV1 near the limit) because a residual of about 0.06 remains on V_INV1T's 0.13 V move even with no offset, which the time step does not explain. A result far from these predictions (more than about ±0.01) means the constant-shift assumption is wrong.

*Retest result, DR-01 (2026-12-06): PASS on every metric.* `d2-lr_DR-01_dt2p5us`, NRMSE 10 µs → 2.5 µs (ρ, Eq. 4.26): Q_INV1 0.086 → 0.033 (0.38), Q_INV2 0.063 → 0.038 (0.60), V_INV1T 0.080 → 0.020 (0.25), V_INV2T 0.075 → 0.019 (0.25); also f 0.019 → 0.009, P 0.037 → 0.025, I 0.032 → 0.025, V_B1–B3 unchanged 0.025. Within 0.01 of the prediction (V_INV1T 0.020 vs 0.029 the largest gap). Settling and nadir/peak PASS, class RECOVERED_STABLE match, mode PASS (σ −8.47 vs −9.18 s⁻¹, 6.28 vs 6.15 Hz, ζ 0.210 vs 0.231).

*Retest result, DR-02 (2026-12-06): FAIL on V_INV1T only.* `d2-lr_DR-02_dt2p5us`, NRMSE 10 µs → 2.5 µs (ρ): Q_INV1 0.127 → 0.048 (0.38) PASS, Q_INV2 0.061 → 0.047 (0.77) PASS, V_INV2T 0.148 → 0.044 (0.30) PASS, **V_INV1T 0.221 → 0.059 (0.27) FAIL** (limit 0.05); f 0.029 → 0.010, P 0.024 → 0.011, I 0.028 → 0.014, V_B1–B3 unchanged 0.025. Against the prediction: Q_INV2 0.010 worse, V_INV1T 0.017 better (outside the ±0.01 band), the rest within 0.005. Settling and nadir/peak PASS, class match, mode PASS (σ −7.99 vs −8.64 s⁻¹, 6.30 vs 6.15 Hz, ζ 0.198 vs 0.218). The remaining V_INV1T error is not the time-step offset: it equals the offset-free estimate (0.062), and the P* step moves V_INV1T by only 0.133 V (0.03 % of 436.2 V), so NRMSE 0.059 is an RMS difference of about 8 mV. Its cause is not yet attributed.

**F4 — DR-02 on D2-LR after the 2.5 µs retest: NRMSE FAIL on V_INV1T. Reclassified to cause (6), the PSIM time-step offset, after the 1.25 µs check (user decision 2026-12-06: "Yes, reclassify F4"); DR-02 on D2-LR passes at 1.25 µs.** First recorded as below (user decision 2026-12-06: "Report as §9 anomaly"). At 2.5 µs V_INV1T NRMSE is 0.059 against 0.05; every other DR-02 metric passes. The P* step moves V_INV1T by only 0.133 V (0.03 % of 436.2 V), so 0.059 is an RMS difference of about 8 mV, far below the steady voltage tolerance (0.2 %, about 0.87 V); Eq. 13.6 has no resolution floor. The residual is not the time-step offset (F2): it equals the estimate with that offset fully removed (0.062). No recorded cause (1)–(6) has been shown to produce it; line-inductor dynamics behind LR1 (A1) is plausible and untested. Attribution: **anomaly, cause open**; verdict stands, no policy change.

*F4 check at 1.25 µs, prediction recorded before the run (2026-12-06).* Decomposing the 2.5 µs error (PSIM − engine on the engine grid) shows the F4 paragraph's premise is wrong: the 0.062 "offset-free estimate" was computed on the 10 µs export. On the 2.5 µs export, V_INV1T still sits −6.1 mV below the engine before the step (−7.2 mV at the end; a quarter of the 10 µs −29.6 mV, as the time-step scaling predicts), and with that offset removed its NRMSE is 0.029. The F4 residual is therefore mostly the remaining time-step offset (cause (6)), not a shape error. Test: rerun DR-02 on D2-LR at Δt = 1.25 µs, print step 400 (0.5 ms kept), same schematic, aid and parameter file (`layer1\d2-lr_DR-02`); run `d2-lr_DR-02_dt1p25us`. Prediction (2.5 µs export shifted by one eighth of the 10 µs steady offset, then Eq. 13.6):

| Signal (limit 0.05) | 2.5 µs measured | 1.25 µs predicted | offset fully removed |
|---|---|---|---|
| Q_INV1 | 0.048 | 0.041 | 0.038 |
| Q_INV2 | 0.047 | 0.044 | 0.042 |
| V_INV1T | 0.059 FAIL | 0.037 | 0.028 |
| V_INV2T | 0.044 | 0.030 | 0.024 |

Expected: DR-02 passes every NRMSE, V_INV1T falls to about 0.037 (ρ ≈ 0.6 against 2.5 µs). V_INV1T above 0.05 refutes the offset explanation and F4 stays an anomaly; a result more than about ±0.01 from the prediction means the constant-shift assumption is wrong.

*F4 check result (2026-12-06): prediction confirmed, PASS on every metric.* `d2-lr_DR-02_dt1p25us`, NRMSE 2.5 µs → 1.25 µs (predicted): Q_INV1 0.048 → 0.041 (0.041), Q_INV2 0.047 → 0.043 (0.044), **V_INV1T 0.059 → 0.038 (0.037) PASS**, V_INV2T 0.044 → 0.030 (0.030); every signal within 0.001 of the prediction. P 0.013/0.011, I 0.013–0.014, V_B1–B3 0.025. Settling and nadir/peak PASS, class RECOVERED_STABLE match, mode PASS (σ −7.98 vs −8.64 s⁻¹, 6.30 vs 6.15 Hz, ζ 0.198 vs 0.218). The F4 residual was the remaining time-step offset (cause (6)), as for F2; F4 is closed (user decision 2026-12-06). Not predicted: the frequency NRMSE rose from 2.5 µs (f_sys 0.010 → 0.022, f_INV1 0.007 → 0.026; at 10 µs 0.028, 0.029), still PASS. The P* step moves f by about 8.5 mHz, so a sub-mHz offset weighs on Eq. 13.6; the non-monotonic trend suggests a second small PSIM offset that does not scale with Δt. Reported, no verdict effect.

**F3 — TS-02 on D2-AB: class mismatch from the pre-step state (user decision 2026-12-06).** Engine RECOVERED_STABLE, PSIM CRITERIA_VIOLATED. The engine starts exactly on the M1 point and, unexcited, stays there until the trip at 1 s, although the point is unstable (+25.3 s⁻¹). PSIM is excited by its start-up transient and enters the trip in the large oscillation of D-123 (at 1.0 s: f_sys 30.4 Hz, V_B2 231 V, P_INV2 3.1 MW). After the trip PSIM recovers (INV2 current zero by about 1.1 s) to the engine's final state (f_sys 49.8178 vs 49.817 Hz, V_B2 430.69 vs 430.74 V, P_INV1 27 333 vs 27 376 W, settled over the last 0.5 s), but the recovery from the oscillation leaves the design limits (f_sys 1.0–1.25 s, V_B1–B3 1.0–1.14 s), which sets CRITERIA_VIOLATED. Attribution: the initial state at the disturbance differs between the tools (D-123), not the response to the trip; no single cause (1)–(6) applies, so it is reported as an anomaly of the D2-AB case set-up. Before 1 s the run differs from `d2_TS-01` by up to 659 V: the breaker changes the circuit slightly and the growing oscillation amplifies the difference.

## 4. Other observations (no verdict)

- Start-up is never flat: the B2 capacitors start at 0 V, so every run shows a transient of about 2–10 ms (D2-AB and D2-LF: the seed of the growth).
- The steady Q residual rises with load: Q_INV1 +50 (D2-LR), +115 (D2S), +176 VAR (D2H); all inside tolerance. It does not change with the aid capacitance and halves with the time step (F2): the PSIM one-step delay.
- `d2-lr_TS-01`: one 514 V sample on V_B1 and V_B2 at 1.0005 s (the load step through the 200 µF aid), absent in the engine; it does not change the class.
- `d2-lr_SM-01`: a mode fit on P_INV1 catches a 200 Hz term (the 2 ms network transient after the load step, A1); the verdict signal is f_INV1.
- `d2-lr_TS-02`: m5 reports f_INV2 NRMSE 0.170 because the engine has no f_INV2 after the trip, so only 0–0.9975 s is compared (PSIM span 1.1 mHz); not applicable.

## 5. Closing check and archive (2026-12-06)

- `python -m m5.verify_layer1` (from `validation/`) reruns all 35 comparisons behind §1–§2 and the F2 time-step runs: **35/35 give the recorded verdict**, all under policy v2 `4455808…d38764`.
- All 32 exports match the sha256 in their sidecars; every sidecar matches its RunRecord (`record_id`, `snapshot_hash`).
- Archive (closes K82, D-132 K425): manifest `validation/archive_layer1.json` (tracked) and `validation/out/archive/m5_layer1_2026-12-06.zip` (git-ignored, 65 MB). Keep a copy of the zip off this machine.
- Final layer-1 count: 20 case–design verdicts, **17 PASS, 1 reported only (SS-02 D2-AB), 2 FAIL (F1, F3)**; F2 and F4 are closed findings with a measured cause (6) and a retest.
