# Skill collection

Shared language for the writing and review capabilities in this collection.

## Language

**Adversarial review**:
An independent assessment that challenges both a work product's underlying goal and assumptions and its fulfillment of the agreed brief.

**Review finding**:
An evidence-supported issue identified by a review. A premise finding challenges the goal or assumptions; a delivery finding identifies a failure to meet the agreed brief.

**Review improvement loop**:
A cycle of independent review, verification of findings by verifier subagents with the main agent's final call, authorized corrections, and independent re-review. The reviewer inspects; the main agent owns corrections.

**Review round**:
An independent assessment of one stable target state, including required specialist reviews and verification of findings. A replacement assessment is another round, even when the target stays unchanged.

**Review level**:
How far forge carries a review improvement loop: `review` stops at verified findings, `fix` corrects and re-reviews within the active limits, and `build` has workers implement before `fix` runs. A limit or stalled loop leaves unfinished work explicit.

**Strict review**:
A review on a Git target by a runtime-enforced read-only reviewer against an immutable, fingerprinted bundle. It is an option on any review level.

**Model tier**:
One of the ordered capability levels that subagent delegation assigns to every delegated agent by how complex its work is, choosing the lowest tier that can do it well. Tiers are numbered like special forces: Tier 1 is the highest, and each larger number is less capable. Each tier is capped by the one above it.
_Avoid_: Model class, model level

**Tier 1**:
The highest model tier, for ambiguous, architectural, or cross-cutting work. It is the model ceiling. Informally the advanced, high, or top tier.
_Avoid_: Architect

**Tier 2**:
The model tier below Tier 1, for bounded, well-specified work that needs judgement, such as implementation and research. Informally the intermediate, middle, or mid tier.
_Avoid_: Engineer

**Tier 3**:
The lowest built-in model tier, for narrow or mechanical work: quick attempts, searching and exploring, running validation, and changes already fully specified. Informally the basic, low, or light tier.
_Avoid_: Technician, apprentice

**Added tier**:
A model tier the user defines below Tier 3, numbered from Tier 4, with the work it takes.
_Avoid_: Custom tier, extra tier

**Staging branch**:
The task branch that delegated changes integrate into. Each worker worktree branches from it and merges back into it.
_Avoid_: Integration branch, base branch

**Worker worktree**:
A disposable Git worktree and branch that the orchestrator creates from the staging branch for one writer. It holds only that writer's changes and is removed after they merge, unless it has moved on since.

**Effort level**:
The reasoning depth a model applies, set per model tier and distinct from the model. Delegation settings write a tier as `model@effort`.
_Avoid_: Reasoning level, thinking budget

**Runtime**:
The coding agent that runs skills and starts subagents, such as Claude Code, Codex, or OhMyPi. Delegation settings map each model tier to a model and optional effort per runtime.
_Avoid_: Client, harness, platform

**Provider**:
The service a runtime gets models from, such as Anthropic, OpenAI, or OpenRouter. A provider is part of a model id, not a separate setting.
_Avoid_: Vendor, backend
