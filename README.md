# Are we alone? Every alien-life claim we checked, December 2026

Are we alone in the galaxy? Are we alone in the universe? It's the million-dollar question, and it's good that
people are trying.

In December 2026 our open-science lanes checked the public claims they could reach: radio signals, infrared waste
heat, an artificial interstellar object and a laser line. We also ran searches of our own. This repository puts all
of it in one place:
- each claim's verdict;
- the method;
- the DOI;
- credit to the people who made it.

It adds no new analysis. Every number comes from a released record (see [SOURCES.md](SOURCES.md)).

## None held up

89 published claims were gathered and 67 could be tested:
- 59 Breakthrough Listen radio signals of interest, of which 37 could be scored;
- 24 infrared-excess claims;
- 6 claims that 3I/ATLAS is artificial.

None held up as evidence of technology or life. Each was either explained, not reproduced, untestable, or
unexplained in the same way known natural objects are.

| family | result | DOI |
|---|---|---|
| Radio signals of interest | 37 scored: 23 RFI SECURE, 8 RFI LIKELY, 6 UNEXPLAINED (4 of them untestable for us) | [10.5281/zenodo.25146855](https://doi.org/10.5281/zenodo.25146855) |
| Infrared excess | 24: 5 no excess, 1 natural explanation SECURE, 9 LIKELY, 9 UNEXPLAINED by contamination, the verdict 5 of 6 known debris disks also get | [10.5281/zenodo.25147066](https://doi.org/10.5281/zenodo.25147066) |
| 3I/ATLAS | 6 claims: 2 contradicted by measurements, 1 the right size for outgassing, 1 untestable as quoted, 2 probabilities recomputed | [10.5281/zenodo.25140778](https://doi.org/10.5281/zenodo.25140778) |
| Gaia 865.68 nm line | reviewed by others on Skydex: unproven, technological origin not supported | Skydex |
| Our DESI laser search | 1,001,833 spectra: no compelling evidence of a technosignature | [10.5281/zenodo.25151007](https://doi.org/10.5281/zenodo.25151007) |
| Our ZTF dimming search | 1 new fading star, nature undetermined, never framed as a technosignature | [10.5281/zenodo.25142129](https://doi.org/10.5281/zenodo.25142129) |
| K2-18b biosignature | in progress | — |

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
