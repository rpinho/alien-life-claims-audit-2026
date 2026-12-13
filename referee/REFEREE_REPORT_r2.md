# Referee report, round 2: blind fidelity audit of AUDIT.md, README.md and LAUNCH_FACTS.md

Scripts are in `_referee_audit/` (`check_copies.py`, `check_external.py`). I contacted no one and posted nothing.
I read `referee/REFEREE_REPORT_r1.md` first, then did a fresh pass on the current text against `sources/` and the
pinned public commits.

## Executive verdict: MINOR REVISION

**All five r1 MAJOR findings are addressed adequately.** I found no FATAL and no MAJOR finding in this round.
Every number I traced is in a source. Every quoted phrase I traced is in a source, apart from the one inference in
finding 4. The `sources/` copies are byte-identical to the public repos. "None held up" is now defined, qualified,
and carried with its caveats in all three files.

What is left is small. It is one wrong pointer in LAUNCH_FACTS (a README badge that does not exist) and a handful of
places where a source's caveat was dropped or a source's wording was generalised. Each can be fixed with a sentence.

## 1. Were the r1 findings addressed?

| r1 | Finding | Status | Evidence in current text |
|---|---|---|---|
| M1 | "Claims" used for items whose authors did not claim alien life | **Addressed** | New section "Not all of these were claims of alien life" (AUDIT.md:20–34). Painter "likely RFI", Margot's five of eight, Hestia-1 and Lehmann positions and the unverified X framing are carried in. README.md:11–13 and LAUNCH_FACTS.md:16–20 repeat it. The 3I wording is "may be artificial" everywhere (README.md:36, LAUNCH_FACTS.md:25, AUDIT.md:32). The title still says "every alien-life claim and candidate signal", but the first screen now qualifies it. Acceptable. |
| M2 | "Held up" undefined; "67 tested" generous | **Addressed** | Definition at AUDIT.md:38–39, README.md:25–26 and LAUNCH_FACTS.md:13–14. It says 67 "could be put through a check". The split into explained / not reproduced / "not refuted, but not evidence either" / unexplained (AUDIT.md:46–60) names the LIKELY flags and 3I L3/L5/L6. The recurrence sensitivity (3 and 7 verdicts move) is in the radio table row. See finding 2 for one residue. |
| M3 | "no laser signal in a million spectra" stronger than DESI source | **Addressed** | The phrase is gone. AUDIT.md:69–71 quotes "no compelling evidence of a technosignature" and adds the unexplained lines and the no-whole-chain-completeness caveat. "We do not call them laser candidates" is quoted accurately (AUDIT.md:80, 187), and "one is marginal" is added (desi README:27). |
| M4 | Radio "4 not re-detected / untestable" omitted track check | **Addressed** | "not re-detected by turboSETI, with sensitivity unknown; a secondary track check sees power near three of them" (AUDIT.md:76). "Untestable" is no longer used for radio. The flag is correctly RECOVERY_UNAVAILABLE ("sensitivity unknown"). |
| M5 | First animation frame unqualified | **Addressed** | LAUNCH_FACTS.md first-frame bullet now carries "unexplained ≠ debunked ≠ artificial" under the tally, and it is "67 we could check". |

r1 MINORs: "seventh family" is fixed (now "fourth"). The P20-02 and P24-02 wording is fixed (AUDIT.md:76). The
pronouns are fixed (no "his", "himself" or "her" remains in the five files). The 0/20 "not a clean hold-out"
disclosure is fixed (AUDIT.md:130–131). The code-not-frozen, D7 and #113 disclosures are added (AUDIT.md:126–129).
Lehmann's "false positive" and the galaxy are added. The saturation caveat is added. The "ON-only grid (run A)"
qualifier is restored (AUDIT.md:103, LAUNCH_FACTS.md). The albedo 0.04 caveat is added (AUDIT.md:158). The ZTF
single-point versus yearly-median numbers are now both given (AUDIT.md:197–198). The "megastructure-style" label and
the unsourced "dimming searches are one of the ways…" sentence are gone. The opening question is quoted in full. The
K2-18b wording is now "lists … as in progress". `referee/` now exists. **Not fixed:** the badge reference (finding 1).

## 2. Copies and external records

- **`sources/*` vs `raw.githubusercontent.com/rpinho/<repo>/<COMMIT>/<file>`:** 16 of 16 files MATCH byte for byte.
  `claims_source_notes.md` is `claims/source_notes.md` in the repo. Output is from `check_copies.py`.
- **Zenodo** (`zenodo.org/api/records/<id>`): 25140778 (v1.0.0), 25142129 (v1.1.0), 25146855 (v1.0.1), 25147066 (v1.0)
  and 25151007 (v1.0) all return 200. The DOI and title equal the local JSON and the DOIs used in AUDIT.md and README.md.
- **Skydex `ad10a76`:** all seven cited files return 200 (`check_external.py`).
  - The finder's file has `status: candidate`, the discoverer Cameron Buccellato, and two transits "46.800021 days"
    apart on 2016-11-14 and 2016-12-31.
  - Vander Galien: "3.11% … against … 0.1%".
  - Wolk: 3.09%, "about 10.3%" and 4.73%.
  - Siraji: `stance: refutes`, Hit 2 in a Venus stray-light scan, Hit 1 the generic RVS spike background.
  - Mathur (latest): "the transient is unproven and a technological origin is not supported", Venus "unlikely to
    explain the spike itself", cosmic-ray hit "remains the simplest instrumental explanation", and the only exact
    atomic match is Ne I 865.676 nm.
  - EXTERNAL.md's summaries agree with all of these.
- **pharaouk/elg-discoveries.**
  - At `e7979ca`, `paper/manuscript.md` line 3 holds the "2026-12-13 Audit Erratum". It withdraws ELG-2 and ELG-3 and
    retains ELG-1 as "a ~550-600 K warm debris-disk candidate (not a Dyson sphere …)".
  - At both `baab004` and `e7979ca`, `ELG-4_GaiaDR4_1227155036451758208/README.md` says "A warm circumstellar debris
    disk is the leading natural interpretation."
  - The `baab004` README lists ELG-2 and ELG-3 among 10 withdrawn.

## 3. Findings (all MINOR)

**1. LAUNCH_FACTS.md:4 points to a badge that does not exist.**
"This repository's DOI is in the badge at the top of README.md." README.md has no badge and no DOI for this
repository. The announcement author will look for it. The final-frame instruction "with the DOI" is therefore
undefined. It could be read as one of the family DOIs. Fix: state the DOI, or say "none yet".

**2. AUDIT.md:47–48 "most of the 37 radio signals … explained" is more than the radio source's own caveat allows.**
The source says "The SECURE count depends on choices … At the frozen default OFF threshold of 6.0, three move … If a
recurrence … must also match the candidate's drift, seven move" (`breakthrough…/REPORT.md:24–27`). Under the
drift-matching rule that is 16 SECURE (plus P20-02) = 17 of 37, which is not "most". The caveat is in the table row
(AUDIT.md:76) but not at the headline bullet. In the same bullet, "2 of the 3I claims, contradicted by published
measurements" sits under "Explained or strongly favoured as ordinary". The source says L1 and L2 are "Contradicted"
by literature (JWST/SOHO, HST), which is not the same as the objects being explained. Fix: "23 of 37 under the frozen
rule (fewer under stricter recurrence rules)", and move the 3I pair to its own line.

**3. Infrared verdict glosses are verdict-level definitions applied to every member.**
- AUDIT.md:52 and :77 say LIKELY means "a soft flag fired and no contaminant was shown". That is the source README's
  phrase (scorecard README:25), but REPORT 2a says it "does **not** mean a contaminant was shown". REPORT 2b group B
  puts three of the 9 LIKELY (ELG-2, ELG-3, WISE J1258+2725) in "no star, or a galaxy by claim". Two of those were
  withdrawn by their discoverer, which AUDIT.md:139 does note, but not next to the "not refuted" count.
- AUDIT.md:59 and :77 say of all 9 UNEXPLAINED "For a star, warm dust is the default explanation". The source ties
  that to the verdict ("the excess is real and on the star as far as these data can tell", README:15–17) and to
  group E in particular (REPORT line 72). Post-hoc, UNEXPLAINED members chief-3 (on-star χ = −2.2) and chief-1, chief-2
  and Hephaistos-C ("deblend impossible or unreliable") are not group E.
- Neither is wrong against the source. Both are less specific than the source's own post-hoc sorting.
- Fix: one clause, e.g. "(3 of the 9 LIKELY are galaxies or have no star in the post-hoc sorting)".

**4. AUDIT.md:172 "which disagrees with Siraji on that point" is the authors' inference.**
I searched the Mathur file: it never names Siraji. The two statements are in tension (Siraji: Venus stray light for
Hit 2; Mathur: Venus "unlikely to explain the spike itself"), but the audit asserts a disagreement the source does
not state. This is a small "combination that changes a meaning". Fix: "Siraji attributes one spike to Venus stray
light; Mathur's latest note finds Venus unlikely to explain the spike", with no claim about a disagreement.

**5. Radio UNEXPLAINED breakdown (AUDIT.md:57–58, :76).**
- MLc8, one of the four "not re-detected", was one of the five Ma signals Margot et al. 2023 called interference
  (`REPORT.md:130`), and the track check sees power at "the frequency and drift Margot et al. report"
  (`REPORT.md:28–29`). The text says only "already called two of them interference" (P20-02 and P24-02), which is
  correct but leaves out MLc8.
- "sees power near three" omits the source's "These are noted, not scored".
- Fix: add MLc8's authors' call and "noted, not scored".

**6. BLC1 (AUDIT.md:98) omits two qualifiers.**
- The source says "in one ON scan".
- It also says the drift (+0.034 Hz/s) has "the opposite sign to what a source at rest in the barycentric frame would
  show".
- It says "This corroborates Sheikh et al.; it does not reconstruct their intermodulation analysis."
- "RFI SECURE" is the rule output. The audit gives it without these limits.
- Low severity, since SECURE is stated as "peaks near the companions".

**7. 3I L3 (AUDIT.md:155–156).**
- The source adds that the fit is 4.4× the central prediction and that the central inputs imply a nucleus "below the
  adopted 1.1–1.5 km interval" (`REPORT.md` 5.3), and that coma ice grains may give no recoil.
- "A weak test of size only" is correct but compresses this.
- AUDIT.md:32 and :144 credit Hibberd, Crowl & Loeb and Loeb. The source names the claimant for L1 and L4 only. The
  claimants of L2, L5 and L6 are not given in the sources I have.

**8. "5 not reproduced" (AUDIT.md:49).**
The source's own label is "no excess at the frozen 5σ threshold" (Hephaistos F–J) and adds "F and G are marginal
(combined χ 5.4 and 4.7)" and "F also has a W3-bright galaxy 8.1″ away". "Not reproduced" is the audit's label. Add
"(two marginal)" to be safe.

**9. Trace gap in SOURCES.md.**
The "leading natural interpretation" quote for ELG-4 is in the ELG-4 subdirectory README, at both commits. EXTERNAL.md
and SOURCES.md route it only through the scorecard's `claims/source_notes.md`. The quote is correct. Add the path to
EXTERNAL.md.

**10. K2-18b.** "In progress, nothing released" has no source in the bundle beyond EXTERNAL.md's own statement. The
audit already says "nothing checked here", so I take this as disclosed, not verified.

## 4. Specific checks requested

- **Counts 89 and 67.** 59 + 24 + 6 = 89. 37 + 24 + 6 = 67. Both are arithmetically correct and disclosed in
  SOURCES.md. "67 could be put through a check" is now fair, because the text says "put through a check", not "ruled
  out", and carries the unrefuted categories (finding 2 is a residue). For 3I, "tested" includes L3 (consistent),
  L5 (reproduced) and L6 (a different statistic), all disclosed.
- **"None held up".** Accurate, defined, and qualified against each source. It is never presented as "all disproved".
  UNEXPLAINED is never called debunked or artificial in any of the three files (AUDIT.md:65–68, README.md:44–45,
  LAUNCH_FACTS.md:61). "Contradicted" is used only for 3I L1 and L2, where the source says "Contradicted". "Untestable"
  is used only for L4, where the source says "we can't test this claim properly". "Not reproduced" is the audit's
  label (finding 8).
- **Credit and framing.** The 865.68 nm row is "reviewed by others … not by our lanes", with no DOI, in every file.
  The finder and all four follow-up authors are credited, and they are the only follow-up authors in the Skydex
  directory at that commit. (AUDIT.md:176 says "all five follow-up authors". There are six follow-up files by four
  authors: Vander Galien, Wolk ×3, Siraji and Mathur. This is a minor miscount in the wording, and LAUNCH_FACTS.md
  correctly lists four names.) The ZTF candidate is never a technosignature, and its source prohibits "megastructure".
  The five X-relayed objects are marked "framing not verified" in AUDIT.md:31, :116–117, README.md:37 and
  LAUNCH_FACTS.md. Hestia-1 and Lehmann positions are correct.
- **Methods table.** All sensitivity numbers are quoted from our records (table below). The z-camera caveat is now
  included. The "what it can detect" column is generic and I found nothing wrong or overstated. One soft spot is
  that the 3I row's "to compare with what outgassing can give" is fine, but it sits next to a failed method gate.
  The row states the gate failure.
- **LAUNCH_FACTS.** The banned list is sensible and now covers my r1 suggestions. Further additions to consider:
  "not found" for DESI, and "artificial" for the 865.68 nm spikes, since the finder's file says `status: candidate`.
  The animation brief is fine except the DOI pointer (finding 1).

Finding on "five follow-up authors": 6 files, 4 distinct authors (Vander Galien, Wolk, Siraji, Mathur). I rate it MINOR
and list it here for the editors as finding 11.

**11. AUDIT.md:176 "all five follow-up authors" and the 865.68 section.** The section names four follow-up authors
(Vander Galien, Wolk, Siraji, Mathur). "Five" is wrong. Fix: "four".

## 5. Numbers checked

| # | Number or quote | Location | Source | Result |
|---|---|---|---|---|
| 1 | 59 signals, nine families; 37 scored | AUDIT:22,91–92 | radio README:8, REPORT §1 | agree |
| 2 | 23 SECURE / 8 LIKELY / 6 UNEXPLAINED | AUDIT:47–58,76 | REPORT §1 | agree |
| 3 | 28 hits; 26 indicators (22 SECURE, 4 LIKELY band-only) | AUDIT:96–97 | REPORT:17–19 | agree |
| 4 | 22 not scored = 18 + 3 + 1 | AUDIT:76 | REPORT:123, README:26 | agree |
| 5 | 4 not re-detected (MLc8, P20-09, P24-03, P24-05); track check near three | AUDIT:58,76 | REPORT:27–29 | agree (see finding 5) |
| 6 | 3 / 7 verdicts move | AUDIT:76 | REPORT:24–27 | agree |
| 7 | P20-02 post-hoc "strongly favours local interference"; five weeks later | AUDIT:99–100 | REPORT §5, README:19–20 | agree |
| 8 | 0 of 1,235 at S/N 8–25 (ON-only grid, run A); 124 of 301 at S/N 50 | AUDIT:103–104,211 | REPORT:32–35 | agree |
| 9 | 33 random windows, method not validated | AUDIT:105 | REPORT:35 | agree |
| 10 | "this is about our configuration, not turboSETI in general" | AUDIT:104 | radio README:34 | agree (verbatim from "so this is about …") |
| 11 | Enriquez/Price/Painter "likely RFI"; Margot five of eight | AUDIT:24–26 | REPORT:130,138–141 | agree |
| 12 | BLC1 SECURE, peaks near companions | AUDIT:98 | REPORT:30, README:25 | agree (qualifiers omitted, finding 6) |
| 13 | Radio DOI 25146855 | AUDIT:76 | Zenodo API | agree |
| 14 | IR 24 objects; 5 / 1 / 9 / 9 | AUDIT:41–60,77,132 | scorecard REPORT 2a | agree |
| 15 | Controls: 6/6, 5 of 6 UNEXPLAINED, 0/20 W3 only not a hold-out, hot DOG flagged | AUDIT:130–131 | REPORT §1, AMENDMENTS D4 | agree |
| 16 | ELG-1/4 and Hestia-2 nothing found; ELG-4, Hestia-2 saturated | AUDIT:134–135 | README:38, REPORT:69,71–72 | agree |
| 17 | Lehmann prediction failed; galaxy missing from catalogue; finder "false positive (a background galaxy)" | AUDIT:30,136–138 | REPORT §4.1, README:39, `source_notes.md`:9 | agree |
| 18 | Hephaistos-A SECURE → LIKELY (D7, after verdict); code not frozen; #113 | AUDIT:126–129 | AMENDMENTS D7, README:54–58 | agree |
| 19 | χ ≥ 5 in W3 (or W4 with good quality) | AUDIT:213 | CRITERIA_FROZEN B0 | agree |
| 20 | ELG-2/3 withdrawn; ELG-1 "not a Dyson sphere"; ELG-4 "the leading natural interpretation" | AUDIT:139–141 | external e7979ca, baab004 | agree |
| 21 | Hephaistos credit (Suazo et al. 2024, MNRAS 531, 695) | AUDIT:113 | scorecard README | agree (r1 verified; unchanged) |
| 22 | IR DOI 25147066 | AUDIT:77 | Zenodo API | agree |
| 23 | 3I: 1.29″ → 0.77″; 8,195 obs | AUDIT:152 | 3I README, REPORT:21,96–98 | agree |
| 24 | A1 = 4.37; 3.1–4.4 with weighting | AUDIT:154,216 | 3I README | agree (REPORT table 4.04–4.38; README states 3.1) |
| 25 | 6.0 × 10⁻⁷ m/s²; "weak test of size only" | AUDIT:155–156 | 3I README (REPORT 5.95) | agree |
| 26 | HST radius 1.3 ± 0.2 km, albedo 0.04 | AUDIT:158 | REPORT:180 | agree |
| 27 | 0.2% retrograde-only; 0.35% either sense | AUDIT:78 | REPORT §5.5 | agree |
| 28 | "Neither calculation is a probability of technology" | AUDIT:54–55 | REPORT:250 | agree (verbatim) |
| 29 | Method gate not validated (C/2023 A3) | AUDIT:159 | 3I README | agree |
| 30 | 3I DOI 25140778 | AUDIT:78 | Zenodo API | agree |
| 31 | DESI 249 exposures; 1,001,833 spectra; 236,840 stars; 159,819 sky | AUDIT:179–180 | DESI README:9 | agree |
| 32 | 81 lines on 80 stars vs about 19 | AUDIT:183 | DESI README:16 | agree |
| 33 | "No compelling evidence of a technosignature" | AUDIT:69,182 | DESI README:15 | agree (verbatim) |
| 34 | 4 repeat; one marginal; "we do not call them laser candidates" | AUDIT:185–187 | DESI README:27 | agree |
| 35 | 3.2 × 10⁻¹⁶ erg/s/cm², relative to plateau, z never reaches | AUDIT:212 | DESI REPORT:115–116 | agree |
| 36 | about a third survive; no whole-chain completeness | AUDIT:212 | DESI REPORT:133 | agree |
| 37 | 2.0–3.6 MW at median 586 pc; 21–120 kW within 100 pc; R ≈ 2,000–5,000 | AUDIT:212 | DESI REPORT:152–156,231 | agree |
| 38 | DESI DOI 25151007 | AUDIT:80 | Zenodo API | agree |
| 39 | ZTF 7,568,652,529 rows; ≥ 1 mag, 10 d, \|b\| ≥ 10°; 45,722 stars | AUDIT:81,192–193,214 | ZTF README:5, REPORT:42,126 | agree |
| 40 | ZTF21aatsofn: yearly median g 0.56–1.30; points 2.4 (g) / 2.8 (r); 103 explained | AUDIT:197–199 | ZTF REPORT:17–18, README:23 | agree |
| 41 | 77–98% recovery; about half for r < 18 | AUDIT:214 | ZTF README:29–31 (92–98% relaxed; 77–95% frozen) | agree (union of tiers) |
| 42 | ZTF DOI 25142129 | AUDIT:81 | Zenodo API | agree |
| 43 | Skydex PR #975, candidate, 46.8 d | AUDIT:164–165 | finder file | agree |
| 44 | 3.11% vs 0.1%; 3.09%; 4.73–10.3% | AUDIT:79,167–169 | Skydex follow-ups | agree |
| 45 | Siraji refutes; Mathur "unproven", "not supported"; Ne I | AUDIT:170–175 | Skydex files | agree (finding 4 for "disagrees") |
| 46 | "all five follow-up authors" | AUDIT:176 | Skydex: four authors | **disagree** (finding 11) |
| 47 | 89 = 59 + 24 + 6; 67 = 37 + 24 + 6 | AUDIT:41–44, SOURCES:31–32 | arithmetic | agree |
| 48 | "most of the 37" explained | AUDIT:47 | REPORT:24–27 | partial (finding 2) |
| 49 | LIKELY "no contaminant shown"; UNEXPLAINED "warm dust is default" for all 9 | AUDIT:52,59,77 | scorecard README:15–17,25; REPORT 2b | partial (finding 3) |
| 50 | "disagrees with Siraji" | AUDIT:172 | Mathur file | not in source (finding 4) |
| 51 | "badge at the top of README.md" | LAUNCH_FACTS:4 | README.md | **disagree** (finding 1) |
| 52 | Not peer-reviewed; blind AI referees; AI agents under Ricardo's direction | AUDIT:220–222 | each repo's README | agree |
| 53 | K2-18b in progress, nothing released | AUDIT:203–205 | EXTERNAL.md only | not verifiable (finding 10) |

## 6. Summary of requested edits

1. LAUNCH_FACTS.md:4 — fix or remove the badge sentence.
2. AUDIT.md:47–48 — "23 of 37 under the frozen rule"; move the contradicted 3I pair out of "explained".
3. AUDIT.md:52,59 and the table row — note that 3 of the 9 LIKELY are galaxies or have no star post hoc, and limit "warm
   dust default" to the on-star cases.
4. AUDIT.md:172 — delete "which disagrees with Siraji".
5. AUDIT.md:176 — "four follow-up authors".
6. Optional: findings 5–9.
