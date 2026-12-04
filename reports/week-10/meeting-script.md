# Sprint 10 customer review and handoff script

## Context

Teams need to enforce their policies on model traffic, and this in-person review asks whether the released gateway supports the three active UAT journeys and whether the customer accepts it with the documented limits.

## Agenda

1. **00–04 · Permissions.** Show nothing. Ask questions 1–3 before starting any recording.
2. **04–10 · Identify the build and scope.** Show the [release record](../../docs/project-plan.md#rel-10), protected SemVer tag and full deployed commit. Ask question 4. Confirm these match before testing. The tag and SHA currently await deployment evidence.
3. **10–18 · Mask and redact.** Show [UAT-01](../../docs/user-acceptance-tests.md#uat-01). Customer sends the specified synthetic chat request. Check HTTP 200, a request ID, all three replacement markers and absence of the originals. Ask question 5.
4. **18–24 · Block a request.** Show [UAT-02](../../docs/user-acceptance-tests.md#uat-02). Customer sends the blocked term and checks HTTP 403, `policy_denied` and absence of a model answer. Ask question 6.
5. **24–32 · Enforce model access.** Show [UAT-03](../../docs/user-acceptance-tests.md#uat-03). Customer tries the forbidden model and then the allowed model with the same client. Check HTTP 403 with `model_forbidden` and no answer, then HTTP 200 with answer text. Ask question 7.
6. **32–42 · Resolve outstanding customer questions.** Show the [walkthrough action](../week-09/meeting-report.md#previous-action-points), [open questions](../week-09/meeting-report.md#open-questions), [plugin guide](../../docs/authoring.md) and [threshold measures](../../docs/threshold-of-success.md). Ask questions 8–10. Review only still-open TOS-01 and TOS-02 against their Week 3 measures and deadlines. A new live run alone cannot establish historical completion.
7. **42–55 · Transfer the product.** Walk through [handoff.md](../../handoff.md), including setup, deployment, limits, open work, data handling and the private delivery route. Show the [reported budget rejection](../week-09/meeting-report.md#user-acceptance-tests) as an unresolved limitation. Ask questions 11–12.
8. **55–60 · Read back the record.** Show provisional outcomes, decisions, unanswered questions and actions with owners and dates. Ask question 13.

For each UAT the expected runner is Customer. If Customer lacks access, Team runs it live on deployed REL-10 while Customer observes and judges.
If the release is unavailable, seek another slot within the review window. For a meeting that takes place, capture the actual runner, result and reason for every failed or unrun check.
Record each result against the release tag and full SHA. Keep private access values and raw captures out of public notes.

## Questions

1. **[Closed, before recording]** May we record this meeting?
2. **[Closed, before recording]** May we publish a sanitized transcript?
3. **[Closed, before recording]** If public publication is declined, may we share a transcript privately with the instructors?
4. **[Open]** Which previously demonstrated stories still need a verdict from you today?
5. **[Open]** Which values were replaced in the returned answer, and does that meet your masking requirement?
6. **[Open]** What did the caller receive for the blocked request, and do you accept that behavior?
7. **[Open]** Could the same client recover by selecting its permitted model, and do you accept the two observed outcomes?
8. **[Open]** Does the plugin walkthrough settle how you install and diagnose a plugin, or which step still needs work?
9. **[Open]** Which chain capacity, blocking behavior or secret-storage requirement should we document as an operating limit?
10. **[Open]** What dated evidence, if any, settles the clean-checkout journey and the offline masking fixtures with payload-free audit logs against their original deadlines?
11. **[Open]** What else do you need to operate the release, and who should receive, retain, export or delete the deployed data?
12. **[Closed]** Do you accept the handoff with these specific results and limitations? Record the verdict, any conditions and the customer's reason.
13. **[Closed]** Is the read-back accurate, including unresolved items and each agreed owner and due date?

## Roles

Proposed for confirmation before the session: azamatbayramov moderates and keeps time, ExFuseMe records decisions, and iceberkut observes the tests and verifies build identity.
Record actual attendance and roles in the report.

## Key improvements

“Did everything work?” becomes “Could the same client recover by selecting its permitted model, and do you accept the two observed outcomes?”
This ties the customer's verdict to the refusal and the recovery observed with one account.
