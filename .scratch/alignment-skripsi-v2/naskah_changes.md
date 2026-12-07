# Manuscript change list (for the writing session)

Status: ready-for-human

Decided 2026-12-07 (D-145): every item below changes the manuscript only; the code stays as it is. Section numbers are those of draft v2/v3 Bab 3–4 as named in `report.md`; check them against v3 while writing. No values here are new: each comes from the code or the register entry named.

| # | Where | Change |
|---|---|---|
| B2 | 3.5.5, 3.7.5, 3.8.1 | No eight-step stepper. Describe the workspace areas Model / Check / Studies / Report, with the area's screens in a row under the header tabs (Doc 14 D15, ADR-016 option B). The FAKE/REAL badge stays on every screen. See also `.scratch/ui-redesign/thesis-notes.md`. |
| B3 | Pipeline order (3.7) | "The input is canonicalised and hashed first, so every RunRecord carries the submitted input; then come validation and size limits, the M1 dependency check, and the engine call under the time limit" (`services/pipeline.py`). The order of decisions is unchanged. |
| B4 | Cable/breaker (3.x, item 23) | The MCB/MCCB split is the `max_in_a` of the MCB class in the user's device table (63 A in the tables used), not a fixed 63 A built into the app. A current with no MCB step ≥ I_B also goes to MCCB (D-101 K273). Keeps "no built-in data". |
| B5 | Cable/breaker methods | Method D is written "D (in duct)" (`D_DUCT`). |
| B7 | Derived outputs (item 19) | The 24-h profile run is one M3b request on axis `LOAD_PROFILE_HOUR` with 24 independent points in one RunRecord, not 24 separate M1 RunRecords. B3 (battery autonomy) is what sends 24 M1 requests. |
| B10 | Time limit (item 12) | 30 s stays (closed). On mgengine 0.5.0 the slowest single app request is M2, about 0.45 s (D-127 K402, `docs/regression/2026-12-03/timing.json`). The offline M5 tools raise the limit to 900 s for unstable M4b runs that continue until the network is lost (D-141 K465). |
| B13 | Offline validation package | The package is `validation/m5`, not `mgval`. |
| B14 | §5 counts | Recount after the evidence tag (P10): requirements, endpoints, ADRs, Doc 4 components. The draft's numbers (FR 116, endpoints 17, ADR 14, components 18) are out of date (report §D). |
| B15 | Analysis types table (3.7.3) | Add the app-side types CB (cable/breaker), BA (battery adequacy) and RS (reactor sizing), each allowing FEASIBLE plus INPUT_INVALID/UNAVAILABLE; or say "app-side checks" in one line. RS may be missing from the draft entirely (ADR-017). |
| B16 | Import rule (3.x, item 3) | The rule "only the Real adapter imports `mgengine`" is enforced by a pytest static test (`tests/static/test_import_rules.py`), not by import-linter. The other layering rules are import-linter contracts. |
| I3 | Tabel 3.13, row I3 | Replace [PERLU DATA] with: "PHYSICALLY_INADMISSIBLE at engine level (`engine/tests/test_m1.py`, v_set < 0); through the app the input is stopped earlier by stage-1 validation as INPUT_INVALID." |
| I2 | Tabel 3.13, row I2 | Parameters: D2-LR, every load × 2·λ_s = 28.4875 (λ_s = 14.24375 from M2 on D2-LR); M1 returns SOLVER_FAILED (MAX_ITERATIONS_REACHED). λ_s is the solution-existence limit, not λ_c = 2.275. |
| Tabel 3.13 note | Under the table | Replace [PERLU DATA] with: the parameters of every case are in `tests/fixtures/injection/catalogue.json`, committed (7f2f4e8) before the first run; base D2-LR with empty design limits; result: 7 of 7 app-level cases pass on the first run (0d7d2ff). |
| Reproducibility | Bab 4 | 935 archived RunRecords replayed on the same computer (engine 972e41e): 933 REPRODUCED under 30 s; the 2 BTL2 SM-01 records REPRODUCED under the 900 s limit they were made with (`docs/regression/2026-12-07/`). Cross-machine replay: limitation, unless it is run (procedure `docs/agents/second-computer-replay.md`). |
| Evidence | Bab 4 | Every cited result links to a committed REAL RunRecord through `validation/evidence/manifest.json` (482 records; one engine source tree behind all). |
| A1 diagnostic (D-146) | 3.10.3 / 4.4 / 4.7 | Boundary test: the engine is optimistic on the reactor axis (PSIM critical k_X about 0.40 against 0.32). An offline diagnostic with line-inductor dynamics (Pogaku [26]; test-only, the model is unchanged) reproduces PSIM at the five boundary points within 0.23 s⁻¹. Under the rule frozen before the run the cause is formally "not attributed" (nominal point 0.05 outside the band, explained post-hoc by fit bias, disclosed); the BT-6/BT-7 pre-registered predictions decide. 4.7: A1 limits the engine's accuracy near weakly damped boundaries with small reactors; the r_τ indicator is low exactly there. |
