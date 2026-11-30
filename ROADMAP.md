# Roadmap

Status: proposed development sequence. Checked items must be backed by actual repository changes or recorded evaluation results.

## P0 — Research and bootstrap

- [x] Complete Deep Research and select a standalone architecture.
- [x] Review and merge the initial foundation PR: requirements, skill draft, fixtures, structural validation and development instructions.
- [ ] Confirm final license, repository naming, release policy and acceptance targets.

## P1 — Core behavior

- [x] Review the draft SKILL.md against R01–R14; resolve contradictions and simplify instructions.
- [x] Expand multilingual, brownfield, conflicting, high-risk and multi-turn fixtures.
- [x] Add adversarial cases for instruction injection, unavailable tools, permission confusion and silent scope expansion.
- [x] Verify local structure with the project's validator and the official Agent Skills validator.

## P2 — Evaluation and portability

- [x] Verify installation, discovery and explicit invocation on Codex and Claude Code. See the [host matrix and local-inference trial](docs/COMPATIBILITY.md).
- [x] Measure automatic activation independently from behavior, including non-trigger controls.
- [x] Run paired baseline / with-skill cases across at least two host/model configurations when available.
- [x] Capture question counts, gap recall, traceability, acceptance quality, prompt length, token/time overhead and unauthorized-action failures.
- [x] Iterate based on failed cases; record exact model/version, host, commit, sample size, configuration and limitations.
- [x] Verify the public skills CLI installation command against an actual committed revision.
- [x] Demonstrate an additional host individually. [OpenCode 1.19.6](docs/COMPATIBILITY.md#opencode-project-discovery-on-windows) found the project copy and explicitly loaded it with local Qwen3 inference.

## P3 — Public preview

- [ ] Meet the proposed release gates in evals/README.md; no critical failures.
- [x] Document verified compatibility, install/uninstall steps, limitations and examples.
- [x] Review security, dependency footprint and third-party attribution.
- [ ] Obtain maintainer approval; publish a semantic-versioned preview and release notes.

## P4 — Stable release and iteration

- [ ] Validate preview feedback and regression cases.
- [ ] Establish stable acceptance criteria and repeatable evaluation evidence before promoting to v1.0.0.
- [x] Maintain a public compatibility matrix and changelog. Avoid unsupported superiority claims.

## Next action

The [foundation PR](https://github.com/whale-devx/prompter-skills/pull/1) is merged. The [requirements review](docs/RESEARCH.md#applying-the-completed-november-research) covers R01–R14. All 22 positive fixtures now have a recorded pair across the tested revisions. See the [behavior trials](evals/README.md) for observed failures and reruns. The [Hermes profile trial](docs/COMPATIBILITY.md#explicit-profile-preload-with-the-codex-app-server) verified explicit preload on a second host interface using the same Codex runtime. Claude Code explicitly loaded the project skill using local Qwen3 inference. Both answers in that paired trial added an unsupported deadline. Obtain independent feedback before preview.

See the [installation, reference validation and behavior record](evals/2026-11-30-codex.md). The [native selection and second-model test](evals/2026-11-30-host-selection.md) adds project discovery on Claude Code and attempted automatic activation on Codex. The [follow-up](evals/2026-11-30-corrections.md) confirms automatic reads and tests two consecutive corrections. A [two-pair manual audit](evals/2026-11-30-attachment-assessment.md) records the metric denominators. The [local Ollama trial](docs/COMPATIBILITY.md#local-ollama-text-handoffs) tested two text handoffs on a separate inference runtime. Larger independent evaluations and release approval remain open.

The [unseen OpenCode handoff trial](docs/COMPATIBILITY.md#unseen-handoffs-and-direct-tasks) recorded zero automatic selections for two prompt requests and two direct controls. Explicit loading succeeded. Improve missed handoffs and retest on a fresh balanced sample before assessing the preview trigger gate.

A [paired description comparison](docs/COMPATIBILITY.md#comparing-two-discovery-descriptions-on-fresh-requests) elicited one additional automatic selection on OpenCode, but that response left the recipient writing another prompt. The candidate was not adopted. Evaluate both selection and executable handoffs on fresh tasks.
