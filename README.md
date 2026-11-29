# Prompter

**Understand deeper. Clarify smarter. Prompt better.**

Prompter is a research-informed, standalone Agent Skill for intent engineering and prompt optimization. It turns rough, ambiguous, or incomplete requests into validated, execution-ready prompts without silently inventing requirements or expanding scope.

> **Status: development / pre-release.** The initial skill is a draft implementation of the research direction. Project-local installation and a small Codex behavior comparison have [dated results](evals/2026-11-30-codex.md). Cross-agent behavior and automatic activation remain open. Do not interpret the planned capabilities as benchmark results.

## Why Prompter?

Most prompt optimizers improve wording. Prompter starts with the problem, checks the available evidence, closes material requirement gaps, and returns a prompt that another agent can execute and verify.

| Stage | Responsibility |
| --- | --- |
| Understand | Interpret raw input, context, desired outcome and pain points. |
| Discover | Find missing requirements, conflicts, assumptions and risks. |
| Clarify | Ask only consequential questions; explain options and trade-offs. |
| Synthesize | Define scope, requirements, constraints and acceptance criteria. |
| Optimize | Produce one proportionate, execution-ready prompt. |
| Validate | Check intent alignment, feasibility, permissions and traceability. |
| Confirm | Present the result for review; gate consequential execution. |

## Design goals

- Exactly one installable skill: `prompter`.
- No required external skills, runtime packages, API keys, or provider-specific tools.
- Adaptive clarification, not a mandatory interview or fixed clarity score.
- Support messy and multilingual input, including Thai and English.
- General-purpose workflows: software, research, writing, business and planning.
- Portable Agent Skills format; host compatibility must be demonstrated by tests.

## Preview usage (not yet release-verified)

From your project directory, install the skill for Codex and Claude Code with the tested CLI version:

```bash
npx skills@1.9.0 add whale-devx/prompter-skills --skill prompter -a codex -a claude-code --copy -y
```

For GitHub Copilot CLI, see the [project installation and rollback trial](docs/COMPATIBILITY.md#github-copilot-cli-project-discovery).

To remove this skill from the project, run `npx skills@1.9.0 remove prompter -y` in the same directory.

For development, inspect [the skill](skills/prompter/SKILL.md) and follow the target host's documented local skill installation procedure. Do not install unreviewed instructions into a sensitive environment.

Example request: "Use prompter to turn my rough idea into a prompt. Ask only questions that materially change the outcome."

If the request is already clear, the skill returns a concise prompt. Otherwise, it surfaces key gaps and asks focused questions before generating the final prompt.

## Development

```bash
python3 scripts/validate.py
```

The structural validator checks the repository's canonical skill metadata and eval fixture structure. It does **not** measure LLM quality or certify compatibility.

- [Research synthesis](docs/RESEARCH.md)
- [Product requirements](docs/REQUIREMENTS.md)
- [Roadmap and release gates](ROADMAP.md)
- [Evaluation protocol](evals/README.md)
- [Project-local compatibility](docs/COMPATIBILITY.md)
- [Package security and attribution review](docs/PACKAGE-REVIEW.md)
- [Changelog](CHANGELOG.md)
- [Examples](examples/README.md)
- [Agent development instructions](AGENTS.md)

## License

[MIT](LICENSE). Third-party projects are research references, not bundled dependencies or copied skill implementations.
