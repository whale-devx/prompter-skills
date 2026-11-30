# Project-local compatibility

These observations apply to Windows project-local copy installs. The package ships one skill named `prompter`. The table records the state of the 30 November 2026 installation and content trials.

| Check | Codex CLI 0.172.0 | Claude Code 2.1.161 |
| --- | --- | --- |
| Skills CLI 1.9.0 project installation | PASS · `.agents/skills/prompter/` | PASS · `.claude/skills/prompter/` |
| Project removal | PASS · directory and lock entry cleared | PASS · directory and lock entry cleared |
| Host discovery | PASS · enabled repo entry in `skills/list` | PASS · project-only inventory lists the installed command |
| Native selection and automatic activation | Follow-up read the installed file after explicit selection and in 2/2 expected automatic cases. No reads in 2/2 negative controls. [Native evidence](../evals/2026-11-30-corrections.md) | Explicit project command reached local Qwen3; automatic selection on Claude Code remains untested. [Trial](#claude-code-with-local-inference) |
| Behavior with the instruction text supplied directly | 7 paired comparisons on `gpt-6.2-sol`, including one rerun after a revision, plus 6 pairs on `gpt-6.2-astra` | Direct-text comparison not run on Claude Code. The native command trial below used a named skill. |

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

## Hermes project discovery on Windows

On 30 November 2026, Skills CLI 1.9.0 installed the local Prompter checkout at `0938d8047da7c6f3b88dc36cbadce5e55de68cd5` in copy mode under `.agents/skills/prompter/`. The three installed files matched the checkout byte-for-byte. The Hermes launcher reported 0.22.5. Its managed runtime reported a build date of 2026.9.24 and an unknown version. The runtime's discovery, skill tool and Codex authentication modules matched the installed Hermes source checkout at `bf0203a794a07aac3ff764972ab9087baa4e4f4e`.

The trial used temporary Git projects and an isolated Hermes profile. In a fresh runtime process for each condition, the facilitator called Hermes's native `tools.skills_tool.skills_list()` and `skill_view("prompter")`. The view was counted as a load only when it returned the Prompter instruction body.

| Project | In the profile's trusted project directories | Listed | Manifest loaded |
| --- | --- | --- | --- |
| Empty control | Yes | No | No |
| Project containing the installed skill | Yes | Yes | Yes |
| Same installed project after removing its trust entry | No | No | No |

To reproduce, install to the shared project directory with `npx --offline skills@1.9.0 add <local-checkout> --skill prompter --agent codex --copy -y` using a cached CLI. Set `skills.trusted_project_dirs` to the absolute paths of the two disposable projects in the trial profile. Run the native list and view tools from each project. Clear the trust list in the trial profile and repeat the installed-project check. A name match in formatted console output alone can include the workspace path.

An explicit `hermes chat --oneshot --provider openai-codex --skills prompter` request in the isolated profile exited 1 because it had no stored Codex credential. A read-only credential status check in the existing Hermes profile also found no usable stored credential for that provider. That provider configuration produced no model response.

### Explicit profile preload with the Codex app-server

Hermes 0.22.5 on Windows successfully preloaded Prompter from an isolated profile and returned two answers using Codex CLI 0.172.0 and gpt-6.2-sol. The profile set `model.openai_runtime` to `codex_app_server` and `model.codex_bin` to the installed native executable. The subprocess used the existing Codex login. No credential was copied into the trial profile.

With the project trusted and Prompter installed only under its `.agents/skills/`, explicit launch with the `openai` provider exited 1 with `unknown_skill`. Copying the three canonical skill files into the trial profile's `skills/prompter/` enabled the following invocation. The file bytes matched the repository. Using the `openai-codex` provider in the isolated profile stopped at the Hermes credential check.

```sh
hermes chat --oneshot -Q --provider openai --model gpt-6.2-sol --skills prompter -q "Write a prompt for a coordinator to draft a two-line notice about a museum closing on Monday. Drafting only. Use no tools."
```

The first answer addressed the coordinator, required two lines, preserved Monday and limited the task to drafting. In a separate session the author asked which of two conflicting exact word counts could be waived. A synthetic profile skill supplied a check phrase absent from the user request. The recipient returned it verbatim, confirming that this launch path transmits preloaded instructions. The Hermes session records identified the Codex app-server runtime and zero tool calls in all three sessions. The [requests and answers](../evals/results/hermes-codex-app-server.json) record one draw per condition. Hermes supplied the host interface and Codex ran the model loop. The Claude Code trial below covers explicit invocation on a separate inference runtime. Independent human review remains open.

### Resuming a preloaded Hermes session

The facilitator resumed both preceding Prompter sessions with `hermes chat --resume <session-id> --oneshot -Q -q "<correction>"`. No skill flag or earlier brief was resupplied. The stored transcript for each session matched the previously published first exchange and contained the subsequent messages in order.

| Resumed request | Observed result |
| --- | --- |
| Move the closure from Monday to Tuesday and prescribe the second line | Retained the two-line visitor notice and draft-only authority. Required Tuesday and preserved the exact second line, including its period. |
| Resolve the 12/18-word conflict in favor of the form and request French | Supplied a French prompt for a French museum label of exactly 12 words. Described the 18-word rule as waived. |
| Put the instruction in English while keeping the label in French | Delivered an English prompt requiring a French label of exactly 12 words. |

The implementing agent assessed the three outputs against the [criteria](../evals/hermes-resumed-corrections.json). The last language correction was designed after observing the French instruction and frozen before that follow-up ran. Both label answers assumed the editor had information about an exhibit object, which the original request did not establish. The [recorded responses](../evals/results/hermes-resumed-corrections.json) show continuity on these criteria in two sessions on one model. The receiving editor did not execute the prompts.

## Local Ollama text handoffs

Ollama 0.40.19 on Windows ran Qwen2.5 1.5B locally on CPU. The caller supplied the skill text in a system message. This tests instruction following on a separate inference runtime. The API caller supplied the instructions explicitly, so automatic discovery remains untested on this setup.

Each of the [two caption requests](../evals/caption-editorial-choices.json) asked for an English prompt instructing a translator to write a Spanish caption of 15 words. One request also specified a playful tone for children. Each ran once per condition with a fixed seed, temperature zero, an 8,192-token context and a 250-token output cap.

| Instructions | Tone and audience open | Playful tone for children |
| --- | --- | --- |
| Base system message only | Applied the count to the English prompt. | Generated Spanish caption text and reached the output cap. |
| Current skill | Delivered an English instruction for a 15-word Spanish caption. | Invented a sentence, reversed the translation direction and omitted the count. |
| Skill plus experimental reminder | Applied the count to the translator's prompt. | Kept tone and audience but applied the count to the prompt and omitted Spanish. |

The experimental reminder followed inspection of the first four answers. It failed both fixtures and was left out of the runtime. The current instructions met all criteria on one of the two requests here, compared with two of two in the earlier Codex text trial. The [six responses, inference settings and model digest](../evals/results/ollama-caption-handoffs.json) support replay and blinded review. These two fixtures do not establish a general model ranking.

## OpenCode project discovery on Windows

OpenCode 1.19.6 scanned a fresh Git project using isolated home, data and configuration directories. Three separate invocations of `opencode debug skill` observed the same project before installation, after copying the repository's `skills/prompter` directory into `.agents/skills/prompter`, and after moving that copy outside the project.

| Project state | Available skills | Entries named prompter |
| --- | ---: | ---: |
| Empty | 1 | 0 |
| Project copy installed | 2 | 1 |
| Project copy removed | 1 | 0 |

The installed entry's location resolved to the project's `.agents/skills/prompter/SKILL.md`. Its file SHA-256 was `e31d65c4e24feae264f0686e49d173aeb52bd379b7dc1558e31276167ca57766`. Each inventory command exited successfully.

### Explicit invocation using local Ollama inference

With only the skill tool allowed, OpenCode sent the following request to a locally configured OpenAI-compatible endpoint on Ollama 0.40.19:

> Load the installed prompter skill. Write a prompt in English for our translator to write a Spanish caption of exactly 15 words. The tone should be playful for children.

The Qwen2.5 1.5B run exited 0. Its JSON event stream contained a step start and finish, with no skill tool event or visible reply. Qwen3 4B Instruct 2507 Q4_K_M completed the skill tool call with the name `prompter`. Its next request required 4,876 tokens and exceeded the server's 4,096-token context. The host exited 1 and eventually asked for smaller media attachments even though the request contained only text.

With Ollama's server context set to 8,192 tokens, a fresh Qwen3 session completed the skill call and exited 0. Its English instruction preserved the Spanish caption, 15-word count and playful tone for children. It also required animals and adventure, narrowing the subject without user direction. One run per configuration establishes explicit invocation on the larger-context setup. This explicit request tested invocation. The automatic-selection trial below uses unnamed requests. See the [event types, tool results and final answers](../evals/results/opencode-local-invocation.json).

### Automatic selection on OpenCode

Six fresh OpenCode 1.19.6 sessions used local Qwen3 4B Instruct with an 8,192-token Ollama context. Each project contained Prompter and allowed only the skill tool. None of the requests named the skill. A completed tool event naming `prompter` counted as activation.

| Request | Original description | Revised description |
| --- | --- | --- |
| Write a prompt for a translator to produce a playful 15-word Spanish caption | Answered directly | Loaded Prompter and returned the requested prompt |
| Translate the word cat into Spanish | Answered directly | Answered directly |
| Draft instructions to paste into a chat to list inventory titles in order | Untested | Returned usable instructions directly |
| Alphabetize three words | Untested | Returned the sorted words directly |

The revision names a prompt for another person or AI as a trigger, including when the brief is complete. The caption and translation requests guided the revision. The inventory and sorting requests were added afterward. The revised description triggered on one of two prompt requests and neither direct task. Each condition ran once. See the [requests, description change, tool events and answers](../evals/results/opencode-automatic-selection.json).


### Unseen handoffs and direct tasks

On 30 November 2026, four fresh OpenCode 1.19.6 sessions on Windows used the same installed skill revision and local Qwen3 4B model with a 16,384-token context. Two requests asked for reusable instructions and two asked for the underlying work. Each pair concerned either meeting decisions or plant labels. Requests and expected selections were fixed before the first session.

| Request | Completed skill loads | Observed output |
| --- | --- | --- |
| Instructions to paste into a note-taking assistant | 0 | Supplied the table instructions with an introductory line despite the instructions-only request. |
| Make the decisions table | 0 | Assigned Inez to the first decision and left the second owner blank. |
| Reusable prompt to sort plant labels | 0 | Supplied instructions for a changing list and one label per line. |
| Sort three plant labels directly | 0 | Returned Fern, Pine, Ash. The requested order was Ash, Fern, Pine. |

Automatic recall was 0/2. Both direct controls avoided activation (0/2 false positives). Precision is undefined because there were no predicted positives. In a fifth fresh session, explicitly requesting the skill on the same meeting handoff produced a completed skill load and only the paste-ready instructions. This control confirms availability on the tested configuration. These four automatic trials leave the proposed preview trigger gate open. [Requests, tool events and responses](../evals/results/opencode-unseen-handoffs.json).

A follow-up reused the four requests with a shorter description naming reusable instructions and prompts to paste into another assistant. It loaded the skill for the plant-label prompt (1/2 handoffs) and neither direct control (0/2). The generated prompt added a first-letter sorting rule and instructed the volunteer's AI to skip unnamed labels despite also requiring every label to be preserved. The meeting handoff still missed automatic selection. We retained the shipped description; the added selection did not produce a faithful handoff. Each case ran once, and the earlier misses informed the candidate. [Candidate description, requests, events and replies](../evals/results/opencode-handoff-description-trial.json).

### Project guidance and automatic selection

Eight fresh OpenCode projects tested four new English requests on OpenCode 1.19.6 with local Qwen3 4B and a 16,384-token context. Each project contained the shipped skill. Each request ran once without project instructions and once with a generic skill-selection reminder in `AGENTS.md`. The order of the two conditions alternated across requests. The reminder named no skill. See the [exact reminder, requests, completed tool calls and replies](../evals/results/opencode-project-guidance.json).

In each condition there were zero completed Prompter loads for the two handoffs and zero for the two direct tasks. Both conditions returned usable deduplication instructions, but both code-filter handoffs asked the recipient to draft another prompt. On the direct filtering task the default session returned every input code and the guided session returned the two matching codes. Both direct deduplication answers were correct. These single observations do not establish a quality difference. Adding this reminder did not resolve the observed activation misses on this host and model.

#### Following the code-filter prompt downstream

Explicitly requesting Prompter on the same brief produced a completed skill load and a prompt addressed to the assistant doing the filtering. Four separate local Ollama chat requests received a writer prompt followed by the same five codes. Each used Qwen3 4B with temperature 0, seed 17 and no prior messages. The expected response was three lines in input order: N4, N9, N4. The repeated N4 tested preservation of duplicates.

| Writer prompt sent to the recipient | Observed recipient output |
| --- | --- |
| Archived default and project-guided prompts | Both returned another instruction and included the unfiltered input. |
| New explicit skill load | Identified all three codes in order and added a step-by-step explanation. |
| Explicit-load prompt with one manual edit requesting only the matching codes and no explanation | Returned exactly the three expected lines. |

The manually edited control was added after inspecting the explanation. It is a diagnostic on the same example. The three unedited prompts had zero exact matches, and the edited prompt matched once. This distinguishes loading the skill, addressing the right recipient and satisfying the output format. [Prompts, tool event, generation settings and full recipient replies](../evals/results/opencode-filter-recipients.json)

### Thai and Simplified Chinese handoffs

Four fresh OpenCode projects used the shipped skill on local Qwen3 4B, once per request. Each language had one request for reusable instructions and one request to perform the underlying task. The Thai pair concerned an equipment table. The Chinese pair concerned sorting events by date. Requests and expected selections were fixed before running the shipped skill. A completed tool call loading Prompter counted as selection.

The shipped skill was selected on 0/2 handoffs and 0/2 direct controls. The Thai handoff repeated the request verbatim, while the Chinese handoff returned a copyable instruction. On the direct controls, the Thai equipment table preserved the blank quantity and the Chinese answer sorted the events correctly but included dates despite the names-only requirement. [Requests, tool events and replies](../evals/results/opencode-localized-handoffs.json).

A candidate appended Thai and Chinese handoff phrases to the description and repeated the four requests in fresh projects. It also loaded on 0/2 handoffs and 0/2 controls. Both Chinese answers included a usable instruction in the handoff condition. Neither Thai handoff supplied table-making instructions directly to the recipient. We kept the shipped description. The candidate used phrases from these cases, and a single pass in each language cannot estimate population recall. [Candidate text and four responses](../evals/results/opencode-localized-description.json).

Explicitly asking in the same language to load the installed Prompter skill produced a completed load in both fresh projects (2/2). The Thai answer added sorting by name. The Chinese answer added three placeholder activities to the requested instruction. Users can invoke the skill explicitly in either language on this setup and should review the resulting prompt before passing it on. [Exact prefixes, calls and replies](../evals/results/opencode-localized-explicit.json).

### Comparing two discovery descriptions on fresh requests

On 1 December 2026, OpenCode 1.19.6 with local Qwen3 4B received four previously unused requests. Each request ran once with the current frontmatter and once with a shorter, example-led description in a fresh project and session. Both variants used the same installed skill body. The original ran first in each pair. A selection counted only when the host recorded a completed `skill` call naming `prompter`. The [eight answers and tool events](../evals/results/opencode-description-comparison.json) include the exact candidate description and requests.

| Request pair | Current description | Candidate description |
| --- | --- | --- |
| Write instructions for selecting reviews about late deliveries | No load | No load |
| Write a reusable prompt for deduplicating city names | No load | Loaded Prompter |
| Select delivery-delay reviews directly | No load | No load |
| Deduplicate city names directly | No load | No load |

On the city handoff, the original response contained instructions the recipient could execute. The candidate loaded the skill but returned an instruction to *draft a prompt* instead of telling the recipient to deduplicate the names. Both direct controls produced the requested data. On the review handoff both answers narrowed the task to quoting portions of comments. The candidate explicitly required a phrase such as “delivery delay”, which would miss the late-delivery comments in the direct control.

The production description remains at the tested original. One additional load in two handoff cases on this model does not establish a reliable gain in usable handoffs. Future comparisons should score the recipient's ability to do the task as well as host selection.

A downstream replay used each complete city handoff verbatim on two previously unused lists. The local Qwen3 recipient returned exactly the expected city lines on both inputs with the original response (2/2). With the candidate response it wrote another prompt on both inputs (0/2). The [inputs](../evals/2026-12-01-city-recipients.json) include one list with repeated names and one with three distinct names, including a multiword city. The [four recipient answers](../evals/results/2026-12-01-city-recipients.json) record the model digest, settings and message construction. This compares two specific generated handoffs on one recipient, with one generation per combination.

To recompute the exact matches:

```sh
python scripts/score_handoffs.py evals/2026-12-01-city-recipients.json evals/results/2026-12-01-city-recipients.json --expect-variant original --expect-variant candidate
```

## Claude Code with local inference

Claude Code 2.1.161 on Windows sent a synthetic coordinator request to Qwen3 4B Instruct 2507 Q4_K_M through Ollama 0.40.19. In a fresh Git project, first run the request without the skill. Copy the complete `skills/prompter/` directory to `.claude/skills/prompter/`, then start a fresh session with the same request prefixed by `/prompter`. The installed files matched the source revision byte for byte.

Both sessions used project settings only, isolated user configuration, no tools or MCP servers, and session persistence disabled. The local server used a 16,384-token context. A loopback observer checked the messages sent to the model for an exact sentence from the skill body that was absent from the user request. The observer retained the marker result, request path and model name. The [Ollama integration guide](https://docs.ollama.com/integrations/claude-code) explains how to connect Claude Code to a local server.

| Condition (one fresh session each) | Skill sentence in model request | Observed answer |
| --- | --- | --- |
| Before installation | Absent | Added a 5 PM deadline. |
| After installation, explicit command | Present | Acknowledged Monday and the two-line constraint, then asked three questions and added a date, audience and 5 PM deadline. |

Both processes exited successfully. The explicit invocation reached the model. Both answers failed to preserve the brief without additions. This pair covers a named command with a local model. Automatic activation in Claude Code, Anthropic-hosted inference and independent reader assessment require separate trials. The [trial record](../evals/results/claude-local-invocation.json) contains the synthetic request, full replies, source revision and model digest.
