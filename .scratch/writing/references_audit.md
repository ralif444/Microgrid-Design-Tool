# Reference audit: Bab I–V (streamlined list)

Status: needs-info (author confirms the items in "Still to confirm" before drafting). Current list: round 2, 44 entries.

Audited 2026-12-09 against the planned text: `outline_bab1-3.md` and `outline_bab4_bab5.md`. Base: the DAFTAR PUSTAKA of draft v2 (`Skripsi/Literature Review/Revisi V2/DRAF_TA_Bab1-3_v2.md`, 63 entries, 13 open [PERLU REF] markers). Candidate sources came from `verified Sources.md`, `docs/CASE_DATA_SOURCES.md`, Doc 13 and the base catalogue (`base-v2.json` provenance).

## Round 2 (2026-12-09, user): cut to 44 — this is the current list

Rules from the user: Bab I cites about 8–10 sources; keep only the design tools the argument needs; methods cite only what is actually used; the whole list under 60; map the model (mathematical) sources to what M1–M5 really use. Round 1 below stays as the verification record; every entry kept here was verified there.

### Bab I: 10 sources, and how 1.1 is rephrased

| 1.1 part | Sources | Rephrasing |
|---|---|---|
| 1.1.1 global | [1] SDG7 (access gap), [2] IEA (fossil share), [3] IPCC SYR (warming) | Drop the Riva, Gielen, IPCC WG I and net-zero sentences; one sentence each for access, fossil share, warming. |
| 1.1.2 remote and Indonesia | [4] Come Zebra (off-grid relies on diesel; hybrid PV–diesel cheaper), [5] PLN (PLTD 3,521 MW, RE 98.33 %), [6] Kepmen BPP (isolated 2,677 vs national 1,025 Rp/kWh) | Drop BIG, Wirawan, Aditya and the NDC: "Indonesia is an archipelago" needs no number; the BPP ratio carries the cost argument. |
| 1.1.3 causes | [7] Olivares (isolated microgrid: no PCC, V/f held by the DERs, droop widely used and its weaknesses), [8] IEEE 1547.4 (studies required for each island mode) | Keep the four causes as claims and point to Bab II (2.2–2.6) for the detail; move every stacked technical citation ("[37], [38], [39], [10], [40], [29]") out of Bab I. |
| 1.1.4–1.1.6 tools and gap | [9] Hasan (sizing in HOMER, then a separate power-system tool; "few studies combine both"), [10] De Mel (design models often leave out power flow, giving infeasible designs) | The tool survey moves to 2.8; Bab I states the gap in two sentences on these two sources, scoped to the reviewed literature. |

### Design tools: 5 kept (2.8)

| Kept | Why it is needed |
|---|---|
| [9] Hasan 2026 | The two-tool workflow (sizing, then electrical check): the problem the tool addresses |
| [10] De Mel 2022 | Why sizing alone can give an infeasible design |
| [31] Polanco 2023 | Closest techno-economic tool for isolated microgrids; stated a pass criterion before testing (the precedent for 3.11); architecture with the calculation layer separate from the display layer (3.4) |
| [32] Azam 2026 | Island case: HOMER Pro sizing, then a MATLAB stability check |
| [33] Plietzsch 2022 | Dynamic-tool class: power flow with droop dynamics already exists, so the combination is not claimed as new |

Cut: Perera 2013, Fioriti 2021, Dougier 2021 (examples of sizing tools; Polanco represents the class), Cuesta 2020 (social factors, not the gap), Salehi 2022 (tool list and a control remark). Rephrase 2.8.1 as two classes with one or two examples each.

### Methods: only what is used

| Use in Bab III / IV | Kept |
|---|---|
| 3.1 rancang bangun framing | [37] Peffers 2007 |
| 3.6.5, 3.11, 4.4–4.7 V&V terms; validation is not calibration (WP-1) | [34] Oberkampf & Roy 2010 |
| 3.11, 4.2.3 reproducibility (versions, hashes, replay) | [35] Sandve 2013 |
| 3.11, 4.6 boundary test: prediction frozen first; post-hoc pass rule disclosed | [36] Nosek 2018 |
| 2.7, 3.6.6 cable and overload check | [29] PUIL 2011, [30] Permen ESDM 7/2021 |
| 3.6.5, 3.13 PSIM layers 1 and 2 | [38] PSIM guide, [19] Pogaku (inverter table), [41] Liserre (p.u. scaling), [42] Holmes (PWM delay), [43] Baeckeland (current limiter) |
| 3.6.5, 4.4 damping fit | [44] Hua & Sarkar (matrix pencil) |
| 3.8 catalogue reference designs | [39] TRUMPF manual, [40] First Cable N2XY |

Cut: Jia & Harman 2011. The injection catalogue I1–I8 is described as the author's verification design under [34]; no mutation-testing analogy.

### Model (mathematical) sources: needed vs. not

| Model / use | Needed | Status |
|---|---|---|
| Droop law (M1 Eq. 3.1–3.4) | [13] Chandorkar 1993, [14] Guerrero 2011 (slope from the allowed band, midpoint convention 3.6.2) | keep |
| Power sharing, feasible ≠ stable | [15] Simpson-Porco 2013 | keep |
| GFM vs GFL, cascaded loops | [11] Rocabert 2012, [12] Rathnayake 2021 | keep |
| Reduction chain A1–A6, A4 (X at nominal ω) | [16] Schiffer 2016 | keep |
| ROM and time-scale separation, validity indicators r_τ, κ, r_in (Eq. 3.30) | [17] Mariani 2015, [18] Mariani 2014 (M4 equations 3.6.4) | keep |
| Small-signal model, participation factors (M4), τ order of magnitude | [19] Pogaku 2007, [28] Eberlein 2021 | keep |
| Gain limits shrinking with load and R (R1, critical k_m) | [27] Barklund 2008 | keep |
| Droop power flow without slack (M1), literature cases (4.3) | [20] Abdelaziz 2013, [21] Bayat 2022, [22] Hameed 2019 | keep |
| Constraints and loadability λ (M2, M3) | [23] Abdelaziz 2014, [24] Abdelaziz & El-Saadany 2014 | keep |
| λ_s as an optimistic upper bound (M3) | [25] Sauer & Pai 1990 | keep |
| Stability classes (TS class, R1 screen) | [26] Farrokhabadi 2020 | keep |
| Other solver families (DBFS, HELM, generalised, unbalanced, QSTS, DE) | Díaz 2016, Morgan 2022, Ren & Zhang 2018, Cunha 2021a, Bai 2022, Kumar 2021 | **cut**: the engine uses Newton; 2.4.2 names the BFS alternative through [22] and says the others exist without a catalogue. Gambar 2.3 is redrawn from [20]–[22]. |
| GFM steady-state equivalent with limiter | Cunha 2021b | **cut**: the limiter is out of the model (A2); 2.5.7 keeps the statement without the number. |
| Load models (ZIP, U2 option) | Kumar 2021 | **cut**: the engine is constant PQ. |
| Quadratic droop | Simpson-Porco 2017 | **cut**: not modelled. |
| Stability bounds and limit cycles of droop | Böttcher 2023 | **cut**: [27] and the boundary test carry the gain-limit argument. |
| Rotated droop, coupling L_c/R_c | Campo-Ossa 2025 | **cut**: not modelled (the reactor result has no section). |
| CIGRE LV case | Song 2021 | **cut**: [26] gives the stability classes. |
| GFL in low inertia; GFM reviews | Aljarrah 2024, Tozak 2024, Wang 2020, Salem 2025 | **cut**: [11], [12] cover GFM vs GFL; the VSG-equivalence sentence is dropped. |
| Hierarchical control Part I | Guerrero 2013 | **cut**: [14] carries the band convention. |
| Accurate power control | Li & Kao 2009 | **cut**: the band-based slope design is in [14]. |
| Line limits | El-Sayed 2022, Jithendranath 2021, IEEE 738 | **cut**: line current limit = manufacturer ampacity [40] and PUIL [29]; [23] for the constraint form. |

### Count

| Group | Kept |
|---|---|
| Bab I background and gap | 10 |
| Control and model foundations | 18 |
| Standards and regulation (PUIL, Permen) | 2 |
| Design tools (beyond Bab I) | 3 |
| Method (V&V, DSRM) | 4 |
| PSIM model and catalogue | 7 |
| **Total** | **44** |

Room for up to 15 more; if the examiner asks for more breadth in 2.10, re-add first from: Wang 2020, El-Sayed 2022, Díaz 2016, Wirawan 2021.

### Current list (IEEE, numbered by planned first citation)

[1] IEA, IRENA, UNSD, World Bank, and WHO, *Tracking SDG 7: The Energy Progress Report 2026*. Washington, DC, USA: World Bank, 2026. [Online]. Available: https://trackingsdg7.esmap.org/
[2] International Energy Agency, *Global Energy Review 2026*. Paris, France: IEA, 2026. [Online]. Available: https://www.iea.org/reports/global-energy-review-2026
[3] IPCC, "Summary for policymakers," in *Climate Change 2023: Synthesis Report*, H. Lee and J. Romero, Eds. Geneva, Switzerland: IPCC, 2023, pp. 1–34, doi: 10.59327/IPCC/AR6-9789291691647.001.
[4] E. I. Come Zebra, H. J. van der Windt, G. Nhumaio, and A. P. C. Faaij, "A review of hybrid renewable energy systems in mini-grids for off-grid electrification in developing countries," *Renew. Sustain. Energy Rev.*, vol. 144, Art. no. 111036, Jul. 2021, doi: 10.1016/j.rser.2021.111036.
[5] PT PLN (Persero), *Statistik PLN 2023*. Jakarta, Indonesia: PLN, 2024. [Online]. Available: https://web.pln.co.id/statics/uploads/2024/08/Statistik-PLN-2023-29.7.24-1.pdf
[6] Menteri Energi dan Sumber Daya Mineral, *Keputusan Menteri ESDM No. 1772 K/20/MEM/2018 tentang Besaran Biaya Pokok Penyediaan Pembangkitan PT PLN (Persero) Tahun 2017*. Jakarta, Indonesia: Kementerian ESDM, 2018. [Online]. Available: https://jdih.esdm.go.id/common/dokumen-external/Kepmen-esdm-1772-Thn%202018.pdf
[7] D. E. Olivares *et al.*, "Trends in microgrid control," *IEEE Trans. Smart Grid*, vol. 5, no. 4, pp. 1905–1919, Jul. 2014, doi: 10.1109/TSG.2013.2295514.
[8] *IEEE Guide for Design, Operation, and Integration of Distributed Resource Island Systems with Electric Power Systems*, IEEE Std 1547.4-2011, 2011, doi: 10.1109/IEEESTD.2011.5960751.
[9] M. M. Hasan, K. Refat, M. Ali, M. Alam, O. Obaidi, and M. Ali, "Design and techno-economic validation of a university campus hybrid microgrid using HOMER Pro and DIgSILENT PowerFactory," *Sci. Rep.*, vol. 16, Art. no. 17248, Apr. 2026, doi: 10.1038/s41598-026-45872-9.
[10] I. A. De Mel, O. V. Klymenko, and M. Short, "Balancing accuracy and complexity in optimisation models of distributed energy systems and microgrids with optimal power flow: A review," *Sustain. Energy Technol. Assess.*, vol. 52, Art. no. 102066, Aug. 2022, doi: 10.1016/j.seta.2022.102066.
[11] J. Rocabert, A. Luna, F. Blaabjerg, and P. Rodríguez, "Control of power converters in AC microgrids," *IEEE Trans. Power Electron.*, vol. 27, no. 11, pp. 4734–4749, Nov. 2012, doi: 10.1109/TPEL.2012.2199334.
[12] D. B. Rathnayake, M. Akrami, C. Phurailatpam, S. P. Me, S. Hadavi, G. Jayasinghe, S. Zabihi, and B. Bahrani, "Grid forming inverter modeling, control, and applications," *IEEE Access*, vol. 9, pp. 114781–114807, Aug. 2021, doi: 10.1109/ACCESS.2021.3104617.
[13] M. C. Chandorkar, D. M. Divan, and R. Adapa, "Control of parallel connected inverters in standalone ac supply systems," *IEEE Trans. Ind. Appl.*, vol. 29, no. 1, pp. 136–143, Jan./Feb. 1993, doi: 10.1109/28.195899.
[14] J. M. Guerrero, J. C. Vasquez, J. Matas, L. García de Vicuña, and M. Castilla, "Hierarchical control of droop-controlled AC and DC microgrids—A general approach toward standardization," *IEEE Trans. Ind. Electron.*, vol. 58, no. 1, pp. 158–172, Jan. 2011, doi: 10.1109/TIE.2010.2066534.
[15] J. W. Simpson-Porco, F. Dörfler, and F. Bullo, "Synchronization and power sharing for droop-controlled inverters in islanded microgrids," *Automatica*, vol. 49, no. 9, pp. 2603–2611, Sep. 2013, doi: 10.1016/j.automatica.2013.05.018.
[16] J. Schiffer, D. Zonetti, R. Ortega, A. M. Stanković, T. Sezi, and J. Raisch, "A survey on modeling of microgrids—From fundamental physics to phasors and voltage sources," *Automatica*, vol. 74, pp. 135–150, 2016, doi: 10.1016/j.automatica.2016.07.036.
[17] V. Mariani, F. Vasca, J. C. Vásquez, and J. M. Guerrero, "Model order reductions for stability analysis of islanded microgrids with droop control," *IEEE Trans. Ind. Electron.*, vol. 62, no. 7, pp. 4344–4354, Jul. 2015, doi: 10.1109/TIE.2014.2381151.
[18] V. Mariani, F. Vasca, and J. M. Guerrero, "Analysis of droop controlled parallel inverters in islanded microgrids," in *Proc. IEEE Int. Energy Conf. (ENERGYCON)*, Dubrovnik, Croatia, May 2014, pp. 1304–1309, doi: 10.1109/ENERGYCON.2014.6850591.
[19] N. Pogaku, M. Prodanovic, and T. C. Green, "Modeling, analysis and testing of autonomous operation of an inverter-based microgrid," *IEEE Trans. Power Electron.*, vol. 22, no. 2, pp. 613–625, Mar. 2007, doi: 10.1109/TPEL.2006.890003.
[20] M. M. A. Abdelaziz, H. E. Farag, E. F. El-Saadany, and Y. A.-R. I. Mohamed, "A novel and generalized three-phase power flow algorithm for islanded microgrids using a Newton trust region method," *IEEE Trans. Power Syst.*, vol. 28, no. 1, pp. 190–201, Feb. 2013, doi: 10.1109/TPWRS.2012.2195785.
[21] M. Bayat, M. Mehrabi Koushki, A. A. Ghadimi, M. Tostado-Véliz, and F. Jurado, "Comprehensive enhanced Newton Raphson approach for power flow analysis in droop-controlled islanded AC microgrids," *Int. J. Electr. Power Energy Syst.*, vol. 143, Art. no. 108493, 2022, doi: 10.1016/j.ijepes.2022.108493.
[22] F. Hameed, M. Al Hosani, and H. H. Zeineldin, "A modified backward/forward sweep load flow method for islanded radial microgrids," *IEEE Trans. Smart Grid*, vol. 10, no. 1, pp. 910–918, Jan. 2019, doi: 10.1109/TSG.2017.2754551.
[23] M. M. A. Abdelaziz, H. E. Farag, and E. F. El-Saadany, "Optimum droop parameter settings of islanded microgrids with renewable energy resources," *IEEE Trans. Sustain. Energy*, vol. 5, no. 2, pp. 434–445, Apr. 2014, doi: 10.1109/TSTE.2013.2293201.
[24] M. M. A. Abdelaziz and E. F. El-Saadany, "Maximum loadability consideration in droop-controlled islanded microgrids optimal power flow," *Electr. Power Syst. Res.*, vol. 106, pp. 168–179, 2014, doi: 10.1016/j.epsr.2013.08.020.
[25] P. W. Sauer and M. A. Pai, "Power system steady-state stability and the load-flow Jacobian," *IEEE Trans. Power Syst.*, vol. 5, no. 4, pp. 1374–1383, Nov. 1990, doi: 10.1109/59.99389.
[26] M. Farrokhabadi *et al.*, "Microgrid stability definitions, analysis, and examples," *IEEE Trans. Power Syst.*, vol. 35, no. 1, pp. 13–29, Jan. 2020, doi: 10.1109/TPWRS.2019.2925703.
[27] E. Barklund, N. Pogaku, M. Prodanovic, C. Hernandez-Aramburo, and T. C. Green, "Energy management in autonomous microgrid using stability-constrained droop control of inverters," *IEEE Trans. Power Electron.*, vol. 23, no. 5, pp. 2346–2352, Sep. 2008, doi: 10.1109/TPEL.2008.2001910.
[28] S. Eberlein and K. Rudion, "Small-signal stability modelling, sensitivity analysis and optimization of droop controlled inverters in LV microgrids," *Int. J. Electr. Power Energy Syst.*, vol. 125, Art. no. 106404, 2021, doi: 10.1016/j.ijepes.2020.106404.
[29] Badan Standardisasi Nasional, *Persyaratan Umum Instalasi Listrik 2011 (PUIL 2011)*, SNI 0225:2011. Jakarta, Indonesia: BSN, 2011.
[30] Menteri Energi dan Sumber Daya Mineral, *Peraturan Menteri ESDM No. 7 Tahun 2021 tentang Penerapan Standardisasi Bidang Ketenagalistrikan dan Pembubuhan Tanda SNI dan/atau Tanda Keselamatan*. Jakarta, Indonesia: Kementerian ESDM, 2021. [Online]. Available: https://jdih.esdm.go.id/storage/document/Permen%20ESDM%20No.%207%20Tahun%202021.pdf
[31] J.-F. Polanco, A. Esparza, J. Singh, M. Gonzalez-Rodríguez, J.-M. Clairand, R. Nutter, and P. Dauenhauer, "A new toolkit for energy planning for isolated microgrids," *IEEE Access*, vol. 11, pp. 93815–93827, 2023, doi: 10.1109/ACCESS.2023.3304546.
[32] E. Azam, M. F. Ali, and M. A. Razzak, "Smart hybrid microgrid for island electrification: Integrated techno-economic optimization, dynamic stability, and demand response," *Energy Convers. Manage.: X*, vol. 30, Art. no. 101656, May 2026, doi: 10.1016/j.ecmx.2026.101656.
[33] A. Plietzsch, R. Kogler, S. Auer, J. Merino, A. Gil-de-Muro, J. Liße, C. Vogel, and F. Hellmann, "PowerDynamics.jl—An experimentally validated open-source package for the dynamical analysis of power grids," *SoftwareX*, vol. 17, Art. no. 100861, 2022, doi: 10.1016/j.softx.2021.100861.
[34] W. L. Oberkampf and C. J. Roy, *Verification and Validation in Scientific Computing*. Cambridge, U.K.: Cambridge Univ. Press, 2010, doi: 10.1017/CBO9780511760396.
[35] G. K. Sandve, A. Nekrutenko, J. Taylor, and E. Hovig, "Ten simple rules for reproducible computational research," *PLoS Comput. Biol.*, vol. 9, no. 10, Art. no. e1003285, Oct. 2013, doi: 10.1371/journal.pcbi.1003285.
[36] B. A. Nosek, C. R. Ebersole, A. C. DeHaven, and D. T. Mellor, "The preregistration revolution," *Proc. Natl. Acad. Sci. USA*, vol. 115, no. 11, pp. 2600–2606, Mar. 2018, doi: 10.1073/pnas.1708274114.
[37] K. Peffers, T. Tuunanen, M. A. Rothenberger, and S. Chatterjee, "A design science research methodology for information systems research," *J. Manage. Inf. Syst.*, vol. 24, no. 3, pp. 45–77, Dec. 2007, doi: 10.2753/MIS0742-1222240302.
[38] Powersim Inc., *PSIM User's Guide*, Version 9.0, Release 3, May 2010. (Software used: PSIM Professional 9.1.4.400.)
[39] TRUMPF Hüttinger, *Operator's Manual TruConvert AC 3025, TruConvert System Control, TruConvert Modular*, doc. A67-0141-00.BKen-001-12, Ed. 2025-02-24.
[40] PT First Cable, "N2XY Cu/XLPE/PVC 600/1000 V, IEC 60502-1," product data page. [Online]. Available: https://firstcable.co.id/product/n2xy-50 (accessed Nov. 16, 2026).
[41] M. Liserre, F. Blaabjerg, and S. Hansen, "Design and control of an LCL-filter-based three-phase active rectifier," *IEEE Trans. Ind. Appl.*, vol. 41, no. 5, pp. 1281–1291, Sep./Oct. 2005, doi: 10.1109/TIA.2005.853373.
[42] D. G. Holmes, T. A. Lipo, B. P. McGrath, and W. Y. Kong, "Optimized design of stationary frame three phase AC current regulators," *IEEE Trans. Power Electron.*, vol. 24, no. 11, pp. 2417–2426, Nov. 2009, doi: 10.1109/TPEL.2009.2029548.
[43] N. Baeckeland, D. Chatterjee, M. Lu, B. Johnson, and G.-S. Seo, "Overcurrent limiting in grid-forming inverters: A comprehensive review and discussion," *IEEE Trans. Power Electron.*, vol. 39, no. 11, pp. 14493–14517, Nov. 2024, doi: 10.1109/TPEL.2024.3430316.
[44] Y. Hua and T. K. Sarkar, "Matrix pencil method for estimating parameters of exponentially damped/undamped sinusoids in noise," *IEEE Trans. Acoust., Speech, Signal Process.*, vol. 38, no. 5, pp. 814–824, May 1990, doi: 10.1109/29.56027.

## How each entry was checked

- **DOI entries (68).** Each was resolved on Crossref, and its title, volume, first page and year were compared with the list. All 68 match. The one exception is a known edition-year difference: [7] carries 2021, while Crossref gives 2023 for the CUP print. The IPCC citation year 2021 is correct, so no change is needed.
- **Retraction check.** Crossref `updated-by` was checked for all 68 DOIs and none carries a retraction, correction or expression of concern.
- **Non-DOI entries** (reports, regulations, standards, manuals, web pages) were traced to an official URL or to a file on disk. The trace is given per entry below.
- **Scope of the check.** It confirms that each reference exists and that its metadata is right. It does not confirm that every cited sentence matches the source. The rows marked *read* were matched to a quoted passage in `verified Sources.md`, `CASE_DATA_SOURCES.md` or the literature ledger. The rows marked *read before citing* need the author to look at the passage.

## Result in numbers

| | Count |
|---|---|
| v2 entries | 63 |
| Dropped (not needed by Bab I–V) | 4 |
| Added (gaps in v2, new Bab II/III sections, PSIM model, catalogue) | 18 |
| **Final list** | **77** |
| [PERLU REF] markers in v2 | 13: 7 closed with a source, 6 closed by cutting or rewording the claim |
| Entries with no traceable source | 0 |

## Dropped (4)

| v2 | Reference | Why |
|---|---|---|
| [57] | Abdelwahab & Vokony 2026 | Cited once, "for context only", and v2 itself notes that the survey contradicts itself (2.1). Nothing in Bab IV leans on it. |
| [59] | Keyvani-Boroujeni et al. 2021 | One Hopf gain value in 2.2.3 for a different network. Bab IV 4.8 finds its own critical k_m by bisection, so this value is not used. |
| [62] | Colorado et al. 2022 | Used only for a Monte Carlo sample-size rule (2.5.6, with an unverified [ASUMSI]) and for an islanding transition that is out of scope. The tool has no probabilistic analysis. Cut that paragraph of 2.5.6; [35] stays for the constraints. |
| [63] | Guerrero et al. 2013, Part II | Cited only to explain why batch B08 held six papers (3.3). Its topics (power quality, storage, AC/DC) are not used. |

Also removed: the candidates in `verified Sources.md` that were never adopted, because each is either unverified or outside the allowed source types:
- Sinha & Chandel 2014: the "19 tools" count comes only from citing papers;
- the HOMER manual (vendor, flywheel context);
- Nugraha 2024 (JAETS);
- the RUPTL decree (number not confirmed);
- IEC 60287-1-1 (replaced by PUIL 2011);
- IEA *Electricity 2024*;
- NREL SERIG;
- IEEE 1547-2018, 2030.7, 2030.8 and IEC TS 62898 (never reviewed, and nothing in Bab IV uses them).

## [PERLU REF] markers in v2: what happens to each

| v2 line | Claim | Action |
|---|---|---|
| 8 | Electricity supports health, education and water | **Cut the sentence.** The next sentence, which [1] supports, carries the point. |
| 11 | The power sector is a large CO₂ source | **Cut the sentence.** No verified source ranks the power sector. [5] (energy CO₂ is two-thirds of GHG) already carries the argument. |
| 14 | Indonesian net-zero target | **New [8]** Second NDC 2025 ("Net Zero Emissions by 2060 or sooner"). Drop "rencana penambahan pembangkit EBT", whose RUPTL number is unconfirmed. |
| 25 | Indonesia is archipelagic | **New [16]** BIG 2024 (17,380 named islands). |
| 25 | "Most remote areas rely on diesel" | **Cut the sentence.** [17]–[20] already show diesel dependence with numbers; the only explicit source is outside the allowed venues. |
| 31 | Size of the emission reduction from hybrid systems | **Remove the marker.** v2 already says no quantitative claim is made. |
| 67 | LV cable ampacity per PUIL/SPLN | **New [64]** PUIL 2011, with **[65]** Permen ESDM 7/2021 for the PUIL 2020 legal edition (K-08). |
| 76 | HOMER Pro followed by PowerFactory | **New [48]** Hasan et al. 2026 (*read*: "few studies combine both tools"). |
| 90, 637 | HOMER does not model P/Q | **Reword** to "design models often leave out power-flow equations" and cite **new [59]** De Mel et al. 2022 (*read*: abstract and highlight). No claim about HOMER internals is made. |
| 90, 637, 797 | A review of "19 tools" | **Cut the count.** [58] Cuesta 2020 stays as the tool review. |
| 191, 607 | IEEE 1547.4 status and edition | [21] now carries its DOI. The *Inactive-Reserved* status is quoted from the document itself (p. 7). |
| 627 | IEEE 1547-2018, 2030.7/8, IEC 62898, PUIL, ESDM | Keep one sentence saying these were not reviewed, with no markers. PUIL and ESDM now have [64], [65]. |
| 857 | Method for design-and-development research | **New [70]** Peffers et al. 2007, DSRM (design science research methodology). |

## New sections in the outline and their sources

| Section | Needs | Source |
|---|---|---|
| 2.7.x PUIL 2011 | Table basis of the cable and overload-device check; why the 2011 edition | [64], [65] |
| 2.8.x Verification of engineering software | Code verification and testing | [66] Oberkampf & Roy 2010 (ch. on code verification and software engineering) |
| | Injecting known faults to show the checks catch them | [67] Jia & Harman 2011 (seeded faults as a measure of test adequacy). *Read before citing*: our injections I1–I8 are seeded faults in inputs and cases, not code mutants, so cite it for the principle only. |
| | Reproducibility: versions, hashes, replay | [68] Sandve et al. 2013 (record versions, intermediate results and exact steps) |
| 2.9.x Validation practice | Validation is not calibration; prediction before comparison | [66] Oberkampf & Roy 2010 |
| | Prediction frozen first; a pass rule set after seeing the data is disclosed | [69] Nosek et al. 2018 (prediction vs. postdiction) |
| 2.8.y Battery adequacy (optional) | — | **No source added.** Recommend skipping 2.8.y and naming the battery check as a supporting feature in 1.5 and 3.6.6. If kept, the sources are the battery entries in `CASE_DATA_SOURCES.md` §1. |
| 3.6.5 / 3.11 PSIM layer 2 | Inverter parameters | [39] Pogaku 2007 (already in the list) |
| | p.u. scaling of the LCL filter | [74] Liserre 2005 |
| | PWM delay and current-loop tuning | [75] Holmes 2009 |
| | Current limiter | [76] Baeckeland 2024. Paquette & Divan 2015 is also used in Doc 13 but not added, since one source is enough. |
| 3.6.5 / 4.4 Damping fit | Matrix pencil | [77] Hua & Sarkar 1990 |
| 3.13 / 4.4 PSIM | Tool and version | [71] PSIM User's Guide |
| 3.8 Tabel 3.10 | Catalogue reference designs (inverter, cable) | [72] TRUMPF operator's manual, [73] First Cable N2XY page |
| 2.4.5 / 4.3 Level-2 literature cases | Six-bus, seven-bus Case 1, 33-bus | [49] Abdelaziz 2013, [33] Bayat 2022, [32] Hameed 2019. The outline used the manuscript's numbers ([20], [45], [22]); `outline_bab1-3.md` 2.4.5 now uses author-year. |

Nothing is cited for rule R1, the tolerance policies or the indicators: these are the author's own (stated as such in v2 and in Doc 13 §6).

## Round 1 list (77 entries, superseded by round 2)

The numbers follow the order in which each source is first cited in the outlined chapters. Renumber once more after drafting if the order of first citation changes. "v2" gives the old number.

| # | v2 | Trace |
|---|---|---|
| 1–7 | 1–7 | DOI or official URL, unchanged |
| 8 | new | UNFCCC URL |
| 9–13 | 8–12 | DOI |
| 14–15 | 13–14 | DOI |
| 16 | new | BIG URL |
| 17–21 | 15–19 | URL, DOI; [21] DOI added |
| 22–47 | 20–45 | DOI; [38] DOI added |
| 48 | new | DOI |
| 49–58 | 46–55 | DOI |
| 59 | new | DOI |
| 60 | 56 | DOI |
| 61 | 58 | DOI |
| 62 | 60 | DOI |
| 63 | 61 | DOI |
| 64–77 | new | see the entries |

[1] F. Riva, H. Ahlborg, E. Hartvigsson, S. Pachauri, and E. Colombo, "Electricity access and rural development: Review of complex socio-economic dynamics and causal diagrams for more appropriate energy modelling," *Energy Sustain. Dev.*, vol. 43, pp. 203–223, 2018, doi: 10.1016/j.esd.2018.02.003.
[2] IEA, IRENA, UNSD, World Bank, and WHO, *Tracking SDG 7: The Energy Progress Report 2026*. Washington, DC, USA: World Bank, 2026. [Online]. Available: https://trackingsdg7.esmap.org/
[3] E. I. Come Zebra, H. J. van der Windt, G. Nhumaio, and A. P. C. Faaij, "A review of hybrid renewable energy systems in mini-grids for off-grid electrification in developing countries," *Renew. Sustain. Energy Rev.*, vol. 144, Art. no. 111036, Jul. 2021, doi: 10.1016/j.rser.2021.111036.
[4] International Energy Agency, *Global Energy Review 2026*. Paris, France: IEA, 2026. [Online]. Available: https://www.iea.org/reports/global-energy-review-2026
[5] D. Gielen, F. Boshell, D. Saygin, M. D. Bazilian, N. Wagner, and R. Gorini, "The role of renewable energy in the global energy transformation," *Energy Strategy Rev.*, vol. 24, pp. 38–50, Apr. 2019, doi: 10.1016/j.esr.2019.01.006.
[6] IPCC, "Summary for policymakers," in *Climate Change 2023: Synthesis Report*, H. Lee and J. Romero, Eds. Geneva, Switzerland: IPCC, 2023, pp. 1–34, doi: 10.59327/IPCC/AR6-9789291691647.001.
[7] IPCC, "Summary for policymakers," in *Climate Change 2021: The Physical Science Basis. Contribution of Working Group I to the Sixth Assessment Report of the Intergovernmental Panel on Climate Change*, V. Masson-Delmotte *et al.*, Eds. Cambridge, U.K.: Cambridge Univ. Press, 2021, pp. 3–32, doi: 10.1017/9781009157896.001.
[8] Republic of Indonesia, *Second Nationally Determined Contribution*, submitted to the UNFCCC, Oct. 2025. [Online]. Available: https://unfccc.int/sites/default/files/2025-10/Indonesia_Second%20NDC_2025.10.24.pdf
[9] M. C. Chandorkar, D. M. Divan, and R. Adapa, "Control of parallel connected inverters in standalone ac supply systems," *IEEE Trans. Ind. Appl.*, vol. 29, no. 1, pp. 136–143, Jan./Feb. 1993, doi: 10.1109/28.195899.
[10] Y. W. Li and C.-N. Kao, "An accurate power control strategy for power-electronics-interfaced distributed generation units operating in a low-voltage multibus microgrid," *IEEE Trans. Power Electron.*, vol. 24, no. 12, pp. 2977–2988, Dec. 2009, doi: 10.1109/TPEL.2009.2022828.
[11] P. C. Böttcher, L. Rydin Gorjão, and D. Witthaut, "Stability bounds of droop-controlled inverters in power grid networks," *IEEE Access*, vol. 11, pp. 119947–119958, 2023, doi: 10.1109/ACCESS.2023.3320944.
[12] Y. Song, S. Sahoo, Y. Yang, and F. Blaabjerg, "System-level stability of the CIGRE low voltage benchmark system: Definitions and extrapolations," in *Proc. IEEE 22nd Workshop Control Model. Power Electron. (COMPEL)*, 2021, pp. 1–6, doi: 10.1109/COMPEL52922.2021.9645971.
[13] R. Aljarrah, B. Bany Fawaz, Q. Salem, M. Karimi, H. Marzooghi, and R. Azizipanah-Abarghooee, "Issues and challenges of grid-following converters interfacing renewable energy sources in low inertia systems: A review," *IEEE Access*, vol. 12, pp. 5534–5561, 2024, doi: 10.1109/ACCESS.2024.3349630.
[14] D. E. Olivares *et al.*, "Trends in microgrid control," *IEEE Trans. Smart Grid*, vol. 5, no. 4, pp. 1905–1919, Jul. 2014, doi: 10.1109/TSG.2013.2295514.
[15] J.-F. Polanco, A. Esparza, J. Singh, M. Gonzalez-Rodríguez, J.-M. Clairand, R. Nutter, and P. Dauenhauer, "A new toolkit for energy planning for isolated microgrids," *IEEE Access*, vol. 11, pp. 93815–93827, 2023, doi: 10.1109/ACCESS.2023.3304546.
[16] Badan Informasi Geospasial, "Pulau Indonesia bertambah jadi 17.380, mengapa angkanya berubah setiap tahun?," siaran pers, Cibinong, Indonesia, Des. 2024. [Online]. Available: https://www.big.go.id/uploads/downloads/Dokumen/Rilis_Jumlah_Pulau.pdf
[17] PT PLN (Persero), *Statistik PLN 2023*. Jakarta, Indonesia: PLN, 2024. [Online]. Available: https://web.pln.co.id/statics/uploads/2024/08/Statistik-PLN-2023-29.7.24-1.pdf
[18] H. Wirawan and Y. M. L. Gultom, "The effects of renewable energy-based village grid electrification on poverty reduction in remote areas: The case of Indonesia," *Energy Sustain. Dev.*, vol. 62, pp. 186–194, Jun. 2021, doi: 10.1016/j.esd.2021.04.006.
[19] I. A. Aditya, H. T. Paradongan, I. Prahastono, S. Kosasih, K. M. Banjar-Nahor, and N. I. Sinisuka, "Biomass power plant prospects in Indonesia's energy transition: IPP and PLN perspectives," *Heliyon*, vol. 10, no. 20, Art. no. e38970, Oct. 2024, doi: 10.1016/j.heliyon.2024.e38970.
[20] Menteri Energi dan Sumber Daya Mineral, *Keputusan Menteri ESDM No. 1772 K/20/MEM/2018 tentang Besaran Biaya Pokok Penyediaan Pembangkitan PT PLN (Persero) Tahun 2017*. Jakarta, Indonesia: Kementerian ESDM, 2018. [Online]. Available: https://jdih.esdm.go.id/common/dokumen-external/Kepmen-esdm-1772-Thn%202018.pdf
[21] *IEEE Guide for Design, Operation, and Integration of Distributed Resource Island Systems with Electric Power Systems*, IEEE Std 1547.4-2011, 2011, doi: 10.1109/IEEESTD.2011.5960751.
[22] A. T. D. Perera, R. A. Attalage, K. K. C. K. Perera, and V. P. C. Dassanayake, "A hybrid tool to combine multi-objective optimization and multi-criterion decision making in designing standalone hybrid energy systems," *Appl. Energy*, vol. 107, pp. 412–425, 2013, doi: 10.1016/j.apenergy.2013.02.049.
[23] D. Fioriti, G. Lutzemberger, D. Poli, P. Duenas-Martinez, and A. Micangeli, "Coupling economic multi-objective optimization and multiple design options: A business-oriented approach to size an off-grid hybrid microgrid," *Int. J. Electr. Power Energy Syst.*, vol. 127, Art. no. 106686, 2021, doi: 10.1016/j.ijepes.2020.106686.
[24] J. Rocabert, A. Luna, F. Blaabjerg, and P. Rodríguez, "Control of power converters in AC microgrids," *IEEE Trans. Power Electron.*, vol. 27, no. 11, pp. 4734–4749, Nov. 2012, doi: 10.1109/TPEL.2012.2199334.
[25] D. B. Rathnayake, M. Akrami, C. Phurailatpam, S. P. Me, S. Hadavi, G. Jayasinghe, S. Zabihi, and B. Bahrani, "Grid forming inverter modeling, control, and applications," *IEEE Access*, vol. 9, pp. 114781–114807, Aug. 2021, doi: 10.1109/ACCESS.2021.3104617.
[26] M. Tozak, S. Taşkın, I. Sengor, and B. P. Hayes, "Modeling and control of grid forming converters: A systematic review," *IEEE Access*, vol. 12, pp. 107818–107843, 2024, doi: 10.1109/ACCESS.2024.3437236.
[27] X. Wang, M. G. Taul, H. Wu, Y. Liao, F. Blaabjerg, and L. Harnefors, "Grid-synchronization stability of converter-based resources—An overview," *IEEE Open J. Ind. Appl.*, vol. 1, pp. 115–134, 2020, doi: 10.1109/OJIA.2020.3020392.
[28] Q. Salem, B. Bany Fawaz, R. Aljarrah, and M. Karimi, "Grid forming converters for low inertia systems—Capabilities and limitations: A critical review," *IEEE Open J. Ind. Electron. Soc.*, vol. 6, pp. 775–801, 2025, doi: 10.1109/OJIES.2025.3566213.
[29] J. W. Simpson-Porco, F. Dörfler, and F. Bullo, "Synchronization and power sharing for droop-controlled inverters in islanded microgrids," *Automatica*, vol. 49, no. 9, pp. 2603–2611, Sep. 2013, doi: 10.1016/j.automatica.2013.05.018.
[30] J. M. Guerrero, J. C. Vasquez, J. Matas, L. García de Vicuña, and M. Castilla, "Hierarchical control of droop-controlled AC and DC microgrids—A general approach toward standardization," *IEEE Trans. Ind. Electron.*, vol. 58, no. 1, pp. 158–172, Jan. 2011, doi: 10.1109/TIE.2010.2066534.
[31] M. Farrokhabadi *et al.*, "Microgrid stability definitions, analysis, and examples," *IEEE Trans. Power Syst.*, vol. 35, no. 1, pp. 13–29, Jan. 2020, doi: 10.1109/TPWRS.2019.2925703.
[32] F. Hameed, M. Al Hosani, and H. H. Zeineldin, "A modified backward/forward sweep load flow method for islanded radial microgrids," *IEEE Trans. Smart Grid*, vol. 10, no. 1, pp. 910–918, Jan. 2019, doi: 10.1109/TSG.2017.2754551.
[33] M. Bayat, M. Mehrabi Koushki, A. A. Ghadimi, M. Tostado-Véliz, and F. Jurado, "Comprehensive enhanced Newton Raphson approach for power flow analysis in droop-controlled islanded AC microgrids," *Int. J. Electr. Power Energy Syst.*, vol. 143, Art. no. 108493, 2022, doi: 10.1016/j.ijepes.2022.108493.
[34] M. M. A. Abdelaziz, H. E. Farag, and E. F. El-Saadany, "Optimum droop parameter settings of islanded microgrids with renewable energy resources," *IEEE Trans. Sustain. Energy*, vol. 5, no. 2, pp. 434–445, Apr. 2014, doi: 10.1109/TSTE.2013.2293201.
[35] M. M. A. Abdelaziz and E. F. El-Saadany, "Maximum loadability consideration in droop-controlled islanded microgrids optimal power flow," *Electr. Power Syst. Res.*, vol. 106, pp. 168–179, 2014, doi: 10.1016/j.epsr.2013.08.020.
[36] W. T. El-Sayed, H. E. Z. Farag, H. H. Zeineldin, and E. F. El-Saadany, "Formation of islanded droop-based microgrids with optimum loadability," *IEEE Trans. Power Syst.*, vol. 37, no. 2, pp. 1564–1576, 2022, doi: 10.1109/TPWRS.2021.3099691.
[37] J. Jithendranath, D. Das, and J. M. Guerrero, "Probabilistic optimal power flow in islanded microgrids with load, wind and solar uncertainties including intermittent generation spatial correlation," *Energy*, vol. 222, Art. no. 119847, 2021, doi: 10.1016/j.energy.2021.119847.
[38] *IEEE Standard for Calculating the Current-Temperature Relationship of Bare Overhead Conductors*, IEEE Std 738-2023 (Revision of IEEE Std 738-2012), 2023, doi: 10.1109/IEEESTD.2023.10382442.
[39] N. Pogaku, M. Prodanovic, and T. C. Green, "Modeling, analysis and testing of autonomous operation of an inverter-based microgrid," *IEEE Trans. Power Electron.*, vol. 22, no. 2, pp. 613–625, Mar. 2007, doi: 10.1109/TPEL.2006.890003.
[40] E. Barklund, N. Pogaku, M. Prodanovic, C. Hernandez-Aramburo, and T. C. Green, "Energy management in autonomous microgrid using stability-constrained droop control of inverters," *IEEE Trans. Power Electron.*, vol. 23, no. 5, pp. 2346–2352, Sep. 2008, doi: 10.1109/TPEL.2008.2001910.
[41] V. Mariani, F. Vasca, J. C. Vásquez, and J. M. Guerrero, "Model order reductions for stability analysis of islanded microgrids with droop control," *IEEE Trans. Ind. Electron.*, vol. 62, no. 7, pp. 4344–4354, Jul. 2015, doi: 10.1109/TIE.2014.2381151.
[42] D. D. Campo-Ossa, E. A. Sanabria-Torres, O. F. Rodriguez-Martinez, J. D. Vasquez-Plaza, and F. Andrade Rengifo, "Rotated-droop control for enhanced stability and power decoupling in microgrids with complex line impedances," *IEEE Access*, vol. 13, pp. 173614–173628, 2025, doi: 10.1109/ACCESS.2025.3615884.
[43] P. W. Sauer and M. A. Pai, "Power system steady-state stability and the load-flow Jacobian," *IEEE Trans. Power Syst.*, vol. 5, no. 4, pp. 1374–1383, Nov. 1990, doi: 10.1109/59.99389.
[44] V. Mariani, F. Vasca, and J. M. Guerrero, "Analysis of droop controlled parallel inverters in islanded microgrids," in *Proc. IEEE Int. Energy Conf. (ENERGYCON)*, Dubrovnik, Croatia, May 2014, pp. 1304–1309, doi: 10.1109/ENERGYCON.2014.6850591.
[45] S. Eberlein and K. Rudion, "Small-signal stability modelling, sensitivity analysis and optimization of droop controlled inverters in LV microgrids," *Int. J. Electr. Power Energy Syst.*, vol. 125, Art. no. 106404, 2021, doi: 10.1016/j.ijepes.2020.106404.
[46] J. Schiffer, D. Zonetti, R. Ortega, A. M. Stanković, T. Sezi, and J. Raisch, "A survey on modeling of microgrids—From fundamental physics to phasors and voltage sources," *Automatica*, vol. 74, pp. 135–150, 2016, doi: 10.1016/j.automatica.2016.07.036.
[47] E. Azam, M. F. Ali, and M. A. Razzak, "Smart hybrid microgrid for island electrification: Integrated techno-economic optimization, dynamic stability, and demand response," *Energy Convers. Manage.: X*, vol. 30, Art. no. 101656, May 2026, doi: 10.1016/j.ecmx.2026.101656.
[48] M. M. Hasan, K. Refat, M. Ali, M. Alam, O. Obaidi, and M. Ali, "Design and techno-economic validation of a university campus hybrid microgrid using HOMER Pro and DIgSILENT PowerFactory," *Sci. Rep.*, vol. 16, Art. no. 17248, Apr. 2026, doi: 10.1038/s41598-026-45872-9.
[49] M. M. A. Abdelaziz, H. E. Farag, E. F. El-Saadany, and Y. A.-R. I. Mohamed, "A novel and generalized three-phase power flow algorithm for islanded microgrids using a Newton trust region method," *IEEE Trans. Power Syst.*, vol. 28, no. 1, pp. 190–201, Feb. 2013, doi: 10.1109/TPWRS.2012.2195785.
[50] L. Ren and P. Zhang, "Generalized microgrid power flow," *IEEE Trans. Smart Grid*, vol. 9, no. 4, pp. 3911–3913, 2018, doi: 10.1109/TSG.2018.2813080.
[51] G. Díaz, J. Gómez-Aleixandre, and J. Coto, "Direct backward/forward sweep algorithm for solving load power flows in AC droop-regulated microgrids," *IEEE Trans. Smart Grid*, vol. 7, no. 5, pp. 2208–2217, Sep. 2016, doi: 10.1109/TSG.2015.2478278.
[52] M. Y. Morgan, M. F. Shaaban, H. F. Sindi, and H. H. Zeineldin, "A holomorphic embedding power flow algorithm for islanded hybrid AC/DC microgrids," *IEEE Trans. Smart Grid*, vol. 13, no. 3, pp. 1813–1825, May 2022, doi: 10.1109/TSG.2022.3149924.
[53] V. C. Cunha, T. Kim, P. Siratarnsophon, N. Barry, S. Santoso, and W. Freitas, "Quasi-static time-series power flow solution for islanded and unbalanced three-phase microgrids," *IEEE Open Access J. Power Energy*, vol. 8, pp. 97–106, 2021, doi: 10.1109/OAJPE.2021.3062312.
[54] H. Bai *et al.*, "A novel three-phase unbalanced power flow solution for islanded microgrids with distributed generations under droop controls," *Energy Rep.*, vol. 8, pp. 1438–1447, 2022, doi: 10.1016/j.egyr.2021.11.110.
[55] V. C. Cunha, T. Kim, N. Barry, P. Siratarnsophon, S. Santoso, W. Freitas, D. Ramasubramanian, and R. C. Dugan, "Generalized formulation of steady-state equivalent circuit models of grid-forming inverters," *IEEE Open Access J. Power Energy*, vol. 8, pp. 352–364, 2021, doi: 10.1109/OAJPE.2021.3108680.
[56] N. Dougier, P. Garambois, J. Gomand, and L. Roucoules, "Multi-objective non-weighted optimization to explore new efficient design of electrical microgrids," *Appl. Energy*, vol. 304, Art. no. 117758, 2021, doi: 10.1016/j.apenergy.2021.117758.
[57] A. Plietzsch, R. Kogler, S. Auer, J. Merino, A. Gil-de-Muro, J. Liße, C. Vogel, and F. Hellmann, "PowerDynamics.jl—An experimentally validated open-source package for the dynamical analysis of power grids," *SoftwareX*, vol. 17, Art. no. 100861, 2022, doi: 10.1016/j.softx.2021.100861.
[58] M. A. Cuesta, T. Castillo-Calzadilla, and C. E. Borges, "A critical analysis on hybrid renewable energy modeling tools: An emerging opportunity to include social indicators to optimise systems in small communities," *Renew. Sustain. Energy Rev.*, vol. 122, Art. no. 109691, Apr. 2020, doi: 10.1016/j.rser.2019.109691.
[59] I. A. De Mel, O. V. Klymenko, and M. Short, "Balancing accuracy and complexity in optimisation models of distributed energy systems and microgrids with optimal power flow: A review," *Sustain. Energy Technol. Assess.*, vol. 52, Art. no. 102066, Aug. 2022, doi: 10.1016/j.seta.2022.102066.
[60] J. M. Guerrero, M. Chandorkar, T.-L. Lee, and P. C. Loh, "Advanced control architectures for intelligent microgrids—Part I: Decentralized and hierarchical control," *IEEE Trans. Ind. Electron.*, vol. 60, no. 4, pp. 1254–1262, Apr. 2013, doi: 10.1109/TIE.2012.2194969.
[61] J. W. Simpson-Porco, F. Dörfler, and F. Bullo, "Voltage stabilization in microgrids via quadratic droop control," *IEEE Trans. Autom. Control*, vol. 62, no. 3, pp. 1239–1253, Mar. 2017, doi: 10.1109/TAC.2016.2585094.
[62] N. Salehi, H. Martínez-García, G. Velasco-Quesada, and J. M. Guerrero, "A comprehensive review of control strategies and optimization methods for individual and community microgrids," *IEEE Access*, vol. 10, pp. 15935–15955, 2022, doi: 10.1109/ACCESS.2022.3142810.
[63] A. Kumar, B. K. Jha, S. Das, and R. Mallipeddi, "Power flow analysis of islanded microgrids: A differential evolution approach," *IEEE Access*, vol. 9, pp. 61721–61738, 2021, doi: 10.1109/ACCESS.2021.3073509.
[64] Badan Standardisasi Nasional, *Persyaratan Umum Instalasi Listrik 2011 (PUIL 2011)*, SNI 0225:2011. Jakarta, Indonesia: BSN, 2011.
[65] Menteri Energi dan Sumber Daya Mineral, *Peraturan Menteri ESDM No. 7 Tahun 2021 tentang Penerapan Standardisasi Bidang Ketenagalistrikan dan Pembubuhan Tanda SNI dan/atau Tanda Keselamatan*. Jakarta, Indonesia: Kementerian ESDM, 2021. [Online]. Available: https://jdih.esdm.go.id/storage/document/Permen%20ESDM%20No.%207%20Tahun%202021.pdf
[66] W. L. Oberkampf and C. J. Roy, *Verification and Validation in Scientific Computing*. Cambridge, U.K.: Cambridge Univ. Press, 2010, doi: 10.1017/CBO9780511760396.
[67] Y. Jia and M. Harman, "An analysis and survey of the development of mutation testing," *IEEE Trans. Softw. Eng.*, vol. 37, no. 5, pp. 649–678, Sep. 2011, doi: 10.1109/TSE.2010.62.
[68] G. K. Sandve, A. Nekrutenko, J. Taylor, and E. Hovig, "Ten simple rules for reproducible computational research," *PLoS Comput. Biol.*, vol. 9, no. 10, Art. no. e1003285, Oct. 2013, doi: 10.1371/journal.pcbi.1003285.
[69] B. A. Nosek, C. R. Ebersole, A. C. DeHaven, and D. T. Mellor, "The preregistration revolution," *Proc. Natl. Acad. Sci. USA*, vol. 115, no. 11, pp. 2600–2606, Mar. 2018, doi: 10.1073/pnas.1708274114.
[70] K. Peffers, T. Tuunanen, M. A. Rothenberger, and S. Chatterjee, "A design science research methodology for information systems research," *J. Manage. Inf. Syst.*, vol. 24, no. 3, pp. 45–77, Dec. 2007, doi: 10.2753/MIS0742-1222240302.
[71] Powersim Inc., *PSIM User's Guide*, Version 9.0, Release 3, May 2010. (Software used: PSIM Professional 9.1.4.400.)
[72] TRUMPF Hüttinger, *Operator's Manual TruConvert AC 3025, TruConvert System Control, TruConvert Modular*, doc. A67-0141-00.BKen-001-12, Ed. 2025-02-24.
[73] PT First Cable, "N2XY Cu/XLPE/PVC 600/1000 V, IEC 60502-1," product data page. [Online]. Available: https://firstcable.co.id/product/n2xy-50 (accessed Nov. 16, 2026).
[74] M. Liserre, F. Blaabjerg, and S. Hansen, "Design and control of an LCL-filter-based three-phase active rectifier," *IEEE Trans. Ind. Appl.*, vol. 41, no. 5, pp. 1281–1291, Sep./Oct. 2005, doi: 10.1109/TIA.2005.853373.
[75] D. G. Holmes, T. A. Lipo, B. P. McGrath, and W. Y. Kong, "Optimized design of stationary frame three phase AC current regulators," *IEEE Trans. Power Electron.*, vol. 24, no. 11, pp. 2417–2426, Nov. 2009, doi: 10.1109/TPEL.2009.2029548.
[76] N. Baeckeland, D. Chatterjee, M. Lu, B. Johnson, and G.-S. Seo, "Overcurrent limiting in grid-forming inverters: A comprehensive review and discussion," *IEEE Trans. Power Electron.*, vol. 39, no. 11, pp. 14493–14517, Nov. 2024, doi: 10.1109/TPEL.2024.3430316.
[77] Y. Hua and T. K. Sarkar, "Matrix pencil method for estimating parameters of exponentially damped/undamped sinusoids in noise," *IEEE Trans. Acoust., Speech, Signal Process.*, vol. 38, no. 5, pp. 814–824, May 1990, doi: 10.1109/29.56027.

## Trace of the non-DOI entries

| # | Trace | State |
|---|---|---|
| [2] | Official SDG7 site; 655 million and 85/98 % quoted in `verified Sources.md` P01b | read |
| [4] | IEA page; "more than half", coal 34 % quoted (P02a) | read |
| [8] | UNFCCC PDF; "Net Zero Emissions by 2060 or sooner" quoted (P03b) | read |
| [16] | BIG PDF; 17,380 quoted (P06c) | read |
| [17] | PLN PDF; PLTD 3,521.21 MW and RE 98.33 % quoted (P06c, P06d) | read |
| [20] | JDIH ESDM PDF; 2,677 and 1,025 Rp/kWh quoted (P06d) | read |
| [21] | Crossref DOI; *Inactive-Reserved* from the document p. 7 (v2 2.7) | read |
| [38] | Crossref DOI, IEEE 2023 edition; scope quoted (P13g) | read |
| [64] | `Skripsi/Catalogues/PUIL 2011.pdf` on disk; tables entered 2026-11-19 (`CASE_DATA_SOURCES.md` §3.1) | read |
| [65] | JDIH ESDM PDF; web search 2026-12-09 shows Pasal 2 lists SNI 0225:2020 (PUIL 2020) as mandatory | **read before citing** |
| [71] | Guide read for Doc 13 (`CASE_DATA_SOURCES.md` §2.3); version 9.1.4.400 from `docs/PSIM_BUILD_GUIDE.md` | read |
| [72] | Catalogue provenance `base-v2.json` (TRUMPF entries), pages cited per field | read |
| [73] | Catalogue provenance `CBL-FIRSTCABLE-N2XY-4X16`, retrieved 2026-11-16; web page, no revision printed | read |

## Still to confirm (author)

1. **[65]** Read Pasal 2 and the Lampiran of Permen ESDM 7/2021 for the exact SNI 0225:2020 wording; the check so far is from a search result.
2. **[64]** Copy the BSN imprint (city, year, any amendment) from the cover of your PUIL 2011 PDF. `CABLE_BREAKER_SIZING_GUIDE.md` mentions "+ Amd. 1:2020". If your copy includes that amendment, add it to [64].
3. **[71]** If a PSIM 9.1.4 user's guide exists in your installation, cite that version instead of 9.0 R3.
4. ~~[67] mutation-testing analogy~~ — cut in round 2.
5. **[59], [48]** The supporting passages come from the abstract or highlights only; check the full text before quoting.
6. **Citation density (no change made).** v2 often stacks 4–6 references on one claim; examples are 1.1.1 "[8]–[11]" and 1.1.3 "[37], [38], [39], [10], [40], [29]". Cap each claim at the 2–3 sources that state it directly. This trims the text, not the list.
