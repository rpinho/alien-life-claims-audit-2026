# Are we alone? Every alien-life claim and candidate signal we checked, December 2026

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25153152.svg)](https://doi.org/10.5281/zenodo.25153152)

Are we alone in the galaxy? Are we alone in the universe? It's the million-dollar question, and it's good that
people are trying.

In December 2026 our open-science lanes checked the public claims and candidates they could reach: candidate radio
signals, infrared-excess objects framed as possible waste heat, and the suggestion that an interstellar object may be
artificial. We also ran searches of our own. Not all of these were claims of alien life: many radio signals of
interest were called interference by their own authors, and some infrared finders favour natural dust. This repository puts all
of it in one place:
- each claim's verdict;
- the method;
- the DOI;
- credit to the people who made it.

It adds no new analysis. Every number comes from a released record (see [SOURCES.md](SOURCES.md)).

## None held up

89 items were gathered and 67 could be put through a check:
- 59 Breakthrough Listen radio signals of interest, of which 37 could be scored;
- 24 infrared-excess objects;
- 6 claims that 3I/ATLAS may be artificial.

None held up as evidence of technology or life. Here "held up" means it still stands as evidence after the check.
That is not the same as explained:
- some were explained or not reproduced;
- some were not refuted but are not evidence either (for example the infrared LIKELY flags, and three of the 3I
  claims);
- some stay unexplained in the same way known natural objects do.

| family | result | DOI |
|---|---|---|
| Radio signals of interest | 37 scored: 23 RFI SECURE, 8 RFI LIKELY, 6 UNEXPLAINED (2 already called interference by their authors; 4 not re-detected, sensitivity unknown) | [10.5281/zenodo.25146855](https://doi.org/10.5281/zenodo.25146855) |
| Infrared excess | 24 (framing of 5 X-relayed objects not verified): 5 no excess, 1 natural explanation SECURE, 9 LIKELY, 9 UNEXPLAINED by contamination, the verdict 5 of 6 known debris disks also get | [10.5281/zenodo.25147066](https://doi.org/10.5281/zenodo.25147066) |
| 3I/ATLAS | 6 claims: 2 contradicted by published measurements, 1 the right size for outgassing (a weak test), 1 untestable as quoted, 2 probabilities recomputed; method gate not validated | [10.5281/zenodo.25140778](https://doi.org/10.5281/zenodo.25140778) |
| Gaia 865.68 nm line | reviewed by others on Skydex: unproven, technological origin not supported | Skydex |
| Our DESI laser search | 1,001,833 spectra: "no compelling evidence of a technosignature"; some lines stay unexplained | [10.5281/zenodo.25151007](https://doi.org/10.5281/zenodo.25151007) |
| Our ZTF dimming search | 1 new fading star, nature undetermined, never framed as a technosignature | [10.5281/zenodo.25142129](https://doi.org/10.5281/zenodo.25142129) |
| K2-18b biosignature | listed as in progress; nothing released | — |

"None held up" is not "all disproved". UNEXPLAINED is not debunked, and neither is artificial. Our own searches are
limited by their completeness, which [AUDIT.md](AUDIT.md) states for each method.

## Files

- [AUDIT.md](AUDIT.md): every claim with its verdict, method and credit, plus a survey of the detection methods
  (what each can detect, at what sensitivity, and what our searches covered).
- [SOURCES.md](SOURCES.md): where each number comes from.
- `sources/`: the released records at the commits read.
- [LAUNCH_FACTS.md](LAUNCH_FACTS.md): facts for anyone writing about this.
- `referee/`: the blind referee reports.

## Credit

The claimants did the hard part: they put their findings in public where anyone can check them. They are named in
AUDIT.md for each family.

## How this was made

I directed the work. AI agents (Claude) did the analysis in each lane and wrote this audit, and a separate blind AI
referee checked it against the sources. Not peer-reviewed.

License: CC-BY-4.0.
