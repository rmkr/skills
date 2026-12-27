# Older tier names

Settings and overrides written before tiers were numbered still work. Read their names as:

| Older name | Current tier |
| --- | --- |
| Architect | Tier 1 |
| Engineer | Tier 2 |
| Technician | Tier 3 |
| Apprentice | Retired; Tier 3 takes its work |

- Older tables list tiers lowest first, so an added tier's row after Architect ranks above it.
- Read `architect` in the Reviewer row or `reviewer=` as `tier1`.
- Within one scope, a numbered row's entry for the active runtime wins over an older name for the same tier. A blank entry does not.
- Ignore a saved Apprentice value. For an `apprentice=` override, use Tier 3 as resolved and report that Apprentice is retired.
- Ignore an added tier named by a word instead of a number, whether saved or in an override, give its work to the built-in tier that fits, and report it.
- A `Reviewed model recommendations` cell with four values lists Apprentice, Technician, Engineer, Architect. Drop the first and read the rest as Tier 3, Tier 2, Tier 1.

Keep the saved settings as they are during the run, and suggest rerunning setup once, in one line at the end of the report, to rename them.
