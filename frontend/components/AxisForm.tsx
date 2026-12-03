"use client";
// Axis input shared by S-10 Sweep and S-12 Envelope (Doc 3 §6.5 Axis): PARAMETER, SCALE_FACTOR
// (every element of the chosen kind that has the field, D-56 K98) or LOAD_SCALE λ; S-10 also offers
// LOAD_PROFILE_HOUR when the design has a LoadProfile, with the range fixed to 0 … 23 (D-113 K337).
import { useKept } from "./useKept";
import { useEffect, useState, type ReactNode } from "react";
import { getMeta } from "../api-client";
import type { ProjectSnapshot } from "../api-types";
import type { ExampleField } from "../store/example";
import { ExampleTag, NotSet } from "./ExampleForm";
import { FIELDS, fieldName, numericPaths, ParamOptions, paramName, paramUnit } from "./Further";
import { NumberField } from "./NumberField";
import { useLanguage } from "./Language";
import { HOUR_AXIS } from "./profileHour";

type Kind = "PARAMETER" | "SCALE_FACTOR" | "LOAD_SCALE" | "LOAD_PROFILE_HOUR";
type Coll = keyof typeof FIELDS;

export interface AxisInput {
  axis: Record<string, unknown>; // ready for the request, range and step_count included
  unit: string;
  name: string; // axis label for plots and tables
  steps: number | null;
  fields: ReactNode;
  reset: () => void; // back to the example axis (Doc 12 X9); no-op without one
  missing: string[]; // what the axis still lacks, named for the Run button
}

// Example mode (Doc 12 X9, D-92): `ex` is the example axis, `needs` lists what the example leaves
// empty: "step_count", or "axis" for the whole axis. Outside example mode both are absent.
export interface AxisExample {
  ex: ExampleField | null;
  needs: string[];
}

// "axis_x.step_count" → "step_count", "axis_y" → "axis", for the axis named `key`.
export function axisNeeds(needs: string[] | undefined, key: string): string[] {
  return (needs ?? []).filter((n) => n === key || n.startsWith(`${key}.`)).map((n) => (n === key ? "axis" : n.slice(key.length + 1)));
}

// `prefix` keeps ids and labels unique when two axes share a screen ("" for one axis).
// shortcut: a SCALE_FACTOR example axis gives its collection and field (the element set is then every
// element of that collection with the field, D-56 K98); a PARAMETER example axis would also need its path.
export function useAxis(design: ProjectSnapshot, prefix = "", example?: AxisExample, hourOk = false): AxisInput {
  const { t } = useLanguage();
  const pre = prefix ? t(prefix) : ""; // `prefix` stays English: it keys the kept state and the ids
  const init = example?.ex?.value as { kind?: Kind; range_min?: number; range_max?: number; step_count?: number; element_set?: string[]; field?: string } | undefined;
  const initColl = init?.element_set?.[0]?.split("/")[0] as Coll | undefined;
  const [tagged, setTagged] = useKept(`${prefix}tagged`, !!init);
  const [kind, setKindRaw] = useKept<Kind>(`${prefix}kind`, init?.kind ?? "PARAMETER");
  const [path, setPath] = useKept(`${prefix}path`, "");
  const [coll, setColl] = useKept<Coll>(`${prefix}coll`, initColl ?? "inverters");
  const [field, setField] = useKept(`${prefix}field`, init?.field ?? FIELDS.inverters[0]);
  const [lo, setLoRaw] = useKept<number | null>(`${prefix}lo`, init?.range_min ?? null);
  const [hi, setHiRaw] = useKept<number | null>(`${prefix}hi`, init?.range_max ?? null);
  const [steps, setSteps] = useKept<number | null>(`${prefix}steps`, init?.step_count ?? null);
  // a typed kind or range is the user's, so the "Example" tag goes
  const setKind = (k: Kind) => (setKindRaw(k), setTagged(false));
  const setLo = (v: number | null) => (setLoRaw(v), setTagged(false));
  const setHi = (v: number | null) => (setHiRaw(v), setTagged(false));
  const reset = () => {
    if (!init) return;
    setKindRaw(init.kind ?? "PARAMETER");
    if (initColl && init.field) (setColl(initColl), setField(init.field));
    setLoRaw(init.range_min ?? null);
    setHiRaw(init.range_max ?? null);
    setSteps(init.step_count ?? null);
    setTagged(true);
  };
  const needs = example?.needs ?? [];

  const elementSet = (design[coll] ?? [])
    .filter((r) => typeof (r as Record<string, unknown>)[field] === "number")
    .map((r) => `${coll}/${r.id}`);
  const shape =
    kind === "PARAMETER"
      ? { kind, parameter_path: path }
      : kind === "SCALE_FACTOR"
        ? { kind, element_set: elementSet, field }
        : { kind };
  const hour = kind === "LOAD_PROFILE_HOUR";
  const unit = kind === "PARAMETER" ? paramUnit(path) : hour ? "h" : "factor";
  const id = (s: string) => `${prefix.trim().replace(/\W+/g, "-").toLowerCase() || "axis"}-${s}`;
  const fields = (
    <>
      <p>
        <label htmlFor={id("kind")}>{pre}{t("Axis")}</label>{" "}
        <select id={id("kind")} value={kind} onChange={(e) => setKind(e.target.value as Kind)}>
          <option value="PARAMETER">{t("One parameter")}</option>
          <option value="SCALE_FACTOR">{t("Shared scale factor over a set of elements")}</option>
          <option value="LOAD_SCALE">{t("Load scale λ (all loads, fixed power factor)")}</option>
          {hourOk && <option value="LOAD_PROFILE_HOUR">{t("Profile hour (24 h, loads scaled by the load profile)")}</option>}
        </select>
        {tagged && example?.ex && <ExampleTag label={`${pre}${t("Axis")}`} source={example.ex.source} />}
        {needs.includes("axis") && !tagged && lo === null && hi === null && <NotSet />}
      </p>
      {kind === "PARAMETER" && (
        <p>
          <label htmlFor={id("path")}>{pre}{t("Parameter")}</label>{" "}
          <select id={id("path")} value={path} onChange={(e) => setPath(e.target.value)}>
            <option value="">{t("Choose…")}</option>
            <ParamOptions paths={numericPaths(design)} />
          </select>
        </p>
      )}
      {kind === "SCALE_FACTOR" && (
        <p>
          <label htmlFor={id("coll")}>{pre}{t("Elements")}</label>{" "}
          <select
            id={id("coll")}
            value={coll}
            onChange={(e) => {
              const c = e.target.value as Coll;
              setColl(c);
              setField(FIELDS[c][0]);
            }}
          >
            <option value="inverters">{t("Inverters")}</option>
            <option value="loads">{t("Loads")}</option>
            <option value="lines">{t("Lines")}</option>
          </select>{" "}
          <label htmlFor={id("field")}>{pre}{t("Field")}</label>{" "}
          <select id={id("field")} value={field} onChange={(e) => setField(e.target.value)}>
            {FIELDS[coll].map((f) => (
              <option key={f} value={f}>
                {t(fieldName(f))}
              </option>
            ))}
          </select>{" "}
          <span>{t("Applies to: {list}", { list: elementSet.join(", ") || t("none") })}</span>
        </p>
      )}
      {hour && <p>{t("Hours 0 to 23, one point per hour; each hour scales every load by its profile value over the load table total (Eq. 12.9).")}</p>}
      {!hour && (
        <>
      <p>
        <NumberField id={id("min")} label={`${pre}${t("From")}`} unit={unit} value={lo} onChange={setLo} />
      </p>
      <p>
        <NumberField id={id("max")} label={`${pre}${t("To")}`} unit={unit} value={hi} onChange={setHi} />
      </p>
      <p>
        <NumberField
          id={id("steps")}
          label={`${pre}${t("Points")}`}
          unit="count"
          step="1"
          value={steps}
          onChange={setSteps}
          note={(needs.includes("step_count") || needs.includes("axis")) && steps === null ? <NotSet /> : undefined}
        />
      </p>
        </>
      )}
    </>
  );
  if (hour) return { axis: { ...HOUR_AXIS }, unit, name: t("Hour"), steps: HOUR_AXIS.step_count, fields, reset, missing: [] };
  const missing = [
    kind === "PARAMETER" && !path && "Parameter",
    kind === "SCALE_FACTOR" && !elementSet.length && "Elements",
    lo === null && "From",
    hi === null && "To",
    steps === null && "Points",
    // SWEEP_RANGE_INVALID (Doc 3 §5): min ≥ max or fewer than 2 steps; named before Run instead of after
    lo !== null && hi !== null && lo >= hi && "To above From",
    steps !== null && steps < 2 && "at least 2 Points",
  ].flatMap((m) => (m ? [`${pre}${t(m)}`] : []));
  return {
    axis: { ...shape, range_min: lo, range_max: hi, step_count: steps },
    unit,
    name:
      kind === "PARAMETER"
        ? paramName(path) || t("Parameter")
        : kind === "SCALE_FACTOR"
          ? t("Scale factor on {field} of {coll}", { field: t(fieldName(field)), coll: t(coll) })
          : t("Load scale λ"),
    steps,
    fields,
    reset,
    missing,
  };
}

// SWEEP_CAP from /api/meta (null = unknown, e.g. service unreachable).
export function useSweepCap(): number | null {
  const [cap, setCap] = useState<number | null>(null);
  useEffect(() => {
    void getMeta().then((m) => setCap(m.ok ? (m.data.limits.sweep_cap ?? null) : null));
  }, []);
  return cap;
}

export function SizeIndicator({ points, cap }: { points: number | null; cap: number | null }) {
  const { t } = useLanguage();
  const over = cap !== null && points !== null && points > cap;
  return (
    <p data-testid="sweep-size" role={over ? "alert" : undefined}>
      {t("Points: {points} of cap {cap} ({note})", { points: points ?? "—", cap: cap ?? t("unknown"), note: t(over ? "too many; the request will be refused" : "ok") })}
    </p>
  );
}
