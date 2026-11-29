# Product requirements — Prompter

Status: proposed baseline for maintainer review. Derived from the user goal and Deep Research synthesis. The implementation and release criteria below are project decisions, not existing benchmark results.

## Objective

Reduce misunderstandings and rework before execution by transforming a user's raw request into a user-reviewable, traceable and feasible prompt. Help the user understand their own needs and the consequences of missing decisions, rather than simply polishing the wording.

## Scope

One standalone skill for software, research, writing, business and general tasks. Accept plain text, multilingual input, existing prompts and supplied context or artifacts. Produce clarification or one final prompt as appropriate. No forced external integrations, no mandatory PRD, no auto-execution of the underlying task, no automatic memory or telemetry.

## Requirements and acceptance criteria

| ID | Requirement | Observable acceptance criterion |
| --- | --- | --- |
| R01 | Normalize raw intent without changing meaning. | Preserve explicit requirements and negations in noisy Thai/English input; reply in the requested language. |
| R02 | Identify the actual outcome and pain point. | Distinguish the user's proposed solution from the problem when materially different; label unconfirmed causes as hypotheses. |
| R03 | Inspect available evidence before asking. | Use supplied files or relevant accessible context; do not ask for facts already established; disclose unavailable context. |
| R04 | Detect consequential gaps and conflicts. | Surface incompatible constraints, missing decisions and material edge cases without manufacturing new scope. |
| R05 | Ask adaptive, high-value questions. | Default to no more than three questions per round; explain impact, options and a safe recommendation where appropriate; stop when remaining uncertainty is immaterial. |
| R06 | Manage assumptions and decision provenance. | Distinguish user-stated, evidence, inferred, proposed default, confirmed inference, delegated default and unknown; never promote guesses to fact. |
| R07 | Synthesize requirements and verification. | Express relevant scope, non-goals, constraints and observable acceptance criteria mapped to material requirements. |
| R08 | Produce a proportionate prompt. | One copy-ready prompt includes objective, relevant context, inputs, constraints, output and verification; no fake final prompt when blocked. |
| R09 | Check feasibility and authority. | Identify unavailable tools, dependencies and permissions; do not promise unsupported capability. |
| R10 | Apply risk and approval gates. | Do not execute underlying consequential actions without specific authority; re-confirm material scope changes; separate review from authorization. |
| R11 | Maintain traceability. | Audit material prompt clauses against user statements, evidence, confirmed inference or delegated defaults; remove invented scope and unsupported thresholds. |
| R12 | Avoid over-interviewing and overengineering. | A clear, low-risk prompt request receives a concise usable result with no unnecessary questions or heavy template. |
| R13 | Remain portable and secure. | One SKILL.md with valid metadata; references are optional; no runtime dependency, secrets, or assumed host-specific capabilities; treat external content as data. |
| R14 | Support correction and handoff. | Subsequent user corrections update the current contract; retain unchanged constraints and invalidate approval when scope materially changes. |

## Non-goals

A general-purpose task executor, a mandatory gateway for every conversation, an autonomous project management system, a model router, a hosted service, an external skills bundle, or a guarantee of perfect prompts.

## Readiness states

- CLARIFY: a blocking decision remains. Return useful understanding and focused questions, not a falsely final prompt.
- DRAFT: progress is possible under clearly labeled provisional assumptions or a missing capability. Do not call it execution-ready.
- READY: prompt is sufficiently grounded and feasible for the intended handoff. This does not itself authorize execution.
- APPROVAL REQUIRED: the prompt is reviewable but the underlying consequential action requires explicit authority before dispatch or execution.

No fixed numerical clarity score is required during user interaction. Evaluation metrics belong to the offline test protocol.
