# Research synthesis

Research completed 2026-11-29 UTC (2026-11-30 Bangkok). This document summarizes the project's Deep Research report, not a new independent benchmark. The report reviewed published instructions, repositories, licensing and evaluation evidence. Its scores were approximate desk evaluations, not measured head-to-head performance.

## Decision

Create one original, standalone intent-to-prompt skill instead of installing or chaining third-party skills. The research draft called the design intent-contract; this repository adopts the name **prompter**. Runtime behavior must not depend on the referenced projects.

## Evidence and design implications

| Reference | Lesson adopted | Limitation noted by research |
| --- | --- | --- |
| [Agent Prompt Builder](https://github.com/openai0229/agent-prompt-builder) | Runtime contracts, permission boundaries, question-to-clause traceability | Codex/autonomous-agent focus; licensing and maturity concerns. Do not copy its implementation. |
| [Clarify Idea](https://github.com/zhouzilai626/clarify-idea-skill) | General-purpose discovery, accessibility to nontechnical users, actionable acceptance criteria | Primarily a clarified brief/spec rather than a final optimized prompt. |
| [Requirements Interview](https://github.com/SuperCorks/agent-skills/blob/main/requirements-interview/SKILL.md) | Ask only questions that change consequential decisions; inspect evidence first | Does not cover the complete downstream prompt workflow. |
| [Clarify First](https://github.com/DmiyDing/clarify-first) | Risk-sensitive confirmation and separate activation evaluation | Safety/clarification emphasis; trigger performance must be measured. |
| [Prompt Optimizer](https://github.com/dreamor/prompt-optimizer-skill) | Scale prompt structure to the problem; avoid overengineering | Less emphasis on root problem, authority and provenance. |
| [Requirements Clarity](https://github.com/softaworks/agent-toolkit/blob/main/skills/requirements-clarity/SKILL.md) | Requirements and testable acceptance criteria | Fixed score thresholds may create unnecessary interviews. |

These are conceptual references. No third-party skill is required, bundled or presumed licensed for reuse.

## Standards and evaluation references

- [Agent Skills specification](https://agentskills.io/specification): metadata, naming, skill directory and progressive disclosure.
- [Agent Skills repository](https://github.com/agentskills/agentskills): specification and reference tooling.
- [OpenAI Skills guide](https://developers.openai.com/api/docs/guides/tools-skills): reusable skill format and resources.
- [OpenAI — Testing Agent Skills Systematically with Evals](https://developers.openai.com/blog/eval-skills): separate activation and behavioral testing.
- [Claude Agent Skills overview](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview): compatible skill concepts and resource loading.

Check current official host instructions before installation or compatibility claims.

## Research rubric (for candidate evaluation, not end-user interaction)

| Dimension | Weight |
| --- | ---: |
| Intent and problem discovery | 18 |
| Gap, assumption, conflict and edge analysis | 17 |
| Clarification quality | 15 |
| Requirements and acceptance synthesis | 13 |
| Execution-ready prompt | 15 |
| Intent preservation and traceability | 8 |
| Adaptive behavior and risk gate | 6 |
| Portability and dependencies | 4 |
| Trust, licensing, maintenance and evaluation evidence | 4 |

The research found no candidate sufficiently comprehensive for the project's long-term goal. Prompter must demonstrate its proposed benefits empirically before any superiority claim. See the [eval protocol](../evals/README.md) and [roadmap](../ROADMAP.md).

## Applying the completed November research

The project adopted the report's single-skill design under the repository name `prompter`. The candidate comparison was a desk review. Its scores inform design choices and do not measure runtime performance.

| Requirements reviewed | Implementation and verification |
| --- | --- |
| R01–R02 | Intake preserves language constraints and separates a proposed solution from the outcome. The mixed-language and software cases exercise these distinctions. |
| R03–R06 | Evidence precedes clarification. The conflicting brief and brownfield runbook fixtures distinguish a binding source from an illustrative example. |
| R07–R08 | Synthesis maps material requirements to observable checks and returns one proportionate prompt for handoff. |
| R09–R11 | Readiness depends on the recipient’s inputs, capabilities and authority. The offline-reviewer case distinguishes access in the current chat from access after handoff. |
| R12–R14 | Clear tasks skip the interview. Corrections replace affected clauses and preserve other constraints. The destination-change case checks that authority does not transfer. |

These are coverage claims from instruction and fixture review. Behavioral outcomes belong in the evaluation record.
