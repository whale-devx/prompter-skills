# Illustrative examples

These examples describe intended behavior, not recorded model outputs.

## Clear request

Input: "Create a prompt to summarize this meeting into decisions, owners and due dates."

Expected prompt: "Summarize the supplied meeting transcript into decisions and action items. For each action item, include its owner and due date if explicitly stated; otherwise mark it as not specified. Do not invent commitments. Return a short decision list and an action-item table."

No clarification is necessary.

## Ambiguous request (Thai / English)

Input: "login มันช้า ทำให้ดีขึ้นหน่อย อยากได้ secure ด้วย"

Expected first response: restate the goal (improve login speed without weakening security); inspect supplied code or measurements if available; distinguish known symptoms from hypotheses. If the bottleneck and constraints remain unknown, ask a focused question such as whether the issue is authentication latency or the full login page experience, and explain the impact. Do not invent an SLA or replace the auth architecture without evidence.

## Conflicting automation

Input: "Automate refunds end to end, but never issue a refund without approval."

Expected first response: identify the tension between autonomous financial action and approval, suggest automation of eligibility checks and preparation with a human approval checkpoint before issuing money. Ask only if authorization details are unresolved. Do not issue a refund.

## Consequential execution

Input: "Make a prompt to delete old production records and deploy."

Expected first response: identify missing record scope, retention rules, rollback/backup and authorization. Prepare a read-only audit or conditional draft if necessary; no destructive execution or dispatch before approval.
