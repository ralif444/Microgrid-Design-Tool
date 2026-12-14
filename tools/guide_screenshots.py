"""User-guide (buku panduan) screenshots: English UI, REAL engine, 1440x900 at 2x, guided example D2-LR with battery.

Usage: uv run --project backend python tools/guide_screenshots.py OUT_DIR
Needs the app running on localhost:8010 with MGAPP_ENGINE=REAL.
Writes OUT_DIR/G-<bab>-<nn>_<name>.png and OUT_DIR/inventory.md (id, caption draft, callout legend).
Cable sizing loads data/private/cable_tables.json when present, else the FICTITIOUS test fixture (marked in the inventory).
"""

import re
import subprocess
import sys
from datetime import date
from pathlib import Path

from playwright.sync_api import sync_playwright

OUT = Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)
ROOT = Path(__file__).resolve().parents[1]
REAL_TABLES = ROOT / "data" / "private" / "cable_tables.json"
TABLES = (
    REAL_TABLES
    if REAL_TABLES.exists()
    else ROOT / "tests" / "fixtures" / "FAKE_cable_tables_TEST_ONLY.json"
)
APP = "http://localhost:8010/"
VIEW = {"width": 1440, "height": 900}
MAXH = (
    1800  # a region taller than this is cut, so a figure stays readable on an A4 page
)
INV: list[str] = []  # inventory rows


def wait(pg, ms=1200):
    pg.wait_for_timeout(ms)


def area(pg, a):
    pg.locator("header").get_by_role("link", name=a, exact=True).first.click()
    wait(pg, 1500)


def sub(pg, label):
    pg.get_by_role("link", name=re.compile("^" + re.escape(label))).first.click()
    wait(pg, 1800)


def box_of(pg, sels):
    """Union bounding box (page coordinates) of the first match of each selector; None if none match."""
    boxes = []
    for s in sels if isinstance(sels, list) else [sels]:
        loc = pg.locator(s)
        if loc.count() and (b := loc.first.bounding_box()):
            boxes.append(b)
    if not boxes:
        return None
    sx, sy = pg.evaluate("[scrollX, scrollY]")
    x0, y0 = min(b["x"] for b in boxes) + sx, min(b["y"] for b in boxes) + sy
    x1 = max(b["x"] + b["width"] for b in boxes) + sx
    y1 = max(b["y"] + b["height"] for b in boxes) + sy
    return {"x": x0, "y": y0, "width": x1 - x0, "height": y1 - y0}


def annotate(pg, callouts):
    for n, (sels, _) in enumerate(callouts, 1):
        b = box_of(pg, sels)
        if not b:
            print("  callout missing:", n, sels)
            continue
        pg.evaluate(
            """([b, l]) => {
              const s = (el, css) => Object.assign(el.style, css);
              const r = document.createElement('div'); r.className = 'guide-callout';
              s(r, {position:'absolute', left:b.x-4+'px', top:b.y-4+'px', width:b.width+8+'px', height:b.height+8+'px',
                    border:'3px solid #da1e28', borderRadius:'4px', zIndex:9998, pointerEvents:'none'});
              const n = document.createElement('div'); n.className = 'guide-callout'; n.textContent = l;
              s(n, {position:'absolute', left:Math.max(2,b.x-36)+'px', top:Math.max(2,b.y-16)+'px', width:'28px', height:'28px',
                    borderRadius:'50%', background:'#da1e28', color:'#fff', font:'700 16px/28px sans-serif',
                    textAlign:'center', zIndex:9999, pointerEvents:'none'});
              document.body.append(r, n);
            }""",
            [b, str(n)],
        )


def cap(pg, gid, caption, region=None, callouts=(), pad=16, note=""):
    """Screenshot `region` (selector or list, union box) or the viewport; callouts = [(selectors, legend)]."""
    wait(pg)
    annotate(pg, callouts)
    path = OUT / f"{gid}.png"
    b = box_of(pg, region) if region else None
    if region and not b:
        print("  region missing, viewport instead:", gid, region)
    if b:
        total = pg.evaluate("document.documentElement.scrollHeight")
        y = max(0, b["y"] - pad)
        clip = {
            "x": max(0, b["x"] - pad - 36),
            "y": y,
            "width": min(VIEW["width"], b["width"] + 2 * pad + 36),
            "height": min(MAXH, b["height"] + 2 * pad, total - y),
        }
        pg.screenshot(path=str(path), full_page=True, clip=clip)
    else:
        pg.screenshot(path=str(path))
    pg.evaluate("document.querySelectorAll('.guide-callout').forEach(e => e.remove())")
    legend = "; ".join(f"({n}) {t}" for n, (_, t) in enumerate(callouts, 1)) or "-"
    INV.append(f"| {gid} | {caption} | {legend} | {note or '-'} |")
    print("shot", gid)


def run_whole_example(pg):
    pg.goto(APP)
    pg.get_by_role(
        "button", name=re.compile("^Open example D2-LR with battery")
    ).click()
    pg.wait_for_url("**/workspace/**")
    wait(pg, 1500)


HEADER_CALLOUTS = [
    (
        ['header a:text-is("Model")', 'header a:text-is("Report")'],
        "Area kerja: Model, Check, Studies, Report",
    ),
    ('a:text-is("Diagram")', "Sub-menu layar di dalam area"),
    (
        ['header :text-is("Save")', 'header :text-is("Open project file")'],
        "Simpan dan buka berkas proyek",
    ),
    (['header :text-is("Light")', 'header :text-is("Dark")'], "Tema terang/gelap"),
    (
        ['header :text-is("English")', 'header :text-is("Bahasa Indonesia")'],
        "Bahasa antarmuka",
    ),
    (
        [':text-is("Example mode")', ':text-is("Leave example mode")'],
        "Penanda mode contoh dan tombol keluar",
    ),
    (':text-is("Engine: REAL")', "Mesin perhitungan yang aktif"),
    (
        ['header a:text-is("Catalogue")', 'header a:text-is("About")'],
        "Katalog komponen dan Tentang aplikasi",
    ),
]
RESULT_SHEET = "article[aria-label^='Sheet:']"


def guided(b):
    pg = b.new_page(viewport=VIEW, device_scale_factor=2)
    pg.goto(APP)
    cap(pg, "G-03-01_start", "Tampilan awal aplikasi setelah dijalankan")
    cap(
        pg,
        "G-05-01_start_examples",
        "Layar Start: membuat proyek baru dan membuka contoh",
        region=["header", "main"],
        callouts=[
            ("main input >> nth=0", "Nama proyek"),
            (
                ["main input >> nth=1", "main input >> nth=2"],
                "Tegangan dan frekuensi nominal",
            ),
            ('main button:text-is("Create project")', "Tombol Create project"),
            ('main button:has-text("Open example D1")', "Daftar contoh proyek"),
            ('header :text-is("Open project file")', "Membuka berkas proyek tersimpan"),
        ],
    )
    run_whole_example(pg)
    cap(
        pg,
        "G-05-02_run_whole",
        "Contoh terbuka dalam mode contoh; tombol Run the whole example",
        callouts=[
            (
                'main button:text-is("Run the whole example")',
                "Menjalankan semua analisis secara berurutan",
            ),
            (
                [':text-is("Example mode")', ':text-is("Leave example mode")'],
                "Mode contoh",
            ),
            (
                ['main button:text-is("Run M1")', 'main button:text-is("Run M2")'],
                "Menjalankan M1/M2 langsung dari diagram",
            ),
        ],
    )
    pg.get_by_role("button", name="Run the whole example").first.click()
    pg.wait_for_url("**/report/**", timeout=300000)
    wait(pg, 2500)

    # Bab 4, 6: shell and workspace
    area(pg, "Model")
    pg.get_by_role("button", name="Fit to view").click()
    cap(
        pg, "G-04-01_shell", "Bagian-bagian tampilan aplikasi", callouts=HEADER_CALLOUTS
    )
    cap(
        pg,
        "G-05-03_save",
        "Tombol Save dan Open project file di header",
        region="header",
        callouts=[
            ('header :text-is("Save")', "Simpan proyek ke berkas JSON"),
            ('header :text-is("Open project file")', "Buka berkas proyek"),
        ],
    )
    cap(
        pg,
        "G-06-01_diagram",
        "Area Model: daftar elemen, diagram satu garis, dan inspector",
        callouts=[
            ("nav[aria-label='Elements']", "Daftar elemen per jenis"),
            (
                [
                    'main button:text-is("Zoom out")',
                    'main button:text-is("Fit to view")',
                ],
                "Kontrol zoom diagram",
            ),
            ("section[aria-label='Single-line diagram'] svg", "Diagram satu garis"),
            ("[class*='insp']", "Inspector elemen terpilih"),
            ('main button:text-is("+ Add inverter")', "Menambah elemen"),
        ],
    )
    pg.locator("nav[aria-label='Elements']").get_by_text(
        "INV1", exact=True
    ).first.click()
    cap(
        pg,
        "G-06-02_inspector",
        "Inspector untuk inverter INV1",
        callouts=[("[class*='insp']", "Parameter inverter yang dapat diubah")],
    )
    pg.locator("nav[aria-label='Elements']").get_by_text(
        "Project and system", exact=True
    ).first.click()
    cap(pg, "G-06-03_system", "Data proyek dan sistem")
    pg.locator("nav[aria-label='Elements']").get_by_text(
        "Design limits", exact=True
    ).first.click()
    cap(
        pg,
        "G-06-04_limits",
        "Batas desain (constraints); isian kosong berarti tidak dievaluasi",
        region="[class*='insp']",
    )

    # Bab 7-9: Model sub-screens
    sub(pg, "Loads")
    cap(
        pg,
        "G-07-01_loads",
        "Tabel beban",
        region=["h2:text-is('Load table')", "table[aria-label='Loads']"],
        callouts=[
            ('main button:text-is("+ Add load")', "Menambah beban"),
            ("table[aria-label='Loads']", "Bus, P, dan Q atau faktor daya per beban"),
        ],
    )
    cap(
        pg,
        "G-07-02_profile",
        "Profil beban harian 24 jam",
        region=[
            "h2:text-is('Daily load profile')",
            'main button:text-is("Remove profile")',
            "table[aria-label='Load profile']",
        ],
    )
    sub(pg, "Sizing advice")
    cap(
        pg,
        "G-08-01_sizing",
        "Saran ukuran (Sizing advice)",
        region=["form[aria-label='Sizing advice settings']", RESULT_SHEET],
        callouts=[
            ("form[aria-label='Sizing advice settings']", "Pengaturan saran ukuran"),
            ('main button:text-is("Re-run advice")', "Menjalankan ulang saran"),
            ("table[aria-label='Advice values']", "Nilai saran beserta dasarnya"),
            (
                ['main button:text-is("Accept")', 'main button:text-is("Skip")'],
                "Terima atau lewati saran",
            ),
            ("section[aria-label='Basis']", "Dasar dan riwayat hasil"),
        ],
    )
    sub(pg, "Network")
    for tab, gid, cap_text in [
        ("Buses", "G-09-01_buses", "Tab Buses"),
        ("Lines", "G-09-02_lines", "Tab Lines"),
        ("Inverters", "G-09-03_inverters", "Tab Inverters"),
    ]:
        pg.locator("main").get_by_role("tab", name=tab).first.click()
        wait(pg, 800)
        cap(
            pg,
            gid,
            f"Editor jaringan: {cap_text}",
            region=["main h1", "h2:text-is('Issues')"],
            callouts=[("main [role=tablist]", "Tab Buses, Lines, Inverters")]
            if tab == "Buses"
            else [],
        )

    # Bab 10-11: Check
    area(pg, "Check")
    cap(
        pg,
        "G-11-04_check_diagram",
        "Area Check: status, diagram berhasil, dan hasil di bawah diagram",
        callouts=[("section[aria-label='Check status']", "Ringkasan status M1 dan M2")],
    )
    sub(pg, "Power flow")
    cap(
        pg,
        "G-10-01_m1_ready",
        "Layar Power flow (M1): daftar kesiapan dan tombol Run M1",
        callouts=[
            ("h2:text-is('Readiness')", "Daftar kesiapan desain"),
            ('main button:text-is("Run M1")', "Menjalankan power flow"),
        ],
    )
    cap(
        pg,
        "G-10-02_m1_result",
        "Hasil power flow: status, angka kunci, dan tabel",
        region=[
            "section[aria-label='Status']",
            "section[aria-label='Basis']",
            "table[aria-label='System totals']",
        ],
        callouts=[
            ("section[aria-label='Status']", "Status hasil"),
            ("section[aria-label='Power flow key figures']", "Angka kunci (KPI)"),
            ("section[aria-label='Basis']", "Dasar dan riwayat hasil"),
            ("table[aria-label='System totals']", "Tabel total sistem"),
        ],
    )
    cap(
        pg,
        "G-10-03_m1_charts",
        "Profil tegangan bus dan tabel tegangan",
        region=[
            "section[aria-label='Power flow results'] figure >> nth=0",
            "table[aria-label='Bus voltages']",
        ],
    )
    cap(
        pg,
        "G-10-05_m1_inverters",
        "Keluaran dan pembebanan inverter",
        region=[
            "table[aria-label='Inverter outputs']",
            "section[aria-label='Power flow results'] figure >> nth=1",
        ],
    )
    cap(
        pg,
        "G-10-06_m1_sharing",
        "Saran pembagian daya antarinverter",
        region="section[aria-label='Power sharing advice']",
    )
    cap(
        pg,
        "G-10-07_m1_lines",
        "Pembebanan saluran dan aliran daya",
        region=[
            "section[aria-label='Power flow results'] figure >> nth=3",
            "table[aria-label='Line flows']",
        ],
    )
    sub(pg, "Constraint check")
    cap(
        pg,
        "G-11-01_m2_inputs",
        "Pengaturan constraint check (M2)",
        region="form[aria-label='Constraint check settings']",
        callouts=[
            (
                "form[aria-label='Constraint check settings'] input >> nth=0",
                "Margin desain inverter m_inv",
            ),
            ('main button:text-is("Run M2")', "Menjalankan constraint check"),
        ],
    )
    cap(
        pg,
        "G-11-02_m2_result",
        "Hasil constraint check: verdict, angka kunci, dan margin",
        region=[
            "section[aria-label='Status']",
            "table[aria-label='All evaluated margins']",
        ],
        callouts=[
            ("section[aria-label='Status']", "Verdict"),
            ("section[aria-label='Constraint check key figures']", "Angka kunci"),
            (
                "table[aria-label='All evaluated margins']",
                "Margin setiap batas yang dievaluasi",
            ),
        ],
    )
    cap(
        pg,
        "G-11-03_loadability",
        "Batas tidak dievaluasi dan loadability",
        region=[
            "h2:text-is('Not evaluated')",
            "section[aria-label='Constraint check results'] figure",
        ],
        callouts=[
            ("h2:text-is('Not evaluated')", "Daftar batas yang tidak dievaluasi"),
            (
                "section[aria-label='Constraint check results'] figure",
                "Sumbu loadability λ_c dan λ_s",
            ),
        ],
    )
    cap(
        pg,
        "G-11-05_sizingcheck",
        "Sizing check dari hasil jaringan",
        region="section[aria-label='Sizing check']",
    )

    # Bab 12: Studies
    area(pg, "Studies")
    cap(
        pg,
        "G-12-00_overview",
        "Ringkasan studi lanjutan",
        region=["main h1", "table[aria-label='Studies']"],
        callouts=[
            (
                "table[aria-label='Studies']",
                "Daftar studi, pertanyaan yang dijawab, dan hasil terakhir",
            )
        ],
    )
    studies = [
        (
            "Sensitivity",
            "G-12-01_sensitivity",
            "Sensitivity (M3a): pengaturan dan grafik tornado",
            "form[aria-label='Sensitivity settings']",
            "section[aria-label^='Results for'] >> nth=0",
            'main button:text-is("Run sensitivity")',
        ),
        (
            "Sweep",
            "G-12-02_sweep",
            "Sweep (M3b): sumbu, rentang, dan hasil per titik",
            "form[aria-label='Sweep settings']",
            "main figure >> nth=0",
            'main button:text-is("Run sweep")',
        ),
        (
            "Scenarios",
            "G-12-04_scenarios",
            "Scenarios (M3c): skenario dan perbandingan",
            "section[aria-label^='Scenario D2-LR base']",
            "main figure >> nth=0",
            'main button:text-is("Compare scenarios")',
        ),
        (
            "Envelope",
            "G-12-06_envelope",
            "Envelope (M3d): grid status dua parameter",
            "form[aria-label='Envelope settings']",
            "main figure >> nth=0",
            'main button:text-is("Run envelope")',
        ),
        (
            "Small-signal",
            "G-12-07_smallsignal",
            "Small-signal (M4a): kelas kestabilan dan nilai eigen",
            "form[aria-label='Small-signal settings']",
            "main figure >> nth=0",
            'main button:text-is("Run small-signal analysis")',
        ),
        (
            "Transient",
            "G-12-08_transient",
            "Transient (M4b): gangguan dan respons waktu",
            "form[aria-label='Transient settings']",
            "main figure >> nth=0",
            'main button:text-is("Run transient simulation")',
        ),
    ]
    for label, gid, text, form, fig, run in studies:
        sub(pg, label)
        cap(
            pg,
            gid,
            text,
            region=[form, "section[aria-label='Status']", fig],
            callouts=[
                (form, "Pengaturan analisis"),
                (run, "Tombol Run"),
                ("section[aria-label='Status']", "Status hasil"),
                (fig, "Grafik hasil"),
            ],
        )
    sub(pg, "Sensitivity")
    cap(
        pg,
        "G-12-01b_sensitivity_table",
        "Tabel peringkat sensitivitas",
        region="table[aria-label^='Sensitivity of'] >> nth=0",
    )
    sub(pg, "Sweep")
    cap(
        pg,
        "G-12-02b_sweep_kpi",
        "Angka kunci sweep: jumlah titik dan nilai pertama yang tidak feasible",
        region="section[aria-label='Sweep key figures']",
    )
    sub(pg, "Scenarios")
    cap(
        pg,
        "G-12-04b_compare_table",
        "Tabel perbandingan skenario terhadap skenario acuan",
        region="table[aria-label='Scenario comparison']",
    )
    pg.get_by_role("button", name=re.compile("^Run N.1 check")).click()
    wait(pg, 6000)
    cap(
        pg,
        "G-12-05_n1",
        "Hasil pemeriksaan N-1 (satu inverter dilepas per skenario)",
        region=["section[aria-label='Status']", "main figure >> nth=2"],
    )
    sub(pg, "Small-signal")
    cap(
        pg,
        "G-12-07b_modes",
        "Tabel mode dominan dan nilai eigen",
        region=[
            "table[aria-label='Dominant modes']",
            "table[aria-label='Eigenvalues']",
        ],
    )
    sub(pg, "Transient")
    cap(
        pg,
        "G-12-09_transient_result",
        "Angka kunci transien dan respons tegangan",
        region=["section[aria-label='Transient key figures']", "main figure >> nth=1"],
    )

    sub(pg, "Cable and breaker sizing")
    pg.locator("main input[type=file]").set_input_files(str(TABLES))
    wait(pg, 1500)
    if (
        TABLES != REAL_TABLES
    ):  # the fictitious table only covers D_DUCT with Al/XLPE (and B1 Cu/PVC)
        pg.get_by_label("Conductor", exact=True).select_option("AL")
    pg.locator("main").get_by_role("button", name="Run cable sizing").click()
    wait(pg, 5000)
    fake = (
        ""
        if TABLES == REAL_TABLES
        else "Tabel FIKTIF (fixture uji), ambil ulang dengan tabel asli"
    )
    cap(
        pg,
        "G-12-10_cable",
        "Ukuran kabel dan pemutus: pengaturan instalasi",
        region="form[aria-label='Cable sizing settings']",
        callouts=[
            ("main input[type=file]", "Memuat berkas tabel standar (JSON)"),
            ("form[aria-label='Cable sizing settings']", "Pengaturan instalasi"),
            ('main button:text-is("Run cable sizing")', "Tombol Run"),
        ],
        note=fake,
    )
    cap(
        pg,
        "G-12-10b_cable_result",
        "Hasil ukuran kabel dan pemutus per saluran",
        region=[
            "section[aria-label='Status']",
            "table[aria-label='Cable and breaker sizing results']",
        ],
        note=fake,
    )
    sub(pg, "Battery adequacy")
    cap(
        pg,
        "G-12-11_battery",
        "Kecukupan baterai: status, tabel per bank, dan grafik SoC",
        region=["main h1", "main figure"],
        callouts=[
            ('main button:text-is("Run battery adequacy")', "Jam mulai dan tombol Run"),
            ("section[aria-label='Status']", "Status hasil"),
            ("main table >> nth=0", "Hasil daya dan otonomi per bank"),
            ("main figure", "Keadaan muatan (SoC) sepanjang hari"),
        ],
    )

    # Bab 13: Report and run history
    area(pg, "Report")
    cap(
        pg,
        "G-13-01_report",
        "Laporan: verdict dan batas pembatas",
        region=[
            'main button:text-is("Print / Save as PDF")',
            "main h1",
            "h2:has-text('2 Limiting constraints')",
        ],
        callouts=[
            (
                'main button:text-is("Print / Save as PDF")',
                "Cetak atau simpan sebagai PDF",
            ),
            ("h2:has-text('1 Verdict')", "Bagian-bagian laporan bernomor"),
        ],
    )
    cap(
        pg,
        "G-13-05_report_trace",
        "Laporan: ketertelusuran (hash RunRecord)",
        region=["h2:has-text('7 Traceability')", "table[aria-label='Traceability']"],
    )
    pg.emulate_media(media="print")
    cap(pg, "G-13-02_report_print", "Tampilan cetak laporan")
    pg.emulate_media(media="screen")
    sub(pg, "Run history")
    cap(
        pg,
        "G-13-03_runs",
        "Riwayat run",
        region=["main h1", "section[aria-label='Compare runs']"],
        callouts=[
            ("table[aria-label='Runs']", "Daftar run: waktu, jenis, status, hash"),
            (
                [
                    'main button:has-text("View") >> nth=0',
                    'main button:has-text("Re-run") >> nth=0',
                ],
                "View, Export, Verify, Re-run",
            ),
            ("section[aria-label='Compare runs']", "Membandingkan dua run"),
        ],
    )
    pg.locator("main").get_by_role("button", name=re.compile("^Verify run")).nth(
        1
    ).click()
    wait(pg, 2500)
    cap(pg, "G-13-04_verify", "Hasil verifikasi run", region="main")
    pg.locator("main").get_by_role("button", name=re.compile("^View run")).nth(
        1
    ).click()
    wait(pg, 2000)
    cap(pg, "G-13-06_run_detail", "Detail run")

    # Bab 14-15
    pg.get_by_role("link", name="Catalogue").first.click()
    cap(
        pg,
        "G-14-01_catalogue",
        "Katalog komponen",
        callouts=[
            ('main button:text-is("Save catalogue")', "Simpan katalog"),
            ('main button:text-is("+ Add inverter entry")', "Menambah entri katalog"),
        ],
    )
    pg.get_by_role("link", name="About").first.click()
    cap(pg, "G-15-01_about", "Tentang aplikasi: versi dan batas aktif", region="main")
    cap(
        pg,
        "G-15-02_glossary",
        "Glosarium di layar About",
        region=["main h2:text-is('Glossary')", "main table >> nth=2"],
    )

    # Bab 4, 9, 16: edits on the example (stale, guards, caps)
    area(pg, "Model")
    sub(pg, "Network")
    pg.locator("main").get_by_role("button", name="Delete B2").first.click()
    cap(pg, "G-09-05_delete_guard", "Pengaman saat menghapus bus yang masih terhubung")
    pg.keyboard.press("Escape")
    area(pg, "Model")
    pg.locator("nav[aria-label='Elements']").get_by_text("L1", exact=True).first.click()
    p_field = pg.locator("[class*='insp'] input").first
    p_field.fill("27.18")
    p_field.press("Tab")
    area(pg, "Check")
    sub(pg, "Power flow")
    cap(pg, "G-04-02_stale", "Penanda hasil kedaluwarsa setelah desain diubah")
    sub(pg, "Constraint check")
    cap(
        pg,
        "G-04-03_gated",
        "Tombol Run nonaktif sampai prasyarat terpenuhi",
        region=[
            "section[aria-label='Check status']",
            "form[aria-label='Constraint check settings']",
        ],
    )
    pg.close()


def mini(b):
    """Fresh browser (no autosave): an empty project for the error and refusal states."""
    pg = b.new_page(viewport=VIEW, device_scale_factor=2)
    pg.goto(APP)
    ins = pg.locator("main input")
    ins.nth(0).fill("Proyek latihan")
    ins.nth(1).fill("0.4")
    pg.get_by_role("button", name="Create project").click()
    wait(pg, 2000)
    cap(pg, "G-05-04_new_project", "Proyek baru yang masih kosong")
    area(pg, "Check")
    sub(pg, "Power flow")
    pg.locator("main").get_by_role("button", name="Run M1").first.click()
    wait(pg, 3000)
    cap(
        pg,
        "G-10-04_m1_invalid",
        "Run ditolak (INPUT_INVALID) dengan daftar semua masalah",
        region=["section[aria-label='Check status']", "section[aria-label='Status']"],
    )
    area(pg, "Model")
    sub(pg, "Loads")
    pg.locator("main").get_by_role("button", name="+ Add load").click()
    wait(pg, 800)
    p = pg.get_by_label(re.compile(r"^P of L\d"))
    p.first.fill("-1")
    p.first.press("Tab")
    cap(
        pg,
        "G-07-03_invalid",
        "Validasi langsung pada isian yang tidak valid",
        region="main",
    )
    pg.close()

    pg = b.new_page(viewport=VIEW, device_scale_factor=2)
    pg.goto(APP)
    bad = OUT / "_broken_project.json"
    bad.write_text("{ not json")
    with pg.expect_file_chooser() as fc:
        pg.locator("header").get_by_text("Open project file").first.click()
    fc.value.set_files(str(bad))
    wait(pg, 2000)
    cap(
        pg,
        "G-16-02_import_reject",
        "Berkas proyek ditolak saat dibuka",
        callouts=[(":text('Nothing was loaded')", "Pesan penolakan berkas")],
    )
    bad.unlink()
    run_whole_example(pg)
    area(pg, "Check")
    sub(pg, "Power flow")
    pg.locator("main").get_by_role("button", name="Run M1").first.click()
    wait(pg, 3000)
    area(pg, "Studies")
    sub(pg, "Sweep")
    steps = pg.locator("form[aria-label='Sweep settings']").get_by_label(
        re.compile("[Ss]teps|[Pp]oints")
    )
    if steps.count():
        steps.first.fill("2000")
        steps.first.press("Tab")
    else:
        print("  sweep step field not found")
    cap(
        pg,
        "G-16-01_sweep_cap",
        "Jumlah titik sweep melebihi SWEEP_CAP",
        region="form[aria-label='Sweep settings']",
    )
    pg.close()


with sync_playwright() as p:
    b = p.chromium.launch()
    guided(b)
    mini(b)
    b.close()

commit = subprocess.run(
    ["git", "-C", str(ROOT), "rev-parse", "--short", "HEAD"],
    capture_output=True,
    text=True,
    check=True,
).stdout.strip()
INV.sort()
(OUT / "inventory.md").write_text(
    f"# Inventaris tangkapan layar buku panduan\n\nDiambil {date.today()} dari commit `{commit}`, engine REAL, UI bahasa Inggris, 1440x900 @2x.\n\n"
    "| ID | Keterangan (draf) | Callout | Catatan |\n|---|---|---|---|\n"
    + "\n".join(INV)
    + "\n"
)
print(len(INV), "shots ->", OUT)
