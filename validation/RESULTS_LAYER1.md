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
| DR-01 | D2-LR | `d2-lr_DR-01` | FAIL (NRMSE), §9 finding F2 | class RECOVERED_STABLE match, mode PASS; NRMSE FAIL Q_INV1 0.086, Q_INV2 0.063, V_INV1T 0.080, V_INV2T 0.075 |
| DR-01 | D2-AB | `d2_DR-01` | PASS | class UNSTABLE = UNSTABLE |
| DR-02 | D2-LR | `d2-lr_DR-02` | FAIL (NRMSE), §9 finding F2 | class and mode PASS; NRMSE FAIL Q_INV1 0.127, Q_INV2 0.061, V_INV1T 0.221, V_INV2T 0.148 |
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

**Aid steady-effect check (D-121), pending.** Each case stays layer 1 only if the aid's steady effect is below the layer-1 tolerance. Measured by rerunning the steady case with a second aid size and `python -m m5 aid M1_RECORD.json RUN_A RUN_B 1`:

| Run pair | Covers | Result |
|---|---|---|
| `d1_M1` 50 µF vs 100 µF | SS-01 | pending |
| `d2-lr_M1` 50 µF vs 100 µF (+ 1 Ω) | SS-02, SM, DR, TS-02, TS-03 on D2-LR | pending |
| `d2s_M1` 200 µF vs 400 µF (+ 1 Ω) | SS-03 | pending |
| `d2h_M1` 200 µF vs 400 µF (+ 1 Ω) | SS-04; d2-lr_TS-01 post-step point | pending |
| `d2_M1` 50 µF vs 100 µF, growth fit 0.05–0.3 s | SM, DR, TS on D2-AB | pending |
| `d2-lf_M1` 50 µF vs 100 µF, growth fit 1–5 s | SS-02 D2-LF | pending |

## 3. Findings under Doc 13 §9

Causes as recorded before testing (Doc 13 §9): (1) reactance at nominal ω (A4); (2) line-inductor dynamics (A1); (3) measurement chain; (4) ideal inverter (A2); (5) engine defect; (6) PSIM set-up error, including a declared numerical aid.

**F1 — SS-02 on D2-LF: steady FAIL from the predicted growing mode (user decision 2026-12-06).** D2-LF is slowly unstable in the engine (M4a +1.030 s⁻¹, 3.762 Hz, ζ −0.0435). PSIM grows from its start-up transient at the same mode: P_INV1 swing 0.3 kW peak to peak at 0.5 s, 1.2 kW at 2 s, 10 kW at 4 s, 37 kW at 4.9 s; matrix pencil on 1–5 s gives +1.098 s⁻¹, 3.755 Hz, ζ −0.0465 (PASS, trusted, r² 0.9999995). The final-window mean therefore misses the M1 point (P_INV1 +1.35 kW, I_LN1 +8.9 A, Q_INV2 +119 VAR) and the full-file steady verdict stays FAIL; no window was cut for the verdict. Attribution: not an error of the operating point; the model predicts the instability that prevents PSIM from holding it (Doc 13 §5 D2-LF rule). Diagnostic only: on a copy ending at 1.0 s every steady row passes (Q_INV1 +52.7 of 55.2 VAR).

**F2 — DR-01 and DR-02 on D2-LR: NRMSE FAIL on Q and inverter-terminal voltage (user decision 2026-12-06).** Frequency, P, I and B1–B3 voltages pass (NRMSE ≤ 0.037), class and mode pass. Q_INV1, Q_INV2, V_INV1T and V_INV2T fail the 0.05 limit (DR-01 0.063–0.086; DR-02 0.061–0.221). Before the step PSIM sits at a small steady offset from M1 that passes SS-02 (Q_INV1 +50 VAR, V_INV1T −0.03 V); Eq. 13.6 divides it by the step's own excursion, which is small on these signals (DR-01: Q_INV1 673 VAR, V_INV1T 0.39 V; DR-02: Q_INV1 423 VAR, V_INV1T 0.13 V, V_INV2T 0.20 V). With the pre-step offset removed every DR-01 NRMSE is ≤ 0.027 and DR-02 is ≤ 0.044 except V_INV1T 0.062 on its 0.13 V move. Attribution: cause (6), the declared load-bus aid, which shifts Q and terminal voltage by a fixed amount; no policy change. The D-121 rerun of `d2-lr_M1` at 100 µF tests this attribution: the offset should change with the capacitance.

**F3 — TS-02 on D2-AB: class mismatch from the pre-step state (user decision 2026-12-06).** Engine RECOVERED_STABLE, PSIM CRITERIA_VIOLATED. The engine starts exactly on the M1 point and, unexcited, stays there until the trip at 1 s, although the point is unstable (+25.3 s⁻¹). PSIM is excited by its start-up transient and enters the trip in the large oscillation of D-123 (at 1.0 s: f_sys 30.4 Hz, V_B2 231 V, P_INV2 3.1 MW). After the trip PSIM recovers (INV2 current zero by about 1.1 s) to the engine's final state (f_sys 49.8178 vs 49.817 Hz, V_B2 430.69 vs 430.74 V, P_INV1 27 333 vs 27 376 W, settled over the last 0.5 s), but the recovery from the oscillation leaves the design limits (f_sys 1.0–1.25 s, V_B1–B3 1.0–1.14 s), which sets CRITERIA_VIOLATED. Attribution: the initial state at the disturbance differs between the tools (D-123), not the response to the trip; no single cause (1)–(6) applies, so it is reported as an anomaly of the D2-AB case set-up. Before 1 s the run differs from `d2_TS-01` by up to 659 V: the breaker changes the circuit slightly and the growing oscillation amplifies the difference.

## 4. Other observations (no verdict)

- Start-up is never flat: the B2 capacitors start at 0 V, so every run shows a transient of about 2–10 ms (D2-AB and D2-LF: the seed of the growth).
- The steady Q residual rises with load: Q_INV1 +50 (D2-LR), +115 (D2S), +176 VAR (D2H); all inside tolerance. The D-121 reruns show how much of it is the aid.
- `d2-lr_TS-01`: one 514 V sample on V_B1 and V_B2 at 1.0005 s (the load step through the 200 µF aid), absent in the engine; it does not change the class.
- `d2-lr_SM-01`: a mode fit on P_INV1 catches a 200 Hz term (the 2 ms network transient after the load step, A1); the verdict signal is f_INV1.
- `d2-lr_TS-02`: m5 reports f_INV2 NRMSE 0.170 because the engine has no f_INV2 after the trip, so only 0–0.9975 s is compared (PSIM span 1.1 mHz); not applicable.
