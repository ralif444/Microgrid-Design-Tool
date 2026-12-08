"""Skripsi screenshots of the app on the D2-LR example (REAL engine, English, 2x).

Usage: uv run --project backend python tools/app_screenshots.py OUT_DIR
Needs the app running on localhost:8010 with MGAPP_ENGINE=REAL (launch config "mgapp-real").
Cable sizing loads the author's table file data/private/cable_tables.json (not in git).
Figure numbers follow .scratch/writing/figures-app.md.
"""

import re
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

OUT = Path(sys.argv[1])
ROOT = Path(__file__).resolve().parents[1]
CABLE_TABLES = ROOT / "data" / "private" / "cable_tables.json"
APP = "http://localhost:8010/"
# 1024 px wide so UI text prints at about 6 pt on a 16 cm figure; MAXH keeps a full-page shot within about 20 cm
WIDE, TALL = {"width": 1024, "height": 800}, {"width": 1024, "height": 1100}
MAXH = 1280
# Result shots start at the result block (first match in page order), not at the input form
RESULT = (
    "article[aria-label^='Sheet:'], section[aria-label='Power flow results'], "
    "section[aria-label='Constraint check results'], section[aria-label^='Battery adequacy'], form[aria-label='Cable sizing settings'] ~ *"
)

# 3.g callouts: (selector, label); a list of selectors gets one box around all of them; the numbers are explained in the figure caption
CALLOUTS = [
    ("header nav, header [role=navigation]", "1"),
    ("main > * > nav, [class*='subnav'], [aria-label='Screens']", "2"),
    ("nav[aria-label='Elements']", "3"),
    ("[class*='canvas'] svg", "4"),
    ("[class*='insp']", "5"),
    (["main button:text-is('Run M1')", "main button:text-is('Run M2')"], "6"),
    ("text=Engine: REAL", "7"),
]


def shot(pg, name, full=True, top=None):
    """Viewport shot, or a page shot from `top` (a selector, default page top) cropped to MAXH."""
    pg.wait_for_timeout(1200)
    if not full:
        pg.screenshot(path=str(OUT / f"{name}.png"))
    else:
        y0 = 0
        if top:
            y = pg.evaluate(
                "s => { const e = document.querySelector(s); return e && e.getBoundingClientRect().top + scrollY }",
                top,
            )
            if y is None:
                print("  no result block, page top:", name)
            y0 = max(0, (y or 0) - 12)
        total = pg.evaluate("document.documentElement.scrollHeight")
        clip = {
            "x": 0,
            "y": y0,
            "width": pg.viewport_size["width"],
            "height": min(MAXH, total - y0),
        }
        pg.screenshot(path=str(OUT / f"{name}.png"), full_page=True, clip=clip)
    print("shot", name, pg.url)


def area(pg, a):
    pg.locator("header").get_by_role("link", name=a, exact=True).first.click()
    pg.wait_for_timeout(1500)


def sub(pg, label):
    pg.get_by_role("link", name=re.compile("^" + re.escape(label))).first.click()
    pg.wait_for_timeout(1800)


def click_run(pg, name=r"^Run\b"):
    btn = pg.locator("main").get_by_role("button", name=re.compile(name)).first
    print("  run:", btn.inner_text())
    btn.click()
    pg.wait_for_timeout(4000)


def element(pg, eid):
    nav = pg.locator("nav[aria-label='Elements']")
    loc = nav.get_by_text(eid, exact=True)
    if loc.count() == 0:  # a flagged element reads "L11 issue"
        loc = nav.get_by_text(re.compile(rf"^{re.escape(eid)}\d+ issue"))
    loc.first.click()
    pg.wait_for_timeout(800)


def set_field(pg, loc, value):
    loc.fill(str(value))
    loc.press("Tab")
    pg.wait_for_timeout(600)


def load_p(pg):
    return pg.locator("[class*='insp'] input").first  # first field after the Bus select is P (kW)


def annotate(pg):
    """Outline each region and put its number on it (for 3.g)."""
    for sel, label in CALLOUTS:
        sels = sel if isinstance(sel, list) else [sel]
        boxes = [
            b
            for b in (pg.locator(x).first.bounding_box() for x in sels if pg.locator(x).count())
            if b
        ]
        if not boxes:
            print("  callout missing:", label, sel)
            continue
        x0, y0 = min(b["x"] for b in boxes), min(b["y"] for b in boxes)
        x1 = max(b["x"] + b["width"] for b in boxes)
        y1 = max(b["y"] + b["height"] for b in boxes)
        box = {"x": x0, "y": y0, "width": x1 - x0, "height": y1 - y0}
        pg.evaluate(
            """([b, l]) => {
              const s = (el, css) => Object.assign(el.style, css);
              const r = document.createElement('div');
              s(r, {position:'absolute', left:b.x+scrollX-3+'px', top:b.y+scrollY-3+'px', width:b.width+6+'px',
                    height:b.height+6+'px', border:'3px solid #da1e28', zIndex:9998, pointerEvents:'none'});
              const n = document.createElement('div'); n.textContent = l;
              s(n, {position:'absolute', left:Math.max(2,b.x+scrollX-34)+'px', top:b.y+scrollY-14+'px', width:'28px', height:'28px',
                    borderRadius:'50%', background:'#da1e28', color:'#fff', font:'700 16px/28px sans-serif',
                    textAlign:'center', zIndex:9999, pointerEvents:'none'});
              document.body.append(r, n);
            }""",
            [box, label],
        )


def clear_annotations(pg):
    pg.evaluate(
        "document.querySelectorAll('body > div[style*=\"z-index: 999\"]').forEach(e => e.remove())"
    )


with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport=WIDE, device_scale_factor=2)
    pg.goto(APP)
    shot(pg, "L_home_examples")
    pg.get_by_role("button", name="Open example D2-LR with battery").click()
    pg.wait_for_url("**/workspace/")
    pg.wait_for_timeout(1500)
    pg.get_by_role("button", name="Run the whole example").click()
    pg.wait_for_url("**/report/**", timeout=300000)
    pg.wait_for_timeout(3000)
    shot(pg, "4i_report")

    # Model area, tall viewport so the whole diagram fits
    pg.set_viewport_size(TALL)
    area(pg, "Model")
    pg.get_by_role("button", name="Fit to view").click()
    shot(pg, "3g_workspace_model", False)
    element(pg, "INV1")
    shot(pg, "4b_workspace_inv1_inspector", False)
    annotate(pg)
    shot(pg, "3g_workspace_annotated", False)
    clear_annotations(pg)
    area(pg, "Check")
    shot(pg, "4c_check_diagram")
    pg.set_viewport_size(WIDE)

    for s, n in [
        ("Loads", "L_model_loads"),
        ("Sizing advice", "L_model_sizing_advice"),
        ("Network", "L_model_network"),
    ]:
        area(pg, "Model")
        sub(pg, s)
        shot(pg, n)
    area(pg, "Check")
    sub(pg, "Power flow")
    shot(pg, "L_check_power_flow", top=RESULT)
    sub(pg, "Constraint check")
    shot(pg, "4c_constraint_check", top=RESULT)
    area(pg, "Studies")
    shot(pg, "L_studies_overview")
    for s, n in [
        ("Sensitivity", "L_studies_sensitivity"),
        ("Sweep", "4d_sweep"),
        ("Scenarios", "L_studies_scenarios"),
        ("Envelope", "L_studies_envelope"),
        ("Small-signal", "4d_small_signal"),
        ("Transient", "L_studies_transient"),
    ]:
        sub(pg, s)
        shot(pg, n, top=RESULT)
    sub(pg, "Cable and breaker sizing")
    pg.locator("main input[type=file]").set_input_files(str(CABLE_TABLES))
    pg.wait_for_timeout(1500)
    click_run(pg)
    pg.set_viewport_size(
        {"width": 1200, "height": 800}
    )  # the 10-column table scrolls sideways at 1024 and hides "R check"
    shot(pg, "4g_cable_sizing", top=RESULT)
    pg.set_viewport_size(WIDE)
    sub(pg, "Battery adequacy")
    click_run(pg)
    shot(pg, "4h_battery", top=RESULT)

    # L.3 run history, then re-run the M1 record
    area(pg, "Report")
    shot(pg, "L_report_area")
    sub(pg, "Run history")
    shot(pg, "L3_run_history")
    pg.locator("main").get_by_role("button", name="Re-run").nth(1).click()  # rows: PS, M1, M2, ...
    pg.wait_for_timeout(4000)
    shot(pg, "L3_run_history_rerun")

    pg.get_by_role("link", name="Catalogue").first.click()
    pg.wait_for_timeout(1500)
    shot(pg, "L_catalogue")
    pg.get_by_role("link", name="About").first.click()
    pg.wait_for_timeout(1500)
    shot(pg, "L_about")

    pg.set_viewport_size(TALL)
    area(pg, "Model")
    pg.get_by_role("button", name="Dark").click()
    pg.get_by_role("button", name="Fit to view").click()
    shot(pg, "L_workspace_dark", False)
    pg.get_by_role("button", name="Light").click()

    # 4.e stale result (injection I8 edit: L1 27.17 -> 27.18 kW after M1); "before" is 4c_check_diagram
    element(pg, "L1")
    set_field(pg, load_p(pg), 27.18)
    shot(pg, "4e_stale_model", False)
    area(pg, "Check")
    shot(pg, "4e_stale_check")
    area(pg, "Studies")
    shot(pg, "4e_stale_studies")

    # 4.f invalid input refused (injection I1: L1 P = -1 kW)
    area(pg, "Model")
    element(pg, "L1")
    set_field(pg, load_p(pg), -1)
    shot(pg, "4f_invalid_input_inspector", False)
    pg.locator("main").get_by_role("button", name="Run M1", exact=True).first.click()
    pg.wait_for_timeout(3000)
    shot(pg, "4f_invalid_input_run", False)
    area(pg, "Check")
    shot(pg, "4f_invalid_input_check")
    area(pg, "Model")

    # 4.c variant: infeasible check (injection I7: line current limit 20.97 A, 0.9 x LN1 current)
    element(pg, "L1")
    set_field(pg, load_p(pg), 27.17)
    pg.locator("nav[aria-label='Elements']").get_by_text("Design limits", exact=True).click()
    pg.wait_for_timeout(800)
    set_field(pg, pg.locator("#lim-line_current_limit_a"), 20.97)
    pg.locator("main").get_by_role("button", name="Run M1", exact=True).first.click()
    pg.wait_for_timeout(3000)
    pg.locator("main").get_by_role("button", name="Run M2", exact=True).first.click()
    pg.wait_for_timeout(3000)
    area(pg, "Check")
    shot(pg, "4c_check_infeasible_I7")
    sub(pg, "Constraint check")
    shot(pg, "4c_constraint_check_infeasible_I7", top=RESULT)

    # L.4 autosave: leave example mode, edit, reload the start page for the restore offer
    pg.set_viewport_size(WIDE)
    pg.get_by_role("button", name="Leave example mode").click()
    pg.wait_for_timeout(1000)
    area(pg, "Model")
    element(pg, "L1")
    set_field(pg, load_p(pg), 27.18)  # an edit outside example mode starts autosave
    pg.wait_for_timeout(2500)
    pg.goto(APP)
    pg.wait_for_timeout(2000)
    shot(pg, "L4_restore_offer", False)
    print(pg.locator("main").inner_text()[:300])
    b.close()
