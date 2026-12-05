# Design review, 2026-12-03

Scope: the running app (REAL engine 0.5.0), guided examples D1 and D2 after "Run the whole example". The screens checked were Start, Model, Check, Studies overview, Small-signal (M4a), Transient (M4b) and Report, at a 1440 × 900 viewport in the light theme.
Maturity: L2. Carbon is bridged through `app/tokens.css`. There is no DESIGN.md and no lint tool, so DS compliance was checked by hand.
Sub-agents: visual quality, UX heuristics, accessibility (measured with a script), DS compliance. Motion was skipped because the app has no animation worth reviewing.
Total findings: 15 (P0: 1, P1: 3, P2: 8, P3: 3). One (#2) was later withdrawn.

**Status 2026-12-03:** all findings are done (D-125, D-126, D-127) except #2, which was withdrawn. #11 is done in part: the smallest text token and the chart text are now 13 px. The diagram (SLD) labels stay at 12 px.

## Verdict on density

The app is not cluttered, but it is too dense to read at a glance. Each study screen shows its answer only after the user has read through four layers:

1. a status banner,
2. the same verdict as a sentence,
3. tiles,
4. a "Class:" heading with bullets.

After those come the validity tables, which repeat the full run hash on every row. 108 of 223 text runs on the Transient screen are 12 px or smaller.

The structure (areas Model, Check, Studies and Report, the diagram workspace, the inspector) is sound. The problem is volume and repetition, not layout. The draft `calm-studies-mockup.html` keeps the structure and changes only how much each screen says before the answer.

## What works

- The Check screen puts the solved and feasible status, the counts and the key facts in one strip above the diagram, which is the right model for the other screens.
- Status never relies on colour alone: every verdict has an icon and a word (guideline §6). The audit fixes held up.
- Example mode is honest. Every prefilled value carries an "Example" tag with its source, and "Reset to example values" restores them.
- The Fake/Real engine badge and the M1-freshness badge are visible on every study screen.

## P0

| # | Category | Location | Issue | Effort | Fix |
|---|---|---|---|---|---|
| 1 | A11y, contrast (WCAG 1.4.3) | Table headers on M4a, M4b and the Report (Indicator, Value, Rev, Date…) | Header text measures 4.32 : 1 against the header fill, below 4.5 : 1. It is marginal, but it is an AA fail on normal-size text. | S | Darken the table-header text token, or lighten the header fill, in `tokens.css`. One token fix covers every table. |

## P1

| # | Category | Location | Issue | Effort | Fix |
|---|---|---|---|---|---|
| 2 | ~~Bug, data loss (H3, H5)~~ **Withdrawn** | Any full page load in example mode | The Project is dropped on a full page load (example mode is never autosaved, D-92). **Correction:** a `beforeunload` guard already runs while the Project is unsaved (`components/ProjectFileMenu.tsx`), and an opened example is unsaved, so a real browser asks "Leave site?" first. The review's automated pane never shows that dialog, which is why no warning appeared. | — | None needed. |
| 3 | UX, misleading verdict (H1, H2) | Report §1 Verdict on guided D2 | The report shows a green "Meets the limits" tick at the top for a design that is small-signal UNSTABLE. The instability first appears in §5. | M | Make one top verdict that combines M2, M4a and M4b, as in the mockup's "Report opening" view. |
| 4 | Bug, content | Report in example mode | It said "Produced in example mode from the guided example D2." for every example, D1 included. **Fixed in this change:** the name now comes from the example id. | S | Done. |

## P2

| # | Category | Location | Issue | Effort | Fix |
|---|---|---|---|---|---|
| 5 | UX, aesthetic and minimalist (H8) | M4a and M4b result panels | The verdict is said four times: the banner title, the "completed: UNSTABLE" sentence, the tile and the "Class:" heading. | S | Keep one answer sentence and the tiles; drop the class heading and the bullet repeat. |
| 6 | UX (H8) | Validity-indicator tables on M4a and M4b | Every row repeats "M4a run 36a4e1837c…" (32 hex characters), and the same table appears on both screens. | S | Show the run id once in a footer and fold the table into a disclosure. |
| 7 | UX (H6) | Studies overview | The "Result" column shows only freshness ("Current"), not the outcome, so the user must open each study to learn its answer. | S | Show the outcome word, for example "unstable, 11.3 Hz". |
| 8 | UX (H1) | "Run the whole example" | It ends on the Report, but the Report has no M3a–M3d or M4b section, so five of the nine results just run are invisible there. | M | Either open the Studies overview with outcomes, or add a short "Studies" section to the Report. |
| 9 | Visual | Studies sub-navigation at 1440 px | The engine chip wraps onto its own row under the tabs and leaves a stray strip. | S | Move the chip into the header, or let the tab row scroll. |
| 10 | UX (H2) | Transient banner | A red ✕ sits beside the title "Simulated" while the run status is FEASIBLE and the class is UNSTABLE, so it is unclear whether the run failed or the design did. | S | Title the banner with the class ("Unstable response"), and give the run status as plain text. |
| 11 | Visual, typography | Every study screen | About half the text is 12 px or less (unit suffixes, captions, table cells). | M | Use a 14 px minimum for data and 15–16 px for body text, set by tokens. |
| 12 | Bug | Start page (now fixed) | The plain example buttons opened projects with empty study forms. **Fixed in this change:** every example opens guided and fully prefilled (D-125). | M | Done. |

## P3

| # | Category | Location | Issue | Effort | Fix |
|---|---|---|---|---|---|
| 13 | Visual | Model sidebar | "Add bus" is an inline text box plus a button, while inverters, lines and loads use a "+ Add …" button. | S | Use the same "+ Add bus" pattern. |
| 14 | Visual | Transient "Example disturbance" select | Labels such as "SM-01 small load step +3 %…" are cut off. | S | Widen the select or put the label in an option description. |
| 15 | Data viz | M4a eigenvalue plot | Only one eigenvalue of the conjugate pair is drawn as "dominant"; its twin is a hollow circle. | S | Mark both members of the dominant pair. |

## Summary

Nothing blocks use except one marginal contrast token. The real work is in three areas:

- **Say the answer once and first.** This covers findings 3, 5, 7 and 10.
- **Fold the traceability detail.** This covers findings 6 and 8.
- **Stop losing work on reload.** This is finding 2.

The mockup shows the first two areas on the M4a screen, the Studies overview and the top of the Report.
