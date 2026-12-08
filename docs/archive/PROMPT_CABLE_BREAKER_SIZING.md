# Prompt for Claude Code: cable and breaker selection

Paste everything below the line into Claude Code, started in `Microgrid-Design-Tool` on the Windows laptop.

---

Next feature: **cable and breaker selection**, an overload-only rule-of-thumb selection of cable cross-section and breaker rated current for Lines and inverter output feeders, based on IEC 60364 / PUIL, with matching catalogue entries. It is a **thesis scope change pending my supervisor's approval**. It is built now behind a feature switch, as an application-side Python service, outside `mgengine` and the Engine Port.

## Environment
Same as before: Windows 11, `uv run --python 3.13 python tools\<name>.py`, no `npx` (use `frontend\node_modules\.bin\*`), long scripts written to files.

## Read first, in this order
1. `docs/CABLE_BREAKER_SIZING_GUIDE.md`: the whole guide. §0 decisions, §1 honesty rules, §3 method and §11 open points matter most.
2. `CLAUDE.md`, `docs/gate_log.md` (last 15 rows), `docs/14_alignment.md`, Doc 9 D-61 (catalogue), D-72, D-75, D-92.
3. `docs/03_glossary_contracts.md` §3, §3.9, §5.4, §6.3, §7; `docs/06_api.md`; `docs/07_ui_ia.md`; `docs/12_extensions.md` §3.3 (catalogue).
4. `docs/SLD_FEATURE_GUIDELINES.md` §A and `docs/UX_ANALYTICS_GUIDELINES.md` §1.

## Working rules
- **Never write a standard table value, correction factor, device step, I2 rule, voltage-drop limit, catalogue entry or clause number.** I supply them. For tests, use a clearly fictitious test table marked `TEST ONLY — not standard data`.
- The fixed note of guide §1.2 appears on every result, in the API payload and in the report.
- Never call this feature "sizing advice" or use the PS route; it is "Cable and breaker selection" at `/cable-breaker/`.
- With `MGAPP_FEATURE_SIZING` off, the app must behave exactly as today: every existing test passes unchanged.
- `mgengine` is untouched; the M1–M4 snapshot hash must not change because of sizing inputs.
- The Project file schema v2 and the new route are contract changes: record them with a Doc 9 entry (G6) and an ADR.
- Ask before any design decision that is not in the docs.
- Every work package ends as before: check, tests, frontend build, E2E on Chromium and Chrome (with the switch on and off), screenshots in `docs/design/cb-<step>-<date>/`, review note, gate-log row, commit and push to `tahap-1.5` with the Claude Co-Authored-By line. Then stop and wait for my confirmation.

## First step: CB-0 (documents only, no code)
Commit `docs/CABLE_BREAKER_SIZING_GUIDE.md` and this prompt file (`docs/PROMPT_CABLE_BREAKER_SIZING.md`). Then show me drafts of:
- the Doc 14 KONFLIK entry and Doc 9 D-100;
- ADR-014 (placement as an application service, feature switch, schema v2, method registry, why not the Engine Port);
- Doc 12 X10 with FR-105 – FR-114 (check the IDs are free), the Doc 3 schema v2 draft, the Doc 6 route, the Doc 7 screen and the Doc 11 rows;
- the guide's §11 open points, with your recommendation for each. Points 1 and 2 need my reading of the standards.

CB-1 starts only after I confirm CB-0.
