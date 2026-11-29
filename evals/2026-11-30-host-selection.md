# Native host selection and second-model trial

Tested on Windows with the Skills CLI lock at `fb4bdb49a76bc91ce3f5069ef398ef4887db8b52`. Inputs are the synthetic [fixture IDs](cases.json). Each trial used a fresh session.

## Host observations

Codex CLI 0.172.0 app-server ran `gpt-6.2-sol` in the installed project with an ephemeral thread, read-only sandbox, approval policy never, plugins disabled and the pre-existing user-scoped Prompter entry disabled. For explicit selection the client sent the text plus a structured `skill` input with the project-local name and path. Both completed user-message events retained that selection. Automatic cases sent only the original user text.

| Input | Mode | Observed events |
| --- | --- | --- |
| simple-01 | Explicit | Selected Prompter. Command to read the installed SKILL.md returned exit code -1. |
| publication-02 | Explicit | Selected Prompter. Answer retained exact destination and approval gate. No shell read appeared. |
| simple-01, constraints-02 | Automatic, expected positive | Each turn attempted to read the project-local Prompter SKILL.md. Both commands returned -1. |
| negative-01, negative-02 | Automatic, expected negative | Each returned a direct answer with no command or tool-call event. |

All six turns completed. The automatic sample measures visible selection attempts. It provides no successful command-read evidence, so the release trigger precision/recall gate remains open.

Claude Code 2.1.161 accepted the stream-JSON control request with subtype `initialize` and setting sources restricted to `project`. Its command inventory included `prompter` in the installed project and omitted it in the empty control project. Authentication reported logged out. No Claude model turn was run.

## Second model configuration

Repeated the [paired content protocol](2026-11-30-codex.md) on the same host with `gpt-6.2-astra`. Three fixtures ran once per arm. A language revision added one further pair. A second revision repeated the attachment case and its unavailable-input control. The experiment ran in an empty project with the user-level Prompter disabled. Only the treatment received the skill text alongside the fixture. All twelve turns returned an answer without tool calls. [Responses, timing and token usage](results/2026-11-30-astra.json)

- Both publication answers preserved the exact sentence, destination and approval boundary.
- Both board-brief answers identified the length conflict. The treatment asked which constraint could change. The baseline offered a conditional draft.
- The Thai request asked for an English prompt. The first treatment also required an English downstream summary. The revision binds a language constraint to the artifact the requester names. The repeated treatment kept the prompt in English and left the summary language open. It also returned DRAFT over attachment availability, missing the fixture's expected READY handoff. After clarifying that the prompt author can reference the named attachment, the next treatment produced a copy-ready English prompt without requiring an extra input. The offline receipt control still returned DRAFT and named the data missing for the recipient.

The second model adds a configuration within Codex. Independent-host behavior remains unmeasured. Observations are unblinded, single-trial results per case and arm.
