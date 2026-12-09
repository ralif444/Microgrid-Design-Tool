# Reference audit: re-based on draft v3 and the author's audit

Status: needs-info (author decides the proposed additions)

**Supersedes** rounds 1–3 of this file (77 → 44 → 58 entries; in git history). Those rounds started from draft v2 and the seminar manuscript, because the author's v3 package was not yet in the repo.

**The authority now** is the author's own audit, `Skripsi/naskah/04_referensi/AUDIT_REFERENSI_v1.md`:
- 57 references were kept on 2026-11-26;
- under KAIDAH rule 22, a reference that audit dropped does not come back without a new audit decision;
- the full entries of the proposal numbers are in `DAFTAR_REFERENSI_final.md`.

## What draft v3 cites (counted from the five v3 files, draft notes excluded)

| Group | References | Count |
|---|---|---|
| Proposal references kept by the author's audit | [1], [2], [5]–[12], [14]–[16], [18]–[26], [28]–[38], [41], [45]–[47], [49], [51], [57], [58], [60], [69], [70], [72]–[74], [77], [81], [85] | 50 |
| New Bab 1–2 references kept by the audit | [N6] PLTD, [N8] 10,068 locations, [N9] mini-grid, [N11] battery inverter as GFM | 4 |
| Added in v2/v3 | [N12] Chiniforoosh 2010, [N13] Reich & Frye 2025, [N14] PUIL 2011, [N15] IEC 60898-1, [N16] IEC 60947-2, [N17] IEC 60228, [N18] Liserre 2005, [N19] Holmes 2009, [N20] Paquette & Divan 2015, [N21] Baeckeland 2024, [N22] TRUMPF manual, [N23] First Cable N2XY, [N24] BLOCK LR3 reactor | 13 |
| **Total cited in v3** | | **67** |

**Checks on this list:**
- The 50 proposal references match the author's kept proposal set exactly. Nothing dropped by the audit is cited in v3.
- Three references the audit kept are no longer cited in v3: [N2] 100 GWp, [N4] village concept and [N5] village priority. They leave the final list unless Bab 1 cites them again.
- 67 is two above the 55–65 target of the author's audit (§1). The main growth came from the v3 additions N12–N24.

## What I withdraw from round 3

Round 3 brought back nine references the author's audit had dropped:
- [4] ESDM press release;
- [27] Schiffer;
- [43] Perera;
- [55] Díaz;
- [59] PanNDE;
- [68] Spadini;
- [71] Morrison;
- [78] Next.js;
- [79] React.

**They are withdrawn.** The claims they supported are already written in v3 either as the author's design decisions or against other sources (audit §3, round 2). Round 3 also dropped [N20] Paquette & Divan; it stays, because v3 cites it for the current limiter of layer 2.

## Proposed additions (each needs the author's audit decision, rule 22)

Only for work finished after v3 (05–06-12) and cited by the Bab 4 outline. Each entry was verified in rounds 1–3 (Crossref match, no retraction; the web page loads).

| Proposed | For | Entry |
|---|---|---|
| Permen ESDM 7/2021 | 4.7: PUIL 2020 is the mandatory edition, so using PUIL 2011 is a limitation (register K-08). Also closes the "status PUIL 2020" [VERIFIKASI] in v3 2.1.7. | Menteri Energi dan Sumber Daya Mineral, *Peraturan Menteri ESDM No. 7 Tahun 2021 tentang Penerapan Standardisasi Bidang Ketenagalistrikan dan Pembubuhan Tanda SNI dan/atau Tanda Keselamatan*. Jakarta, Indonesia: Kementerian ESDM, 2021. [Daring]. Tersedia: https://jdih.esdm.go.id/storage/document/Permen%20ESDM%20No.%207%20Tahun%202021.pdf |
| Nosek et al. 2018 | 4.4.3: the boundary-test prediction was frozen before any run. | B. A. Nosek, C. R. Ebersole, A. C. DeHaven, dan D. T. Mellor, "The preregistration revolution," *Proc. Natl. Acad. Sci. USA*, vol. 115, no. 11, hlm. 2600–2606, 2018, doi: 10.1073/pnas.1708274114. |
| PSIM user's guide | 3.12, only if the faculty wants software cited | Powersim Inc., *PSIM User's Guide*, Versi 9.0, Rilis 3, Mei 2010. |

**Approved 2026-12-09:** [N25] M. E. Baran dan F. F. Wu, "Network reconfiguration in distribution systems for loss reduction and load balancing," *IEEE Trans. Power Del.*, vol. 4, no. 2, hlm. 1401–1407, Apr. 1989, doi: 10.1109/61.25627.
- **Why:** it is the source of the 33-bus line and load data for level-2 case [22] (3.10.2).
- **Check:** Crossref match, no correction notice.
- **Effect:** the list is 68 entries, or 69 with Permen ESDM.

**Recommendation:**
- **Permen ESDM 7/2021:** add it (list becomes 68). Without it, the PUIL 2011 limitation has no source.
- **Nosek:** skip it. The frozen prediction can be stated as method.
- **PSIM guide:** skip it. Naming PSIM Professional 9.1.4.400 in 3.12 is enough.

## Still open from v3 (Catatan Draf A; unchanged by this audit)

- **[PERLU REF] in 2.1.5:** N−1 contingency.
- **[PERLU REF] in 2.3.2:** the Indonesian V/f band (SPLN/ESDM).
- **[VERIFIKASI] vol./no./pages of [N18], [N19] and [N21]:** these match Crossref (round 3):
  - N18: vol. 41, no. 5, pp. 1281–1291;
  - N19: vol. 24, no. 11, pp. 2417–2426;
  - N21: vol. 39, no. 11, pp. 14493–14517.
- **[VERIFIKASI] [N20]:** check it at IEEE Xplore.
- **[VERIFIKASI] [N22]–[N24] document metadata:**
  - the TRUMPF manual is A67-0141-00.BKen-001-12, Ed. 2025-02-24 (catalogue provenance);
  - the First Cable page currently returns a server error, so keep your saved copy.
- **[VERIFIKASI] contents:** PUIL 2011 433.1, 523.2, A.52-x and 7.3-40; and that [37] contains the CIGRE LV network.
- **⟦CEK⟧:** the full texts of [N12] and [N13].
- **App label:** done 2026-12-09. The UI cites Farrokhabadi by author-year, so renumbering cannot break it.
