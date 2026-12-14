# Where each number comes from

Each released repository was read at the commit in `sources/<repo>/COMMIT`. Copies of its README, REPORT and
LAUNCH_FACTS at that commit are in `sources/<repo>/`. Zenodo record metadata is in `sources/zenodo_<id>.json`.
External records are in `sources/EXTERNAL.md`.

| number or statement in AUDIT.md | source file (in `sources/`) |
|---|---|
| 59 radio signals, nine families, 37 scored; 23 / 8 / 6; 28 near hits, 26 indicators; P20-02, P24-02; BLC1; 22 not scored (18 / 3 / 1) | `breakthrough-listen-soi-rfi-battery-2026/README.md`, `.../LAUNCH_FACTS.md` §2 |
| 4 not re-detected UNEXPLAINED (MLc8, P20-09, P24-03, P24-05) | `.../LAUNCH_FACTS.md` §2 |
| 0 of 1,235 at S/N 8–25; 124 of 301 at S/N 50; 33 random windows, method not validated | `.../LAUNCH_FACTS.md` §2, `README.md` |
| "strongly favours local interference"; "means this battery found no interference indicator" | `.../LAUNCH_FACTS.md` §3 |
| Radio DOI 10.5281/zenodo.25146855 (v1.0.1) | `zenodo_25146855.json`; `.../LAUNCH_FACTS.md` header |
| Infrared: 24 claims; 5 / 1 / 9 / 9; controls 6/6, 5 of 6 UNEXPLAINED, 0/20, hot DOG flagged; ELG-1, ELG-4, Hestia-2; Lehmann prediction; X framing not verified | `technosignature-claims-scorecard-2026/REPORT.md` §1–2, `README.md`, `LAUNCH_FACTS.md` |
| ELG-1 "not a Dyson sphere"; ELG-4 "the leading natural interpretation"; ELG-2 and ELG-3 withdrawn | `EXTERNAL.md` (pharaouk/elg-discoveries); the infrared repo's `claims/source_notes.md` |
| Infrared threshold χ ≥ 5 in W3 (or W4 with A/B quality); W3-only C3 | infrared repo `CRITERIA_FROZEN.md` B0; `AMENDMENTS.md` (D4 disclosure) |
| 3I: 1.29″ → 0.77″, 8,195 observations; A1 = 4.37 × 10⁻⁸ au/d², 3.1–4.4 with weighting; 6.0 × 10⁻⁷ m/s²; "weak test of size only"; L1–L6 outcomes; 0.2% / 0.35%; "Neither calculation is a probability of technology"; method gate not validated; ʻOumuamua open | `interstellar-orbit-check/README.md`, `REPORT.md` §5 |
| DESI: 249 exposures; 1,001,833 target spectra (236,840 stars); 159,819 sky fibers; 81 lines on 80 stars vs ~19; 4 repeating lines; "No compelling evidence of a technosignature"; "We do not call them laser candidates" | `desi-laser-line-search-2026/README.md` |
| DESI sensitivity: 90% from 3.2 × 10⁻¹⁶ erg/s/cm²; about a third survive; 2.0–3.6 MW at the median 586 pc; 21–120 kW within 100 pc; R ≈ 2,000–5,000 | `desi-laser-line-search-2026/REPORT.md` §3, §4, §7 |
| ZTF: 7,568,652,529 rows; ≥ 1 mag in two bands for ≥ 10 d; \|b\| ≥ 10°; 45,722 stars; ZTF21aatsofn numbers; 103 explained; completeness 77–98%, about half for r < 18; "Do not say ... megastructure" | `deep-dimmers-ztf-2026/README.md`, `LAUNCH_FACTS.md` |
| Radio: MLc8 called interference by Margot; track check "noted, not scored"; BLC1 "in one ON scan", corroborates without reconstructing; 4 of 26 LIKELY on band test alone; "all eight ... band test alone"; secondary track check sees power near three; three / seven verdicts move; ON-only grid (run A); authors' interference calls (Enriquez, Price, Painter "likely RFI"; Margot five of Ma's eight) | `breakthrough-listen-soi-rfi-battery-2026/README.md`; `REPORT.md` §1 (lines 18–29), §4 (lines 130–141), §6 |
| Infrared: 2 of 5 no-excess marginal; post-hoc groups B (ELG-2, ELG-3, J1258) and non-E UNEXPLAINED (chief-1, -2, -3, Heph-C); Hestia-1 finder favours natural dust, Lehmann finder calls it a false positive, unmodelled galaxy in residual; saturation; code not frozen and D7 after the verdict; conflict of interest (#113); 0/20 "not a clean hold-out" | infrared `REPORT.md` lines 11–12, §4; `README.md` lines 35–58; `LAUNCH_FACTS.md` items 6, 8; `AMENDMENTS.md` D4, D7 |
| 3I: detection call depends on bin counting; HST radius 1.3 ± 0.2 km at albedo 0.04; 4.4 × central value, nucleus below 1.1–1.5 km, icy grains no recoil; claimants named for L1 and L4 | `interstellar-orbit-check/REPORT.md` line 21, §3, §5.1–5.4 |
| DESI: one of four repeating lines marginal | `desi-laser-line-search-2026/README.md` line 27 |
| ZTF: yearly median g 0.56–1.30 mag below baseline; single points 2.4 (g), 2.8 (r) | `deep-dimmers-ztf-2026/REPORT.md` lines 17–19 |
| 865.68 nm claim and follow-ups (3.11%, 3.09%, 4.73–10.3%, Siraji refutes, Mathur "unproven ... not supported", Ne I) | `EXTERNAL.md` (Skydex commit ad10a76) |
| K2-18b: in progress, not released | `EXTERNAL.md` |
| "Not peer-reviewed"; AI agents under Ricardo's direction; blind AI referees | each repo's README ("What this is and isn't" or equivalent) |
| v1.1: Suazo et al. 2024 has 7 candidates; A–G Gaia DR3 IDs in the paper, H–J not | arXiv:2405.02927 (MNRAS 531, 695), Gaia IDs in `technosignature-claims-scorecard-2026` targets |
| v1.1: Hibberd (first author of arXiv:2507.12213) doubling of 0.2%; 0.39% from `interstellar-orbit-check/REPORT.md` §5.5 | https://i4is.org/3i-atlas-in-plane-language/ (2025-11-26) |
| v1.1: Novella's retrograde remark and 2.7% band count | https://theness.com/neurologicablog/avi-loeb-and-the-alien-technology-hypothesis/ (2025-07-22) |
| v1.1: DOI badge and LAUNCH_FACTS now use the all-versions DOI 10.5281/zenodo.25153151 | Zenodo concept record |
| v1.1: prior frameworks | arXiv:1812.08681; arXiv:2203.10899; doi:10.1038/s41586-021-03804-9; doi:10.1017/S1473550418000162 |

**Counts made in this file, not copied from any record:**
- 89 = 59 + 24 + 6 published claims gathered.
- 67 = 37 + 24 + 6 tested by our lanes.
