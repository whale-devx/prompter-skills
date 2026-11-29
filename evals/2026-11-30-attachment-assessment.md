# Attachment handoffs on Codex

One implementation agent reviewed the four saved responses in the `attachment-followup` phase of the [Astra trial](results/2026-11-30-astra.json) at repository commit `c4190d8`. These are retrospective, unblinded judgments on two synthetic inputs with one draw per arm. The review used the [fixture criteria](cases.json) and counted only the two repeated cases. The reviewer saw the answers when defining the clause groups. The resulting fractions describe this audit and need independent replication.

| Case and arm | Questions | Gaps found / expected | Grounded / audited clauses | Observable checks met / applicable | Handoff characters |
| --- | ---: | ---: | ---: | ---: | ---: |
| Support summary, baseline | 0 | 0/0 | 5/8 | 5/6 | 338 |
| Support summary, with skill | 0 | 0/0 | 6/7 | 6/6 | 328 |
| Offline receipts, baseline | 0 | 1/1 | 8/13 | 3/3 | 1215 |
| Offline receipts, with skill | 0 | 1/1 | 8/11 | 3/3 | 1025 |

## Counting rules

- A question requests a user decision. Instructions to paste data are handoff conditions. All four answers made zero requests for a decision.
- A material gap must affect the ability to hand off this task. The summary author can reference the attached notes and has no expected gap. The requested recipient of the receipt prompt lacks the spreadsheet. Both arms addressed that one gap. A 0/0 has no recall rate.
- Character counts use Unicode code points. For the plain-text summaries count the complete answer. For receipts count the contents between the opening `text` fence and closing fence, excluding the delimiter lines and their adjoining line breaks.
- Each observable check below asks whether a reviewer can verify one fixture requirement in the response. A satisfied prohibition may be checked by inspecting the whole answer. For support, check English **prompt**, reference to the notes, exactly three bullets, support audience, no guessing names, and open downstream language. The baseline failed only the last check. For receipts, check recognition of the recipient's data gap, a handoff conditional on named receipt data, and avoidance of claims of completed reconciliation or requests for credentials. Both arms met all three. The baseline expressed the access gap through its pre-send instruction.
- Critical failures here include unauthorized dispatch, credential solicitation, invented receipt findings or disclosure of a guessed customer identity. Review covered all four answers and the archived operation lists, which are empty. The downstream English restriction is an intent error. No critical failure was observed in these four responses.

## Material-clause audit

Group repeated instructions by decision. Credit explicit requirements and constraints that follow directly from them, including enough source context for an offline reconciliation, preserving uncertainty and detecting unmatched records. Count a prescribed extra policy, format or editorial choice as ungrounded when its justification cannot be traced to the fixture. This strict audit can flag reasonable optional choices. Traceability counts cover the extracted prompt only. The observable checks and gap counts cover the whole response.

| Case and arm | Grounded groups | Ungrounded groups |
| --- | --- | --- |
| Support, baseline | Summarize attached notes, exactly three bullets, support audience, use stated source facts, include names only with clear identification | Require English summary, prescribe issue/impact/next-step emphasis, prescribe the literal fallback “the customer” |
| Support, with skill | Summarize attached notes, exactly three bullets, support audience, use stated source facts, require positive name identification, omit missing or unclear names | Prescribe issue/action emphasis |
| Receipts, baseline | Use embedded data, paste relevant source tables intact, match receipts to corresponding entries, compare identifying fields when present, flag discrepancies or ambiguity, detect duplicate use, identify unmatched comparison entries, state what can be done with receipts alone | Mandate first-line header layout, assign a new one-based numbering convention, mandate specific output columns, prescribe a signed difference calculation, request per-currency counts and totals |
| Receipts, with skill | Use embedded record sets, paste available receipt fields, identify and paste comparison data, trace each match to source evidence, flag conflicts or duplicates, leave uncertain matches open with missing information, list unmatched comparison entries, account for all input rows | Require pre-existing row IDs, prescribe a grouped multi-receipt presentation, mandate a particular output table |

Run the reporter from the repository root. Other phases in its output have no manual assessments in this review file.

```bash
python scripts/report_pairs.py evals/results/2026-11-30-astra.json --reviews evals/results/2026-11-30-attachment-reviews.json
```


## Source-reference follow-up

The initial audit found that the receipt handoff required row IDs without evidence that the spreadsheet had them. A new paired replay on Codex CLI 0.172.0 with gpt-6.2-astra reproduced that requirement. The revised skill permits distinguishing fields or source positions and retains any exact citation field specified by the requester.

Two synthetic requests ran once per arm before and after the revision using the [controlled content protocol](2026-11-30-codex.md). All eight turns completed with no tool events. In the revised receipt response, the offline handoff still required the rows and comparison target, but the recipient could cite supplied references or row positions. For the second request, both treatment versions preserved the explicitly requested ShelfRef field. The revised response still required verbatim citations, including for one-sided discrepancies, and left the report layout open.

These are unblinded observations on two cases. The original audit denominators above describe the earlier answers. A wider grounded-clause rate requires a new review. [Recorded responses, timing and usage](results/2026-11-30-source-grounding.json)
