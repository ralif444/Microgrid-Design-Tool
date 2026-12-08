# Figure and table data for the validation chapter

Made by `python tools/validation_figdata.py` (repo root, needs the local `validation/records/`). No new results: every value comes from a record, an engine study or a verdict table, which win on any difference. Rerun after any change to `RESULTS_BOUNDARY.md` §2 or `RESULTS_CALIBRATION.md` §2.

| File | Rows | Columns | Source | Planned figure / table (`.scratch/writing/structure.md`) |
|---|---|---|---|---|
| `boundary_points.csv` | every boundary PSIM point (1.25 µs reruns left out) | PSIM σ, f and verdict; engine σ, f (layer 1: M4a; layer 2: engine with $L_c$, σ only); A1A4 σ, f (layer 1 and the no-$L_c$ run) | RESULTS_BOUNDARY §2; `records/BT*_M4a`; `tools/a1_network_dynamics.py` | 4.x.5: σ against k_X per k_m, engine / A1A4 / PSIM; per-point table |
| `engine_sigma_kx.csv` | engine grid k_m 0.25–4 × k_X | status, dominant σ | `parametric/km_kx.json` (D-137) | 4.x.5 engine curves; 4.x.7 k_X × k_m study |
| `critical_kx.csv` | k_m 0.25–4 | engine critical bracket; PSIM bracket at k_m 1, 2, 4 (k_m 4 at the cap) | `parametric/km_kx.json`; RESULTS_BOUNDARY §0 | 4.x.5: critical k_X against k_m, shift growing with k_m |
| `calibration_wp1.csv` | six WP-1 cases and D2-LR | r_τ, κ, engine (M4b fit) and PSIM σ, f, \|Δσ\|, σ tolerance 0.5 + 0.1\|σ_PSIM\|, verdict | RESULTS_CALIBRATION §2; `records/CAL_*_M4a`; D2-LR from RESULTS_LAYER1 §1 | 4.x.6: \|Δσ\| against r_τ and κ, PASS/FAIL marked |
| `dr01_waveforms.csv` | engine M4b, PSIM layer 1 (2.5 µs) and layer 2 samples, 0–4 s | source, t, f_INV1 (Hz), P_INV1 (kW), V_B1 (V, line-line), raw (no averaging) | `records/d2-lr_DR-01`; `out/results/d2-lr_DR-01_dt2p5us.txt`, `out/results_layer2/d2-lr_DR-01.txt` via `m5.psim` | 4.x.3 / 4.x.4: DR-01 waveforms, layer 1 and layer 2 |
| `growth_series.csv` | PSIM f_INV1 (resampled as `m5 eig` does, dt 2.5 ms) for d2ab_l1, d2lf_l1, d2ab_l2, d2ab_l2_nolc | id, t, f_INV1 (Hz) | `out/results/d2_M1.txt`, `d2-lf_M1.txt`; `out/results_layer2/d2_SM-01.txt`, `d2_SM-01_NLC.txt` via `m5.psim` | 4.x.3 / 4.x.4: unstable growth, layer 1 and layer 2 (with and without L_c) |
| `growth_fits.csv` | one row per growth case | layer, fit window, PSIM σ, f, ζ, trusted; engine M4a σ, f; verdict; envelope anchor f_ref (engine M1 f_sys) and amp (max deviation over the last fitted cycle) | `m5.compare.eig` on the series above; `records/d2_M4a`, `d2-lf_M4a`, `*_M1` | same figures: fitted envelopes |
| `ts01_waveforms.csv` | engine M4b and PSIM layer 2, raw and one-cycle mean (20 ms, `diagnostics/layer2_onecycle.py`) | source, t, f_sys (Hz), V_B2 (V) | `records/d2-lr_TS-01`; `out/results_layer2/d2-lr_TS-01.txt` | 4.x.4: TS-01 D2-LR layer 2 |
| `delay_offset.csv` | F2: steady error at 10 and 5 µs (D1, D2-LR M1); NRMSE of DR-01 (10, 2.5 µs) and DR-02 (10, 2.5, 1.25 µs) on D2-LR | kind (steady / nrmse), record, Δt (µs), quantity, value (steady: PSIM − engine in W, VAR, V; nrmse: Eq. 13.6) | `m5 steady` / `m5 series` layer 1 on the runs of `m5/verify_layer1.py` | 4.x.3: F2, the PSIM one-step delay |
| `km_lambda.csv` | 729 λ × k_m points | status, ζ_min | `parametric/km_lambda.json` (D-136) | 4.x.7: ζ_min against λ, largest FEASIBLE λ against k_m |

Notes for the plots:
- Layer-2 engine values are the engine with $L_c$ added (test-only snapshot, the D-138 layer-2 prediction); frequency not recorded (NaN).
- The k_m 1 engine critical bracket in `critical_kx.csv` ([0.32, 0.3225], grid 0.0025) is the study grid; the frozen prediction uses [0.320, 0.321] (`predictions/boundary_v1.json`).
- CAL_tau0p01 is fit-limited (RESULTS_CALIBRATION §2): mark it, or leave it off the \|Δσ\| figure with a note.
