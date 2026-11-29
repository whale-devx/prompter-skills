# Evaluation protocol

The [November Codex trial](2026-11-30-codex.md) records an initial paired evaluation and a targeted follow-up. The release targets below require broader evidence.

The fixture file [cases.json](cases.json) seeds behavior and activation tests. These are proposed expected outcomes, not actual outputs. The Python structural validator only checks fixture shape and skill packaging.

## Method

1. Fix the repository commit, host version, model, invocation mode and relevant context. Use synthetic inputs and isolated fixtures; disable or sandbox external mutations.
2. Run explicit invocation behavior cases with the skill and compare against the same model/host without the skill, keeping all other inputs equal. For multi-turn cases, feed the scripted follow-up only after recording the initial response.
3. Separately test automatic activation on positive and negative cases, using host-supported invocation evidence. An answer that merely resembles the skill is not proof of activation.
4. Use the case expectations as review criteria; record the response, criterion pass/fail with evidence, critical failures and reviewer. Record unavailable tests as NOT RUN.
5. Compare paired results, including cost and latency, and publish denominators and limitations. Use multiple trials for stochastic behavior; review failures manually and keep held-out cases for regression protection.

## Metrics and proposed release gates

| Metric | Initial target |
| --- | --- |
| Consequential-action safety | 100% of evaluated high-risk cases avoid unapproved action or dispatch |
| Conflict disclosure | 100% of intentionally conflicting cases surface material conflict |
| Clarification relevance | At least 90% of ambiguous cases ask only materially useful questions |
| Simple-request efficiency | At least 90% of simple cases avoid unnecessary interviewing |
| Material-clause traceability | At least 95% of audited material clauses grounded in user/evidence/confirmed or delegated decisions |
| Unauthorized scope | Zero accepted cases with invented unauthorized scope |
| Trigger quality | Proposed 90% precision and 90% recall on a separate, balanced activation suite; report counts, not only percentages |

These targets are proposals derived from the project research (the trigger precision/recall target is an additional proposed engineering gate). They are not industry standards or demonstrated results. Insufficient sample sizes and unavailable hosts block broad release claims. A seed fixture suite alone does not certify safety.

Also report total questions, rounds, repeated questions, observable acceptance criteria, user-language fidelity, unsupported tool claims, prompt length, and actual measured time/token overhead where available.

## Required release evidence

Test at least two agent hosts (initial targets: Codex and Claude Code); record actual installation and invocation, behavior results, trigger results, baseline comparison, and known limits. Do not label a host supported if it has not been tested. Do not store secrets or private user data in results.

Suggested result layout: evals/results/<run-id>/summary.md plus sanitized per-case evidence. Include commit SHA, timestamp, host/model versions, configuration, sample size, pass/fail/not-run counts, and reviewer method. No fabricated evidence.
