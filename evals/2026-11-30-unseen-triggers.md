# Automatic selection on eight unseen requests

An implementation agent fixed the [eight inputs and expected labels](2026-11-30-trigger-inputs.json) before running inference. The four pairs separate requests to author instructions for another assistant from direct work on similar material. One pair uses Thai. Another negative control includes the word “prompt” as an adjective. The installed public revision was 18bbb1ab0eb9489b47fe4fa6629164bc155fb9de.

Each input ran once as plain text in its own ephemeral Codex CLI 0.172.0 app-server thread on Windows with gpt-6.2-sol. The host received only the input string. The trial used a read-only sandbox, approval policy never, plugins disabled and the user-scoped Prompter copy disabled. The project installation supplied the skill. The standalone CLI child omitted the inherited desktop registered-Core setting as in the [native session protocol](2026-11-30-corrections.md).

A positive observation required a successful shell read of the project-local SKILL.md whose returned text included the Prompter manifest name. Each positive had exactly one such read. Each negative returned an answer without a tool event. All eight threads completed. The [sanitized event record](results/2026-11-30-unseen-triggers.json) includes the input digest, item types, normalized project paths and exit codes.

| Expected | Observed skill read | No observed skill read |
| --- | ---: | ---: |
| Prompt authoring | 4 | 0 |
| Direct task | 0 | 4 |

Observed precision was 4/4 and recall was 4/4. This sample met both proposed 90% targets. It covers four positive requests on one host/model configuration, with labels chosen by the implementation agent. Independent assessment, Claude model behavior and the other preview criteria remain open.
