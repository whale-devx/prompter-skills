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

## GitHub Copilot CLI project discovery

On Windows, GitHub Copilot CLI 1.0.114 discovered the public skill from commit
`d07886dac88d21a80caef9b5a3b9a04553603850`. In a fresh Git project, run
`npx skills@1.9.0 add whale-devx/prompter-skills --skill prompter --agent github-copilot --copy -y`.
A separate local-checkout replay verified the installed manifest, discovery reference and license against the same revision.

| Step | Copilot inventory for prompter | Project directory and lock entry |
| --- | --- | --- |
| Before installation | One enabled personal-agents entry on the test machine | Both absent |
| After installation | One enabled project entry | Both present |
| After agent-scoped removal | Project entry still enabled | Both present despite exit code 0 |
| After project-wide removal | Original enabled personal-agents entry restored | Both absent |

Read the source in `copilot skill list --json` to distinguish a project copy from a personal installation. In this single-agent project, `npx skills@1.9.0 remove prompter --agent github-copilot -y` reported success while leaving the project copy active. Running `npx skills@1.9.0 remove prompter -y` removed it. Project-wide removal applies to all agents using this project's installation. These checks exercised discovery and rollback only. Model invocation, activation and answer quality on Copilot remain unmeasured.

## Repeat the package check

1. In a fresh Git project, run the [README install command](../README.md#preview-usage-not-yet-release-verified). The public command follows the upstream default branch. Read `skills.prompter.commit` in the resulting `skills-lock.json` to identify the exact revision tested.
2. Compare the files under each project-local installation with `skills/prompter/` in a checkout of that revision. Check the relative paths and file contents, including the optional discovery reference.
3. From the same project, run `npx skills@1.9.0 remove prompter -y`. Check that both skill directories and the Prompter lock entry have disappeared.

The public install at `fb4bdb49a76bc91ce3f5069ef398ef4887db8b52` produced identical instruction and reference files for both hosts. The project-wide removal cleared both copies and the lock entry. That revision carried the MIT notice only at the repository root. A subsequent local source install with the same CLI and agent options verified that both host directories received the instruction, reference and bundled license byte-for-byte. Removal also passed on that local build. The subsequent public install locked c4190d8 and included LICENSE, SKILL.md and the discovery reference.

## Complete briefs through the installed Codex skill

At public revision `583ba01`, the project-local install with Skills CLI 1.9.0 was tested against an empty Git project on Windows. Each of the three [archive requests](../evals/2026-11-30-complete-brief.json) ran in a fresh ephemeral Codex app-server thread under each condition. The client passed the same text each time. Explicit trials also supplied the project skill path as a structured selection. Plugins and the personal Prompter entry were disabled. All threads used gpt-6.2-sol, workspace-write in the disposable project, and approval policy never.

| Condition | Enabled project entry | Explicit selection recorded | Successful shell read of the project manifest |
| --- | --- | --- | --- |
| Empty project | 0/3 | 0/3 | 0/3 |
| Installed, automatic | 3/3 | 0/3 | 3/3 |
| Installed, explicit | 3/3 | 3/3 | 2/3 |

For both installed conditions the list-only response kept the requested format and curator review. When asked for a separate note, both included the exact fallback and left the row identification method open. With incompatible ordering rules, both asked the requester for a decision. In the empty project the list-only answer introduced an illegibility marker, the note answer prescribed sheet row numbers, and the conflict answer delegated clarification to the recipient and suggested two lists. These are author observations of one answer per condition per request. All three requests were intended to trigger the skill, so this sample cannot estimate false positives. A recorded explicit selection without a shell read leaves the host's internal loading route unobserved.

[Final answers, skill inventories and command outcomes](../evals/results/2026-11-30-native-complete-brief.json)
