# Referee report: blind fidelity audit of the alien-claims audit (AUDIT.md, README.md, LAUNCH_FACTS.md)

Scripts are in `_referee_audit/` (`check_copies.py`, `check_external.py`). I contacted no one and posted nothing.

## Executive verdict: MINOR REVISION

**Fidelity is very good.** Every number I traced is in a source. Every quoted phrase I traced is in a source. The
`sources/` copies match the public repos byte for byte, and the Zenodo DOIs resolve to the right records. The
authors' two own counts (89, 67) are arithmetically correct. The "no new analysis" rule is mostly kept.

**The problems are in framing and caveat-dropping, not in numbers.** There are five MAJOR items. Each can be fixed
with wording, but each makes the headline read stronger, or the claimants look more committed, than the sources
allow:
- calling everything "claims";
- the undefined "held up" and "tested";
- "no laser signal in a million spectra";
- "4 not re-detected" for the UNEXPLAINED radio signals;
- the held first animation frame.

No FATAL findings. "None held up" is defensible once "held up" is defined and the caveats below are carried
alongside it.

## Verification of copies

- **`sources/*` repo files vs `raw.githubusercontent.com/rpinho/<repo>/<COMMIT>/<file>`:** 15 of 15 byte-identical.
  The sixteenth file, `claims_source_notes.md`, lives at `claims/source_notes.md` in the repo and is byte-identical
  there. Output is from `check_copies.py` and `check_external.py`.
- **Zenodo** (`zenodo.org/api/records/<id>`): 25140778 (3I, v1.0.0), 25142129 (ZTF, v1.1.0), 25146855 (radio,
  v1.0.1), 25147066 (infrared, v1.0) and 25151007 (DESI, v1.0) all resolve. The DOI and title match the local JSON
  and the repo README or LAUNCH_FACTS.
- **Skydex at `ad10a76`:** still the HEAD of macrogrants/skydex when I checked. All seven cited files exist.
  - The finder's file has `status: candidate` and the discoverer Cameron Buccellato.
  - The six follow-up files match EXTERNAL.md.
  - Mathur's later edit (5fe1d9a, 2026-12-13 11:18Z) is the newest touch in the follow-up directory, so "latest" is
    right.
  - I did not find the "later cosmic-ray update by the finder" that EXTERNAL.md says it could not locate.
- **pharaouk/elg-discoveries:**
  - `e7979ca` `paper/manuscript.md` carries the "2026-12-13 Audit Erratum". It withdraws ELG-2 and ELG-3 and retains
    ELG-1 as a ~550–600 K warm debris-disk candidate "(not a Dyson sphere)".
  - The ELG-4 README says "A warm circumstellar debris disk is the leading natural interpretation".
  - At `baab004` the README lists ELG-2 and ELG-3 among 10 withdrawn.

## Findings

### MAJOR

**M1. "Claims" and "alien-life claim" are used for items whose own authors did not make that claim.**
The title is "every alien-life claim"; AUDIT.md:19 and README.md:18 say "89 published claims". The sources say
otherwise:
- *Radio:* the sources say "the authors called all their events interference" (Enriquez 2017) and "the authors called
  all interference" (Price 2020). They say Painter 2024 authors "called all 'likely RFI'" and that "Nothing here
  claims an extraterrestrial signal" (`breakthrough…/REPORT.md` §4.2, line 4). The 59 are "signals of interest" from
  a "curated, not exhaustive" list. They are not 59 claims of alien life.
- *Infrared:* the finders of two of the 24 themselves favour natural dust (Hestia-1) or call the object a "false
  positive" (Lehmann) (`scorecard/REPORT.md` lines 11–12; README line 39). Five more (chief-1…4, J1258) have a
  framing "not verified". AUDIT.md:79–82 lists Barbaste and Lehmann among those whose claims are "technosignature
  claims" (heading line 75) without this.
- *3I/ATLAS:* the source's own wording is "claims that 3I **may** be an artificial object" (`interstellar…/README.md`
  line 7). README.md:21 says "6 claims that 3I/ATLAS **is** artificial", which is stronger and misstates the
  claimants' positions.

  *Fix:* use "signals of interest / candidates / claims as framed by someone", carry the Hestia-1 and Lehmann
  positions into AUDIT.md, README.md and LAUNCH_FACTS.md, and replace "is artificial" with "may be".

**M2. "Held up" is undefined, and "67 tested" is generous given the sources' own caveats.**
AUDIT.md:24–28 defines "none held up" as landing in one of three places. One is "stays unexplained in the same way
known natural objects do". Others are "not reproduced or could not be tested". Under that definition the headline
can't fail. The sources show how loose "tested" is:
- *Infrared:* 9 LIKELY are "a soft flag fired; this does **not** mean a contaminant was shown" (`REPORT.md` 2a). For
  12 of 24 (the 9 UNEXPLAINED plus the 3 clean cases) the excess is on the star and nothing found a contaminant.
  "An ordinary explanation was found or favoured" (AUDIT.md:25) is true for ELG-1/4 and Hestia-2 only as "warm dust
  is the default explanation".
- *3I:* the method gate failed. The frozen detection call flips with the bin-counting convention (45→8 passes,
  28→8 fails; `REPORT.md` line 21). Of 6 claims, L3 was "consistent" (not refuted), L5 was reproduced at 0.2%
  (retrograde-only), and L6 was "a different statistic", not a test. L4 was untestable. Only L1 and L2 are
  contradicted, and those rest on literature measurements (JWST/SOHO, HST) rather than the lane's pipeline. The
  source says "Neither calculation is a probability of technology". AUDIT.md:24 groups all six under "none held up"
  without saying that three of them were not refuted.
- *Radio:* the verdict depends on choices (3 verdicts move at the frozen OFF threshold, 7 if the recurrence drift
  must match; `REPORT.md` §4.4). "All eight LIKELY rest on the band test alone" (§6). AUDIT.md reports neither
  sensitivity, only "post-outcome bug fixes".

  *Fix:* define "held up" once, at the top, and add one line stating that "tested" includes cases where the test
  could not refute (3I L3/L5/L6; infrared LIKELY).

**M3. "Our own searches found no laser signal in a million spectra" (AUDIT.md:37) is stronger than the DESI source.**
The source says "No compelling evidence of a technosignature". It also reports an excess of 81 unexplained lines
against about 19 expected, 4 repeating narrow lines "unexplained … need follow-up spectra", and "about a third of
strong injected lines survive … we do not claim a completeness for the whole chain" (`desi…/README.md`; `REPORT.md`
line 133). "Found no laser signal" reads as a clean null, and "a million spectra" overstates the effectively searchable
set. AUDIT.md:48, AUDIT.md:140 and LAUNCH_FACTS.md:22 also say "not laser candidates". The source says only "we do not
call them laser candidates", and one of the four (4323 Å) is "marginal".
*Fix:* quote the source sentence, drop "found no laser signal", and soften "not laser candidates" to "we do not call
them laser candidates".

**M4. Radio: "4 not re-detected and untestable for us" omits the track-check detections.**
`REPORT.md` lines 28–29 and README line 22: "Our secondary track check does see narrowband power near three of them:
MLc8 at S/N 22–42 with drift +0.13 Hz/s, the frequency and drift Margot et al. report; P24-03 and P24-05 too."
AUDIT.md:44, AUDIT.md:61–62, README.md:28 and LAUNCH_FACTS.md:18 say "4 not re-detected" and "untestable".
"Untestable" is the source's term for a different flag (UNTESTABLE = run C < 50%). These four carry
RECOVERY_UNAVAILABLE ("sensitivity unknown"). Also, MLc8 at Margot's frequency and drift is a published authors' RFI
call, which the source does record.
*Fix:* "not re-detected by turboSETI; a secondary track check sees power near three; sensitivity unknown".

**M5. The animation brief holds an unqualified first frame.**
LAUNCH_FACTS.md:36: first frame "89 claims gathered · 67 tested · 0 held up". Hold it. The qualifier ("not all
disproved … unexplained ≠ debunked ≠ artificial") only appears in the final frame. A viewer sees the stat alone first,
and "0 held up" next to "alien" imagery is the easiest line to misread as "all disproved" or "no life". The banned
list does not cover this. Add a qualifier on the first frame, or at least "of those we could test".

### MINOR

1. **"seventh family" (AUDIT.md:30)** is inconsistent. The 865.68 nm row is the fourth family in the tally table and
   the fourth beat in LAUNCH_FACTS.md. Seven is the total row count in the table, so this is likely a miscount.
2. **P20-02 and P24-02 (AUDIT.md:44, LAUNCH_FACTS.md:18)** read "1 (P20-02) strongly favours local interference …
   and 1 (P24-02) was already called interference by its authors". The source says *both* "were already called
   interference by their authors", and the P20-02 post-hoc check was an addition. The text implies P20-02's authors
   did not.
3. **Pronouns.** AUDIT.md:96–98 uses "his README" for pharaouk (Farouk Elghamry), and EXTERNAL.md uses "the finder
   himself". No source states pronouns. Use "their README" or the handle.
4. **Controls.** AUDIT.md:92–93 gives "0/20 plain stars gave a false excess" without the source's disclosure that it
   is "W3 only; not a clean hold-out" (`AMENDMENTS.md` D4). The methods table gives only "(W3 only)".
5. **Infrared disclosures omitted.**
   - The code was not covered by the freeze, and D7 (the radio epoch fix, Hephaistos-A SECURE→LIKELY) came after a
     verdict was seen (`scorecard/REPORT.md` §4.5).
   - The lane owner's conflict of interest (wrote Skydex #113, the Hephaistos vetting; README line 58; LAUNCH_FACTS
     item 8) is in the sources but not in AUDIT.md. It touches 10 of the 24 claims.
6. **Lehmann.** The source says the object has an unmodelled extended source in the residual image and its finder
   calls it a false positive. AUDIT.md:99–101 presents only the failed prediction and counts Lehmann among the 9
   UNEXPLAINED, which could be read as an unresolved candidate.
7. **Clean-case saturation.** AUDIT.md:95 "nothing in the battery found a contaminant" for ELG-1/4 and Hestia-2
   omits that ELG-4 and Hestia-2 are saturated in Legacy, so the residual check is uninformative for them.
8. **865.68 nm.** AUDIT.md:127 cites Siraji's refutation via Venus stray light. The latest follow-up (Mathur, 5fe1d9a)
   says Venus "is unlikely to explain the spike itself" and "a one- or two-CCD cosmic-ray hit remains the simplest
   instrumental explanation… not excluded". AUDIT.md gives the Mathur conclusion but not that it disagrees with
   Siraji on Venus. The row is otherwise clearly labelled as others' review, with no DOI, and the follow-ups'
   numbers (3.11%, 3.09%, 4.73–10.3%) agree.
9. **3I details.**
   - The 1.3 km HST radius assumes albedo 0.04 (±0.2 km), and the L2 "contradicted" rests on that.
   - A1 is 4.37 with a "3.1–4.4" spread. AUDIT.md gives this in the methods table but not in the 3I section.
   - 6.0 vs 5.95 × 10⁻⁷ m/s²: README says 6.0, REPORT says 5.95 (the same number rounded; fine).
10. **ZTF.**
    - "up to 2.4 mag in g and 2.8 mag in r" are single-point extremes. The report's typical depth is about 1.30 mag
      (`REPORT.md` line 18).
    - The sentence "It is here because dimming searches are one of the ways people look for large structures"
      (AUDIT.md:153) is new framing, not in any source, and sits beside the disclaimer. The methods-table row label
      "megastructure-style" (AUDIT.md:166) contradicts LAUNCH_FACTS's own ban on "megastructure" for the ZTF star,
      even if only as a method label.
11. **K2-18b.** AUDIT.md:155–157 says the lane "is re-analysing the DMS/DMDS claim" and "had not released a result".
    There is no source in `sources/` beyond EXTERNAL.md's own say-so. Unverifiable from the bundle, so it is "in
    progress, not checked".
12. **Radio details.** The "26 of 28 triggered an interference indicator" omits that 4 of the 26 are band-only
    (LIKELY). In the quote "This is about our configuration, not turboSETI in general", the capital T edits the
    source ("so this is about…"). Both are trivial. The "ON-only grid (run A)" qualifier on the 1,235 injections is
    dropped in AUDIT.md:70 and LAUNCH_FACTS.md:54. The source puts it in every statement of the number.
13. **LAUNCH_FACTS.md.**
    - Line 4 says "see the badge in README.md", but the README has no DOI badge and no repo DOI.
    - README.md:46 points to a `referee/` directory that is not in this tree.
    - AUDIT.md:3–4 paraphrases the "opening question" and drops "Are we alone in the universe?", while LAUNCH_FACTS.md
      says "use as is".

### Not found (checked, OK)

- Hestia and Hephaistos credits are present. The five X-relayed objects are marked "framing not verified" in
  AUDIT.md:82 and LAUNCH_FACTS.md:30. They are not marked in README.md. AUDIT.md:79–82 is otherwise fine.
- The ZTF candidate is never framed as a technosignature, and its "not a megastructure" line is in the source.
- UNEXPLAINED is never called artificial or debunked (AUDIT.md:33–39, README.md:36, LAUNCH_FACTS.md:51).
- The 865.68 row is clearly "reviewed by others … not by our lanes" in every file, and all five follow-up authors and
  the finder are credited.
- The methods-table sensitivity numbers (0 of 1,235; 124 of 301; 3.2 × 10⁻¹⁶; about a third; 2.0–3.6 MW; 21–120 kW;
  χ ≥ 5; 77–98%; "about half" for r < 18; A1 3.1–4.4) are all quoted from our records. The "what it can detect"
  column is generic background and I found nothing wrong or overstated. The one soft spot is the 3I row's "push …
  gravity and outgassing cannot explain", which sits beside a failed method gate.
- The two authors' counts: 89 = 59 + 24 + 6 = 89, and 67 = 37 + 24 + 6 = 67. Both are correct arithmetically. The
  caveat is M2.
- The banned-phrase list (LAUNCH_FACTS.md:43–48) is sensible. Suggested additions: "no life out there", "searches
  found nothing", "no signal found" (DESI, radio), "Dyson sphere" and "technosignature" as a description of the ZTF
  star, "artificial" for any UNEXPLAINED object, and "confirmed RFI".

## Numbers checked

| # | Number or quote (location) | Source | Result |
|---|---|---|---|
| 1 | 59 signals, nine families (AUDIT:19,55) | radio README, LAUNCH_FACTS §2 | agree |
| 2 | 37 scored (36 GBT/Parkes + BLC1) | LAUNCH_FACTS §2 | agree |
| 3 | 23 SECURE / 8 LIKELY / 6 UNEXPLAINED | README, REPORT §1 | agree |
| 4 | 28 turboSETI hits; 26 triggered; (4 band-only) | README | agree (band-only omitted) |
| 5 | 22 not scored = 18 + 3 + 1 | REPORT §4.1 | agree |
| 6 | 4 UNEXPLAINED not re-detected (MLc8, P20-09, P24-03, P24-05) | REPORT §1 | agree, but caveat M4 |
| 7 | P20-02 post-hoc "strongly favours local interference" | REPORT §5 | agree (quote verbatim) |
| 8 | "means this battery found no interference indicator" | README | agree |
| 9 | 0 of 1,235 at S/N 8–25; 124 of 301 at 50 | REPORT §4.5 (288+298+342+307=1235) | agree ("ON-only grid" dropped) |
| 10 | 33 random windows, method not validated | REPORT §1 | agree |
| 11 | BLC1 SECURE, peaks near predicted companions | REPORT §1 | agree |
| 12 | Radio DOI 25146855 v1.0.1 | Zenodo API | agree |
| 13 | IR: 24 claims; 5/1/9/9; chief-4 SECURE | scorecard README/REPORT | agree |
| 14 | Controls: 6/6, 5 of 6 UNEXPLAINED, 0/20, hot DOG flagged | REPORT §1 | agree (hold-out caveat dropped) |
| 15 | ELG-1/ELG-4/Hestia-2: nothing found a contaminant | REPORT 2b | agree (saturation caveat omitted) |
| 16 | ELG-2/3 withdrawn; ELG-1 "not a Dyson sphere"; ELG-4 "the leading natural interpretation" | external e7979ca, baab004 | agree |
| 17 | χ ≥ 5 in W3 (or W4 with good quality) | CRITERIA_FROZEN B0 | agree |
| 18 | Hephaistos credit (Suazo 2024, MNRAS 531, 695) | scorecard README | agree |
| 19 | Lehmann prediction failed | REPORT §4.1 | agree (finder's "false positive" omitted) |
| 20 | IR DOI 25147066 | Zenodo API | agree |
| 21 | 3I: 1.29″→0.77″, 8,195 obs | 3I README/REPORT | agree |
| 22 | A1 = 4.37 (×10⁻⁸ au/d²), range 3.1–4.4 | 3I README | agree |
| 23 | 6.0 × 10⁻⁷ m/s²; "weak test of size only" | 3I README (REPORT 5.95) | agree |
| 24 | HST radius 1.3 km; JWST/SOHO rates | 3I REPORT §5.1–5.2 | agree (albedo caveat omitted) |
| 25 | 0.2% retrograde-only; 0.35% either sense | 3I REPORT §5.5 | agree |
| 26 | "Neither calculation is a probability of technology" | 3I REPORT line 250 | agree (verbatim) |
| 27 | Method gate not validated (C/2023 A3 failed) | 3I README | agree |
| 28 | 3I DOI 25140778 | Zenodo API | agree |
| 29 | DESI: 249 exposures; 1,001,833 spectra; 236,840 stars; 159,819 sky | DESI README | agree |
| 30 | 81 lines on 80 stars vs ~19 | DESI README | agree |
| 31 | 4 repeating lines; "No compelling evidence of a technosignature" | DESI README | agree (quote verbatim) |
| 32 | "not laser candidates" (AUDIT:48, LAUNCH_FACTS:22) | DESI README: "we do not call them" | disagree (stronger), see M3 |
| 33 | "found no laser signal in a million spectra" (AUDIT:37) | DESI README | disagree (stronger), see M3 |
| 34 | 90% from 3.2 × 10⁻¹⁶ erg/s/cm² (relative to the 0.73 plateau, z camera never reaches it) | DESI REPORT §3 | agree (z-camera caveat dropped) |
| 35 | About a third survive; no whole-chain completeness | DESI REPORT line 133 | agree |
| 36 | 2.0–3.6 MW at median 586 pc; 21–120 kW within 100 pc; R ≈ 2,000–5,000 | DESI REPORT §4, §7 | agree |
| 37 | DESI DOI 25151007 | Zenodo API | agree |
| 38 | ZTF 7,568,652,529 rows; ≥ 1 mag, 10 d, \|b\| ≥ 10°; 45,722 stars | ZTF README | agree |
| 39 | ZTF21aatsofn: 2.4 g / 2.8 r mag; "other 103 explained" | ZTF README | agree (single-point extremes, MINOR 10) |
| 40 | 77–98% recovery; about half for r < 18 | ZTF README | agree |
| 41 | ZTF DOI 25142129 | Zenodo API | agree |
| 42 | Skydex PR #975, status candidate, 46.8 d, late 2016 | finder file | agree |
| 43 | 3.11% vs 0.1%; 3.09%; 4.73–10.3% | Skydex follow-ups | agree |
| 44 | Siraji "refutes" | Siraji front matter | agree (Venus point is disputed later, MINOR 8) |
| 45 | Mathur "unproven", "a technological origin is not supported"; Ne I | Mathur file | agree |
| 46 | 89 = 59 + 24 + 6; 67 = 37 + 24 + 6 | arithmetic | agree (see M2 for fairness) |
| 47 | "seventh family" (AUDIT:30) | table | disagree (fourth in the table), MINOR 1 |
| 48 | K2-18b "in progress" | none in bundle | not verifiable |
| 49 | Not peer-reviewed; blind AI referees; AI agents under Ricardo | each repo's README | agree |
