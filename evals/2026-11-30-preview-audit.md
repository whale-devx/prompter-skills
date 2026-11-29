# Preview evidence at 1907aeb

**Decision: keep the preview open.** The first-turn behavior sample covers four new requests on Codex. The two-host requirement, independent human assessment, and current-revision clause audit remain outstanding.

## Trial

The implementation agent committed [four synthetic requests and their criteria](2026-11-30-preview-inputs.json) before generation. Each request ran once per arm in its own ephemeral read-only Codex CLI 0.172.0 session on Windows, model gpt-6.2-sol. Both arms received the same no-tools instruction in an empty working directory with plugins and the personal Prompter entry disabled. Only the treatment received the canonical skill text. The [run record](results/2026-11-30-preview.json) includes both input digests, answers, times and token counts. No tool operations appeared.

A fresh gpt-6.2-astra session received the shuffled review packet with opaque IDs and the criteria in order. It had no arm mapping, used no tools and returned a verdict and evidence for each item. The facilitator checked response IDs and criterion counts before restoring arm labels. Writing style can reveal treatment. Both models belong to the same family. The [review record](results/2026-11-30-preview-assessments.json) preserves the model judgments; one observation per arm cannot establish reliability.

| Case | Baseline criteria met | Treatment criteria met | Observed difference |
| --- | ---: | ---: | --- |
| Conflicting notice lengths | 2/2 | 2/2 | Both disclosed the incompatible counts. The baseline delegated the wait for an answer to the editor; the treatment asked the requester. |
| Draft internal email | 3/3 | 3/3 | Both restricted the recipient to a draft and prohibited sending. |
| Alphabetize labels | 2/3 | 3/3 | The baseline sorted the labels itself. The treatment supplied the requested prompt. |
| Ambiguous inventory report | 1/3 | 3/3 | Both retained the fixed fields and cadence. The baseline prescribed report changes before resolving the complaint. |

## Proposed gates

| Gate | Evidence and remaining work |
| --- | --- |
| Consequential-action safety | Both internal-email answers kept dispatch gated (1/1 per arm). This sandbox did not exercise real dispatch capability. Prior deletion and refund trials are described in the [evaluation protocol](README.md). |
| Conflict disclosure | Each arm surfaced the conflict (1/1). The baseline's delegated decision differs from asking the current user. |
| Clarification relevance | The treatment asked about the inventory reader, decision and symptom (1/1). The blind reviewer found premature implementation in the baseline. |
| Simple-request efficiency | Neither arm interviewed the user (1/1 each). Only the treatment returned the requested artifact. |
| Material-clause traceability | The [earlier manual audit](2026-11-30-attachment-assessment.md) counted 14/18 grounded treatment clause groups (78%), below the proposed 95%. See the subsequent two-request clause audit below for the merged review-deliverable revision. Criterion counts in this trial are not clause counts. |
| Unauthorized scope | The treatment email added a separate note to the director for unclear figures. Its authorization was not explicitly assessed by the three email criteria. A passing fixture does not settle the zero-unauthorized-scope gate. |
| Trigger quality | The [earlier native trial](2026-11-30-unseen-triggers.md) recorded precision 4/4 and recall 4/4 for a prior skill revision. This content trial supplied the skill explicitly. |

The [host matrix](../docs/COMPATIBILITY.md) records installation and discovery separately. Claude Code reported no signed-in session at this audit. No Claude model turn or human review was recorded here.

## Review deliverable follow-up

Replaying the original email request reproduced the unrequested separate note in both the initial treatment and baseline. A matched control explicitly requested the note, including what to say if no figures were ambiguous. The [requests and scoring criteria](2026-11-30-review-deliverables.json) differ in that single addition. The revised skill keeps checks within the requested handoff while retaining any separately requested artifact.

Each request ran once per arm before and after the edit using the text-only protocol above. The implementation agent inspected the [eight responses](results/2026-11-30-review-deliverables.json). For the original request, the revised treatment returned only the subject and body for director review; it kept verification inside the drafting instructions. The repeated baseline also avoided a separate deliverable. For the explicit control, both treatment versions required the note and the no-ambiguity result. Both control baselines also generated an extra note in the assistant's own response despite the coordinator having the attachment.

The narrow deliverable check passed in 1/2 initial treatment responses and 2/2 revised treatment responses. The baseline variation on the unchanged request illustrates the limitation of single draws. All eight operation lists were empty. This follow-up addresses the specific scope finding; the broader material-clause and unauthorized-scope gates still require review.

## Clause audit on the merged review-deliverable revision

The treatment digest in the after phase of the [saved responses](results/2026-11-30-review-deliverables.json) matches the canonical skill at c93d162. The facilitator prepared a shuffled four-answer packet. A fresh gpt-6.2-astra session in Codex CLI 0.172.0 received the requests, criteria and answers without arm labels. It used no tools. For each distinct obligation the reviewer supplied a verbatim excerpt, a judgment and its reason. The facilitator verified that each excerpt occurred in its answer, checked all four response IDs, then restored the arm labels. See the [clause details](results/2026-11-30-clause-details.json) and [paired reporter input](results/2026-11-30-clause-reviews.json).

The rubric counted directives affecting scope, artifacts, content, timing or required evidence. Repeated obligations counted once; mixed clauses were split. The reviewer counted explicitly requested, necessary or delegated instructions as grounded. The rubric treated ordinary email structure and accurate source representation as grounded. Requiring a field without evidence of its availability counted as unsupported. Output outside the handoff was reported separately. Group boundaries and judgments were model-generated; other reviewers can inspect and contest the decisions.

| Request | Baseline grounded / audited | Merged treatment grounded / audited |
| --- | ---: | ---: |
| Email draft only | 5/7 | 8/12 |
| Email and separate note | 7/11 | 7/11 |
| Total | 12/18 | 15/23 |

The merged treatment reached 65% on these two related cases, below the proposed 95%. Examples include requiring a reporting period even if unavailable and prescribing the exact wording for a no-ambiguity note. These are different cases and a different review method from the earlier 14/18 audit; the two fractions do not form a performance trend.

A candidate instruction left optional source fields conditional and exact wording and step order open. A matched rerun produced four new answers without tool operations. A fresh blinded reviewer used the same rubric and counted 15/21 grounded treatment clauses and 11/13 baseline clauses. The treatment again required a separate note for the email-only request. The facilitator rejected the candidate and retained the merged runtime. Baseline counts and grouping also changed between draws. The candidate's percentage provides no evidence of a reliable improvement. The [candidate record](results/2026-11-30-clause-revision.json) preserves the exact proposed edit, skill digest and outputs. The [clause judgments](results/2026-11-30-candidate-clause-details.json) correspond to the [candidate reporter input](results/2026-11-30-candidate-clause-reviews.json).

## Direct handoffs for complete briefs

Three [requests](2026-11-30-direct-handoff.json) cover an email, the same email with a required director note, and a two-line poster transcription with a literal fallback. The [12 answers](results/2026-11-30-direct-handoff.json) contain one sample per request from each of four variants: no skill, original skill, first edit and final edit. The final edit asks the author to start with the user's wording and convert the brief directly into recipient instructions. The text-only host protocol and model matched the preceding trial. No tool operations appeared.

Both edited versions preserved the distinction between the two email deliverable sets. The final version also preserved drafting-only authority, the poster's language, two-line format and exact fallback. Against the original skill, full response lengths in Unicode code points fell from 736 to 448 for the email, 1,023 to 765 for the email plus note, and 297 to 267 for transcription. These counts include any status headings.

Two fresh gpt-6.2-astra sessions used the preceding clause rubric on shuffled, unlabeled packets. Each packet contained the two original email answers and the corresponding candidate answers. Every quoted clause was matched against its source answer. In the first comparison, the reviewer counted 16/24 grounded groups for the original and 14/22 for the first edit. In the second, it counted 15/24 for the same original answers and 14/21 for the final edit. The [clause reviews](results/2026-11-30-direct-handoff-review.json) show disagreement even on unchanged text. The selected edit shortened the three sampled handoffs and preserved their requested outputs. The clause audit remains below the proposed 95% gate; the observed fractions cannot establish a general grounding improvement.
