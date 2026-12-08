# Figure list: app side of the skripsi

Status: ready-for-human

Drafted 2026-12-08. App-side figures only (the PSIM/validation figures already exist in `validation/figures/`). Each line: number (provisional), what it shows, where the content comes from, kind. Kinds: **D** = drawn diagram (draw.io/Visio, export EMF), **S** = app screenshot (real engine, light theme, EN or ID decided once for the whole book), **P** = plot from data (MATLAB, like the Bab 4 figures). Section numbers follow `structure.md`; map them to draft v3 when writing.

Rules for every screenshot: one design case for the whole book, **D2-LR** (decided 2026-12-08: stable, ζ_min 0.218, two inverters 75 + 50 kVA, every layer-1 case PASS after the time-step retest; Doc 13 §4, `SKRIPSI_M5_LAYER1_REFERENCE.md`), English UI (decided 2026-12-08), real engine with the badge visible, never the Fake Engine, same window width, crop to the area that the text discusses.

## Bab 3 (method)

| # | Figure | Source | Kind |
|---|---|---|---|
| 3.a | System context: user, browser app, local backend, engine, file storage (single-user, local) | `docs/04_architecture.md`, ADR-001/002/004/010 | D |
| 3.b | Layered architecture with the Engine Port seam; Fake Engine and real engine behind it | `docs/04_architecture.md`, ADR-008 | D |
| 3.c | Analysis request pipeline: canonicalise + hash → validation → size/time limits → dependency (stale M1) → engine → result record | structure.md A (3.7, B3); `services/` guarded outcome | D (flowchart) |
| 3.d | Data model: Project → buses, lines, inverters, loads, limits; catalogue entries; run record with hashes | `docs/03_glossary_contracts.md` | D (class/ER) |
| 3.e | Analysis types and their dependencies (M1 power flow → M2 constraint check → M3 small-signal/sweeps → M4 transient; CB, BA, RS app-side) | `docs/06_api.md`, Tabel 3.x analysis types | D |
| 3.f | Information architecture: four areas Model / Check / Studies / Report, their screens, the 18 routes; replaces the manuscript's stepper (Doc 14 D15) | `docs/07_ui_ia.md` §9, ADR-016 | D (site map) |
| 3.g | Diagram workspace anatomy, annotated: element list, SLD, inspector, results drawer, engine badge, area tabs | `/workspace/` | S + callouts |
| 3.h | Validation design: verification levels (tests, injections I1–I8, replay, Level-2 literature, PSIM layer 1/2, boundary test) as one evidence chain | structure.md B, Doc 13 | D |
| 3.i | App-side cable and breaker sizing flow (I_rated → method D in duct → correction → MCB/MCCB pick) | `docs/CABLE_BREAKER_SIZING_GUIDE.md`, ADR-014 | D (flowchart) |
| 3.j | Battery adequacy flow (bank = modules × module energy, power part, 24-point profile hour walk) | `docs/BESS_FEATURE_GUIDELINES.md`, ADR-015 | D (flowchart) |

Optional for Bab 3: SLD layout rule (radial placement, ADR-013) only if the text explains how the diagram is drawn.

## Bab 4 (results)

App verification (4.x.1) is mostly tables; these figures carry the "the app works on a real design" part.

| # | Figure | Source | Kind |
|---|---|---|---|
| 4.b | Case walkthrough 1, Model: the design in the workspace (SLD + inspector of one inverter) | `/workspace/` | S |
| 4.c | Case walkthrough 2, Check: results diagram with bus voltages/line loading and the margins drawer (D2-LR passes; if a flagged constraint is wanted, show it on D2H, INFEASIBLE on frequency, and say so in the caption) | Check area | S |
| 4.d | Case walkthrough 3, Studies: small-signal eigenvalue / ζ_min result and one 1D sweep chart | `/small-signal/`, `/sweep/` | S |
| 4.e | Stale-result blocking: an edit after M1 marks dependent results stale and blocks M2 (FR-38/40/93) | Screens row `step-6-blocked` | S (before/after pair) |
| 4.f | One refused request from the injection catalogue as the user sees it (error panel with reason) | I1–I8, pick one shown through the app | S |
| 4.g | Cable sizing result for the case (table + chosen MCB/MCCB) | `/cable-sizing/` | S |
| 4.h | Battery adequacy result for the case (hour walk chart, autonomy) | `/battery/` | S |
| 4.i | Report page (first page of the exported report) | `/report/` | S |

4.x.7 parametric study: the λ × k_m and k_X × k_m figures already exist (`km-lambda`, `bt-critical-km`); add only if missing: 1D sweep summary (variable → ζ_min) as **P** from `tools/parametric_1d.py` output, otherwise keep it a table as structure.md says.

## Lampiran (appendix)

| # | Figure | Kind |
|---|---|---|
| L.1 | Every screen once, grouped by area (Model: workspace, loads table, network table, catalogue; Check: constraint check, power flow; Studies: small-signal, sweep, sensitivity, scenarios, envelope, transient, sizing; Report: runs, report; about) | S, one per page or 2×2 |
| L.2 | Dark theme of the workspace (ADR-016 §3 quiet-panel rules) | S |
| L.3 | Run history and a replayed record showing REPRODUCED | S (`/runs/`) |
| L.4 | Example mode and autosave/restore prompt | S |
| L.6 | Sequence diagram of one analysis call (frontend → API → service → Engine Port → engine → record) | D |
| L.7 | Folder structure of the repository (backend, frontend, validation, tools) | D or tree listing |

## Not worth a figure (keep as table or text)

Coverage counts (145 / 140 / 5, decided 2026-12-08: table, not a chart), injection catalogue I1–I8, reproducibility counts (935 / 563), Level-2 literature errors, 1D sweep table, API endpoint list, ADR list. A table carries these better.

## Decisions (2026-12-08)

1. Walkthrough case: D2-LR.
2. Screenshots: English UI.
3. Coverage counts: table.

## Done (2026-12-08)

All screenshots (3.g incl. annotated, 4.b–4.i, L.1–L.4) are in `docs/figures/app/`, index in its README; script `tools/app_screenshots.py`. Not done yet: the drawn diagrams 3.a–3.f, 3.h–3.j, L.6, L.7.
