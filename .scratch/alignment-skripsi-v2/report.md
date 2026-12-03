# Code vs skripsi draft v2 (Bab 1–3): alignment report

Status: needs-info (waiting for the author's decisions in §B; nothing implemented)
Date: 2026-12-03. Brief: `BRIEF_APLIKASI_alignment_v2.md` (03-12-2026).
Code checked: branch `feat/base-catalogue-cable-on`, commit `d38fb1d` (2026-12-03). This is newer than the brief's `main e30c717` and `feat/cable-sizing 0476874`, and already holds BESS, catalogue and cable sizing, so the brief's stop rule ("code older than the laptop") does not apply.

**Limits of this check.** The draft files named in brief §1 (`claude/DRAF_BAB1-3_v2_*.md`, `OUTLINE_skripsi_v1.md`, `KONTEKS_TERKINI.md`, `STRESSTEST_BAB1-3_v1.md`, `validation_plan/*`) are **not on this disk** (Downloads, Documents, Desktop, OneDrive searched; only `DRAF_Bab4_v6.docx` found). So every row below checks the claim **as the brief states it**, not the draft text. Table numbers, Lampiran C–G contents and Tabel 3.9 I/O columns were not checked. Please provide the three draft parts and the outline if a line-by-line check is wanted.

Paths are repo-relative. Test counts are from `--collect-only` / `vitest list`. The full suites were not run in this session.

---

## A. §2 alignment table (24 items)

| # | Claim (brief §2) | Status | Evidence / difference |
|---|---|---|---|
| 1 | FastAPI + Pydantic; Next.js static export served by the same process; one Project store; stateless server, each request carries snapshot, parameters, solver config and the M1 RunRecord ref | SESUAI | `backend/src/mgapp/main.py:106-108` (StaticFiles mount), `frontend/next.config.*` `output: "export"`, `frontend/store/index.tsx`, `services/pipeline.py:53-60` (`AnalysisRequestBody`: project_snapshot, parameters, solver_config, depends_on, scenarios), ADR-010 |
| 2 | Synchronous execution with a time budget, no queue | SESUAI | `services/guard.py:3-5, 79-85` (worker thread + join(time_budget), abandon on overrun → UNAVAILABLE/TIMEOUT), ADR-007 |
| 3 | Engine Port: two operations (run, identity: version, commit, FAKE/REAL); only the Real adapter imports `mgengine`; among services only the guard imports the Port; import-linter + dependency-cruiser | SESUAI (wording note) | `engine_port/__init__.py:20-31`; `backend/pyproject.toml:58-108` (7 import-linter contracts, guard exception at :93-101); `frontend/.dependency-cruiser.cjs:6-47`. Note: the "only Real adapter imports `mgengine`" rule is enforced by a pytest static test, `tests/static/test_import_rules.py:109`, not by import-linter. |
| 4 | Allowed statuses per analysis; disallowed → UNAVAILABLE + ENGINE_ERROR | SESUAI (extra types) | `domain/enums.py:53-71` matches PS, M1, M2, M3a–d, M4a/b exactly; `services/guard.py:100-105`. Extra: app-side types CB, BA, RS each allow {FEASIBLE} + INPUT_INVALID/UNAVAILABLE (`enums.py:68-70`). RS (reactor sizing, ADR-017) may not be in the draft at all. |
| 5 | Contract suite, nine behaviours, on both adapters; Fake covers all six statuses and timeout, results marked FAKE | SESUAI | `tests/contract/suite.py:1` (C1–C9), `tests/contract/test_contract_suite.py:22` (`{"FAKE", "REAL"}`), `:45` every allowed outcome; Fake `delay_s` for timeout `adapters/fake_engine/engine.py:42,116`; FAKE warning `ENGINE_KIND_FAKE` (`components/StatusBanner.tsx:35`) |
| 6 | Pipeline order: validation + size limits → canonicalise + SHA-256 → M1 dependency check → engine call under budget | BERBEDA (minor) | `services/pipeline.py:172-186`: canonicalisation and hashing run **first**, before validation, "so every RunRecord carries the submitted input"; then validation `:210`, limits `:216`, dependency `:220-227`, app service `:228-262` or guarded engine call `:263-276`. The decision order is the same; only the hashing step moves. |
| 7 | Valid M1: FEASIBLE, same snapshot hash, same SHA-256 over status+payload; else UNAVAILABLE + DEPENDENCY_NOT_MET without an engine call; INFEASIBLE design may still run M3/M4 | SESUAI | `services/dependency.py:56-77` (reasons MISSING, NOT_FEASIBLE, ALTERED, STALE); `pipeline.py:220-227` returns before any call; `tests/api/test_dependency.py:62` (`test_fr_41_m3_m4_allowed_after_m2_infeasible`). Extra: CB depends on M2 (FEASIBLE or INFEASIBLE), `dependency.py:58-63`. |
| 8 | Every analysis outcome (incl. INPUT_INVALID, timeout) → HTTP 200 + RunRecord; 4xx only for transport 400/404/405/413/415; body limit 10 MiB | SESUAI | `api/error_mapper.py:21-33`, `api/routers/analyses.py:25-35,72`, `main.py:96-97`; `services/limits.py:21` (`body_limit_mib = 10`); `domain/run_record.py:39-43` |
| 9 | RunRecord built by the app for every request; 17 fields; exact input, settings, engine identity, result, input and result hashes; fixed number-writing rule in canonicalisation | SESUAI | `domain/run_record.py:14-36`: identity 4 + input 7 + engine 3 + result 2 + replay 1 = **17**; `services/canonical.py`; Doc 3 §7 "17 fields, manuscript Tabel D.2" |
| 10 | Re-run → new RunRecord; REPRODUCED if status and result hash equal, else DIFFERS + list; imported record unchanged | SESUAI | `services/rerun.py:1-7, 27-52` (exact, no tolerance, Doc 9 A-25) |
| 11 | Contract units kV LL, kW, kvar, Ω/km, Hz, degrees, p.u.; engine SI per phase; conversion in the Real adapter | SESUAI | `adapters/real_engine/convert.py:1-33` (only place for √3 and 2π), `domain/entities.py:31-32,67,78-79,90` |
| 12 | Time budget 30 s; sweep cap 1 000; margin warning 0.05; λ_c per-point cap 50; M4b duration 60 s; replace with measured values (WP 1.4.3 / 1.7.1) | SESUAI (values) — see note | `services/limits.py:18-25`. Measured: D-54 K80 (2026-11-02, mgengine 0.3.0): worst PS 0.012 s, M1 0.014 s, M2 0.39 s, user kept 30 s; D-67 K136 (2026-11-03, mgengine 0.4.0): M3b 1 000 pts 1.45 s (5.3 s with M4a per point), λ_c 50 pts 18.6 s, M3d 891 pts 1.6 s, M4a 0.016 s, M4b 20 s simulated 2.56 s. **Note:** the engine is now 0.5.0 (`engine/pyproject.toml:3`); both measurements predate it, and A-01 says "revisit when M3/M4 join the Real adapter", which has happened. |
| 13 | Eight-step stepper; FAKE/REAL badge on every screen | BERBEDA (recorded decision) | Stepper removed: Doc 14 D15 (`docs/14_alignment.md:88`, KONFLIK user-decided 2026-11-14, ADR-016 option B); the workspace areas Model / Check / Studies / Report replace it (`frontend/components/AreaNav.tsx:4-5`). Badge: SESUAI, `components/AppShell.tsx:62,85`. **Manuscript change needed.** |
| 14 | M1 button always enabled (bad input → INPUT_INVALID + RunRecord); M2 and further analyses disabled until a valid M1; edits after M1 make results stale | SESUAI | `app/power-flow/page.tsx:57` (disabled only while busy); `app/constraint-check/page.tsx:92` and `components/Further.tsx:178` (`fresh !== "current"`); staleness `components/AreaNav.tsx:66-95`. Extra: further-study Run also waits until its form is complete (`Further.tsx:173-178`). |
| 15 | Display route per status; M1 banner "titik operasi ditemukan" | SESUAI (one wording difference) | `components/status-text.ts:61-110`. INPUT_INVALID → "Fix the listed fields"; SOLVER_FAILED → "Check Inverter and Line data" (:74); INFEASIBLE → "Change the element named first" (:68); UNAVAILABLE → retry / re-run M1 (:86-105). **Difference:** PHYSICALLY_INADMISSIBLE says "Review loads, ratings and impedances" (`status-text.ts:80`), not "inverter and line data". Banner ID text "Aliran daya selesai: titik operasi ditemukan…" (`components/lang/id-shell.ts:172`). |
| 16 | Indicator panel r_τ, κ, r_in, ε_X on M1, M4a, M4b and report; no client recalculation; raw values with label **"keabsahan belum dikalibrasi"**, no colour; not-evaluated shows a reason; r_in only with τ_in; r_τ and κ undefined without line R | BERBEDA (label only) | Label is "threshold not yet calibrated" / ID "**ambang** belum dikalibrasi": `components/IndicatorPanel.tsx:76`, `components/lang/id-pages.ts:162`, `components/lang/id-model.ts:108`, `components/kpi.ts:35`, `components/sld/buildSldModel.ts:153`; glossary says "Ambangnya dikalibrasi pada tahap 1.6" (`components/glossary.ts:55-70`). Rest SESUAI: used on `app/power-flow`, `small-signal`, `transient`, `report` pages; reads engine output only (`IndicatorPanel.tsx:32-50`); no colour; reasons from engine `engine/src/mgengine/m4.py:202-216` ("tau_in not given", "line without resistance: T_l undefined"). Note: on study screens the panel is folded in a `<details>` (D-126, `IndicatorPanel.tsx:97-102`). → P6. |
| 17 | Report: verdict, limiting constraints, margins, A1–A6 checklist (A2, A5, A6 by construction; A1, A2, A4 by indicator; A3 by user + sweep), RunRecord hashes, warnings | BERBEDA (warnings) | SESUAI for verdict `app/report/page.tsx:152-170`, limiting constraints `:174-185`, margins `:190`, A1–A6 `:44-49` (handling text matches the brief), hashes `:269-295`, cable caveat `components/CableReport.tsx:43`. **Not found:** a list of the RunRecords' result warnings (no `.warnings` use in `app/report/`; warnings appear only in each screen's status banner details, `StatusBanner.tsx:80`). |
| 18 | Modules PS, M1, M2, M3a–d, M4a (eigen + participation factors), M4b (LSODA, rtol 1e-8); Q-sharing error and ε_X leave M1 as metrics and do not affect the M2 verdict | SESUAI | `engine/src/mgengine/{ps,m1,m2,m3,m4,m4b}.py`; `m4b.py:3,24,241` (LSODA, `RTOL = 1e-8`); `m4.py:184-185` participation; `results.py:4,38-63` (sharing, `epsilon_x_ratio`, derived output). Tabel 3.9 I/O columns not checked (draft not available). |
| 19 | Derived outputs: per-point stability metrics; 24-h profile run (24 independent M1, loads scaled uniformly); static N−1 (one M3c scenario per removed inverter, ≥ 2 inverters) | SESUAI (wording note) | Per-point metrics `domain/enums.py:195` (`ZETA_MIN`, `RE_LAMBDA_DOM`, `INDICATORS`); N−1 `app/scenarios/page.tsx:188-190`. **Note:** the 24-h profile run is **one M3b request** on axis `LOAD_PROFILE_HOUR` (`adapters/real_engine/convert.py:135-146`, D-113): 24 independent points in one RunRecord, not 24 separate M1 RunRecords. B3 is what sends 24 M1 requests (item 22). |
| 20 | Supporting checks computed by the app service from M1/M2; never change verdict, limiting constraints or M2 margins | SESUAI (one exception) | CB and BA are separate analysis types with their own RunRecord, run in place of the engine call (`pipeline.py:94-106, 226-262`); they never write an M2 record. **Exception:** B1 (module series/parallel hint) is computed **in the client**, `frontend/components/battery.ts:39` (`moduleHint`), not by an app service. |
| 21 | No defaults: an empty parameter → "not evaluated", not zero, not a default | SESUAI | `services/cable_sizing/method.py:40` ("no defaults"); `services/battery/power.py:43-49` (reasons instead of values); BESS guideline R4 (η_dc = 1 default dropped, D-59 K105); Doc 9 D-54 K84 |
| 22 | BESS B1–B3: B1 fits / does not fit / unknown; B2 adequate / short (negative inverter power → not evaluated); B3 depleted / not depleted + final SoC; SoC post-processing only, not in M1; B3 calls 24 M1 through the Engine Port | SESUAI (B1 placement, see 20) | B1 verdicts fit / no-fit / unknown in `frontend/components/battery.ts` (tests `battery.test.ts:9-21`); B2 OK / SHORT / NOT_EVALUATED, negative power → reason "inverter absorbs power" (`services/battery/power.py:48-53`); B3 DEPLETED / NOT_DEPLETED (`services/battery/autonomy.py`); 24 M1 through the guard (`services/battery/service.py:71-87`, `pipeline.py:231-250`). |
| 23 | Cable/breaker: from M2, no Engine Port; I_B = I_ℓ(1+m_line); MCB (IEC 60898-1) if I_n ≤ 63 A, MCCB (IEC 60947-2) above; PUIL 433.1; methods B1, A1, C, D; **no PUIL or vendor tables in the app**, user enters k₂, rated-current series and KHA tables with source; fixed GFM fault-current warning on screen and in report; reactance not checked | BERBEDA (two details) | SESUAI: depends on M2 (`dependency.py:58-63`), CB lambda gets no engine run (`pipeline.py:96-98`); I_B = `current_a * (1 + line_margin_ratio)` (`engine/src/mgengine/m2.py:274`, read at `cable_sizing/service.py:102`); CB.2 1.45 (PUIL 433.1) `method.py:28`; tables not in git (`.gitignore:19-20`, loaded file `data/private/cable_tables.json`); fixed caveat `cable_sizing/service.py:23-26`, shown at `app/cable-sizing/page.tsx:330-332` and `components/CableReport.tsx:43`; only R is checked (CB.4/CB.5). **Differences:** (a) the MCB/MCCB split is **not a fixed 63 A**: it is the user-entered `max_in_a` of the MCB class in the table file (`cable_sizing/tables.py:58`, `method.py:210-245`), and a current with no MCB step ≥ I_B also falls through to MCCB (D-101 K273); (b) method "D" is `D_DUCT` (`tables.py:18`). Extra: inverter feeders are sized from inverter rated current (`service.py:117`). |
| 24 | Seven 1D sweeps (λ 81, k_m 9, k_n 9, τ 8, k_R 6, V* 8, k_S 11) + one 2D λ×k_m (729) = 861 points on D2 via the local API, REAL engine; RunRecords stored as is; same hashes on repeat | BELUM ADA | No study script in `tools/` or `validation/`. The app can express the sweeps: M3b/M3d axes `LOAD_SCALE`, `PARAMETER`, `SCALE_FACTOR` (`services/validation.py:300-318`, `convert.py:135-144`). Arithmetic checks: 81+9+9+8+6+8+11 = 132, +729 = 861; each request ≤ sweep cap 1 000. **Open:** which D2 (catalogue D2 is small-signal UNSTABLE, D-118; D2-LR is the stable counterpart, `docs/13_psim_modeling.md:81`) and how k_R, V*, k_S map to contract fields. → P7. |

Summary: 16 SESUAI (5 of them with a wording or extra-feature note), 7 BERBEDA (6, 13, 15, 16, 17, 20, 23), 1 BELUM ADA (24).

---

## B. Differences that need the author's decision

"Code" = change the app; "Naskah" = change the manuscript (for the writing session). My recommendation is in the last column; nothing has been changed.

| # | Item | Difference | Options | Recommendation |
|---|---|---|---|---|
| B1 | 16 / P6 | Label "threshold not yet calibrated" / "ambang belum dikalibrasi" (5 places + glossary) | Code: ID "keabsahan belum dikalibrasi", EN wording to choose (e.g. "validity not yet calibrated"); glossary "Ambangnya…" → "rentang keberlakuan…" | Code (already decided in brief P6). **Need:** the English text, and whether the glossary "ambang" sentences change too. |
| B2 | 13 | Stepper removed (Doc 14 D15) | Naskah only | Naskah: 3.5.5/3.7.5/3.8.1 describe the workspace areas; badge stays. |
| B3 | 6 | Hashing happens before validation | Code: move hashing (breaks "every RunRecord carries the input") / Naskah: say "canonicalise + hash first, so every RunRecord carries the submitted input; then validation, limits, dependency, engine" | Naskah. |
| B4 | 23a | MCB/MCCB threshold is user-entered, not fixed 63 A | Code: hard-code 63 A (adds a value the app was designed not to carry) / Naskah: "threshold from the user's device table (63 A in the tables used)" | Naskah (keeps "no built-in data"). |
| B5 | 23b | Method "D" is `D_DUCT` | Naskah: "D (in duct)" | Naskah. |
| B6 | 20, 22 | B1 hint computed in the client | Code: move `moduleHint` into the BA service / Naskah: "B1 is a client-side hint from PS nominal energy" | Ask author; the code move is small but changes the BA payload and contract (G6). |
| B7 | 19 | 24-h profile = one M3b over `LOAD_PROFILE_HOUR`, not 24 M1 RunRecords | Naskah: "one M3b request with 24 independent points" | Naskah. |
| B8 | 17 | Report has no list of result warnings | Code: add a "Warnings" section listing each shown RunRecord's `result.warnings` / Naskah: drop "peringatan" from the list | Code (small, `app/report/page.tsx` + one E2E assert). |
| B9 | 15 | PHYSICALLY_INADMISSIBLE hint: "loads, ratings and impedances" | Code: "Check Inverter and Line data" / Naskah: follow the code | Ask author (either is one line). |
| B10 | 12 | Measured values predate mgengine 0.5.0; A-01 "revisit when M3/M4 join" still open | Re-measure in P4 on the evidence tag; author decides if 30 s stays | Re-measure (P4), then decide. |
| B11 | 24 / P7 | "D2" is ambiguous (catalogue D2 unstable; D2-LR stable); k_R, V*, k_S definitions and grids not in the repo | Author supplies design id and, per sweep, the contract field and grid | **Blocking for P7.** |
| B12 | P1 | I3 (extreme n_q → PHYSICALLY_INADMISSIBLE) has no trigger; the only engine case uses v_set < 0 (`engine/tests/test_m1.py:102-106`), which stage-1 validation rejects as INPUT_INVALID, so it may be unreachable through the API | Author gives the n_q value (searched on REAL before committing) or accepts I3 at engine level only | **Blocking for I3 only.** |
| B13 | P3 | Brief names `mgval`; the repo's offline package is `validation/m5` | Naskah uses `validation/m5` (or rename the package) | Naskah. |
| B14 | §5 | Counts differ from the draft (see §D): FR 128 vs 116, endpoints 19 vs 17, ADR 17 vs 14, Doc 4 components 18 (code 20) | Naskah after the evidence tag (P10) | Naskah. |
| B15 | 4 | App-side types CB, BA, RS and their statuses; RS may be missing from the draft | Naskah: add CB/BA/RS rows or state "app-side checks" | Naskah (check draft 3.7.3 table). |
| B16 | 3 | `mgengine` import rule is a pytest test, not import-linter | Naskah wording | Naskah. |

---

## C. Implementation plan P1–P10 (not started; needs approval)

Order: quick label first, then tests that produce Bab 4 evidence, then the study, then the tag. Tests first in each (TDD); new tests carry FR/NFR or I-ids so the coverage matrix (P5) picks them up.

| Order | P | What | Files touched | New tests | Depends on |
|---|---|---|---|---|---|
| 1 | P6 | Label → "keabsahan belum dikalibrasi" (ID) + chosen EN text; "ambang" → "rentang keberlakuan" where it names the indicator's range | `components/IndicatorPanel.tsx:76`, `kpi.ts:35`, `sld/buildSldModel.ts:153`, `lang/id-pages.ts:162`, `lang/id-model.ts:108`, `glossary.ts:55-70`; register entry D-127 | update `components/*.test.ts` and `tests/e2e/test_indicators.py` asserts on the caption | B1 |
| 2 | P1 | Injection catalogue I1–I8 as a REAL regression; parameters committed in their own commit **before** the first run; pass = exact status + limiting constraints | new `tests/fixtures/injection/I1…I8.json`, new `tests/injection/test_injection_catalogue.py` (REAL via the `real` fixture of `tests/api/conftest.py`), `tools/test.py` (new seam `injection`) | 8 parametrised cases `test_i1…i8` | B12 (I3), Tabel 3.13 values from the author |
| 3 | P2 | (a) provenance: every Bab 4 number linked to RunRecord id + engine version → an evidence manifest `validation/evidence/manifest.json` checked by a test that each listed record exists and is REAL; (b) consistency: M2 on stale M1 on REAL = I8 (reuse P1 case, extend `tests/api/test_dependency.py:40` to REAL); (c) change impact: script that replays archived RunRecords through `/api/run-records/rerun` and writes REPRODUCED/DIFFERS per record | new `tools/replay_archive.py`, `validation/evidence/`, `tests/reproducibility/test_replay_archive.py` | manifest test, replay-on-same-machine test | P1; a second computer for (c) cross-machine run (manual) |
| 4 | P5 | Requirement → test matrix generated from test names / id markers; requirements without a test listed | extend `tests/static/test_id_coverage.py` logic into `tools/coverage_matrix.py` (writes `docs/regression/coverage_matrix.md`); seam-6 test stays the gate | test that the generator lists every FR/NFR and flags the 5 recorded exceptions | none (can run in parallel with 2–3) |
| 5 | P4 | Run-time log: M1, M2, M4a on the reference design and sweep wall times, archived | extend `tools/measure_time.py` to M4a and to one M3b sweep, output to `docs/regression/<date>/timing.json` | none (tool); one smoke test that the tool writes the file | B10 |
| 6 | P3 | Numeric tolerance comparer in the offline package (not in the app): on hash mismatch, max abs/rel difference per quantity | new `validation/m5/tolerance.py` (+ CLI in `m5/__main__.py`); app `rerun.py` unchanged | `validation/tests/test_tolerance.py` (identical → 0, perturbed → known max) | B13 |
| 7 | P7 | 861-point study script: 7 × M3b + 1 × M3d through the local API on REAL; store RunRecords as returned; rerun once and assert equal hashes; no "best design" rule, no λ×k_S or k_m×τ 2D sweeps | new `tools/parametric_study.py`, output `validation/records/parametric/` (git-ignored like other records) | test of the request builder: 8 requests, point counts sum to 861, each ≤ sweep cap | **B11** |
| 8 | P8 | Confirm #20–#23 by test: no defaults, M2 verdict untouched after CB/BA, no bundled tables, caveat always present | `tests/api/test_cable_sizing.py`, `tests/api/test_battery.py` (asserts only; code already conforms except B6/B4 decisions) | `test_cb_does_not_change_m2_record`, `test_no_table_file_in_repo`, `test_caveat_text_fixed` | B4, B6 |
| 9 | P9 | PSIM input sheet from RunRecord + hash-locked tolerance policy **already exist** (`validation/m5/sheet.py`, `policy_v2.json` + `.sha256`). Missing: invalidate evidence when the engine changes after the evidence tag | `validation/m5/sheet.py` / `compare.py`: refuse or flag a record whose `engine_git_commit` differs from the tag's engine commit | `validation/tests/test_engine_lock.py` | P10 tag exists |
| 10 | P10 | Evidence release tag (only `v0.1.0-rc1` exists) + full regression archived; then re-read every §5 number | `docs/gate_log.md`, `docs/regression/<date>/`, git tag (author creates/pushes) | full `tools/test.py` + `e2e` run logged | all above |

Not planned (brief §3 "Tidak diterapkan"): SUS, auto-optimisation, X(ω) in the Jacobian, dynamic network, ZIP loads, current limiter, short-circuit/coordination, tolerant replay in the app.

---

## D. §5 numbers read from the code (commit d38fb1d, no evidence tag yet)

| Quantity | Draft | Code / docs now | Source |
|---|---|---|---|
| Functional requirements | 38 Must / 45 Should / 33 Could = 116 | **38 Must / 45 Should / 45 Could = 128** (PRD 60: 38/21/1; Doc 12: 68 unique: 0/24/44) | `docs/02_prd.md`, `docs/12_extensions.md` (FR-61…FR-127) |
| Non-functional requirements | 18 | 18 | `docs/02_prd.md` |
| Documentation requirements | 9 | 9 | `docs/02_prd.md` §4 |
| API endpoints | 17 | **19** (12 `POST /api/analyses/{PS,M1,M2,M3a–d,M4a,M4b,CB,BA,RS}` + health, meta, projects/validate, projects/import, catalogs/import, run-records/verify, run-records/rerun) | `backend/openapi/openapi.json` |
| Screens | 19 | 19 screen ids in Doc 7 (S-01…S-17, S-19, S-20; no S-18); **21** routes in `frontend/app/` (excl. `dev`) | `docs/07_ui_ia.md`, `frontend/app/*/page.tsx` |
| Architecture decisions | 14 (last four rows empty) | **17 ADRs**; the four "empty" rows exist: ADR-011 styling, ADR-012 Carbon, ADR-013 SLD layout, ADR-014 app-side cable sizing; plus ADR-015 battery, ADR-016 workspace, ADR-017 reactor + R_s | `docs/05_adr/` |
| RunRecord fields | 17 | 17 | `domain/run_record.py:14-36` |
| Local process components (Gambar 3.5b) | ? | Doc 4 lists **18**; code also has a reactor sizing service and a catalogue service not in Doc 4's list (20) | `docs/04_architecture.md`, `services/reactor_sizing/`, `services/catalog.py` |
| Contract entities (Lampiran D) | ? | Doc 3 §3: 10 (Project, Bus, Line, Load, LoadProfile, Inverter, DesignConstraints, SizingAdvice, SizingCheck, Scenario) + Engine Port types AnalysisRequest, AnalysisResult, LimitingConstraint + RunRecord; code adds BatteryBank and 9 catalogue classes | `docs/03_glossary_contracts.md`, `domain/{entities,contract,battery,catalog}.py` |
| Tests per seam (collected, not run) | log 09-11: engine 53, Python 514, client 101, E2E 69 | engine **55**, Python app **644** (static, contract, api, reproducibility, project_file), offline validation **17**, client **149**, E2E **87** | `--collect-only`, `npx vitest list` |
| Control values | §2 #12 | 30 s / 1 000 / 0.05 / 50 / 60 s; measured values see A #12 (pre-0.5.0) | `services/limits.py:18-25`, Doc 9 D-54 K80, D-67 K136 |
| Python | ? | 3.13.15 (requires `>=3.13,<3.14`) | `backend/pyproject.toml:5` |
| Libraries (lock) | ? | fastapi 0.162.0, pydantic 2.14.2, uvicorn 0.54.0, numpy 2.5.4, scipy 1.18.1 | `backend/uv.lock` |
| Frontend | ? | Node v26.7.0 (this machine), Next 16.4.3, React 19.3.1, TypeScript 5.9.3, @carbon/react 1.119.0 | `frontend/package.json` |
| Versions | ? | app 0.1.0, mgengine 0.5.0 | `backend/pyproject.toml:3`, `engine/pyproject.toml:3` |
| Commit / tag | ? | `d38fb1d` (2026-12-03, branch `feat/base-catalogue-cable-on`); only tag `v0.1.0-rc1`; **no evidence tag yet** | `git tag` |

All §5 numbers must be re-read at the evidence tag (P10).

---

## E. Manuscript change list (for the writing session; do not edit here)

1. 3.5.5 / 3.7.5 / 3.8.1: stepper → workspace areas (B2).
2. 3.7.4 pipeline order: hashing first (B3).
3. 3.7.3 status table: add CB, BA, RS rows if kept (B15); mgengine import rule enforced by a static test (B16).
4. 3.8.2 / Lampiran F: MCB/MCCB threshold from user table (B4); "D (in duct)" (B5); B1 in client if not moved (B6).
5. 3.6 / Lampiran F.1: 24-h profile as one M3b (B7).
6. 3.10.1 / P3: `validation/m5`, not `mgval` (B13).
7. §5 counts after the evidence tag (B14), using table D.
