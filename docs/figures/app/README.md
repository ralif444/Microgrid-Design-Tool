# App screenshots for the skripsi

Taken 2026-12-08 by `tools/app_screenshots.py` (rerun it to refresh). Design D2-LR ("D2-LR with battery" example: D2-LR plus one battery rack per inverter), REAL engine (mgengine 0.5.0), English UI, light theme, 1024 px wide at 2× so UI text prints at about 6 pt on a 16 cm figure (4g_cable_sizing: 1200 px, its table scrolls sideways at 1024). Page shots are cut at 1280 px (about 20 cm at 16 cm wide); result shots (4c_constraint_check*, 4d_*, 4g, 4h, L_check_power_flow, L_studies_* except overview) start at the result block, so the header and its engine badge are cropped out there; the result's own "Run …, engine REAL" line or the M1 basis shows the engine. Insert at 16 cm wide in Word (the files carry no dpi). Figure numbers follow `.scratch/writing/figures-app.md`.

| File | Figure | Shows |
|---|---|---|
| 3g_workspace_model | 3.g | Workspace, Model area, nothing selected |
| 3g_workspace_annotated | 3.g | Same with callouts: 1 area tabs, 2 screens of the area, 3 element list, 4 single-line diagram, 5 inspector, 6 Run M1 / Run M2, 7 engine badge |
| 4b_workspace_inv1_inspector | 4.b | INV1 in the inspector (droop, catalogue entry, battery bank) |
| 4c_check_diagram | 4.c | Check area after M1 + M2: feasible, 16 pass, 3 not evaluated; results on the diagram, margins drawer |
| 4c_constraint_check | 4.c | M2 screen, feasible |
| 4c_check_infeasible_I7 | 4.c / 4.x.1 | Injection I7: line current limit 20.97 A (0.9 × LN1 current); LN1 violated, "Not feasible" |
| 4c_constraint_check_infeasible_I7 | 4.c / 4.x.1 | M2 screen of the same case |
| 4d_small_signal, 4d_sweep | 4.d | M4a and M3b results |
| 4e_stale_model, 4e_stale_check, 4e_stale_studies | 4.e | Injection I8 edit (L1 27.17 → 27.18 kW after M1): M1 stale, M2 blocked; "before" is 4c_check_diagram |
| 4f_invalid_input_inspector, 4f_invalid_input_run, 4f_invalid_input_check | 4.f | Injection I1 (L1 P = −1 kW): field error, M1 "Input needs fixing" |
| 4g_cable_sizing | 4.g | Cable and breaker sizing with the author's PUIL 2011 table file |
| 4h_battery | 4.h | Battery adequacy, state of charge over the profile day |
| 4i_report | 4.i | Report after "Run the whole example" |
| L3_run_history, L3_run_history_rerun | L.3 | Run history; M1 re-run gives "Reproduced" |
| L4_restore_offer | L.4 | Autosave restore offer on the start page (after leaving example mode) |
| L_* | L.1, L.2 | Every other screen; L_workspace_dark for the dark theme; L_home_examples for example mode |

Example mode is visible (title "Guided example …", the Example mode badge) on all shots except L4.
