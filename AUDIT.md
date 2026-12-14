# Are we alone? An audit of the alien-life claims and candidate signals our open-science lanes checked, 12-13 December 2026

**Correction (v1.1, 14 December 2026):** the scope is narrowed in the title, the Hephaistos credit is fixed (Suazo et al.
2024 has 7 candidates, A–G), the either-sense 3I alignment figure is credited to Hibberd (and Novella's retrograde remark), and the prior
frameworks are cited. See "Prior frameworks" and "What this audit does not cover" below. No verdict or count changed.

"Are we alone in the galaxy? Are we alone in the universe? It's the million-dollar question, and it's good that
people are trying." (Ricardo Pinho)

On 12-13 December 2026, our open-science lanes checked three kinds of public item:
- candidate radio signals;
- infrared-excess objects framed as possible waste heat;
- the suggestion that an interstellar object may be artificial.

They also ran searches of their own. This file collects all of it in one place, with:
- the verdict each released record gives;
- the method used;
- the DOI;
- credit to the people who made the claim or flagged the candidate.

**Rule for this file:** it adds no new analysis. Every number is taken from a released record, and each one has a
pointer in [SOURCES.md](SOURCES.md).

## Not all of these were claims of alien life

- **Radio.** The 59 Breakthrough Listen signals of interest are candidates flagged by searches, not claims of alien
  life:
  - the authors of Enriquez 2017, Price 2020 and Painter 2024 called all their events interference (Painter: "likely
    RFI");
  - Margot et al. 2023 called five of Ma et al.'s eight interference.
- **Infrared.** The 24 infrared objects were put forward in projects framed around technosignatures or Dyson-style
  waste heat, but not every finder believed it:
  - Hestia-1's finder favours natural dust;
  - the Lehmann object's finder calls it a false positive (a background galaxy);
  - the framing of five objects relayed from posts on X (chief-1…4, WISE J1258+2725) was not verified.
- **3I/ATLAS.** The 3I/ATLAS items are claims that it *may* be an artificial object.

We use "claims and candidates" for all of them.

## Answer first: none held up

**What "held up" means here:** an item held up if, after the check, it still stands as evidence of technology or
life.

89 items were gathered and 67 could be put through a check:
- 59 radio signals of interest, of which 37 could be scored;
- 24 infrared-excess objects;
- 6 claims about 3I/ATLAS.

**None held up.** That does not mean every one was explained:
- **Explained or strongly favoured as ordinary:**
  - 23 of the 37 radio signals are RFI SECURE under the frozen rule. The release says the SECURE count depends on
    choices: at the default OFF threshold three move, and seven if a recurrence must also match the drift.
  - P20-02 is strongly favoured as local interference by a post-hoc check.
  - 1 infrared object is SECURE.
- **Claim contradicted:** 2 of the 3I claims (no outgassing; too large), by published JWST, SOHO and HST
  measurements.
- **No excess found:** 5 infrared objects (no excess at the frozen 5σ threshold; two of them marginal).
- **Not refuted, but not evidence either:**
  - 8 radio signals are RFI LIKELY on a frequency-band test alone.
  - 9 infrared objects are LIKELY, which means a soft flag fired and no contaminant was shown. In the post-hoc
    sorting three of them (ELG-2, ELG-3, WISE J1258+2725) have no star or are a galaxy by claim, and their finder
    withdrew ELG-2 and ELG-3.
  - Of the 3I claims: 1 is consistent with outgassing (a weak test of size only); 1 probability is reproduced
    (0.2%, retrograde-only); 1 was tested with a different statistic; and 1 could not be tested as quoted. "Neither
    calculation is a probability of technology."
- **Unexplained:**
  - 6 radio signals for which the battery found no interference indicator. Their own authors already called two of
    them interference (P20-02, P24-02), and Margot et al. 2023 called a third (MLc8) interference. Our sensitivity
    is unknown for four.
  - 9 infrared objects UNEXPLAINED by contamination: as far as these data can tell, the excess is real and on the
    star, and for an excess on the star warm dust is the default explanation. In the post-hoc sorting, four of the
    nine (chief-1, chief-2, chief-3, Hephaistos-C) are not clean on-star cases. 5 of 6 known debris disks get the
    same verdict.

A fourth family, the Gaia 865.68 nm line, was reviewed by other people on Skydex, not by our lanes. Their latest
follow-up calls it unproven, with a technological origin not supported.

**"None held up" is not "all disproved".**
- Unexplained is not debunked.
- Not re-detected is not refuted.
- Neither is artificial.
- Our own laser-line search found "no compelling evidence of a technosignature" in a million DESI spectra. It also
  left unexplained lines, and it does not claim a completeness for its whole veto chain.

## The tally

| family | items | what the released record says | DOI |
|---|---|---|---|
| Radio narrowband (Breakthrough Listen signals of interest) | 59 gathered, 37 scored | 23 RFI SECURE, 8 RFI LIKELY (band test alone), 6 UNEXPLAINED. Of the 6: P20-02 and P24-02 were already called interference by their own authors, and a post-hoc check strongly favours local interference for P20-02. 4 (MLc8, P20-09, P24-03, P24-05) were not re-detected by turboSETI, with sensitivity unknown; a secondary track check sees power near three of them (noted, not scored); MLc8 was also called interference by Margot et al. 2023. 22 not scored (18 no public data found, 3 not run, 1 missed). Three verdicts move with the frozen default OFF threshold, seven if a recurrence must match the drift | [10.5281/zenodo.25146855](https://doi.org/10.5281/zenodo.25146855) |
| Infrared excess (projects framed around Dyson-style waste heat) | 24 | 5 no excess at the 5σ threshold, 1 natural explanation SECURE, 9 LIKELY (a soft flag only, no contaminant shown), 9 UNEXPLAINED by contamination (warm dust is the default explanation) | [10.5281/zenodo.25147066](https://doi.org/10.5281/zenodo.25147066) |
| Interstellar object (claims that 3I/ATLAS may be artificial) | 6 | 2 contradicted by published measurements (no outgassing; too large); 1 the right size for outgassing (propulsion; a weak test); 1 untestable as quoted (mass loss); 2 probability numbers recomputed (alignment reproduced at 0.2% retrograde-only, 0.35% either sense, a doubling Hibberd had already stated; planet approaches tested with a different statistic). The method gate was not validated | [10.5281/zenodo.25140778](https://doi.org/10.5281/zenodo.25140778) |
| Optical line (Gaia DR4 865.68 nm, TYC 5808-328-1) | 1 | reviewed by others on Skydex, not by our lanes: the spikes reproduce, the significance does not (3.11% chance rate against a 0.1% threshold); the latest follow-up calls it unproven, technological origin not supported | Skydex finding (no DOI) |
| Our own laser-line search (DESI DR1) | 1,001,833 spectra searched | "No compelling evidence of a technosignature". 81 unexplained lines against about 19 expected from sky fibers, concentrated in three exposures and the faintest targets. 4 lines repeat on faint targets ("we do not call them laser candidates"; one is marginal) | [10.5281/zenodo.25151007](https://doi.org/10.5281/zenodo.25151007) |
| Our own dimming search (ZTF DR23) | 7,568,652,529 rows searched | 1 new fading star (ZTF21aatsofn), nature undetermined, needs a spectrum. Never framed by its lane as a technosignature | [10.5281/zenodo.25142129](https://doi.org/10.5281/zenodo.25142129) |
| Biosignatures (K2-18b DMS/DMDS) | 1 | listed as in progress by our seti-bio-iso lane; nothing released, nothing checked here | — |

## Item by item

### Radio: Breakthrough Listen signals of interest
- **Items.** 59 narrowband signals of interest from nine families of papers, from a curated list that is not
  exhaustive:
  - Ma et al. 2023's eight ML signals;
  - BLC1;
  - candidates from Enriquez 2017, Price 2020, Traas 2021, Franz 2022, Siemion 2013, Gajjar 2021 and Painter 2024.
- **Method.** One interference battery, frozen before the archive data were read, applied to the 37 with public
  data. Post-outcome bug fixes are disclosed (A5, A6).
- **Verdicts.**
  - 23 RFI SECURE, 8 RFI LIKELY, 6 UNEXPLAINED.
  - 28 had a turboSETI hit near the published frequency. 26 of those triggered an interference indicator (22
    SECURE; 4 LIKELY on the band test alone). These are rule outputs, not 26 identified transmitters.
  - BLC1 is RFI SECURE: in one ON scan there are peaks near the companions Sheikh et al. 2021 predicted. The release
    says this corroborates Sheikh et al. and does not reconstruct their intermodulation analysis.
  - P20-02: a post-hoc check finds a line at nearly the same frequency on another star five weeks later, in every
    scan including the OFF ones. That "strongly favours local interference".
  - UNEXPLAINED "means this battery found no interference indicator".
- **Limits.**
  - As run (the ON-only injection grid, run A), the pipeline found 0 of 1,235 injected signals at setigen S/N 8–25
    and 124 of 301 at S/N 50. The release says "this is about our configuration, not turboSETI in general".
  - The fresh re-search of 33 random archive windows did not validate ("method not validated", not "nothing there").
- **Credit.** Breakthrough Listen for the open archive, and the original authors. Margot et al. 2023 and Sheikh et
  al. 2021 for the earlier checks.

### Infrared excess: the December technosignature-framed objects
- **Items.**
  - Farouk Elghamry (pharaouk): ELG-1–5.
  - Paul Barbaste: Hestia-1, whose finder favours natural dust, and Hestia-2.
  - Suazo et al. 2024 (MNRAS 531, 695): Hephaistos A–G, the paper's 7 candidates (Gaia DR3 IDs checked against it).
  - Hephaistos H, I and J: not in Suazo et al.; they come from the Hephaistos list Skydex carries
    (`spherex-hephaistos`). Earlier versions of this file credited all ten to Suazo et al.
  - Tim Lehmann, who calls the object a false positive.
  - Sahin Torlakcik / Dyson Atlas: CoRoT-102631100.
  - chiefofautism: four stars and WISE J1258+2725, relayed from posts on X. Their technosignature framing is not
    verified, because the posts were not read.
- **Method.** One battery frozen before any claim was run:
  - AllWISE photosphere excess;
  - Legacy Surveys DR10 deblend;
  - AGN and hot-DOG colours;
  - Gaia astrometry;
  - NEOWISE variability;
  - radio;
  - catalogues.
- **Disclosures in the release.**
  - The freeze did not cover the code.
  - One change (the radio epoch fix, Hephaistos-A SECURE → LIKELY) came after that verdict was seen.
  - The lane owner wrote a Skydex vetting note (#113) for the Hephaistos list.
- **Controls, run first.** 6/6 known debris disks reproduced, and 5 of 6 get UNEXPLAINED. 0/20 plain stars gave a
  false excess (W3 only; not a clean hold-out). The hot dust-obscured galaxy was flagged.
- **Verdicts.** 5 no excess, 1 SECURE (chief-4), 9 LIKELY, 9 UNEXPLAINED by contamination.
- **Post hoc.**
  - For ELG-1, ELG-4 and Hestia-2 nothing in the battery found a contaminant. ELG-4 and Hestia-2 are saturated in
    Legacy optical, so the residual-image check is uninformative for them.
  - The Lehmann object, one of the 9 UNEXPLAINED, has an unmodelled galaxy in the Legacy residual image.
    The release's prediction that it would show as a galaxy blend failed, because that galaxy is missing from the
    Legacy catalogue.
- **The claimant's own revisions.** pharaouk withdrew ELG-2 and ELG-3, and now describes ELG-1 as a warm
  debris-disk candidate, "not a Dyson sphere". For ELG-4, their README calls a warm circumstellar debris disk "the
  leading natural interpretation".

### Interstellar object: 3I/ATLAS (and ʻOumuamua)
- **Claims.** That 3I may be an artificial object. The release names Hibberd, Crowl & Loeb 2025 (L1) and Loeb (L4, quoted secondhand via
  J. Wright).
- **Method.**
  - An orbit fit from public MPC astrometry with non-gravitational (NG) terms.
  - Controls: 2I/Borisov, C/2023 A3, 2024 YR4, Apophis.
  - A rocket-effect size test.
  - Monte Carlo checks of the probability claims.
- **Results.**
  - 3I needs an NG acceleration: residuals fall from 1.29″ to 0.77″ over 8,195 observations. Whether the frozen rule
    calls it "detected" depends on how biased 10-day bins are counted.
  - A1 = 4.37 × 10⁻⁸ au/d², moving between 3.1 and 4.4 with the weighting choice.
  - The size, 6.0 × 10⁻⁷ m/s² at perihelion, is inside the range the measured water production predicts. That is "a
    weak test of size only". The fit sits at 4.4 × the central prediction, and the central inputs would imply a
    nucleus smaller than the adopted 1.1–1.5 km. Part of the gas may come from icy coma grains, which give no
    recoil.
  - "No outgassing" is contradicted by JWST and SOHO gas rates. "Too large" is contradicted by the HST nucleus
    radius, 1.3 ± 0.2 km for an assumed albedo of 0.04.
  - The method gate was not validated: the bright comet C/2023 A3 failed the frozen detection rule.
  - For ʻOumuamua the cause stays open.
- **Credit.** The claimants above, and the MPC and JPL data. The either-sense doubling of the 0.2% alignment figure
  had already been stated by Adam Hibberd, first author of the 0.2% paper (arXiv:2507.12213; i4is, "3I/ATLAS in
  Plane Language", 26 November 2025). S. Novella (NeuroLogica, 22 July 2025) noted that Loeb's figure includes the
  retrograde direction and argued for a band-based 2.7%. What is new in the release is the either-sense figure
  under a modelled stellar-velocity population (0.39%, its REPORT §5.5) and the conditional planet-approach Monte
  Carlo.

### Optical line: TYC 5808-328-1 at 865.68 nm (reviewed by others)
- **Claim.** Cameron Buccellato (Skydex PR #975, status "candidate"): two Gaia DR4 RVS spikes, 46.8 d apart in late
  2016.
- **Our lanes did not analyse it.** This section summarises the public Skydex follow-ups, at commit ad10a76:
  - Craig Vander Galien: the spikes reproduce, the significance does not (3.11% against a 0.1% threshold).
  - Joshua Wolk: 3.09%, and 4.73–10.3% under other match rules; DR3 shows elevated uncertainty at the same
    wavelength.
  - Siam Siraji: refutes (Venus stray light for one spike, the RVS spike background for the other).
  - Varun Mathur, latest version:
    - Venus is unlikely to explain the spike itself (Siraji attributes one spike to Venus stray light);
    - a one- or two-CCD cosmic-ray hit remains the simplest instrumental explanation;
    - "the transient is unproven and a technological origin is not supported";
    - the only exact atomic match is the Ne I calibration-lamp line.
- **Credit.** The finder and all four follow-up authors.

### Our own laser-line search: DESI DR1 single exposures
- **What was searched.** 249 random DESI DR1 main-survey exposures: 1,001,833 target spectra (236,840 stars) and
  159,819 sky-fiber spectra as the false-positive reference.
- **Result.**
  - "No compelling evidence of a technosignature."
  - The chain leaves 81 unexplained lines on 80 stars against about 19 expected from the sky fibers. The excess is
    concentrated in three backup-program exposures and in the faintest targets.
  - Four lines repeat in a second exposure, all on faint targets with low S/N, and one is marginal. They are
    unexplained narrow-line candidates that need follow-up spectra. The release says "we do not call them laser
    candidates".
- **Prior work.** Keck and APF searches (Reines & Marcy; Tellis & Marcy; Zuckerman et al.); C. C. Norton's
  seti-tools; trimcrae/Seti.

### Our own dimming search: ZTF DR23
- **What was searched.** The whole ZTF DR23 objects table (7,568,652,529 rows), for stars that fade by at least
  1 mag in two bands for 10 days or more, at |b| ≥ 10°.
- **Result.**
  - One new candidate, ZTF21aatsofn (Gaia DR4 1842873159934811136). It was flat from 2014 to 2020.
  - Since 2021 its yearly median g is 0.56 to 1.30 mag below the old baseline, with single points 2.4 mag (g) and
    2.8 mag (r) below it.
  - Its nature is undetermined (dust passing in front, or a fading blue component) and it needs a spectrum.
  - The other 103 survivors are explained.
- **Framing.** This lane never framed its candidate as a technosignature, and its release says not to call it a
  megastructure.

### Biosignatures: K2-18b
Our seti-bio-iso lane lists a re-analysis of the DMS/DMDS claim as in progress. Nothing had been released when this
audit was written, so nothing is quoted and nothing was checked here.

## How each method looks, and what our searches covered

| method | what it can detect | sensitivity, from our records | what our search covered |
|---|---|---|---|
| Radio narrowband | a radio signal far narrower than known natural sources, drifting in frequency with the transmitter's motion | our configuration of turboSETI with BL's event filter, ON-only grid (run A): 0 of 1,235 injected signals at setigen S/N 8–25, 124 of 301 at S/N 50. The release says this is about its configuration, not turboSETI in general | the 37 published signals of interest with public data (GBT and Parkes), plus 33 random archive windows (method not validated) |
| Optical/IR laser lines | an unresolved emission line in a star's spectrum, the kind a continuous laser pointed at us would leave | 90% detector-level recovery (relative to the plateau; the z camera alone never reaches it) from line fluxes of 3.2 × 10⁻¹⁶ erg/s/cm²; about a third of strong stellar lines survive the tested vetoes, and no whole-chain completeness is claimed. Nominal median transmitter power 2.0–3.6 MW for a diffraction-limited 10 m laser at the median 586 pc; 21–120 kW within 100 pc | 249 random DESI DR1 exposures, 1,001,833 target spectra, R ≈ 2,000–5,000 |
| Infrared excess (Dyson-style waste heat) | mid-infrared light above a star's photosphere. Warm dust gives the same signature, and broadband photometry cannot tell them apart | excess called at χ ≥ 5 in WISE W3 (or W4 with good quality); 0 of 20 plain stars gave a false excess (W3 only, not a clean hold-out); the deblend test needs Legacy coverage, and saturated stars weaken it | the 24 technosignature-framed objects and 8 natural-dust claims; our own sky search (Phase 2) has not been run |
| Transit / dimming | a star that fades deeply and irregularly | 77–98% of injected 1.5–3 mag fades lasting 30–300 days are recovered when ZTF samples them; about half overall for hosts brighter than r = 18, few for fainter hosts | all of ZTF DR23 at \|b\| ≥ 10° (45,722 stars evaluated or decided); the Galactic plane not searched |
| Biosignatures | gases in an exoplanet atmosphere that, on Earth, mainly come from life | no released number | K2-18b re-analysis in progress |
| Interstellar objects | a non-gravitational push on the orbit, to compare with what outgassing can give | 3I's NG terms measured (A1 = 4.37 × 10⁻⁸ au/d², moving between 3.1 and 4.4 with the weighting); method gate not validated (one positive control failed) | 3I/ATLAS and 1I/ʻOumuamua, with four control objects, from public MPC astrometry |

## Prior frameworks

The methods survey above and the verdict scheme (held up, SECURE, LIKELY, UNEXPLAINED) cover ground that earlier work
covered first:
- NASA Technosignatures Workshop Participants 2018, "NASA and the Search for Technosignatures", arXiv:1812.08681:
  a survey of technosignature methods and their reach.
- Wright et al. 2022, "The Case for Technosignatures", ApJL 927, L30 (arXiv:2203.10899).
- Green et al. 2021, "Call for a framework for reporting evidence for life beyond Earth", Nature 598, 575
  (doi:10.1038/s41586-021-03804-9): the Confidence of Life Detection (CoLD) scale.
- Forgan et al. 2018 (online; print 2019), "Rio 2.0: revising the Rio scale for SETI detections", International
  Journal of Astrobiology 18, 336 (doi:10.1017/S1473550418000162).

Our labels were made per lane, without reference to these, and are not mapped to CoLD or Rio 2.0 levels.

## What this audit does not cover

It covers the items above, from releases made on 12-13 December 2026, and nothing else. It does not cover:
- well-known claims our lanes did not check for this audit: pulsars (including LGM-1), fast radio bursts (including
  the Hippke et al. 2015 dispersion-measure steps), the IM1 meteor, Venus phosphine, Mars methane, the Wow! signal,
  Boyajian's (Tabby's) Star, and K2-18b beyond "in progress";
- our own releases on related questions made after this audit, for example pulsar-spinup-census-2026,
  nanograv-15yr-beacon-search-2026, jpl-sbdb-hyperbolic-nongrav-2026, asteroid-area-to-mass-census-2026,
  kepler-bright-f-dippers-2026, exotica-multimessenger-audit-2026 and the Venus phosphine and Mars methane
  repositories under the same GitHub account. Their verdicts are in their own records, not summarised here.

## What all of this is and isn't

- **Not peer-reviewed.** Each release was checked by blind AI referees in a clean room. No human expert reviewed
  them.
- **The lanes' work.** AI agents did the analysis under Ricardo Pinho's direction.
- **The claimants.** They did the hard part, putting their findings in public where anyone can check them. Several
  revised their own claims as the evidence came in.
- **Scope.** This file only covers what our lanes checked on 12-13 December 2026 (see "What this audit does not
  cover"). It is not a census of SETI, and it says nothing about the sky outside these searches.
