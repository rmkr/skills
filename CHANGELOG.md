# Changelog

This log starts at version 0.3.0. Earlier changes are in the Git history.

## Unreleased

## 0.7.1

### Changed

- Persistent Forge `fix` and `build` runs of any length can continue past saved and default round counts. They stop when clean, when they reach an explicit round, time or cost limit, when the same issue survives two fixes, or when two consecutive rounds show no verified progress. Normal runs keep their existing limits.

## 0.7.0

### Removed

- The ArtCraft skill.

### Existing installations

- Updating the plugin removes ArtCraft. If you installed it individually, run `npx skills@latest remove artcraft --global` or `bunx skills@latest remove artcraft --global`.

## 0.6.0

### Changed

- Model tiers are now numbered, with Tier 1 the highest: Architect is Tier 1, Engineer is Tier 2, and Technician is Tier 3. Overrides are `tier1=`, `tier2=`, and `tier3=`, and Forge's `architect` reviewer setting is `tier1`.
- Added tiers are numbered from Tier 4 and sit below Tier 3. They can no longer have their own names or sit above or between the built-in tiers.
- Claude Code setup now recommends Opus at every tier: high effort for Tier 1, medium for Tier 2, and low for Tier 3.
- Codex setup now recommends Astra at low effort for Tier 3, replacing Sol at medium effort. Tier 1 and Tier 2 keep Astra at high and medium effort.

### Removed

- The Apprentice tier. Tier 3 takes its work.

### Existing installations

- Saved settings and overrides that use the older built-in names keep working. Saved Apprentice values and named added tiers are ignored. Your saved models stay in effect until you rerun setup, which renames the settings and offers the new recommendations. Use `/rmkr-skills:setup-rmkr-skills` in Claude Code and `$rmkr-skills:setup-rmkr-skills` in Codex.
- Before renaming shared repository settings, update the skills in every runtime that reads them. Earlier versions do not recognize the numbered tiers.
- If you install skills individually, update Forge, Subagent Delegation, and Setup rmkr skills together.

## 0.5.2

### Changed

- Codex setup now recommends Astra at medium effort for Engineer and high effort for Architect.
- Validated `main` is the rolling development channel. Stable releases are published when a dedicated version-bump PR merges and passes checks. The collection version lives in `release.toml`.

### Existing installations

- To adopt the new recommendations, run `$rmkr-skills:setup-rmkr-skills` in Codex. Your saved tiers stay in effect until you change them.

## 0.5.1

### Added

- Forge flags changes to installed model recommendations before starting agents. Setup lets users keep or update their saved tiers and records the recommendations they reviewed.

## 0.5.0

### Added

- Add ArtCraft to the Codex and Claude Code plugins and the standalone skill catalog. It selects among 17 apps and includes workflows for combining PDFs in order and editing named vector objects.

## 0.4.3

### Changed

- Codex setup now recommends Sol at xhigh effort for Engineer.

## 0.4.2

### Changed

- Codex setup now recommends Sol at low effort for Apprentice, medium for Technician, and high for Engineer. It recommends Astra at xhigh effort for Architect.

## 0.4.1

### Changed

- Rename the Codex and Claude Code plugin to `rmkr-skills` to match the marketplace name.

### Migration

- Reinstall the plugin as `rmkr-skills@rmkr-skills`. The installation guide includes commands to remove the previous `rmkr` plugin.
- Update saved skill commands to use the new prefix, such as `$rmkr-skills:forge` in Codex and `/rmkr-skills:forge` in Claude Code.

## 0.4.0

### Removed

- Move `concise-writeup` and `triage-investigate` to the private `rmkr/skills-private` repository, including the renderer, its tests, and its dependencies.
- Remove both skills from the public Codex and Claude Code plugins. The public collection now contains four skills.

### Migration

- Update the public plugin to remove its old copies. Users with access can install the moved skills from `rmkr/skills-private`; its plugin uses the `rmkr-private:` prefix. Individual skill names stay unchanged.
- Earlier releases and Git history still contain both skills. This change removes them from the current public source only.

## 0.3.5

### Added

- Package all six skills as the `rmkr` Claude Code plugin with its own marketplace catalog, using the existing skill folders.
- Document Claude plugin installation, updates, and local checks. Plugin commands use the `/rmkr:` prefix; the strict reviewer still needs separate setup.
- Check that Claude plugin metadata matches the collection and its marketplace uses the canonical skill folders. Keep other runtimes' agents out of Claude's plugin discovery.

## 0.3.4

### Added

- Package all six skills as the `rmkr` Codex plugin with a Git marketplace catalog.
- Document native plugin installation and updates, an optional daily macOS task, and migration from individual skill copies. Plugin skills use the `rmkr:` prefix; the strict reviewer still needs separate setup.
- Check that the plugin version matches the collection and its marketplace uses the canonical skill folders.
- Publish a GitHub Release after successful validation on `main`, with a version tag and generated notes. Publish an existing draft when present and preserve versions already released.

## 0.3.3 (unreleased)

### Changed

- Rename The Forge to `forge` in skill titles, Codex display metadata, current documentation, and validation. Keep `$forge` and `/forge` as the commands.

## 0.3.2 (unreleased)

### Changed

- Let Setup rmkr skills save The Forge's round limit globally or per repository; resolve explicit run choices before saved preferences.
- Limit The Forge's review loops to a shared round budget, with incomplete work reported at the limit.
- Focus later reviews on fixes and affected behavior, group repeated findings, and keep optional suggestions from extending the loop.
- Load applicable baseline `REVIEW.md` rules explicitly and preserve the agreed review scope.

### Added

- Reusable review-loop replay cases and a grading guide for native agent behavior trials.

## 0.3.1 (unreleased)

### Changed

- Suggest the latest Terra at high effort for Codex's Apprentice tier, followed by the latest Sol at medium, high, and xhigh effort for Technician, Engineer, and Architect, based on Artificial Analysis results.
- Use the skills CLI directly for installation and removal.
- Use matching quick-install tables in the README and installation guide, with `npx` and `bunx` commands, interactive skill and agent selection, and Symlink as the default installation choice.
- Keep the installation guide focused on this collection's setup and link to the skills CLI documentation for other commands.

### Removed

- The Python install picker, its `preferred-skills.json` settings file, and its tests.
- The legacy Python uninstall helper, its unused support code, and its tests.
- The `questionary` package and its unused dependencies.

## 0.3.0 (2026-10-26, untagged)

### Added

- Shared test cases and a fresh-session guide for checking review findings.

### Changed

- Group review findings by model tier and shared source context for verification.
- Move delegation's tier override rules and worker worktree steps into separate reference files.

### Removed

- The Forge's Claude Code `workflow` option, its script, reference, and tests. Use `/forge review`, `/forge fix`, or `/forge build` directly.
