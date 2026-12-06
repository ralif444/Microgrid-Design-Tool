# M5 layer-2 results (PSIM switching model)

Basis: Doc 13 (layer-2 subset §5, D-128; tolerance policy v2 layer-2 column §6; parameters and decisions §7, D-122; causes §9; aids §10). Engine 0.5.0 records in `validation/records`, case folders `validation/out/layer2/<case>` (`layer2_hash` `be08c043…9b3b4e79`), PSIM 9.1.4.400 exports in `validation/out/results_layer2` (not tracked; per-run log `runlog.txt` there). Time step 1.25 µs, print step 400 (0.5 ms); no t = 0 row in the export (D-131 K415). Policy v2 sha256 `4455808075cf3857d8f0e7e0a68dbfbc742fad715fb303040d54a3d9d0d38764`.

## 1. Predictions (written 2026-12-06, before any layer-2 run)

Engine values from the records; bands are the policy v2 layer-2 column, |a − p| ≤ ε_abs + ε_rel |p| (Eq. 13.5), so a band in the table is evaluated at the engine value and is approximate. A prediction is not a pass rule: the verdict is `python -m m5 … 2` under the frozen policy.

Common to every run:

- **Start-up aids inactive in the compared windows** (Doc 13 §10): load gate `u_on` 0.1 s, denominator `+1`, droop freeze until `u_rel` 0.3 s, 50 µF + 1 Ω at B2 with its RC current cancelled.
- **Time-step residual** about 1/8 of layer 1 at 10 µs (Doc 13 §10): D2-LR Q_INV1 about +6 VAR, Q_INV2 about +4 VAR (layer 1: +50.4, +33.9).
- **Export aliasing** +0.13 % on P and v_od (0.5 ms = 4 carrier periods, Doc 13 §10): about +21 W on P_INV1, +14 W on P_INV2.
- **The remaining steady difference is A2** ($L_c$, $C_f$, inner loops, PWM): what layer 2 measures. Build check D2LR_L2 0.55–0.6 s (`PSIM_STEP3_MODEL_BUILD.md` §13.6): f +0.00003 Hz, P +16/+10 W, Q +24/+1 VAR, V B1–B3 −0.47 V, V INV1T +0.03 V.
- **Limiter** (`predictions/limiter_v1.json`, Doc 13 §7 decision 3): D2-LR never engages (SM-01 peak 26.0/17.1 A, DR-01 27.0/17.8 A against 147.6/98.4 A). D2-AB engages only through the growing oscillation. An engagement on D2-LR after the 0.3 s release is an anomaly.

### Tier A — SS-02, D2-LR (`d2-lr_M1`, 1.5 s, no disturbance: `t_dist` 2.5 > `t_end`)

`m5 steady records/d2-lr_M1.mgrun.json CSV 2`, steady window = last 0.5 s (1.0–1.5 s; the release kick decays as e^{−8.6 t}, about 0.2 % left at 1.0 s).

| Quantity | Engine | Layer-2 band | Expected PSIM − engine |
|---|---|---|---|
| f_sys, f_INV1, f_INV2 | 49.8909 Hz | ±0.015 Hz | ≈ 0 |
| P_INV1 / P_INV2 | 16 372 / 10 915 W | ±276 / ±194 W | +16 / +10 W plus aliasing |
| Q_INV1 / Q_INV2 | 6 471 / 4 656 VAR | ±254 / ±200 VAR | +24 / +1 VAR plus residual |
| V_B1 / V_B2 / V_B3 | 434.77 / 433.05 / 434.37 V | ±2.6 V | −0.47 V |
| V_INV1T / V_INV2T | 436.20 / 435.90 V | ±2.6 V | +0.03 V (INV1T) |
| I_LN1 = I_LR1 / I_LN2 = I_LR2 | 23.30 / 15.72 A | ±0.50 / ±0.39 A | small |
| share_INV1 / share_INV2 | 60.0 / 40.0 % | ±0.9 points | ≈ 0 |
| loss_total | 117.2 W | ±22 W | small |

Prediction: **PASS on every row**; LIM_INV1 = LIM_INV2 = 0 from the release on.

### Tier A — SM-01, D2-AB (`d2_SM-01`, run to 1.5 s, fit window cut at the first LIM = 1 or 10 % exit)

`m5 eig records/d2_M4a.mgrun.json CSV 2 P_INV1 T_FROM T_TO` and the same on `f_INV1` (as layer 1). M4a dominant eigenvalue +25.31 ± j71.02 s⁻¹ (11.30 Hz, ζ −0.336).

- **Expected:** equilibrium held while the droop is frozen (to 0.3 s); the mode grows from the release, not from t = 0 as in layer 1 (`PSIM_STEP3_MODEL_BUILD.md` §13.5), so the 1 s step lands on an already diverged network, as in layer 1. Growth ends at the first LIM = 1 (engine first crossing after the step: 1.330 s INV2; here earlier, because the growth starts at 0.3 s). T_FROM once the oscillation stands clear of the release kick, T_TO before the first LIM = 1 or 10 % V/f exit: both read from the export and logged before the fit.
- **Pass region** (Eq. 13.5 on the mode, layer 2): σ 18.3–38.3 s⁻¹, f 9.8–13.1 Hz, ζ −0.43 to −0.25; trust R² ≥ 0.99, SNR ≥ 10.
- **Direction of the A2 effect:** $L_c$ adds coupling impedance, so layer 2 may damp D2-AB more than the engine (D-122 decision 1, cause (4)). Magnitude not predicted. If the run comes out damped or stable, tier C SM-01-NLC is built.
- **Fallback** if the trust rule fails: class UNSTABLE vs UNSTABLE. Open: `m5 class` refuses a run shorter than the record end (3 s) with RUN_ENDED_EARLY, so the fallback needs a D-128 run-end clip in `class` first, as `series` and `mode` have.

### Tier B — DR-01, D2-LR (`d2-lr_DR-01`, 2.5 s, load +2 717 W / +1 087 VAR at 1 s)

`m5 series records/d2-lr_DR-01.mgrun.json CSV 2`, `m5 mode … CSV 2` beside it.

- **NRMSE** limit 0.15. Layer 1 at 2.5 µs: every NRMSE ≤ 0.038. The tightest rows are those with small excursions, where a pre-step steady offset enters the NRMSE directly (F2, D-131): Q_INV1 (step move 673 VAR; +24 VAR offset ≈ 0.036) and V_INV1T (0.39 V move). Prediction: **PASS**, largest on Q and V at the inverter terminals.
- **Settling:** 0.0 s in both tools (excursion inside the band, as layer 1): PASS, not informative.
- **Nadir:** engine f_sys 49.8799 Hz, band ±0.03 Hz.
- **Mode** on f_INV1, 1–2.5 s: engine σ −9.19 s⁻¹, 6.14 Hz, ζ 0.232 (layer 1 PSIM: −8.50, 6.28 Hz, 0.211). Pass region σ −15.3 to −5.9 s⁻¹, f 5.1–7.4 Hz, ζ 0.14–0.32.
- **Class:** RECOVERED_STABLE in the engine; same `m5 class` run-end gap as above (record end 4 s).
- LIM = 0 throughout after the release.

### Tier C — SM-01, D2-LR (`d2-lr_SM-01`, 2.0 s, load +815 W / +326 VAR at 1 s)

`m5 mode records/d2-lr_SM-01.mgrun.json CSV 2` (f_INV1, window 1–2 s): engine σ −9.18 s⁻¹, 6.15 Hz, ζ 0.231 (layer 1 PSIM: −8.51, 6.29 Hz, 0.211). Pass region σ −15.3 to −5.9 s⁻¹, f 5.1–7.4 Hz, ζ 0.14–0.32. $L_c$ adds about a quarter to the LR reactor coupling (0.063/0.094 mH against 0.30 mH), so a slightly lower frequency or more damping is the expected direction; magnitude not predicted. P_INV1 is diagnostic only (layer 1: the 2 ms network transient after the step took the fit). LIM = 0.

### Not predicted yet

SM-01-NLC (only if SM-01 D2-AB is damped or stable) and TS-01 D2-LR (tier D, needs the load-aid check at 108.7 kW first).

## 2. Parallel-run pilot (Doc 13 §11 #16; nothing verified yet)

Question: can several PSIM 9.1.4 windows run layer-2 cases at once without corrupting each other's output, and at what wall time? Pilot: Save As copies `PILOT_SS02.psimsch` (in `d2-lr_M1\`) and `PILOT_SM01AB.psimsch` (in `d2_SM-01\`), total time 0.2 s (past the 0.1 s load gate), case files untouched. Two different topologies, so a cross-written export cannot pass as a match. Run each alone, then both at once; export all four.

Pass: each parallel export is byte-identical (sha256) to its solo export, and the two cases differ from each other. Wall time recorded per run.

**Outcome (2026-12-06).** Only the parallel pair was run. Each instance wrote its `.smv` next to its own schematic; `Documents\PSIM\tempgraphfile.smv` was not touched; each export has its own design's columns (23 and 17), 400 rows, a unique sha256 and values near its own M1 point with the droop frozen (D2-LR P +25/+2 W, V −0.53 V; LIM 0). Both ended within about 7 min of the last save (≤ 35 min per simulated second against 29 solo). The solo byte check was skipped (user decision 2026-12-06); parallel runs are accepted on these checks.

## 3. Verdicts

| Tier | Case | Design | Run | Verdict | Note |
|---|---|---|---|---|---|
| A | SS-02 | D2-LR | `d2-lr_M1` | pending | |
| A | SM-01 | D2-AB | `d2_SM-01` | pending | |
| B | DR-01 | D2-LR | `d2-lr_DR-01` | pending | |
| C | SM-01 | D2-LR | `d2-lr_SM-01` | pending | |
