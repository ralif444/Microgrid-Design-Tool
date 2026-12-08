# Guide: cable and overcurrent-device selection (rule of thumb, overload only)

> **Superseded** by `docs/CABLE_BREAKER_FEATURE_GUIDELINES.md` and Doc 9 D-114 and D-117. The supervisor approved the feature on 2026-11-19, and the flag is `MGAPP_FEATURE_CABLE_SIZING` (on by default).

> Standalone feature guide and PRD for Claude Code. Written 2026-11-07 against `tahap-1.5` at commit `de5792c` (example mode EX-0 – EX-7 done). Decisions come from a design session with the owner (§0). Source of truth stays `Seminar.pdf`; this feature is a **scope change, approved by the supervisor on 2026-11-19 (D-117)** and is recorded as KONFLIK in Doc 14 (§1).
> Companion files: `docs/UX_ANALYTICS_GUIDELINES.md` §1 (hard rules), `docs/SLD_FEATURE_GUIDELINES.md` (v2), `docs/EXAMPLE_MODE_PRD.md`, `docs/VISUAL_DESIGN_GUIDELINES.md`, ADR-012, ADR-013.

## Ringkasan

Fitur ini menambahkan pemilihan penampang kabel dan arus pengenal pengaman arus lebih (MCB/MCCB) secara otomatis sebagai aturan praktis, tanpa studi koordinasi proteksi. Metode versi pertama hanya memeriksa beban lebih menurut kondisi koordinasi IEC 60364-4-43 (Ib ≤ In ≤ Iz dan syarat arus trip konvensional). Arus gangguan, kapasitas pemutusan, dan selektivitas tidak diperiksa. Karena proteksi berada di luar cakupan naskah, fitur ini merupakan perubahan cakupan yang menunggu persetujuan pembimbing. Fitur dibangun di balik sakelar fitur, dihitung oleh layanan Python di sisi aplikasi (bukan di mesin dan bukan di peramban), dan setiap hasil menyebut metode serta versinya agar metode khusus sistem terisolasi dapat ditambahkan kemudian. Tabel standar dan data katalog diisi sendiri oleh pemilik dari dokumen asli; Claude Code tidak boleh mengisinya.

## 0. Decisions (owner, 2026-11-07)

| # | Decision |
|---|---|
| S1 | **Thesis scope change**, approved by the supervisor on 2026-11-19 (D-117); KONFLIK in Doc 14. Built so more methods can be added later. |
| S2 | Built **now, before stage 1.6**, behind the feature switch `MGAPP_FEATURE_CABLE_SIZING` (on by default; `=0` turns it off). Off = no screen, no API route, no report section, no SLD symbols, no schema-v2 fields in the UI. |
| S3 | **Overload only.** No fault current, breaking capacity, selectivity or conductor short-circuit withstand. |
| S4 | **Application-side Python service** in `backend/src/mgapp/services/` — not `mgengine`, not behind the Engine Port, no Fake profile. The browser only displays. Results are stored as a record with input and output hashes (§6). |
| S5 | **Method registry.** Every result names `method_id` and `method_version`. v1 = `IEC60364_OVERLOAD`, labelled "grid-practice overload rule". Islanded-specific methods come later (§12). |
| S6 | Ib for Lines = M2 `sizing_check.per_line[].required_current_a` of the current M2 (Doc 3 §3.9). Ib for inverter output feeders = rated current from `rated_kva` and the nominal line-to-line voltage. |
| S7 | Circuits: **Lines + inverter output feeders.** No load feeders. Neutral and PE conductors out of scope (balanced three-phase, A6), stated in the output. |
| S8 | **One-shot advice.** The user applies a chosen cable (catalogue pick or Scenario) and re-runs M1/M2 manually. No automatic iteration. |
| S9 | Voltage drop: Lines use M1/M2 bus voltages (no extra formula). Inverter feeders get a %-drop check against a **user-entered** limit (no default). |
| S10 | Ampacity source: **standard tables entered by the owner** (IEC 60364-5-52 / PUIL KHA) in a versioned table file, each row citing its source table; catalogue datasheet ampacity is shown as a cross-check. |
| S11 | Inputs: one **installation profile** per Project plus per-circuit overrides; ambient temperature has no default. Contract change: Project file schema v2 with forward migration. |
| S12 | Device standard chosen by the user (IEC 60898-1 or IEC 60947-2) in the profile, per-circuit override; In = smallest step ≥ Ib from that standard's step list (entered by the owner). |
| S13 | Ib above the largest table size → status INFEASIBLE, reason "no single cable fits". Parallel conductors are a later method. |
| S14 | Catalogue gains a `BREAKER` kind; matching CONDUCTOR and BREAKER entries are listed. A separate example catalogue file is filled by the owner from real datasheets and labelled "example, verify before use". |
| S15 | New screen under **Further analyses**; the 8-step stepper is unchanged. |
| S16 | SLD: a breaker symbol on each sized circuit after a sizing run, without a per-symbol label; In and cable size in the tooltip; legend entry "Circuit breaker (sizing result)". Report gets a sizing section. |
| S17 | Validation: hand calculation on D1/D2, plus comparison with ETAP cable sizing (BAB IV). |

## 1. Scope position and honesty rules

1. Record in Doc 14: KONFLIK "scope change pending supervisor approval: cable and overcurrent-device selection (overload only) added while the manuscript lists protection and short circuit out of scope". Record in Doc 9 (D-100) with S1–S17.
2. The feature never claims protection adequacy. Every result screen, the report section and the API payload carry the fixed note: **"Overload selection only. Fault current, breaking capacity and selectivity are not checked. Inverter-fed fault currents are limited by the inverter and may not trip a standard breaker; check with the inverter datasheet and a protection study."**
3. v1 is labelled as the **grid-practice** rule. It must not be described as validated for islanded inverter-fed systems.
4. **Nothing invented.** No standard table value, correction factor, In step, voltage-drop limit, catalogue entry or clause number is written by Claude Code. Missing data → status UNAVAILABLE or INPUT_INVALID with a reason naming what is missing.
5. Standards are named without clause, table or figure numbers until the owner has checked them; the table file carries the owner's citations.
6. **Terminology:** the PS screen `/sizing/` is "Sizing advice" (*saran kapasitas awal*) and M2 has *penentuan kapasitas awal*. This feature is called **"Cable and breaker selection"** (*pemilihan kabel dan pengaman*) everywhere, route `/cable-breaker/`, so the locked terms are never mixed.

## 2. Standards the owner will supply (verify every item)

| Standard | Used for | Needed by |
|---|---|---|
| IEC 60364-4-43 | Overload coordination conditions | v1 |
| IEC 60364-5-52 | Current-carrying capacity tables, installation methods, correction factors, voltage-drop guidance | v1 |
| PUIL 2011 (SNI 0225:2011) + Amd. 1:2020 | Indonesian adoption; KHA tables | v1 |
| IEC 60228 | Standard cross-section steps, maximum conductor resistance | v1 |
| IEC 60898-1 | MCB rated-current steps, conventional tripping current | v1 |
| IEC 60947-2 | MCCB/ACB rated-current steps, conventional tripping current | v1 |
| IEC 60502-1 | LV cable construction (insulation, conductor material) for catalogue fields | v1 (catalogue) |
| IEC 60287-1-1 | Current-rating calculation basis | optional |
| IEC TS 62898-1, IEC TS 62898-3-1 | Microgrid planning; microgrid protection incl. islanded operation | later (islanded review) |
| IEEE 835 | IEEE ampacity tables (alternative source) | optional |
| IEEE 1547-2018 | Inverter-based DER fault behaviour | later (islanded review) |
| IEEE 3004.5 | LV circuit-breaker application practice | supporting |
| IEEE 242 | Conductor protection practice (older) | optional |

Not used: IEC 60909, IEEE 1584 (no fault calculation in v1). NEC 125 % rules are NFPA 70, not IEEE, and must not be called IEEE.

## 3. Method v1: `IEC60364_OVERLOAD`

Equations are written here generically; the owner confirms the exact form and factor names against the standard before EX-0-style sign-off (CB-0). Claude Code implements only what is confirmed in D-100.

Per circuit $c$:

1. **Design current** $I_{b,c}$:
   - Line: $I_{b} =$ `required_current_a` from the current M2 RunRecord (already includes $m_{line}$).
   - Inverter feeder: $I_{b} = \dfrac{S_{rated}}{\sqrt{3}\,V_{LL,nom}}$ with $S_{rated}$ = `rated_kva` (kVA), $V_{LL,nom}$ = `nominal_voltage_kv` (kV) → A. (New equation; part of the scope change.)
2. **Device rated current** $I_n$ = smallest value in the chosen device standard's step list with $I_n \ge I_b$. None → INFEASIBLE "no device step ≥ Ib in the entered list".
3. **Corrected cable capacity** for each candidate cross-section $A$ (ascending, from the table file, matching material, insulation, cores and installation method):
   $I_z(A) = I_{tab}(A) \cdot \prod_k f_k$, where $I_{tab}$ is the tabulated capacity and $f_k$ the correction factors that apply (ambient temperature, grouping, and others the owner enters). A factor that is needed but missing from the table file → INPUT_INVALID naming it.
4. **Overload conditions** (IEC 60364-4-43, to be confirmed): $I_b \le I_n \le I_z$ and $I_2 \le 1.45\,I_z$, where $I_2$ is the conventional tripping current of the device. $I_2$ comes from the device-standard entry in the table file (as a multiple of $I_n$, entered by the owner per standard and $I_n$ range). Pick the smallest $A$ that satisfies all conditions.
5. **Voltage drop (inverter feeders only):** $\Delta u\% = \dfrac{\sqrt{3}\, I_b\, L\,(R'\cos\varphi + X'\sin\varphi)}{V_{LL,nom}} \times 100$, with $L$ the feeder length, $R', X'$ per-length values of the chosen cable from the table file or catalogue, and $\cos\varphi$ — **open point**: the inverter feeder power factor is not a model input; options are worst case $(\cos\varphi = 1$ uses $R'$ only, not conservative for $X'$-dominated cables$)$, the M1 operating point of that inverter, or a user entry. Decide at CB-0. Fails the user-entered limit → choose the next larger $A$; none → INFEASIBLE.
6. **Lines' voltage** is not recomputed: the result links to the M1/M2 voltage check and says "re-run M1/M2 after applying the selected cable".
7. **Catalogue matches:** CONDUCTOR entries with the same material, insulation, cores and cross-section $A$; BREAKER entries with the chosen standard, $I_n$, poles ≥ 3. Datasheet ampacity of a matched cable is shown beside $I_z$ as a cross-check, never used in the decision.

Output per circuit: `circuit_kind` (LINE | INVERTER_FEEDER), `element_id`, `ib_a`, `device_standard`, `in_a`, `i2_a`, `cross_section_mm2`, `material`, `insulation`, `iz_a`, `factors` (name, value, source), `conditions` (each with values and pass/fail), `voltage_drop_pct` and limit (feeders), `catalog_matches`, `status`, `reason`. Plus `method_id`, `method_version`, `table_file_id`, `table_file_hash`, the fixed note of §1.2, and "Neutral and PE conductors are not selected (balanced three-phase model, A6)".

Statuses: reuse the six result statuses (Doc 3 §5.4) — FEASIBLE (all circuits selected), INFEASIBLE (at least one circuit has no fitting cable or device step), INPUT_INVALID (missing profile field, missing table entry, missing factor), UNAVAILABLE with DEPENDENCY_NOT_MET (no current M2), NOT_APPLICABLE when the feature switch is off.

## 4. Data

### 4.1 Standards table file (owner-filled)

`backend/data/sizing_tables/<id>.json` (path decided at CB-0), schema `sizing_tables_version: 1`:

- `meta`: id, title, owner, created, list of source documents (standard, edition, year).
- `cable_capacity`: rows {material, insulation, cores_loaded, installation_method, cross_section_mm2, capacity_a, reference_ambient_c, source} — `source` names the standard and its table as the owner reads it.
- `correction_factors`: {kind (AMBIENT_TEMPERATURE | GROUPING | …), insulation, installation_method, key (temperature °C or circuit count), factor, source}.
- `conductor_impedance`: {material, cross_section_mm2, r_ohm_per_km, x_ohm_per_km, temperature_c, source} (for feeders; R from IEC 60228 or datasheet, X from datasheet).
- `device_steps`: {standard (IEC_60898_1 | IEC_60947_2), in_a list, i2_ratio rules by In range, source}.
- Validated on load; a row without `source` is rejected. The repo ships a **template with no values** and a README explaining how to fill it.

### 4.2 Project file (schema v2, contract change)

- `installation_profile` (one per Project, all optional, **no defaults**): material, insulation, cores_loaded, installation_method, ambient_temperature_c, grouping_circuits, device_standard, feeder_voltage_drop_limit_pct.
- Per Line: optional `installation_override` with the same fields.
- Per Inverter: optional `feeder` {length_km, installation_override}.
- Not in the canonical snapshot used by M1–M4 (they must not change hash because of sizing inputs); a separate canonical form covers sizing inputs for the sizing record hash. Confirm this split at CB-0 (G6 entry).
- Migration v1 → v2: add empty fields; no value invented.

### 4.3 Catalogue

- New entry kind `BREAKER`: standard, rated_current_a, poles, curve (if MCB), datasheet reference {document, page, date}, manufacturer/model as the owner enters them.
- CONDUCTOR entries gain optional material, insulation, cores, cross_section_mm2, datasheet ampacity with its stated conditions.
- `docs/ref/` or `examples/catalogue-example.json`: an **example catalogue file filled by the owner** from real datasheets, every entry with its datasheet reference, labelled "example, verify before use". Claude Code creates only the empty structure.

## 5. Architecture

```
frontend /cable-breaker/  ──POST /api/sizing/cable-breaker──►  mgapp.services.cable_breaker
                                                                 ├─ methods/registry.py
                                                                 ├─ methods/iec60364_overload.py   (v1)
                                                                 ├─ tables.py  (load + validate table file)
                                                                 └─ uses: current M2 RunRecord (Ib), Project snapshot, catalogue
```

- Not in `mgengine`; does not import engine internals; the import-linter contract gains a rule that `mgengine` never imports the service and the service never imports `mgengine` internals.
- API route exists only when the switch is on (OpenAPI regenerated both ways; `tools/gen.py --check` must pass with the switch off, which is the committed state — decide at CB-0 whether the committed OpenAPI includes the route).
- ADR-014 records: placement (S4), feature switch (S2), schema v2 (S11), method registry (S5), why not the Engine Port.

## 6. Traceability record

A `SizingRecord` stored with the Project like RunRecords: id, created_at, method_id, method_version, table_file_id, table_file_hash, input_hash (sizing inputs + the M2 RunRecord id and result_hash it used), result_hash, status, payload. Verify/re-run follows the RunRecord rules (REPRODUCED iff same status and equal result_hash). It is **not** a RunRecord (the 17-field schema stays frozen) and shows in Run history as its own kind. Decide at CB-0 whether it reuses the RunRecord table UI.

## 7. UI

- **Screen** "Cable and breaker selection", route `/cable-breaker/`, under Further analyses; Run gated on a current M2 (FR-93 selector), like M3/M4.
- Sections: installation profile form (Carbon fields; empty = required error on Run, no defaults); per-line and per-feeder override table; Run; KPI strip (circuits selected, circuits with no fit, largest Ib, method and version); result table per circuit (Ib, In, I2, A, Iz, factors, each condition with icon + word, voltage drop for feeders, catalogue matches); the fixed note of §1.2 as a caution banner; "Apply to Line" per row = catalogue pick on S-05 or "Create scenario with these cables" (no automatic re-run).
- **SLD** (S16): after a sizing run that matches the current design, draw an IEC-style breaker symbol on each Line end that was sized and on each inverter feeder; tooltip shows In, device standard, cross-section, Iz and status; legend "Circuit breaker (sizing result)". Symbols disappear when the sizing record is stale. Keep all SLD test ids.
- **Report:** section "Cable and breaker selection" with the table, method and version, table-file id and hash, the fixed note, and the sizing record id; only when the switch is on and a current record exists.
- **Example mode:** no example values for this screen unless the owner supplies a sourced profile (NEEDS VALUE by default).
- Glossary toggletips for Ib, In, Iz, I2, installation method, correction factor — Indonesian, from the standards the owner supplies (FR-91 rule).

## 8. Requirements (proposed Doc 12 X10 / scope change; FR IDs from FR-105, check free)

| FR | Requirement | Priority |
|---|---|---|
| FR-105 | Feature switch: everything in this guide is absent when `MGAPP_FEATURE_CABLE_SIZING` is `0`. | Must (for this feature) |
| FR-106 | Installation profile, overrides and feeder data in Project schema v2 with forward migration; no defaults. | Must |
| FR-107 | Owner-filled standards table file, validated, every row with a source; shipped as an empty template. | Must |
| FR-108 | Method `IEC60364_OVERLOAD` v1 per §3 for Lines and inverter feeders, with the statuses of §3. | Must |
| FR-109 | Method registry; every result names method and version. | Must |
| FR-110 | SizingRecord with hashes, verify and re-run (§6). | Should |
| FR-111 | Screen `/cable-breaker/` per §7 with the fixed note. | Must |
| FR-112 | Catalogue BREAKER kind and CONDUCTOR fields; matching entries listed; example catalogue file structure. | Should |
| FR-113 | SLD breaker symbols and tooltip (§7). | Could |
| FR-114 | Report section (§7). | Should |

## 9. Tests

- Python unit (service): each condition with hand-checked numbers from a **test table** built from clearly fictitious values marked `TEST ONLY — not standard data` (never the real tables); boundary cases Ib = In, In = Iz, I2 = 1.45 Iz; no fitting cable; missing factor; feeder voltage drop pass/fail; determinism; the table loader rejects a row without `source`.
- API: switch off → route absent (404) and OpenAPI unchanged; switch on → statuses including DEPENDENCY_NOT_MET without M2; SizingRecord hashes stable.
- Migration: v1 files open as v2 with empty fields and the same M1–M4 snapshot hash.
- E2E (switch on, Fake engine for M1/M2): run the screen after M2; fixed note visible; FAKE marking on the M2 dependency; SLD symbols after a run and gone after a design edit; report section; 200 % zoom; external-request guard. Switch off: no trace in the UI.
- Unchanged: every existing test, including the P2, SLD and example-mode tests.
- BAB IV evidence (owner, after real tables are entered): hand calculation for D1 and D2 circuits; comparison with ETAP cable sizing for the same inputs, with differences explained.

## 10. Work packages

Same workflow as before (plan first, decisions listed, check/test/build/E2E on Chromium and Chrome, screenshots in `docs/design/cb-<step>-<date>/`, review note, gate-log row, commit and push to `tahap-1.5`, stop for confirmation).

| WP | Content |
|---|---|
| CB-0 | Docs only: Doc 14 KONFLIK, Doc 9 D-100 (S1–S17 + CB-0 answers), ADR-014, Doc 12 X10 + FR-105 – FR-114, Doc 3 schema v2 draft, Doc 6 route, Doc 7 screen, Doc 11 rows. Answer §11 open points. **Owner confirms before CB-1.** |
| CB-1 | Feature switch, schema v2 + migration, installation profile UI (no calculation). |
| CB-2 | Table file schema, loader, validator, empty template + README; test table (fictitious, marked). |
| CB-3 | Service, method registry, `IEC60364_OVERLOAD` v1, API route, SizingRecord; Python tests. |
| CB-4 | Screen `/cable-breaker/` with results, fixed note, apply-to-line / create-scenario. |
| CB-5 | Catalogue BREAKER kind, CONDUCTOR fields, matching, example catalogue structure. |
| CB-6 | Report section; SLD symbols (Could). |
| CB-7 | Regression (switch on and off), docs update, demo-script appendix. Real table data and ETAP comparison are the owner's work after this. |

## 11. Open points (answer at CB-0)

| # | Item |
|---|---|
| 1 | Exact form of the overload conditions and I2 rules, as the owner reads IEC 60364-4-43, 60898-1, 60947-2. |
| 2 | Power factor for the feeder voltage drop (§3 step 5). |
| 3 | Breaker placement on Lines: one end or both ends (sources may sit on both sides in an islanded network). |
| 4 | Whether sizing inputs stay out of the M1–M4 canonical snapshot (recommended) and how the sizing input hash is formed. |
| 5 | Committed OpenAPI with or without the sizing route. |
| 6 | Whether the SizingRecord reuses the Run history UI. |
| 7 | Table file location and whether it is committed (if it holds copyrighted table values, keep it out of the public repo and load it from a local path). |

## 12. Later methods (brainstorm with the owner, not in v1)

- **Islanded inverter-fed rules:** fault current limited by inverter current limiters; whether standard MCB magnetic trip is reachable; alternative protection concepts (IEC TS 62898-3-1, IEEE 1547-2018 behaviour, inverter datasheet current limit as a user input).
- Worst-case Ib over N−1 and scenarios (M3c results).
- Parallel conductors with the standard's derating.
- Automatic re-run loop (apply → M1/M2 → re-select until stable).
- Load feeders, if load-side cable data is added to the model.
