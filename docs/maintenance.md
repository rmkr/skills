# Releases and maintenance

Austin ([@rmkr](https://github.com/rmkr)) owns scope, merge decisions, and releases. Maintenance is best effort. Contributors follow the [contribution guide](../CONTRIBUTING.md).

## Releases

Validated `main` is the rolling development channel. Each merge runs CI and keeps the collection version fixed until the maintainer chooses to release. Development installations can follow `main`. Claude Code may keep a cached plugin for the current version.

Ship the collection together under one immutable version tag. Tagged releases are the stable installation source. Skills with companion requirements must ship compatible versions together. Merging a dedicated release PR to `main` authorizes publication after checks pass.

When preparing a release PR:

1. Set the approved collection version in [release.toml](../release.toml). Set both plugin manifests (`plugin.json` and `.claude-plugin/plugin.json`) to the same version so plugin clients can pick up the release. The Python tooling version in `pyproject.toml` is independent.
2. Move the entries from `## Unreleased` in [CHANGELOG.md](../CHANGELOG.md) under the new version heading. Cover behavior changes, dependency changes, renames, removals, and migration or manual setup steps. GitHub Releases records publication status and date.
3. Run the repository validator and full tooling suite, and resolve independent-review findings. For changed instructions, retain representative fresh-session evidence and describe unverified runtime behavior.
4. Exercise the [installation instructions](installation.md) in a disposable project for a standalone skill and the integrated workflow set. Check required agent configuration against the same release. Preserve live installations and customizations.
5. Write the PR title and description for release readers. GitHub generates the release notes from merged PRs and contributors. State checks and remaining limitations in the PR.

The `Validate` workflow checks a `main` push for an increase in the collection version after the validator and tooling tests pass. The release job runs only for a validated push that increases the version. It publishes `v<version>` from that push's validated commit. This job alone gets `contents: write`. Pull requests, ordinary pushes, and new manual workflow runs only validate.

The job generates notes through GitHub, creates the tag and release, or publishes an existing draft with fresh notes and the validated target. It skips publication if the version is already published, the release commit is no longer on `main`, or `main` declares a different version. An existing tag must resolve to the validated commit. A mismatch stops the job and preserves the tag. Release jobs run one at a time.

No package build or custom release asset is needed for this Git-based plugin. GitHub supplies [source archives](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases). After publication, verify installation from the actual tag in a disposable Codex profile before presenting that route as verified:

```bash
trial_profile="$(mktemp -d)"
CODEX_HOME="$trial_profile" codex plugin marketplace add rmkr/skills --ref v0.4.1
CODEX_HOME="$trial_profile" codex plugin add rmkr-skills@rmkr-skills --json
```

Replace `v0.4.1` with the published version being checked. Fixed tags stay pinned; the daily development updater continues to follow `main`.

If publication fails, inspect the failed job and [rerun the original `Validate` run](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/re-run-workflows-and-jobs) for the release merge. A rerun can still publish that original commit after ordinary merges while `main` declares the same version. Fix a version or tag mismatch through a reviewed change. The job uses GitHub's built-in token.

The [skill evaluation guide](skill-evaluation.md) describes reusable verifier cases and fresh-context comparisons. Keep raw trial artifacts outside the tracked tree.

## Merge enforcement

Require maintainer approval for contributed pull requests, and require the `validate` status check on `main` with an up-to-date branch whenever the `Validate` workflow is enabled. The repository's code owner is `@rmkr`. Protect against force pushes and branch deletion. Keep existing protections when adjusting settings.

GitHub code-owner review requires the ownership file on the target branch. Repository administrators can bypass classic branch protection unless administrator enforcement is enabled. A sole maintainer cannot approve their own pull request: for maintainer-authored work, use the independent-review process and passing local checks before merging, and record both in the pull request. Do not claim this human decision is mechanically enforced by a self-approval rule.

On 2026-11-05, the public repository's `Validate` workflow was active, and the plugin PR and its merge to `main` passed `validate`. Branch protection required that check and one approving code-owner review, with stale-review dismissal. The check did not require an up-to-date branch. Administrator bypass remained enabled. Recheck live enforcement with `gh api repos/rmkr/skills/branches/main/protection` when changing it.

CI configuration and ownership declarations take effect on GitHub after they are pushed. Local tests do not prove a live release job or publication from the final tag.

## Public-readiness review

Keep the landing documentation focused on maintained skills. Historical research, plans, and the incomplete inspector evaluation are preserved in [the archive](archive/) with historical-state notices; they do not grant current task authority or establish current runtime support. New scratch work is ignored by default.

Before changing visibility, review the intended public tree and reachable history for credentials, personal information, and third-party attribution. Removing a file from the current tree does not remove it from history. Resolve concrete findings without discarding unrelated work or rewriting history without authorization.

The project uses the [MIT license](../LICENSE). Unslop retains its [original MIT notice](../skills/unslop/LICENSE), including Lauren Tan's attribution. Keep imported notices with their material.

Unslop is adapted from [cursor/plugins pstack](https://github.com/cursor/plugins/blob/main/pstack/skills/unslop/SKILL.md) at `bc697d0`. Its rules are rewritten and renumbered for this repository, so port upstream changes by hand.

Making the repository public, publishing a release, and pushing local commits are separate actions from preparing and committing these changes.
