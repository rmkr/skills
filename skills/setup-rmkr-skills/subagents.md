# Subagent delegation settings

## Repository settings

Write this as `docs/agents/subagents.md` with the active runtime's column only. Include the Reviewer row and separate Forge settings table only when forge is installed. List tiers highest first, with added tiers after Tier 3 in number order, and include the added tiers list only when the user added a tier. In an existing file, add or update the active runtime's column in each table and keep the others. The global `### Subagent delegation` block uses the same format.

```markdown
# Subagent delegation settings

Model and effort for subagent delegation's model tiers and forge's reviewer, one column per runtime. Write each tier as `model@effort`, with effort optional, and the reviewer as `capped`, `tier1`, `inherit`, or a model; `inherit` follows the session model and effort on each run, `inherit@<effort>` fixes only the effort, and a missing column or entry falls back to the next settings scope.

| Tier | <runtime> |
| --- | --- |
| Tier 1 | <tier 1> |
| Tier 2 | <tier 2> |
| Tier 3 | <tier 3> |
| Reviewer | <reviewer> |

Forge settings:

| Setting | <runtime> |
| --- | --- |
| Review rounds | <positive integer> |
| Reviewed model recommendations | <reviewed recommendations> |

Added tiers:

- **Tier <number>**: <the work it takes>
```

`Review rounds` is a positive integer, not a model tier. Write the confirmed choice; recommend the existing valid value, or three when no choice exists. Preserve absent values for other runtimes so they can fall back to their global settings. Resolve forge through the runtime's skill catalog; its "Bound the loop" rules own resolution and validation.

Include `Reviewed model recommendations` after the user confirms a review of the recommendations. If the installed `subagent-delegation` skill lacks the recommendation reference, report that recommendations are unavailable and preserve any existing reviewed values.

## Older tier names

Settings written before tiers were numbered use Architect, Engineer, Technician, and Apprentice. Read `references/older-tier-names.md` in the installed `subagent-delegation` skill for what each means. In the draft:

- Rename Architect, Engineer, and Technician rows to Tier 1, Tier 2, and Tier 3, highest first, keeping every runtime's values. When the numbered row already exists, merge into it, filling only its blank cells. Change a Reviewer value of `architect` to `tier1`, and update the introductory sentence.
- Remove the Apprentice row and show the user which values it held.
- Older tables list the lowest tier first. For an added tier named by a word and ranked below Technician, ask whether to renumber it by the setup skill's added-tier rule or drop it. For one ranked higher, say where it ranked and offer to use its model for a built-in tier, Tier 1 if it ranked above Architect, or drop it. A tier numbered from Tier 4 would be capped at Tier 3's model.
- Rewrite every runtime's four-value `Reviewed model recommendations` cell as three values, Tier 1 first. A cell the user has just reviewed takes the current recommendations instead.

Repository settings are shared. Tell the user that teammates and other runtimes need a skill version with numbered tiers to read the renamed file.

## Effort agents

Replace `<effort>` with the level. Set effort only: no model, no tool limits.

Claude Code, `delegate-<effort>.md`:

```markdown
---
name: delegate-<effort>
description: Delegated agent at <effort> effort.
effort: <effort>
---

Serve as a delegated agent. Follow your assignment.
```

Codex, `delegate_<effort>.toml`:

```toml
name = "delegate_<effort>"
description = "Delegated agent at <effort> effort."
model_reasoning_effort = "<effort>"
developer_instructions = "Serve as a delegated agent. Follow your assignment."
```
