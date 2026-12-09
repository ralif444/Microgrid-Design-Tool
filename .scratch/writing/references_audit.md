# Reference audit: final list for the skripsi (Bab I–V)

Status: needs-info (author confirms the five items at the end before drafting)

Final audit, 2026-12-09, round 3. It supersedes rounds 1 and 2 (77 and 44 entries), which are kept in git history only.

## The finding that changed the base

Rounds 1 and 2 started from the reference list of draft v2 (`DRAF_TA_Bab1-3_v2.md`, 2026-10-15, 63 entries). The final seminar manuscript `docs/ref/Seminar.pdf` (2026-10-28) is newer and is the source of truth (CLAUDE.md). It has its own list of **85 entries**. That list already covers several roles the earlier rounds filled with new sources:

| Role | Manuscript source | Round 1–2 addition it makes redundant |
|---|---|---|
| Verification and validation | IEEE 1012-2024, IEEE WG on cascading-failure tools | Oberkampf & Roy |
| Reproducibility and provenance | DeCarolis, Morrison, Pritchard | Sandve |
| Testing scientific software | Kanewala & Bieman | Jia & Harman |

Round 3 therefore starts from the manuscript list. Each entry is kept only if something built (app, engine, validation, parametric study) or the Bab IV–V outline uses it. Additions are made only for work done after the proposal (PUIL cable check, PSIM layer 2, catalogue designs, boundary test).

**Consequence for the outline:** `outline_bab1-3.md` was aligned to v2. Since the manuscript is newer and wins on conflict, Bab I–III should be drafted from the manuscript text. The outline's structural changes still apply on top of it.

## How the list was checked

- **Manuscript DOIs:** all 74 resolved on Crossref and match on title; the three "CHECK" flags were title-parsing artefacts of the standards' long titles. Crossref `updated-by` shows no retraction or correction on any of them.
- **The 5 added DOIs** (Nosek, Liserre, Holmes, Baeckeland; Hua & Sarkar was already in the manuscript as [85]) were checked the same way in round 1.
- **Web entries, checked 2026-12-09:**
  - FastAPI, Next.js, React, SciPy, the ESDM press release and Permen ESDM 7/2021 load (HTTP 200).
  - Tracking SDG 7 refuses automated access (403); it was read for the manuscript.
  - The First Cable product page returned a server error (500). Save a PDF copy of the page you used on 2026-11-16.
- **Non-web entries:** the PSIM guide, the TRUMPF manual and PUIL 2011 are files the project has read (`CASE_DATA_SOURCES.md`, catalogue provenance, `Skripsi/Catalogues/PUIL 2011.pdf`).
- **Scope of the check:** it confirms that each source exists and its details are right. Whether each sentence matches its source was checked for the manuscript at proposal stage and is not re-checked here.

## What we built → the references it rests on

| Built item | Where in the thesis | References (final numbers) |
|---|---|---|
| Problem: remote areas, diesel, Indonesia | Bab I 1.1 | [1] IPCC, [2] SDG7, [3] ESDM press release, [6] Rodríguez-Gallegos |
| Isolated microgrid and droop-based GFM as the object | 1.1, 2.1 | [4] Olivares, [7] Chandorkar, [10] Rocabert, [11] Rathnayake |
| Electrical studies the design must pass | 1.1, 2.1, 3.8 | [9] IEEE 1547.4 |
| Gap: tools size without an electrical check, or check without design support | 1.1.4, 2.3 | [5] Polanco, [8] Fioriti, [31] Perera, [28] MDT, [29] pandapower, [30] PowerDynamics.jl |
| M1 droop power flow without slack (Newton, X at nominal ω, A4) | 2.1.4, 3.6.1 | [7], [15] Abdelaziz 2013, [32] Bayat, [16] Guerrero 2011 (band convention), [27] Schiffer (static case of the reduction), [36] Jithendranath (system power balance Eq. 2.10, constraint set), [33] El-Sayed (A4 support, load scaling) |
| Power sharing by ratings | 2.1.2, Doc 12 Eq. 12.10 | [20] Simpson-Porco |
| M2 constraints and M3 λ_c, λ_s | 2.1.5, 3.6.2 | [18] Abdelaziz 2014, [19] Abdelaziz & El-Saadany, [24] Sauer & Pai (λ_s is only an upper bound), [35] Díaz (warm start for λ tracing, sweep sign convention) |
| M4 reduced-order small-signal model, participation, validity indicators r_τ, κ, r_in | 2.1.3, 3.6.4 | [21] Pogaku, [23] Mariani 2015, [25] Mariani 2014, [26] Eberlein, [27] Schiffer |
| M4b time-domain run (LSODA) | 3.6.4 | [51] SciPy solve_ivp |
| Stability classes, TS class, R1 screen | 2.1.6, 3.10 | [14] Farrokhabadi, [12] Wang (droop+LPF as a second-order VSG; transient class), [13] Salem (why small-signal results do not replace time-domain checks, hence PSIM) |
| Gain limits shrinking with load and R (parametric study, critical k_m) | 2.1.2, 4.8 | [22] Barklund |
| R1, lexicographic with no weighted score | 3.10, 4.8 | [8] Fioriti, [31] Perera (weighted results depend strongly on the weights) |
| Engine Port, Fake Engine, contract types | 2.2, 3.4, 4.1 | [39] PanNDE (dependency inversion), [40] Spadini (test doubles), [48] FastAPI (OpenAPI from Pydantic) |
| Static web front end, single store | 3.4 | [49] Next.js static export, [50] React reducer and context |
| Requirements (145, MoSCoW, deferral) | 3.4, 4.2 | [42] ISO/IEC/IEEE 29148 |
| Verification levels, regression tests, literature cases | 2.2.3, 3.11, 4.2–4.3 | [41] IEEE 1012, [45] Kanewala, [46] IEEE WG (several reference cases; verification vs validation) |
| RunRecords, hashes, REPRODUCED | 2.2.4, 4.2.3 | [34] DeCarolis (archive data and versions), [44] Pritchard (number rules and hash differences), [43] Morrison (REPRODUCED does not mean correct) |
| Boundary test: prediction frozen first; post-hoc pass rule disclosed | 2.3, 3.11, 4.6 | [47] Nosek |
| Literature cases for M1 (4.3) | 4.3 | [15] six-bus, [32] seven-bus Case 1, [17] Hameed 33-bus |
| PSIM layers 1 and 2 | 3.6.5, 4.4–4.5 | [52] PSIM guide, [21] Pogaku (inverter table), [55] Liserre (p.u. scaling), [56] Holmes (PWM delay), [57] Baeckeland (current limiter) |
| Damping and frequency fit | 3.6.5, 4.4 | [58] Hua & Sarkar |
| Catalogue reference designs D1, D2-LR … D2H | 3.8 | [53] TRUMPF manual, [54] First Cable N2XY |
| Cable and overload-device check | 2.1.5, 3.6.6 | [37] PUIL 2011, [38] Permen ESDM 7/2021 (PUIL 2020 is the mandatory edition; K-08) |
| Battery adequacy, coupling reactor | 3.6.6 | none: app-side checks with no new theory; values come from the catalogue entries |

Every final entry appears in this table, and every built item has a source or is marked as the author's own design.

## Final list: 58 entries (IEEE, Indonesian style as in the manuscript)

Order: manuscript order first, with additions placed where they are first cited. Renumber once after drafting.

[1] IPCC, “Summary for policymakers,” dalam Climate Change 2023: Synthesis Report. Contribution of Working Groups I, II and III to the Sixth Assessment Report of the Intergovernmental Panel on Climate Change, Core Writing Team, H. Lee, dan J. Romero, Eds. Geneva, Switzerland: IPCC, 2023. Diakses: 18 Okt. 2026. [Daring]. Tersedia: https://www.ipcc.ch/report/ar6/syr/summary-for-policymakers/
[2] IEA, IRENA, UNSD, World Bank, dan WHO, Tracking SDG 7: The Energy Progress Report 2026. Washington, DC, USA: World Bank, 2026. Diakses: 18 Okt. 2026. [Daring]. Tersedia: https://www.irena.org/-/media/Files/IRENA/Agency/Publication/2026/Jun/IRENA_POL_Tracking_SDG7_energy_progress_2026.pdf
[3] Kementerian Energi dan Sumber Daya Mineral, “Kementerian ESDM tuntaskan program elektrifikasi di tahun 2024,” Siaran Pers No. 27.Pers/04/SJI/2024, Media Center Kementerian ESDM, 15 Jan. 2024. Diakses: 24 Okt. 2026. [Daring]. Tersedia: https://www.esdm.go.id/id/media-center/arsip-berita/kementerian-esdm-tuntaskan-program-elektrifikasi-di-tahun-2024
[4] D. E. Olivares, A. Mehrizi-Sani, A. H. Etemadi, C. A. Cañizares, R. Iravani, M. Kazerani, A. H. Hajimiragha, O. Gomis-Bellmunt, M. Saeedifard, R. Palma-Behnke, G. A. Jiménez-Estévez, dan N. D. Hatziargyriou, “Trends in microgrid control,” IEEE Trans. Smart Grid, vol. 5, no. 4, hlm. 1905–1919, Jul. 2014, doi: 10.1109/TSG.2013.2295514.
[5] J.-F. Polanco, A. Esparza, J. Singh, M. Gonzalez-Rodríguez, J.-M. Clairand, R. Nutter, dan P. Dauenhauer, “A new toolkit for energy planning for isolated microgrids,” IEEE Access, vol. 11, hlm. 93815–93827, 2023, doi: 10.1109/ACCESS.2023.3304546.
[6] C. D. Rodríguez-Gallegos, O. Gandhi, M. Bieri, T. Reindl, dan S. K. Panda, “A diesel replacement strategy for off-grid systems based on progressive introduction of PV and batteries: An Indonesian case study,” Appl. Energy, vol. 229, hlm. 1218–1232, 2018, doi: 10.1016/j.apenergy.2018.08.019.
[7] M. C. Chandorkar, D. M. Divan, dan R. Adapa, “Control of parallel connected inverters in standalone AC supply systems,” IEEE Trans. Ind. Appl., vol. 29, no. 1, hlm. 136–143, 1993, doi: 10.1109/28.195899.
[8] D. Fioriti, G. Lutzemberger, D. Poli, P. Duenas-Martinez, dan A. Micangeli, “Coupling economic multi-objective optimization and multiple design options: A business-oriented approach to size an off-grid hybrid microgrid,” Int. J. Electr. Power Energy Syst., vol. 127, Art. no. 106686, 2021, doi: 10.1016/j.ijepes.2020.106686.
[9] IEEE Guide for Design, Operation, and Integration of Distributed Resource Island Systems with Electric Power Systems, IEEE Std 1547.4-2011, 2011, doi: 10.1109/IEEESTD.2011.5960751.
[10] J. Rocabert, A. Luna, F. Blaabjerg, dan P. Rodríguez, “Control of power converters in AC microgrids,” IEEE Trans. Power Electron., vol. 27, no. 11, hlm. 4734–4749, 2012, doi: 10.1109/TPEL.2012.2199334.
[11] D. B. Rathnayake et al., “Grid forming inverter modeling, control, and applications,” IEEE Access, vol. 9, hlm. 114781–114807, 2021, doi: 10.1109/ACCESS.2021.3104617.
[12] X. Wang, M. G. Taul, H. Wu, Y. Liao, F. Blaabjerg, dan L. Harnefors, “Grid-synchronization stability of converter-based resources—An overview,” IEEE Open J. Ind. Appl., vol. 1, hlm. 115–134, 2020, doi: 10.1109/OJIA.2020.3020392.
[13] Q. Salem, B. Bany Fawaz, R. Aljarrah, dan M. Karimi, “Grid forming converters for low inertia systems—Capabilities and limitations: A critical review,” IEEE Open J. Ind. Electron. Soc., vol. 6, hlm. 775–801, 2025, doi: 10.1109/OJIES.2025.3566213.
[14] M. Farrokhabadi et al., “Microgrid stability definitions, analysis, and examples,” IEEE Trans. Power Syst., vol. 35, no. 1, hlm. 13–29, 2020, doi: 10.1109/TPWRS.2019.2925703.
[15] M. M. A. Abdelaziz, H. E. Farag, E. F. El-Saadany, dan Y. A.-R. I. Mohamed, “A novel and generalized three-phase power flow algorithm for islanded microgrids using a Newton trust region method,” IEEE Trans. Power Syst., vol. 28, no. 1, hlm. 190–201, Feb. 2013, doi: 10.1109/TPWRS.2012.2195785.
[16] J. M. Guerrero, J. C. Vasquez, J. Matas, L. García de Vicuña, dan M. Castilla, “Hierarchical control of droop-controlled AC and DC microgrids—A general approach toward standardization,” IEEE Trans. Ind. Electron., vol. 58, no. 1, hlm. 158–172, 2011, doi: 10.1109/TIE.2010.2066534.
[17] F. Hameed, M. Al Hosani, dan H. H. Zeineldin, “A modified backward/forward sweep load flow method for islanded radial microgrids,” IEEE Trans. Smart Grid, vol. 10, no. 1, hlm. 910–918, 2019, doi: 10.1109/TSG.2017.2754551.
[18] M. M. A. Abdelaziz, H. E. Farag, dan E. F. El-Saadany, “Optimum droop parameter settings of islanded microgrids with renewable energy resources,” IEEE Trans. Sustain. Energy, vol. 5, no. 2, hlm. 434–445, 2014, doi: 10.1109/TSTE.2013.2293201.
[19] M. M. A. Abdelaziz dan E. F. El-Saadany, “Maximum loadability consideration in droop-controlled islanded microgrids optimal power flow,” Electr. Power Syst. Res., vol. 106, hlm. 168–179, 2014, doi: 10.1016/j.epsr.2013.08.020.
[20] J. W. Simpson-Porco, F. Dörfler, dan F. Bullo, “Synchronization and power sharing for droop-controlled inverters in islanded microgrids,” Automatica, vol. 49, no. 9, hlm. 2603–2611, Sep. 2013, doi: 10.1016/j.automatica.2013.05.018.
[21] N. Pogaku, M. Prodanovic, dan T. C. Green, “Modeling, analysis and testing of autonomous operation of an inverter-based microgrid,” IEEE Trans. Power Electron., vol. 22, no. 2, hlm. 613–625, 2007, doi: 10.1109/TPEL.2006.890003.
[22] E. Barklund, N. Pogaku, M. Prodanovic, C. Hernandez-Aramburo, dan T. C. Green, “Energy management in autonomous microgrid using stability-constrained droop control of inverters,” IEEE Trans. Power Electron., vol. 23, no. 5, hlm. 2346–2352, Sep. 2008, doi: 10.1109/TPEL.2008.2001910.
[23] V. Mariani, F. Vasca, J. C. Vásquez, dan J. M. Guerrero, “Model order reductions for stability analysis of islanded microgrids with droop control,” IEEE Trans. Ind. Electron., vol. 62, no. 7, hlm. 4344–4354, 2015, doi: 10.1109/TIE.2014.2381151.
[24] P. W. Sauer dan M. A. Pai, “Power system steady-state stability and the load-flow Jacobian,” IEEE Trans. Power Syst., vol. 5, no. 4, hlm. 1374–1383, 1990, doi: 10.1109/59.99389.
[25] V. Mariani, F. Vasca, dan J. M. Guerrero, “Analysis of droop controlled parallel inverters in islanded microgrids,” dalam Proc. IEEE Int. Energy Conf. (ENERGYCON), Dubrovnik, Croatia, Mei 2014, hlm. 1304–1309, doi: 10.1109/ENERGYCON.2014.6850591.
[26] S. Eberlein dan K. Rudion, “Small-signal stability modelling, sensitivity analysis and optimization of droop controlled inverters in LV microgrids,” Int. J. Electr. Power Energy Syst., vol. 125, Art. no. 106404, 2021, doi: 10.1016/j.ijepes.2020.106404.
[27] J. Schiffer, D. Zonetti, R. Ortega, A. M. Stanković, T. Sezi, dan J. Raisch, “A survey on modeling of microgrids—From fundamental physics to phasors and voltage sources,” Automatica, vol. 74, hlm. 135–150, 2016, doi: 10.1016/j.automatica.2016.07.036.
[28] J. Eddy, N. E. Miner, dan J. Stamp, “Sandia’s Microgrid Design Toolkit,” Electr. J., vol. 30, no. 4, hlm. 62–67, 2017, doi: 10.1016/j.tej.2017.04.002.
[29] L. Thurner, A. Scheidler, F. Schäfer, J.-H. Menke, J. Dollichon, F. Meier, S. Meinecke, dan M. Braun, “Pandapower—An open-source Python tool for convenient modeling, analysis, and optimization of electric power systems,” IEEE Trans. Power Syst., vol. 33, no. 6, hlm. 6510–6521, Nov. 2018, doi: 10.1109/TPWRS.2018.2829021.
[30] A. Plietzsch, R. Kogler, S. Auer, J. Merino, A. Gil-de-Muro, J. Liße, C. Vogel, dan F. Hellmann, “PowerDynamics.jl—An experimentally validated open-source package for the dynamical analysis of power grids,” SoftwareX, vol. 17, Art. no. 100861, 2022, doi: 10.1016/j.softx.2021.100861.
[31] A. T. D. Perera, R. A. Attalage, K. K. C. K. Perera, dan V. P. C. Dassanayake, “A hybrid tool to combine multi-objective optimization and multi-criterion decision making in designing standalone hybrid energy systems,” Appl. Energy, vol. 107, hlm. 412–425, 2013, doi: 10.1016/j.apenergy.2013.02.049.
[32] M. Bayat, M. Mehrabi Koushki, A. A. Ghadimi, M. Tostado-Véliz, dan F. Jurado, “Comprehensive enhanced Newton Raphson approach for power flow analysis in droop-controlled islanded AC microgrids,” Int. J. Electr. Power Energy Syst., vol. 143, Art. no. 108493, 2022, doi: 10.1016/j.ijepes.2022.108493.
[33] W. T. El-Sayed, H. E. Z. Farag, H. H. Zeineldin, dan E. F. El-Saadany, “Formation of islanded droop-based microgrids with optimum loadability,” IEEE Trans. Power Syst., vol. 37, no. 2, hlm. 1564–1576, 2022, doi: 10.1109/TPWRS.2021.3099691.
[34] J. F. DeCarolis, K. Hunter, dan S. Sreepathi, “The case for repeatable analysis with energy economy optimization models,” Energy Econ., vol. 34, hlm. 1845–1853, 2012, doi: 10.1016/j.eneco.2012.07.004.
[35] G. Díaz, J. Gómez-Aleixandre, dan J. Coto, “Direct backward/forward sweep algorithm for solving load power flows in AC droop-regulated microgrids,” IEEE Trans. Smart Grid, vol. 7, no. 5, hlm. 2208–2217, 2016, doi: 10.1109/TSG.2015.2478278.
[36] J. Jithendranath, D. Das, dan J. M. Guerrero, “Probabilistic optimal power flow in islanded microgrids with load, wind and solar uncertainties including intermittent generation spatial correlation,” Energy, vol. 222, Art. no. 119847, 2021, doi: 10.1016/j.energy.2021.119847.
[37] Badan Standardisasi Nasional, Persyaratan Umum Instalasi Listrik 2011 (PUIL 2011), SNI 0225:2011. Jakarta, Indonesia: BSN, 2011.
[38] Menteri Energi dan Sumber Daya Mineral, Peraturan Menteri ESDM No. 7 Tahun 2021 tentang Penerapan Standardisasi Bidang Ketenagalistrikan dan Pembubuhan Tanda SNI dan/atau Tanda Keselamatan. Jakarta, Indonesia: Kementerian ESDM, 2021. [Daring]. Tersedia: https://jdih.esdm.go.id/storage/document/Permen%20ESDM%20No.%207%20Tahun%202021.pdf
[39] W. C. Schneck III, E. L. Frankforter, dan E. D. Gregory, “PanNDE: A modular architecture for high-performance NDE simulation,” SoftwareX, vol. 15, Art. no. 100779, 2021, doi: 10.1016/j.softx.2021.100779.
[40] D. Spadini, M. Aniche, M. Bruntink, dan A. Bacchelli, “To mock or not to mock? An empirical study on mocking practices,” dalam Proc. IEEE/ACM 14th Int. Conf. Mining Softw. Repositories (MSR), 2017, hlm. 402–412, doi: 10.1109/MSR.2017.61.
[41] IEEE Standard for System, Software, and Hardware Verification and Validation, IEEE Std 1012-2024 (Revision of IEEE Std 1012-2016), 2025, doi: 10.1109/IEEESTD.2025.11134780.
[42] Systems and Software Engineering—Life Cycle Processes—Requirements Engineering, ISO/IEC/IEEE 29148:2018, 2nd ed., Nov. 2018, doi: 10.1109/IEEESTD.2018.8559686.
[43] R. Morrison, “Energy system modeling: Public transparency, scientific reproducibility, and open development,” Energy Strategy Rev., vol. 20, hlm. 49–63, 2018, doi: 10.1016/j.esr.2017.12.010.
[44] N. J. Pritchard dan A. Wicenec, “Formal definition and implementation of reproducibility tenets for computational workflows,” Future Gener. Comput. Syst., vol. 166, Art. no. 107684, 2025, doi: 10.1016/j.future.2024.107684.
[45] U. Kanewala dan J. M. Bieman, “Testing scientific software: A systematic literature review,” Inf. Softw. Technol., vol. 56, no. 10, hlm. 1219–1232, 2014, doi: 10.1016/j.infsof.2014.05.006.
[46] IEEE Working Group on Understanding, Prediction, Mitigation dan Restoration of Cascading Failures, “Benchmarking and validation of cascading failure analysis tools,” IEEE Trans. Power Syst., vol. 31, no. 6, hlm. 4887–4900, Nov. 2016, doi: 10.1109/TPWRS.2016.2518660.
[47] B. A. Nosek, C. R. Ebersole, A. C. DeHaven, dan D. T. Mellor, “The preregistration revolution,” Proc. Natl. Acad. Sci. USA, vol. 115, no. 11, hlm. 2600–2606, Mar. 2018, doi: 10.1073/pnas.1708274114.
[48] FastAPI, “Features,” FastAPI Documentation. Diakses: 18 Okt. 2026. [Daring]. Tersedia: https://fastapi.tiangolo.com/features/
[49] Vercel, “How to create a static export of your Next.js application,” Next.js Docs, diperbarui 9 Agu. 2026. Diakses: 18 Okt. 2026. [Daring]. Tersedia: https://nextjs.org/docs/app/guides/static-exports
[50] React, “Scaling up with reducer and context,” React Documentation. Diakses: 18 Okt. 2026. [Daring]. Tersedia: https://react.dev/learn/scaling-up-with-reducer-and-context
[51] SciPy, “scipy.integrate.solve_ivp,” SciPy v1.18.0 Manual. Diakses: 18 Okt. 2026. [Daring]. Tersedia: https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.solve_ivp.html
[52] Powersim Inc., PSIM User's Guide, Versi 9.0, Rilis 3, Mei 2010. (Perangkat lunak yang dipakai: PSIM Professional 9.1.4.400.)
[53] TRUMPF Hüttinger, Operator's Manual TruConvert AC 3025, TruConvert System Control, TruConvert Modular, dok. A67-0141-00.BKen-001-12, Ed. 2025-02-24.
[54] PT First Cable, “N2XY Cu/XLPE/PVC 600/1000 V, IEC 60502-1,” halaman data produk. Diakses: 16 Nov. 2026. [Daring]. Tersedia: https://firstcable.co.id/product/n2xy-50
[55] M. Liserre, F. Blaabjerg, dan S. Hansen, “Design and control of an LCL-filter-based three-phase active rectifier,” IEEE Trans. Ind. Appl., vol. 41, no. 5, hlm. 1281–1291, Sep./Okt. 2005, doi: 10.1109/TIA.2005.853373.
[56] D. G. Holmes, T. A. Lipo, B. P. McGrath, dan W. Y. Kong, “Optimized design of stationary frame three phase AC current regulators,” IEEE Trans. Power Electron., vol. 24, no. 11, hlm. 2417–2426, Nov. 2009, doi: 10.1109/TPEL.2009.2029548.
[57] N. Baeckeland, D. Chatterjee, M. Lu, B. Johnson, dan G.-S. Seo, “Overcurrent limiting in grid-forming inverters: A comprehensive review and discussion,” IEEE Trans. Power Electron., vol. 39, no. 11, hlm. 14493–14517, Nov. 2024, doi: 10.1109/TPEL.2024.3430316.
[58] Y. Hua dan T. K. Sarkar, “Matrix pencil method for estimating parameters of exponentially damped/undamped sinusoids in noise,” IEEE Trans. Acoust., Speech, Signal Process., vol. 38, no. 5, hlm. 814–824, Mei 1990, doi: 10.1109/29.56027.

## Cut from the manuscript list (36), and the rephrasing each needs

| Ms # | Reference | Why it is out | Rephrase |
|---|---|---|---|
| 3 | Tracking SDG 7 2025 | Duplicates the 2026 edition | Cite [2], or drop the "decentralised systems as the way out" sentence |
| 8 | Guerrero 2013, Part I | Islanded-microgrid definition is in [4]; [16] carries the hierarchy | A4 support rests on [33] alone; say it is unquantified |
| 10 | Li & Kao 2009 | Slope-from-band is in [16] | Drop the Q-sharing-in-resistive-LV sentence, or let Bab IV show it from D2-LR |
| 13 | Aljarrah 2024 | "GFL needs a grid" is in [10] | — |
| 17 | Tozak 2024 | Overlaps [11], [13] | — |
| 33 | Sinha & Chandel 2014 | HOMER/RETScreen comparison; not needed for the gap | "HOMER does not compute bus voltages" stays only if [8] or [31] state it; otherwise cut |
| 34 | Höffner & Glombik | Tool meta-review; the gap stands on [5], [28]–[30] | — |
| 35 | Arvanitou et al. | Practice survey; [45] covers testing scientific software | — |
| 39, 40, 41 | Kannisto, Madhusoodhanan, GridPACK | Architecture alternatives; [39] PanNDE carries the Engine Port | Shorten the "why not distributed" paragraph to one sentence |
| 42 | Thesing et al. | Process choice (agile vs waterfall) is not a result; weak basis (15 experts) | Describe the staged development without a source |
| 44 | Dougier et al. | [8], [31] already show tools without a network model | — |
| 47, 48, 53, 54, 56, 57 | Morgan, Bai, Cunha ×2, Ren & Zhang, Kumar | Other solver families, unbalanced or QSTS, limiter equivalents, ZIP loads: none is built | 2.1.4 names Newton (built) and BFS ([17], [35]) and says other families exist, with no list |
| 50, 51, 52 | Dhruv, Trisovic, Wiese | Overlap [34], [43], [44] | — |
| 60, 61 | Ayas, Giamattei | Contract testing; [40] and [48] carry the Fake Engine and generated types | — |
| 62 | Song 2021 (CIGRE) | [14] gives the classes; layer-2 results show the inner-loop effect directly | — |
| 63, 64, 66, 67 | Simpson-Porco 2017, Keyvani-Boroujeni, Böttcher, Campo-Ossa | Analytic bounds and droop variants not modelled; the boundary test and [22] carry gain limits | Drop the "analytic bounds" paragraph |
| 65 | IEEE 738-2023 | Bare overhead conductors; the designs use N2XY cable with catalogue ampacity | "Line limit = manufacturer ampacity [54], checked against PUIL [37]" |
| 75, 80 | Iriondo Pascual, SUS (Brooke) | UAT is internal and not in the thesis | Remove the usability evaluation from Bab III |
| 76, 82, 83, 84 | FastAPI request body and static files, Pydantic JSON schema, FastAPI SDKs | Same facts as [48] | One sentence on [48] |

Also **not carried over** from v2 and rounds 1–2:
- PLN Statistik, Kepmen BPP, IEA, Gielen, IPCC WG I, Come Zebra, Wirawan, Aditya, BIG, Second NDC: the manuscript's Bab I chose [1]–[3], [6] instead.
- Azam, Hasan, De Mel, Cuesta, Salehi, Colorado, Abdelwahab, Guerrero Part II: the gap stands on the manuscript's sources.
- Oberkampf & Roy, Sandve, Jia & Harman, Peffers: redundant, as explained above.
- Paquette & Divan: [57] alone carries the limiter.

Every one of these was verified, so any can return without risk if an examiner asks for a specific point.

## Bab I: 10 sources

[1] IPCC, [2] SDG7, [3] ESDM press release (99.78 % ratio; unelectrified villages in Papua), [6] Rodríguez-Gallegos (Indonesian island diesel replacement), [4] Olivares, [9] IEEE 1547.4, [5] Polanco, [8] Fioriti, [28] MDT, [30] PowerDynamics.jl. Every other technical citation in the manuscript's 1.1.3–1.1.6 moves to Bab II, and Bab I points to the subsection.

## Count

| Group | Entries |
|---|---|
| Background and Bab I gap | 10 |
| Converters, droop, stability, power flow, constraints (models M1–M4) | 23 |
| Standards and regulation (IEEE 1547.4 is counted above) | 2 |
| Further design tools (pandapower, Perera) | 2 |
| Software engineering, V&V, reproducibility, boundary test | 10 |
| Technology documentation (FastAPI, Next.js, React, SciPy) | 4 |
| PSIM, catalogue, layer 2, matrix pencil | 7 |
| **Total** | **58** |

## Still to confirm (author)

1. **App label:** `frontend/components/lang/id-studies.ts:318` shows "di luar definisi [19]", which is the manuscript's number for Farrokhabadi. In this list Farrokhabadi is [14], and numbers will move again after drafting. Switch the label to an author-year form ("Farrokhabadi dkk., 2020"), which no renumbering can break.
2. **[38]:** read Pasal 2 and the Lampiran of Permen ESDM 7/2021 for the SNI 0225:2020 wording; the check so far is from a search result.
3. **[37]:** copy the BSN imprint from your PUIL 2011 copy, and add "Amd. 1:2020" if your copy includes it.
4. **[54]:** the First Cable page currently returns a server error; save the copy you used.
5. **[52]:** if a 9.1.4 user's guide exists in your PSIM install, cite it instead of 9.0 R3.
