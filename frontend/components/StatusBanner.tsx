// Status banner (Doc 7 P2, §5): colour role + icon + Status word, plain message, next step,
// collapsible details. Texts come from status-text.ts; this file only presents them.
import type { AnalysisResult, AnalysisType, ValidationIssue } from "../api-types";
import { issueWhere } from "./elementFields";
import { Icon, type IconName } from "./Icon";
import styles from "./StatusBanner.module.css";
import { Term } from "./Term";
import { useLanguage } from "./Language";
import { type BannerText, bannerText, statusWord } from "./status-text";

// status-text roles → token roles (tokens.css, guideline §7.2)
export const TOKEN_ROLE: Record<BannerText["role"], string> = {
  success: "success", warning: "negative", error: "error", caution: "caution", attention: "attention", neutral: "info",
};

// One icon per guideline §7.2 row; calculation failures share a colour and differ by icon.
export function statusIcon(r: Pick<AnalysisResult, "status" | "status_code">): IconName {
  if (r.status === "UNAVAILABLE")
    return ({ TIMEOUT: "clock", DEPENDENCY_NOT_MET: "link", ENGINE_ERROR: "wrench" } as Record<string, IconName>)[r.status_code] ?? "info";
  const p = (r as { payload?: { stability_class?: string; transient_class?: string } | null }).payload;
  const cls = p?.stability_class ?? p?.transient_class; // M4a / M4b class, as the KPI shows it
  if (r.status === "FEASIBLE" && cls && cls !== "STABLE" && cls !== "RECOVERED_STABLE") return cls === "UNSTABLE" ? "misuse" : "warn";
  return ({ FEASIBLE: "feasible", INFEASIBLE: "misuse", SOLVER_FAILED: "alert", PHYSICALLY_INADMISSIBLE: "hex", INPUT_INVALID: "list" } as Record<string, IconName>)[r.status];
}

// the answer sentence keeps the test ids the class paragraphs had
const ANSWER_ID: Partial<Record<AnalysisType, string>> = { M4a: "stability-class", M4b: "transient-class" };

const plain = (s: string) => s.trim().replace(/\.$/, "");

export function StatusBanner({ type, result }: { type: AnalysisType; result: AnalysisResult }) {
  const { t: tr } = useLanguage();
  const t = bannerText(type, result);
  const issues = (result.diagnostics?.issues ?? []) as ValidationIssue[];
  const fake = result.warnings?.find((w) => w.code === "ENGINE_KIND_FAKE"); // D-48 K20
  // The engine message often repeats the headline; show it only when it adds something.
  const answer = result.status === "FEASIBLE" ? ANSWER_ID[type] : undefined;
  // The M4a answer already says the engine's "completed: CLASS"; the M4b message adds when and why, so it stays.
  const message = result.message && !(answer && type === "M4a") && !t.headline.includes(plain(result.message)) ? result.message : null;
  return (
    <section role="status" aria-label={tr("Status")} data-status={result.status} data-role={TOKEN_ROLE[t.role]} className={styles.banner}>
      <h2 className={styles.status}>
        <Icon name={statusIcon(result)} size={20} />
        {statusWord(type, result)}
        <Term k={result.status} />
      </h2>
      <p className={styles.headline} data-testid={answer}>{t.headline}</p>
      {message && <p className={styles.message}>{message}</p>}
      {fake && (
        <p className="fake-note" data-testid="fake-warning">
          <strong>{tr("FAKE engine:")}</strong> {fake.message}
        </p>
      )}
      {issues.length > 0 && (
        <ul aria-label={tr("Issues")} className={styles.issues}>
          {issues.map((i, k) => (
            <li key={k}>
              <span className={styles.where}>{issueWhere(i)}</span>: {i.message}
            </li>
          ))}
        </ul>
      )}
      {t.hint && (
        <p className={styles.next}>
          <strong>{tr("Next step:")}</strong> {t.hint}
        </p>
      )}
      <details className={styles.details}>
        <summary>{tr("Details")}</summary>
        <dl>
          <dt>{tr("Status")}</dt>
          <dd>
            <code>{result.status}</code>
          </dd>
          <dt>status_code</dt>
          <dd>
            <code>{result.status_code}</code>
          </dd>
          <dt>warnings</dt>
          <dd>{(result.warnings ?? []).map((w) => w.code).join(", ") || tr("none")}</dd>
        </dl>
      </details>
    </section>
  );
}
