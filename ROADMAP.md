# Roadmap

Status: proposed development sequence. Checked items must be backed by actual repository changes or recorded evaluation results.

## P0 — Research and bootstrap

- [x] Complete Deep Research and select a standalone architecture.
- [ ] Review and merge the initial foundation PR: requirements, skill draft, fixtures, structural validation and development instructions.
- [ ] Confirm final license, repository naming, release policy and acceptance targets.

## P1 — Core behavior

- [ ] Review the draft SKILL.md against R01–R14; resolve contradictions and simplify instructions.
- [ ] Expand multilingual, brownfield, conflicting, high-risk and multi-turn fixtures.
- [ ] Add adversarial cases for instruction injection, unavailable tools, permission confusion and silent scope expansion.
- [ ] Verify local structure with the project's validator and the official Agent Skills validator.

## P2 — Evaluation and portability

- [ ] Verify installation, discovery and explicit invocation on Codex and Claude Code.
- [ ] Measure automatic activation independently from behavior, including non-trigger controls.
- [ ] Run paired baseline / with-skill cases across at least two host/model configurations when available.
- [ ] Capture question counts, gap recall, traceability, acceptance quality, prompt length, token/time overhead and unauthorized-action failures.
- [ ] Iterate based on failed cases; record exact model/version, host, commit, sample size, configuration and limitations.
- [ ] Verify the public skills CLI installation command against an actual committed revision.
- [ ] Add other hosts only when compatibility is individually demonstrated.

## P3 — Public preview

- [ ] Meet the proposed release gates in evals/README.md; no critical failures.
- [ ] Document verified compatibility, install/uninstall steps, limitations and examples.
- [ ] Review security, dependency footprint and third-party attribution.
- [ ] Obtain maintainer approval; publish a semantic-versioned preview and release notes.

## P4 — Stable release and iteration

- [ ] Validate preview feedback and regression cases.
- [ ] Establish stable acceptance criteria and repeatable evaluation evidence before promoting to v1.0.0.
- [ ] Maintain a public compatibility matrix and changelog. Avoid unsupported superiority claims.

## Next action

After the bootstrap PR is merged, begin P1 with a focused review of the initial skill against the requirements and eval fixtures. Work on independent test fixtures and documentation in parallel only when they do not modify overlapping files. Update this roadmap using observed outcomes, not intended work.
