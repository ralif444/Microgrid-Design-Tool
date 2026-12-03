import { describe, expect, it } from "vitest";
import type { M4aPayload } from "../api-types";
import { eigenRows } from "./M4aCharts";

describe("dominant conjugate pair (design review #15)", () => {
  it("marks the twin of a dominant eigenvalue for the plot, not as dominant", () => {
    const p = {
      eigenvalues: [{ real_per_s: 2, imag_per_s: 5 }, { real_per_s: 2, imag_per_s: -5 }, { real_per_s: -1, imag_per_s: 0 }],
      modes: [],
      dominant_modes: [{ eigenvalue_index: 0 }],
    } as unknown as M4aPayload;
    const rows = eigenRows(p);
    expect(rows.map((r) => [r.dominant, r.pair])).toEqual([[true, true], [false, true], [false, false]]);
  });
});
