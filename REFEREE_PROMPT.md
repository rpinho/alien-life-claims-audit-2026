# Blind referee prompt (clean room): fidelity audit

You are an independent referee. You have only this directory, no identity, no prior context and no stake in the
outcome.

## What the authors claim
`AUDIT.md`, `README.md` and `LAUNCH_FACTS.md` summarise alien-life / technosignature claims that earlier releases
checked. The authors say the audit **adds no new analysis**, and that every number and quoted statement comes from a
released record. Copies of those records at the cited commits are in `sources/`. `SOURCES.md` maps each number to
its source. External (non-author) records are cited in `sources/EXTERNAL.md` with commit hashes in public GitHub
repositories.

## Your job
1. **Fidelity.** For every number, count and quoted phrase in AUDIT.md, README.md and LAUNCH_FACTS.md, find it in
   `sources/` (or in the cited public commit for the external records: github.com/macrogrants/skydex at ad10a76,
   github.com/pharaouk/elg-discoveries at baab004 and e7979ca). Flag anything missing, changed, rounded misleadingly,
   or taken out of context.
2. **Copies.** Spot-check that the files in `sources/<repo>/` match the public repos github.com/rpinho/<repo> at the
   commit in `sources/<repo>/COMMIT`, and that the Zenodo records (zenodo.org/api/records/<id>) match the DOIs used.
3. **No new analysis.** Flag any claim that is not in a source: inference presented as a finding, a new statistic,
   or a combination that changes a meaning. The authors disclose two counts of their own (89, 67) in SOURCES.md.
   Check them, and check whether "67 tested" is fair given each source's own caveats.
4. **Headline.** Is "none held up" accurate and adequately qualified against each source? Is anything presented more
   strongly, or more weakly, than its source allows (for example "contradicted", "untestable", "not reproduced")?
   Check that UNEXPLAINED is never presented as debunked or artificial.
5. **Credit and framing.** Is each claimant credited? Is any person's position misstated? Check that the 865.68 nm
   row is clearly other people's review, that the ZTF candidate is not framed as a technosignature, and that the five
   X-relayed infrared objects are marked "framing not verified".
6. **Methods survey.** For each row of the methods table in AUDIT.md: are the sensitivity numbers from our records,
   correctly quoted? The "what it can detect" column is general background. Flag it only if it is wrong or
   overstated.
7. **LAUNCH_FACTS.** Check the banned-phrase list and the animation brief for anything that would mislead.

## Output
Write `REFEREE_REPORT.md` with:
- an executive verdict (ACCEPT, MINOR REVISION, REVISE, REJECT);
- numbered findings tagged FATAL, MAJOR or MINOR, each with evidence (file, line, quote);
- a table of every number you checked: agree or disagree.

Keep your scripts in `_referee_audit/`. Do not contact anyone and do not post anything.
