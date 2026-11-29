# Project-local compatibility

These observations apply to Windows project-local copy installs. The package ships one skill named `prompter`. The table records the state of the 30 November 2026 installation and content trials.

| Check | Codex CLI 0.172.0 | Claude Code 2.1.161 |
| --- | --- | --- |
| Skills CLI 1.9.0 project installation | PASS · `.agents/skills/prompter/` | PASS · `.claude/skills/prompter/` |
| Project removal | PASS · directory and lock entry cleared | PASS · directory and lock entry cleared |
| Host discovery | PASS · enabled repo entry in `skills/list` | PASS · project-only inventory lists the installed command |
| Native selection and automatic activation | Follow-up read the installed file after explicit selection and in 2/2 expected automatic cases. No reads in 2/2 negative controls. [Native evidence](../evals/2026-11-30-corrections.md) | NOT RUN · host logged out |
| Behavior with the instruction text supplied directly | 7 paired comparisons on `gpt-6.2-sol`, including one rerun after a revision, plus 6 pairs on `gpt-6.2-astra` | NOT RUN · host logged out |

See the [model trial](../evals/2026-11-30-codex.md) for inputs, outcomes, configuration and limitations.

See the [native selection and second-model trial](../evals/2026-11-30-host-selection.md) for event evidence and the multilingual regression.

## Repeat the package check

1. In a fresh Git project, run the [README install command](../README.md#preview-usage-not-yet-release-verified). The public command follows the upstream default branch. Read `skills.prompter.commit` in the resulting `skills-lock.json` to identify the exact revision tested.
2. Compare the files under each project-local installation with `skills/prompter/` in a checkout of that revision. Check the relative paths and file contents, including the optional discovery reference.
3. From the same project, run `npx skills@1.9.0 remove prompter -y`. Check that both skill directories and the Prompter lock entry have disappeared.

The public install at `fb4bdb49a76bc91ce3f5069ef398ef4887db8b52` produced identical instruction and reference files for both hosts. The project-wide removal cleared both copies and the lock entry. That revision carried the MIT notice only at the repository root. A subsequent local source install with the same CLI and agent options verified that both host directories received the instruction, reference and bundled license byte-for-byte. Removal also passed on that local build. The subsequent public install locked c4190d8 and included LICENSE, SKILL.md and the discovery reference.
