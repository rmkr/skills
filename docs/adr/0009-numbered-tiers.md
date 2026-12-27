---
status: accepted
---

# Three numbered tiers, with Tier 1 the highest

On 2026-12-27 the maintainer dropped the apprentice tier and replaced the trade names with numbers that work like special forces: Tier 1 is the elite.

The same day's benchmark check left little reason for a fourth tier. Artificial Analysis scored Haiku 5.5 at high effort 26 on its Intelligence Index, against 49 for Sonnet 5.6 at medium. Published estimates put the Haiku run at slightly more per task, and Opus 5.6 at low effort at 59 for about the price of Sonnet at high.

## Settled design

- Architect becomes Tier 1, engineer Tier 2, and technician Tier 3. Tier 3 also takes the apprentice's quick attempts and narrow work. Caps, escalation counts, and informal names keep their meaning.
- Higher and above always mean toward Tier 1, so "the lowest tier that can do it well" is the largest number that can.
- Added tiers are numbered from Tier 4 and sit below Tier 3. This replaces ADR 0006's named tiers with a chosen place, which could sit above architect and contradict Tier 1 being the highest. Tier 1 is now always the model ceiling.
- Settings rows read `Tier 1`, overrides read `tier1=`, and the reviewer value `architect` becomes `tier1`. Settings list the highest tier first.
- The repository is public, so older names in saved settings and overrides keep working through one reference file. Setup renames them when it next changes those settings.
- Suggested settings live only in delegation's `references/recommended-models.md`.
