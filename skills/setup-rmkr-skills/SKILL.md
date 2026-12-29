---
name: setup-rmkr-skills
description: Configure rmkr skills globally or for this repository, including subagent model tiers and forge's reviewer policy and review-round limit. Run once before relying on them, or again to change settings.
disable-model-invocation: true
compatibility: Explicit-only invocation requires a client that honors disable-model-invocation or the OpenAI allow_implicit_invocation policy.
---

# Setup rmkr skills

Write the settings the rmkr skills read from instruction files. Configure only the active runtime; teammates on another runtime run this skill there. In a runtime other than Claude Code or Codex, write nothing and report that delegated agents use the session model and effort there. Explore, present what you found, confirm with the user, then write.

## 1. Explore

Read what exists instead of assuming:

- The active runtime's global instruction file and agent folder: `~/.claude/CLAUDE.md` and `~/.claude/agents/` for Claude Code, `~/.codex/AGENTS.md` and `~/.codex/agents/` for Codex. Use the configured directory when one is relocated, such as by `CLAUDE_CONFIG_DIR` or `CODEX_HOME`.
- In Claude Code, the `env` block of the user settings file (`settings.json` in that same directory) and, in a repository, of `.claude/settings.json`: the current `CLAUDE_CODE_SUBAGENT_MODEL`, and whether `CLAUDE_CODE_SUBAGENT_MODEL_FORCE` is set.
- In a repository: root `CLAUDE.md` and `AGENTS.md`, and `docs/agents/subagents.md`.
- Existing `## Agent skills` blocks and `### Subagent delegation` sub-blocks in all of these, and existing effort agents. Only a `delegate-<effort>` or `delegate_<effort>` name whose suffix is an effort level delegation's "Assign model tiers" accepts is an effort agent.
- Which rmkr skills are installed. Configure only installed skills: subagent delegation has the tiers, and forge adds the reviewer policy and review-round limit. Read existing Forge settings tables as well as the model-tier tables.
- When forge is installed, resolve its entrypoint through the runtime's skill catalog and read "Bound the loop" for the settings contract. Reading it for setup does not start a review.
- For model setup or a recommendation review, resolve `subagent-delegation` through the skill catalog and read `references/recommended-models.md` from its installed directory. Get the model IDs and effort levels the active runtime offers from its live model list.

## 2. Ask

Summarise what exists and what is missing. Then ask these questions in order, one at a time, skipping any that exploration already settled.

Ask through the runtime's multiple-choice question tool when it has one, such as `AskUserQuestion` in Claude Code or `request_user_input` in Codex: put the recommended option first, marked "(Recommended)", and give each option a one-line description. Without such a tool, lead with the recommended answer so the user can accept it in a word, and add a one-line explainer only when the choice genuinely branches.

When the user asks only to review model recommendations, settle the scope and show its saved models alongside the current recommendations, including any differences from the last reviewed recommendations. Offer to keep the saved tiers or adopt verified recommendations for the tiers the user chooses. If the live model list is unavailable, show the published recommendations and still offer to keep the saved tiers. Then go to confirmation. Preserve added tiers, reviewer policy, and round limit. A keep choice changes only the reviewed row.

1. **Scope:** global, recommended when no global settings exist, or this repository. Repository settings override global ones, so use them for exceptions.
2. **Tiers:** offer the active runtime's recommended Tier 1, Tier 2, and Tier 3, resolved against its live model list, and **Inherit session** (`inherit` for every tier). Explain that `inherit` follows the session model and effort on each run. Any tier may use `inherit` independently, `inherit@<effort>` for a fixed effort, or any model and effort the runtime offers. Write `inherit` literally, preserving any chosen effort suffix. In Claude Code, map a chosen full id to the alias that currently resolves to that exact id, or ask the user to pick an alias, before writing.
3. **Added tiers:** ask whether to add a tier below Tier 3, recommending no. Number each one with the next number from Tier 4 that no runtime uses in either scope, and reuse a number only for the same tier. For each, ask the work it takes in one line, and its model and effort. Ask again until the user is done.
4. **Reviewer**, when forge is installed: offer `capped` (recommended), `tier1`, and `inherit`, explained from forge's "Match models to roles".
5. **Review rounds**, when forge is installed: ask whether to keep the current valid limit, or choose another positive whole number. When none is configured, recommend three. Explain that persistent runs use only an explicit per-run round limit. The saved limit is the total non-persistent `fix` or `build` budget, including the initial review; specialists share a round, and replacement assessments consume another. One allows an assessment but no correction that needs re-review. A standalone `review` still uses one round. Ask this even when a saved limit exists, unless the user already chose the desired value. Reject zero, negative, fractional, or unbounded values before writing. Store the choice in the separate Forge settings table from [subagents.md](subagents.md).

## 3. Confirm and write

Show the draft and let the user edit it. Then write:

- **Global:** add or update a `### Subagent delegation` sub-block under `## Agent skills` in the active runtime's global file, confirming the path with the user before creating a missing file, and hold the settings inline in the format [subagents.md](subagents.md) gives.
- **Repository:** write the active runtime's column in `docs/agents/subagents.md` from [subagents.md](subagents.md), keeping other runtimes' columns. In the root instruction file, add or update this sub-block under `## Agent skills`:

  ```markdown
  ### Subagent delegation

  Model tiers and forge's reviewer policy and round limit: see `docs/agents/subagents.md`.
  ```

  Edit `CLAUDE.md` if it exists, else `AGENTS.md`. If neither exists, ask which to create.

- **Effort agents:** at either scope, write the [effort agents](subagents.md#effort-agents) for each explicit effort level these settings use, plus any level the user asks for unprompted, to the active runtime's agent folder, confirming the path before creating a missing folder. Plain `inherit` needs no effort agent. Generate only known effort levels the runtime offers for the chosen model, and report any others.
- **Subagent model default**, Claude Code only: set `env.CLAUDE_CODE_SUBAGENT_MODEL` in the scope's settings file, the user settings file for global scope or the repository's `.claude/settings.json` for repository scope, to Tier 2's model alias, the part before `@`, so an agent started without delegation's tiers gets the Tier 2 model rather than the session model. Skip it when the Tier 2 model is `inherit`. Leave `CLAUDE_CODE_SUBAGENT_MODEL_FORCE` unset: it overrides every tier. Include the change in the draft, and edit the JSON in place, keeping every other key, or create the file.

When Forge is installed and the user confirms after reviewing the recommendations, record `Reviewed model recommendations` for the chosen scope and active runtime as defined in delegation's reference. Preserve the row on changes that skip recommendation review. For a recommendation-only update, limit the draft to that row, the selected tier changes, and effort agents needed by those changes. Update Claude Code's subagent-model default only if that update changes the Tier 2 alias to a concrete model.

When the settings being changed use [older tier names](subagents.md#older-tier-names), rename them in the same draft, including on a recommendation-only update where the user keeps their tiers. A round-limit change alone keeps the saved names.

Update existing blocks, tables, and effort agents in place. Preserve other runtimes' columns, unrelated settings, and surrounding content, including sub-blocks other setup skills wrote under `## Agent skills`. A round-limit change alone needs no effort agent or subagent-model change.

## 4. Done

Report the files written, the settings in effect, the saved review-round limit, and the `CLAUDE_CODE_SUBAGENT_MODEL` value set or skipped. If `CLAUDE_CODE_SUBAGENT_MODEL_FORCE` is already set, report that it overrides the tiers until the user removes it. Repository settings govern delegation once written, and Forge runs once they are in the baseline of the reviewed change, for example committed to the base branch; global settings, effort agents, and `CLAUDE_CODE_SUBAGENT_MODEL` apply in new sessions. Mention that `<tier>=` for any tier, such as `tier2=opus@high`, and forge's `reviewer=` and `rounds=<positive integer>` override saved settings for one run. Edit settings directly in `docs/agents/subagents.md` or the global block later; rerun this skill to add a scope or a newly installed skill, or when a newer model ships.
