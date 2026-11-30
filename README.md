# Prompter

**English** · [ไทย](README.th.md) · [简体中文](README.zh-CN.md)

Prompter is a research-informed, standalone Agent Skill for intent engineering and prompt optimization. It turns rough requests into prompts that another agent can act on and verify. It checks the available context, asks about gaps that affect the outcome, and keeps the prompt within the scope you set.

> **In development · Pre-release.** See the [compatibility record](docs/COMPATIBILITY.md) and [Codex evaluation](evals/2026-11-30-codex.md) for the setups tested and the limits of the results. Behavior and automatic activation still need broader testing across agents.

## Example request

> Use Prompter to write a prompt for an agent to investigate why sign-in fails. Ask me only about missing information that would change the investigation.

If the request is clear, Prompter returns a concise prompt. If a missing detail changes the outcome, Prompter asks a focused question before drafting the final prompt.

## Why Prompter?

1. **Understand the request.** Identify the context, the problem and the desired outcome.
2. **Find gaps.** Check for missing requirements, conflicts, assumptions and risks.
3. **Clarify what matters.** Ask only questions that can change the result and explain the trade-offs where relevant.
4. **Define the task.** Capture scope, requirements, constraints and acceptance criteria.
5. **Draft one prompt.** Match its level of detail to the task.
6. **Check the prompt.** Verify that it follows the user's intent, can be carried out with the available tools and permissions, and has a basis for each material instruction.
7. **Hand it off for review.** Get explicit approval before any consequential execution.

## Design goals

- One installable skill named `prompter`.
- No required external skills, runtime packages, API keys, or provider-specific tools.
- Clarification that adapts to the request and stops when enough is known.
- Support messy and multilingual input, including Thai and English.
- General-purpose workflows: software, research, writing, business and planning.
- Portable Agent Skills format, with compatibility documented for the hosts tested.

## Preview usage (not yet release-verified)

From your project directory, install the skill for Codex and Claude Code with the tested CLI version:

```bash
npx skills@1.9.0 add whale-devx/prompter-skills --skill prompter -a codex -a claude-code --copy -y
```

For GitHub Copilot CLI, see the [project installation and rollback trial](docs/COMPATIBILITY.md#github-copilot-cli-project-discovery).

To remove the skill, run this command from the same project directory:

```bash
npx skills@1.9.0 remove prompter -y
```

Review [the skill instructions](skills/prompter/SKILL.md) before installing in a sensitive environment. For a manual install, follow your host's local setup guide.

## Development

```bash
python3 scripts/validate.py
```

The validator checks the skill metadata and evaluation fixture structure.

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

[MIT](LICENSE). The package ships original skill instructions and cites third-party projects as research references.
