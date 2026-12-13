# External sources (not released by our lanes)

These are public records written by other people. They are cited with the commit read. Summaries are kept short,
so check the originals.

## Skydex: TYC 5808-328-1 865.68 nm claim and follow-ups
Repository github.com/macrogrants/skydex, commit ad10a762f53cb14bb93206249a18d0477af29671 (2026-12-13 11:18 UTC).

- **The claim.** `findings/tyc-5808-328-1-gaia-dr4-865nm-transient.md` (PR #975), by Cameron Buccellato
  (GitHub astronomy-AI).
  - Frontmatter `status: candidate`.
  - It reports two unflagged Gaia DR4 RVS 3-CCD transits, 46.8 d apart in late 2016, at 865.68 nm (stellar rest),
    with a quoted p_LEE = 0.38%.
- **Follow-ups**, in `findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/`:
  - `independent-check-significance.md`, Craig Vander Galien (AI-assisted). Both excesses reproduce, but the quoted
    separation and score cut do not. A 74,000-star randomization gives a 3.11% chance rate against a 0.1%
    threshold. Its summary: "Unexplained but not significant".
  - `pair-selection-audit.md`, Joshua Wolk. Direct counting confirms 3.09%. Other match rules give about 10.3% and
    4.73%.
  - `detector-scatter-and-population-controls.md`, Joshua Wolk. 7 of 30 other strong Gaia peaks showed at least as
    much relative scatter. No comparable repeat was found in 4,852 stars, with about 41% recovery of simulated
    pairs.
  - `dr3-uncertainty-and-dr4-controls.md`, Joshua Wolk. Gaia DR3 shows elevated flux uncertainty at
    865.66–865.71 nm, and the origin remains open.
  - `siraji-independent-verification.md`, Siam Siraji (stance: refutes). Hit 2 is in a Venus stray-light
    contaminated scan, and Hit 1 matches the generic RVS spike background.
  - `865nm-spikes-match-documented-rvs-artefacts.md`, Varun Mathur. The latest version (PR #1170, commit 5fe1d9a)
    says Venus stray light is unlikely to explain the spike itself, and that a one- or two-CCD cosmic-ray hit
    remains the simplest instrumental explanation. Its conclusion: "the transient is unproven and a technological
    origin is not supported". The only exact atomic match is the Ne I calibration-lamp line.
- **Not located.** The orchestrator mentioned a later cosmic-ray update by the finder. This audit could not
  locate it in the Skydex repository at the commit above, so it is not used.

## pharaouk/elg-discoveries
Commit baab0047c0cd943de7fc061ccd7605c91a110f53 (2026-12-13).
- `README.md`: 10 entries withdrawn in place. Of the mid-infrared waste-heat-framed ELG-1–5, two are withdrawn:
  ELG-2 and ELG-3.
- The 2026-12-13 audit erratum in `paper/manuscript.md` is quoted in the infrared scorecard's `claims/source_notes.md`
  (commit e7979ca): ELG-1 is retained as a warm debris-disk candidate, "not a Dyson sphere".
- `ELG-4_GaiaDR4_1227155036451758208/README.md` (at both baab004 and e7979ca): "A warm circumstellar debris disk is the
  leading natural interpretation."

## K2-18b DMS/DMDS re-analysis (our seti-bio-iso lane, Check A)
Not released when this audit was written (2026-12-13). No result is quoted here.
