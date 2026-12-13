# Are we alone? An audit of every alien-life claim our open-science lanes checked, December 2026

Are we alone in the galaxy? In the universe? That is the million-dollar question, and it is good that people are
trying to answer it.

In one week of December 2026, our open-science lanes checked published claims of radio signals, infrared waste
heat, an artificial interstellar object and a laser line. We also ran searches of our own. This file collects every
one of those claims in one place, with:
- the verdict each released record gives;
- the method used;
- the DOI;
- credit to the people who made the claim.

**Rule for this file:** it adds no new analysis. Every number is taken from a released record, and each one has a
pointer in [SOURCES.md](SOURCES.md).

## Answer first: none held up

89 published claims were gathered by our lanes and 67 could be tested:
- 59 radio signals of interest, of which 37 could be scored;
- 24 infrared-excess claims;
- 6 "artificial object" claims about 3I/ATLAS.

**None of the 67 held up as evidence of technology or life.** Every one of them lands in one of three places:
- an ordinary explanation was found or favoured;
- the claimed effect was not reproduced or could not be tested;
- or it stays unexplained in the same way known natural objects do. 5 of 6 known debris disks also get the
  infrared verdict "UNEXPLAINED by contamination".

A seventh family, the Gaia 865.68 nm laser-line claim, was reviewed by other people on Skydex, not by our lanes.
Their latest follow-up calls it unproven, with a technological origin not supported.

**"None held up" is not "all disproved".**
- Unexplained by contamination is not debunked.
- Not re-detected is not refuted.
- Neither is artificial.
- Our own searches found no laser signal in a million spectra. They are limited by their own completeness, which is
  stated below.

## The tally

| family | claims | what the released record says | DOI |
|---|---|---|---|
| Radio narrowband (Breakthrough Listen signals of interest) | 59 gathered, 37 scored | 23 RFI SECURE, 8 RFI LIKELY, 6 UNEXPLAINED. Of the 6: 4 not re-detected and untestable for us, 1 (P20-02) strongly favours local interference in a post-hoc check, and 1 (P24-02) was already called interference by its authors. 22 not scored (18 no public data found, 3 not run, 1 missed) | [10.5281/zenodo.25146855](https://doi.org/10.5281/zenodo.25146855) |
| Infrared excess (Dyson-sphere / waste-heat framed) | 24 | 5 no excess at the 5σ threshold, 1 natural explanation SECURE, 9 LIKELY (a soft flag only, no contaminant shown), 9 UNEXPLAINED by contamination (warm dust is the default explanation) | [10.5281/zenodo.25147066](https://doi.org/10.5281/zenodo.25147066) |
| Interstellar object (3I/ATLAS "artificial object" claims) | 6 | 2 contradicted by measurements (no outgassing; too large); 1 the right size for outgassing (propulsion); 1 untestable as quoted (mass loss); 2 probability numbers recomputed (alignment reproduced at 0.2% retrograde-only, 0.35% either sense; planet approaches tested with a different statistic). "Neither calculation is a probability of technology" | [10.5281/zenodo.25140778](https://doi.org/10.5281/zenodo.25140778) |
| Optical laser line (Gaia DR4 865.68 nm, TYC 5808-328-1) | 1 | reviewed by others on Skydex, not by our lanes: the spikes reproduce, the significance does not (3.11% chance rate against a 0.1% threshold), and the latest follow-up calls it unproven, technological origin not supported | Skydex finding (no DOI) |
| Our own laser-line search (DESI DR1) | 1,001,833 spectra searched | "No compelling evidence of a technosignature". 4 repeating unexplained narrow lines on faint targets; not laser candidates | [10.5281/zenodo.25151007](https://doi.org/10.5281/zenodo.25151007) |
| Our own dimming search (ZTF DR23) | 7,568,652,529 rows searched | 1 new fading star (ZTF21aatsofn), nature undetermined, needs a spectrum. Never framed by its lane as a technosignature | [10.5281/zenodo.25142129](https://doi.org/10.5281/zenodo.25142129) |
| Biosignatures (K2-18b DMS/DMDS) | 1 | in progress; no released result | — |

## Claim by claim

### Radio: Breakthrough Listen signals of interest
- **Claims.** 59 narrowband signals of interest from nine families of papers:
  - Ma et al. 2023's eight ML signals;
  - BLC1;
  - candidates from Enriquez 2017, Price 2020, Traas 2021, Franz 2022, Siemion 2013, Gajjar 2021 and Painter 2024.
- **Method.** One interference battery, frozen before the archive data were read, applied to the 37 with public
  data. Post-outcome bug fixes are disclosed (A5, A6).
- **Verdicts.**
  - 23 RFI SECURE, 8 RFI LIKELY, 6 UNEXPLAINED.
  - 28 had a turboSETI hit near the published frequency, and 26 of those triggered an interference indicator.
    These are rule outputs, not 26 identified transmitters.
  - BLC1 is RFI SECURE: there are peaks near the companions Sheikh et al. 2021 predicted.
  - P20-02: a post-hoc check finds a line at nearly the same frequency on another star five weeks later, in every
    scan including the OFF ones. That "strongly favours local interference".
  - UNEXPLAINED "means this battery found no interference indicator".
- **Limits.**
  - As run, the pipeline found 0 of 1,235 injected signals at setigen S/N 8–25 and 124 of 301 at S/N 50.
  - The fresh re-search of 33 random archive windows did not validate ("method not validated", not "nothing there").
- **Credit.** Breakthrough Listen for the open archive, and the original authors. Margot et al. 2023 and Sheikh et
  al. 2021 for the earlier checks.

### Infrared excess: the December technosignature claims
- **Claims.**
  - Farouk Elghamry (pharaouk): ELG-1–5.
  - Paul Barbaste: Hestia-1, Hestia-2.
  - Suazo et al. 2024 (MNRAS 531, 695): Hephaistos A–J.
  - Tim Lehmann.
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
- **Controls, run first.** 6/6 known debris disks reproduced, and 5 of 6 get UNEXPLAINED. 0/20 plain stars gave a
  false excess. The hot dust-obscured galaxy was flagged.
- **Verdicts.** 5 no excess, 1 SECURE (chief-4), 9 LIKELY, 9 UNEXPLAINED by contamination.
- **Post hoc.** For ELG-1, ELG-4 and Hestia-2 nothing in the battery found a contaminant.
- **The claimant's own revisions.** pharaouk withdrew ELG-2 and ELG-3, and now describes ELG-1 as a warm
  debris-disk candidate, "not a Dyson sphere". For ELG-4, his README calls a warm circumstellar debris disk "the
  leading natural interpretation".
- **A failed prediction.** We predicted the Lehmann object would show as a galaxy blend. It did not, because the
  galaxy is missing from the Legacy catalogue.
- **Credit.** As listed above; the record names every finder.

### Interstellar object: 3I/ATLAS (and ʻOumuamua)
- **Claims.** Hibberd, Crowl & Loeb 2025, and Loeb (L4, quoted secondhand via J. Wright).
- **Method.**
  - An orbit fit from public MPC astrometry with non-gravitational (NG) terms.
  - Controls: 2I/Borisov, C/2023 A3, 2024 YR4, Apophis.
  - A rocket-effect size test.
  - Monte Carlo checks of the probability claims.
- **Results.**
  - 3I needs an NG acceleration: residuals fall from 1.29″ to 0.77″ over 8,195 observations. The size, 6.0 × 10⁻⁷
    m/s² at perihelion, is inside the range the measured water production predicts. That is "a weak test of size
    only".
  - "No outgassing" is contradicted by JWST and SOHO gas rates. "Too large" is contradicted by the HST nucleus
    radius of 1.3 km.
  - The method gate was not validated: the bright comet C/2023 A3 failed the frozen detection rule.
  - For ʻOumuamua the cause stays open.
- **Credit.** The claimants above, and the MPC and JPL data.

### Optical laser line: TYC 5808-328-1 at 865.68 nm (reviewed by others)
- **Claim.** Cameron Buccellato (Skydex PR #975, status "candidate"): two Gaia DR4 RVS spikes, 46.8 d apart in late
  2016.
- **Our lanes did not analyse it.** This row summarises the public Skydex follow-ups, at commit ad10a76:
  - Craig Vander Galien: the spikes reproduce, the significance does not (3.11% against a 0.1% threshold).
  - Joshua Wolk: 3.09%, and 4.73–10.3% under other match rules; DR3 shows elevated uncertainty at the same
    wavelength.
  - Siam Siraji: refutes (Venus stray light and the RVS spike background).
  - Varun Mathur, latest version: "unproven", "a technological origin is not supported". The only exact atomic
    match is the Ne I calibration-lamp line.
- **Credit.** The finder and all five follow-up authors.

### Our own laser-line search: DESI DR1 single exposures
- **What was searched.** 249 random DESI DR1 main-survey exposures: 1,001,833 target spectra (236,840 stars) and
  159,819 sky-fiber spectra as the false-positive reference.
- **Result.**
  - "No compelling evidence of a technosignature."
  - The chain leaves 81 unexplained lines on 80 stars against about 19 expected from the sky fibers. The excess is
    concentrated in three backup-program exposures and in the faintest targets.
  - Four lines repeat in a second exposure, all on faint targets with low S/N. They are unexplained narrow-line
    candidates that need follow-up spectra. The release says "we do not call them laser candidates".
- **Prior work.** Keck and APF searches (Reines & Marcy; Tellis & Marcy; Zuckerman et al.); C. C. Norton's
  seti-tools; trimcrae/Seti.

### Our own dimming search: ZTF DR23
- **What was searched.** The whole ZTF DR23 objects table (7,568,652,529 rows), for stars that fade by at least
  1 mag in two bands for 10 days or more, at |b| ≥ 10°.
- **Result.**
  - One new candidate, ZTF21aatsofn (Gaia DR4 1842873159934811136): flat from 2014 to 2020, then fading by up to
    2.4 mag in g and 2.8 mag in r since 2021.
  - Its nature is undetermined (dust passing in front, or a fading blue component) and it needs a spectrum.
  - The other 103 survivors are explained.
- **Framing.** This lane never framed its candidate as a technosignature. Its own release says not to call it a
  megastructure. It is here because dimming searches are one of the ways people look for large structures.

### Biosignatures: K2-18b
Our seti-bio-iso lane is re-analysing the DMS/DMDS claim. It had not released a result when this audit was
written, so nothing is quoted.

## How each method looks, and what our searches covered

| method | what it can detect | sensitivity, from our records | what our search covered |
|---|---|---|---|
| Radio narrowband | a radio signal far narrower than any natural source, drifting in frequency with the transmitter's motion | our configuration of turboSETI with BL's event filter: 0 of 1,235 injected signals at setigen S/N 8–25, 124 of 301 at S/N 50. "This is about our configuration, not turboSETI in general" | the 37 published signals of interest with public data (GBT and Parkes), plus 33 random archive windows (method not validated) |
| Optical/IR laser lines | an unresolved emission line in a star's spectrum, the kind a continuous laser pointed at us would leave | 90% detector-level recovery (relative to the plateau) from line fluxes of 3.2 × 10⁻¹⁶ erg/s/cm²; about a third of strong stellar lines survive the tested vetoes, and no whole-chain completeness is claimed. Nominal median transmitter power 2.0–3.6 MW for a diffraction-limited 10 m laser at the median 586 pc; 21–120 kW within 100 pc | 249 random DESI DR1 exposures, 1,001,833 target spectra, R ≈ 2,000–5,000 |
| Infrared excess (Dyson-style waste heat) | mid-infrared light above a star's photosphere. Warm dust gives the same signature, and broadband photometry cannot tell them apart | excess called at χ ≥ 5 in WISE W3 (or W4 with good quality); 0 of 20 plain stars gave a false excess (W3 only); B2 deblend needs Legacy coverage, and saturated stars weaken it | the 24 technosignature-framed claims and 8 natural-dust claims; our own sky search (Phase 2) has not been run |
| Transit / dimming (megastructure-style) | a star that fades deeply and irregularly | 77–98% of injected 1.5–3 mag fades lasting 30–300 days are recovered when ZTF samples them; about half overall for hosts brighter than r = 18, few for fainter hosts | all of ZTF DR23 at \|b\| ≥ 10° (45,722 stars evaluated or decided); the Galactic plane not searched |
| Biosignatures | gases in an exoplanet atmosphere that, on Earth, mainly come from life | no released number | K2-18b re-analysis in progress |
| Interstellar objects | a push on the orbit that gravity and outgassing cannot explain | 3I's NG terms measured (A1 = 4.37 × 10⁻⁸ au/d², moving between 3.1 and 4.4 with the weighting); method gate not validated (one positive control failed) | 3I/ATLAS and 1I/ʻOumuamua, with four control objects, from public MPC astrometry |

## What all of this is and isn't

- **Not peer-reviewed.** Each release was checked by blind AI referees in a clean room. No human expert reviewed
  them.
- **The lanes' work.** AI agents did the analysis under Ricardo Pinho's direction.
- **The claimants.** They did the hard part, putting their findings in public where anyone can check them. Several
  revised their own claims as the evidence came in.
- **Scope.** This file only covers what our lanes checked in December 2026. It is not a census of SETI, and it says
  nothing about the sky outside these searches.
