// KPI selectors (Doc 12 X2, FR-87): values read straight from the payload. Only select (min, max,
// argmin, argmax) and count; no arithmetic on physical quantities (guideline §1 rule 1).
import { violatedCount } from "./status-text";
import type { M1Payload, M2Payload, M3bPayload, M3dPayload, M4aPayload, M4bPayload } from "../api-types";
import { numText } from "./format";
import { displayLang, translate } from "./i18n";
import type { GlossaryKey } from "./glossary";
import type { IconName } from "./Icon";
import { KIND_WORDS } from "./M2Results";

// Dynamic details are translated here; static labels and details are wrapped at the render site (KpiStrip).
const T = (s: string, v?: Record<string, string | number>) => translate(displayLang(), s, v);

// `value` is a payload number, or a payload word (the M2 verdict) shown with `icon`.
export type Kpi = { label: string; value: number | string | null; unit: string; detail?: string; icon?: IconName; term?: GlossaryKey };

// The row with the smallest (sign -1: largest) value, or null for an empty list.
export function pick<R>(rows: R[], get: (r: R) => number, sign: 1 | -1 = 1): R | null {
  return rows.reduce<R | null>((best, r) => (best === null || sign * get(r) < sign * get(best) ? r : best), null);
}

export function m1Kpis(p: M1Payload): Kpi[] {
  const lo = pick(p.bus_results, (b) => b.voltage_pu);
  const hi = pick(p.bus_results, (b) => b.voltage_pu, -1);
  const load = pick(p.inverter_results, (i) => i.loading_ratio, -1);
  return [
    { label: "System frequency", value: p.system_frequency_hz, unit: "Hz" },
    { label: "Lowest bus voltage", value: lo?.voltage_pu ?? null, unit: "p.u.", term: "pu", detail: lo?.bus_id },
    { label: "Highest bus voltage", value: hi?.voltage_pu ?? null, unit: "p.u.", term: "pu", detail: hi?.bus_id },
    { label: "Highest inverter loading", value: load?.loading_ratio ?? null, unit: "ratio", term: "loading", detail: load?.inverter_id },
    { label: "Total load, active", value: p.total_load_kw, unit: "kW", term: "kw" },
    { label: "Total load, reactive", value: p.total_load_kvar, unit: "kvar", term: "kvar" },
    { label: "Total losses", value: p.total_losses_kw, unit: "kW", term: "kw" },
    { label: "Iterations", value: p.iterations, unit: "count" },
    { label: "Validity indicator ε_X", value: p.epsilon_x_ratio, unit: "ratio", term: "eps_x", detail: "validity not yet calibrated" },
  ];
}

export function m2Kpis(p: M2Payload): Kpi[] {
  const tight = pick(p.constraint_margins, (c) => c.normalised_margin);
  const l = p.loadability;
  const res = T("resolution {v}", { v: numText(l.resolution) });
  return [
    { label: "Verdict", value: p.verdict === "FEASIBLE" ? "Meets the limits" : "Limits violated", unit: "", term: p.verdict, icon: p.verdict === "FEASIBLE" ? "feasible" : "misuse" },
    { label: "Violated constraints", value: violatedCount(p) ?? 0, unit: "count", term: "margin" },
    {
      label: "Tightest constraint",
      value: tight?.normalised_margin ?? null,
      unit: "ratio",
      term: "nmargin",
      detail: tight ? T("normalised margin; {kind}, {id}", { kind: T(KIND_WORDS[tight.kind] ?? tight.kind), id: tight.element_id }) : "no evaluated constraint",
    },
    { label: "Not evaluated", value: p.not_evaluated.length, unit: "count", detail: "no limit given" },
    { label: "Constraint loadability λ_c", value: l.lambda_c, unit: "ratio", term: "lambda_c", detail: res },
    { label: "λ_s", value: l.lambda_s, unit: "ratio", term: "lambda_s", detail: T("solution-existence diagnostic, not a stability limit; {res}", { res }) },
  ];
}

const CLASS_ICON: Record<string, IconName> = { STABLE: "feasible", MARGINAL: "warn", UNSTABLE: "misuse" };

/** S-13 tiles; the damping check only when the run was given a threshold (guideline §4). */
export function m4aKpis(p: M4aPayload, thresholdGiven: boolean): Kpi[] {
  const dom = p.dominant_modes[0];
  return [
    { label: "Stability class", value: p.stability_class, unit: "", term: "eigen", icon: CLASS_ICON[p.stability_class] },
    { label: "Lowest damping ζ_min", value: p.zeta_min, unit: "ratio", term: "zeta", detail: p.zeta_min === null ? "no oscillatory mode" : "of the oscillatory modes" },
    ...(thresholdGiven
      ? [{ label: "Damping check", value: p.damping_pass === null || p.damping_pass === undefined ? null : p.damping_pass ? "passes" : "fails", unit: "", detail: p.damping_pass == null ? "not judged: no oscillatory mode" : "against the given threshold" }]
      : []),
    { label: "Dominant mode frequency", value: dom?.frequency_hz ?? null, unit: "Hz", detail: dom ? `${T("eigenvalue")} #${dom.eigenvalue_index}${dom.associated_element_ids.length ? `, ${dom.associated_element_ids.join(", ")}` : ""}` : "no dominant mode" },
    { label: "Outside definition", value: p.outside_definition ? "yes" : "no", unit: "", detail: p.outside_definition ? "the operating point violates constraints (Farrokhabadi et al., 2020)" : undefined },
  ];
}

const TRANSIENT_ICON: Record<string, IconName> = { RECOVERED_STABLE: "feasible", CRITERIA_VIOLATED: "warn", UNSTABLE: "misuse" };

/** S-14 tiles (guideline §4): class or "not classified" with its reason, settled, max RoCoF. */
export function m4bKpis(p: M4bPayload): Kpi[] {
  const c = p.transient_class;
  return [
    { label: "Transient class", value: c ?? "not classified", unit: "", term: "transient", icon: c ? TRANSIENT_ICON[c] : undefined, detail: c ? undefined : (p.class_reason ?? "reason not given") },
    { label: "Settled", value: p.settled === null || p.settled === undefined ? null : p.settled ? "yes" : "no", unit: "", detail: p.settled == null ? "not judged: no settling criteria" : undefined },
    { label: "Largest RoCoF", value: p.max_rocof_hz_per_s, unit: "Hz/s", term: "rocof", detail: "descriptive, not a criterion" },
  ];
}

const STATUS_ORDER = ["FEASIBLE", "INFEASIBLE", "PHYSICALLY_INADMISSIBLE", "SOLVER_FAILED", "UNAVAILABLE", "INPUT_INVALID"];

// One "Points <Status>" tile per Status that occurs (count only).
function perStatus(points: { status: string }[]): Kpi[] {
  return STATUS_ORDER.map((s) => [s, points.filter((p) => p.status === s).length] as const)
    .filter(([, n]) => n > 0)
    .map(([s, n]) => ({ label: T("Points {status}", { status: s }), value: n, unit: "count" }));
}

/** S-10 tiles (guideline §4): points, first infeasible value, points per Status. */
export function m3bKpis(p: M3bPayload, axisUnit: string): Kpi[] {
  const first = p.first_infeasible_value;
  return [
    { label: "Points", value: p.points.length, unit: "count" },
    { label: "First infeasible value", value: first, unit: axisUnit, detail: first === null ? "none in range" : "first grid value not FEASIBLE" },
    ...perStatus(p.points),
  ];
}

/** S-12 tiles (guideline §4): feasible fraction, points, points per Status. */
export function m3dKpis(p: M3dPayload): Kpi[] {
  return [
    { label: "Feasible fraction", value: p.feasible_fraction, unit: "ratio", detail: "share of FEASIBLE points" },
    { label: "Points", value: p.grid.length, unit: "count" },
    ...perStatus(p.grid),
  ];
}
