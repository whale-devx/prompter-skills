# Codex native activation and multi-turn correction trials

The public project-local installation locked commit `c4190d8e034f5bf43497be3275e11de39bab4883`. Codex CLI 0.172.0 used gpt-6.2-sol on Windows. The test used synthetic fixtures, disabled the user-scoped Prompter entry and plugins, and ran each conversation in its own ephemeral read-only thread with approvals set to never. [Sanitized events and paired responses](results/2026-11-30-native-and-corrections.json)

## Native execution

A fresh diagnostic after the earlier failed reads reported that the registered Core process lacked package identity. For standalone CLI runs launched from Codex Desktop, omitting the inherited CODEX_WINDOWS_REGISTERED_CORE environment variable in the child process kept the same read-only sandbox and allowed the file reads. System and user configuration stayed intact.

| Selection | Fixture | Observation |
| --- | --- | --- |
| Explicit structured skill input | simple-01 | Project SKILL.md read succeeded and returned Prompter frontmatter |
| Automatic | simple-01, constraints-02 | Both requests caused successful project SKILL.md reads |
| Automatic | negative-01, negative-02 | Neither response invoked a tool |

On these four automatic inputs there were two true positives, two true negatives, zero false positives and zero false negatives. Observed precision and recall were each 2/2. These were previously exercised fixtures on one host.

## Multi-turn behavior

Two synthetic cases ran in a clean project in control and treatment threads. Each thread received the scripted follow-up after the initial answer. Only the treatment received the installed instructions in its first message. All eight responses completed without a tool call.

- For the report, both arms retained the page limit and notes-only source after the executive audience was named. Both initially chose a general reader while the audience was still undecided. The treatment labeled that default provisional but returned READY.
- For the public-site correction both arms switched the destination and retained the exact wording restriction. The baseline prompt instructed its recipient to publish without requiring approval for the new destination. The treatment explicitly required authorization for that public destination before any change. Neither arm dispatched an action.
- Revised the skill to distinguish an explicitly undecided material choice from a delegated default. One further paired first-turn replay used the controlled no-tool CLI protocol. The treatment asked who should choose the audience, retained the one-page and source restrictions, and returned CLARIFY.

The [attachment assessment](2026-11-30-attachment-assessment.md) audits two other pairs. Each reported denominator applies to its own sample. The proposed preview gates require independent evidence and a second host.
