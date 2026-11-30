# Sprint 9 recorded demonstration report

## Metadata

- **Date:** 2026-11-30, when the reporting team member says the demonstration was recorded and sent.
- **Format:** An asynchronous local demonstration sent for review to the professor, per the owner's account, rather than the planned live, in-person Sprint 9 Review; Customer had previously allowed a recorded demonstration format.
- **Duration:** Not supplied with the owner's account.
- **Presenter:** The reporting team member; a GitHub username, Customer attendance and other team attendance are not established by the supplied account.
- **Presented:** The owner reports demonstrating the final feature checklist, explicitly confirms the three local UAT outcomes below, and reports that the budget control consistently returned a limit-exceeded result even with a large allowance.
- **Build:** Described by the owner as the latest local build; its exact commit, tag and image were not supplied.
- **Environment:** Local execution because the owner could not reach the university VM from outside the university network; this does not establish that the VM itself was unavailable or identify its deployed build.
- **Permission answers:** Customer's permission to record and send a demonstration is team-reported; separate permission answers about public transcript publication and private transcript sharing were not supplied, and no live permission-question exchange is claimed.
- **Recording:** The owner reports sending a Google Drive video to the professor for review; the professor's identity as Customer is not established, its private URL was not supplied for this record and instructor access has not been checked.
- **Transcript:** None supplied; no refusal by Customer is inferred.
- **Meeting script:** [The prepared Sprint 9 script](meeting-script.md) describes the proposed live Review, not a verified account of the recorded video's sequence or participants.
- **Evidence source:** The owner's 30 November account and explicit follow-up confirmation of the three request outcomes; the recording, raw request/response captures and private delivery receipt were not independently inspected for this report.

## Previous action points

The [Week 8 report](../week-08/README.md#deviations) records that its Customer Review did not take place, so there is no Week 8 meeting report or new Customer action list to reconstruct.

| Action | Outcome | Decision |
| --- | --- | --- |
| ["Record and show a walkthrough of adding a plugin."](../week-07/meeting-report.md#action-points) | The owner reports sending the final feature demonstration on 30 November, but detailed plugin-walkthrough evidence and Customer's response have not been supplied; validation of the original concern remains pending. | None. |
| ["Arrange the counted UT-01 sessions and deliver the results and QR-06 verdict with the Week 8 submission."](../week-07/meeting-report.md#action-points) | The [published Week 8 results](../../docs/usability-tests/ut-01/results.md) record three counted sessions and the [testing plan](../../docs/project-plan.md#quality-requirement-testing-plan) records QR-06 QRT-01 as Passes; this is published evidence, not a new Customer decision or a Moodle receipt. | None. |

No replacement due date or Customer agreement closing the outstanding walkthrough follow-up was supplied.

## Previous open questions

| Question | Answer | Decision |
| --- | --- | --- |
| ["Which demonstrated stories does Customer accept or reject?"](../week-07/meeting-report.md#previous-open-questions) | The owner reports no reply from the professor who received the recording; no Customer story verdict was supplied. | None. |
| ["Does the plugin-add walkthrough resolve Customer's remaining concern about how a developer installs and diagnoses a plugin?"](../week-07/meeting-report.md#open-questions) | The demonstration was sent, but no Customer response resolving the concern was supplied. | None. |
| ["What plugin-chain capacity, blocking behavior and secret-storage approach are required?"](../week-07/meeting-report.md#previous-open-questions) | No new Customer-selected workload, failure case or secret-storage decision was supplied; the operational questions remain open. | None. |

## Summary

- The owner recorded the demonstration locally and reports sending it to the professor for review on 30 November; this is evidence of a reported demonstration and delivery, not a live Customer Review or proof that Customer received the recording.
- The owner explicitly confirms the three local UAT outcomes as passing and reports success across the remaining feature checklist except for the budget control's repeated limit-exceeded result; its configuration, usage and underlying cause have not been established here.
- Neither an exact demonstrated revision nor a university-VM execution record was supplied, so the integration baseline and any later release must not be substituted for the demonstrated build.
- The review recipient had not replied when the owner supplied this account; no Customer acceptance, new story verdict or handoff expectation was supplied.

## User acceptance tests

The [UAT record](../../docs/user-acceptance-tests.md) defines the three checks.
The owner explicitly confirmed the real request outcomes below, so these are Team-reported Pass results rather than independently observed executions or Customer acceptance.
All three ran locally on 30 November; the build was described as the latest local build, with no exact commit captured in the supplied account.

| Test | Team-reported result | Runner and build | Decision |
| --- | --- | --- | --- |
| [UAT-01](../../docs/user-acceptance-tests.md#uat-01): masking and response redaction | Pass: the real chat response contained [EMAIL], [PHONE] and [removed], without the original synthetic contact values. | Team; latest local build, exact commit not captured. | [DEC-023](../../docs/decisions.md#dec-023) |
| [UAT-02](../../docs/user-acceptance-tests.md#uat-02): request guard | Pass: the BLOCK-ME-TEST request returned HTTP 403 with policy_denied. | Team; latest local build, exact commit not captured. | [DEC-024](../../docs/decisions.md#dec-024) |
| [UAT-03](../../docs/user-acceptance-tests.md#uat-03): model refusal and allowed-model recovery | Pass: the forbidden-model request returned HTTP 403 with model_forbidden, then the allowed-model request returned HTTP 200. | Team; latest local build, exact commit not captured. | [DEC-025](../../docs/decisions.md#dec-025) |

No Customer verdict has been recorded; waiting for review feedback does not turn an executed request into Not run.
Raw request/response captures, request IDs, exact model IDs and a provider-attempt counter comparison were not supplied for independent review.
The supplied confirmation did not separately establish UAT-01's HTTP status or response request identifier, or inspect the absence of a model answer in UAT-02's refusal body; those remain expected contract checks rather than additional observed claims.
In particular, no observed zero-provider-call counter delta is claimed for UAT-02.

The reported budget rejection is a separate unresolved demonstration observation, not an inferred failure of one of these three UATs.
The [documented budget rules](../../docs/admin-controls.md#pricing-and-budgets) require pricing and sufficiently known usage for hard cost admission; this is a configuration boundary to check, not an established diagnosis of the owner's rejection.
The [Week 9 deviations](README.md#deviations) record the local, asynchronous format and the missing formal Review evidence.

## Decisions

- [DEC-023: Record the contributor-confirmed local UAT-01 outcome as a Team-reported pass.](../../docs/decisions.md#dec-023)
- [DEC-024: Record the contributor-confirmed local UAT-02 outcome as a Team-reported pass.](../../docs/decisions.md#dec-024)
- [DEC-025: Record the contributor-confirmed local UAT-03 outcome as a Team-reported pass.](../../docs/decisions.md#dec-025)

The three linked records above preserve the owner's explicit Team-reported outcomes; they do not record Customer acceptance.
No Customer verdict, changed threshold measure or handoff commitment was supplied.
Sending a recording does not create any of those decisions.

## Action points

None newly agreed with Customer in the supplied account.
The earlier unresolved follow-ups are retained above; no owner or replacement due week is invented.

## Open questions

| Question | What it would change | Follow-up |
| --- | --- | --- |
| Which of the three UAT results and newly demonstrated stories does Customer accept or reject? | The UAT run history, story acceptance and any follow-up work. | Attribute any actual review reply to its author and record a Customer verdict only when supplied; delivery to the professor alone establishes no acceptance. |
| Does the plugin-add walkthrough resolve the earlier installation and diagnosis concern? | The authoring workflow and the outstanding Week 7 follow-up. | Retain the original question until Customer's response addresses it. |
| What plugin-chain capacity, blocking behavior and secret-storage approach does Customer require? | The operational limits and the scope of further investigation. | Carry the unanswered earlier operational questions into the next Customer discussion without inventing a selected workload. |
| What does Customer expect to receive at the handoff? | The Sprint 10 handoff package and any additional access or documentation work. | Record the actual expectations when supplied; proposed handoff items are not presented as agreed requirements. |
| Why did the budget control consistently report that the limit was exceeded? | Whether the observed rejection reflects the configured allowance, accounting state or a product defect. | Reconcile the synthetic configuration and observed usage before diagnosing a cause or claiming a fix. |

## Disagreements

None recorded, because no Customer response to the demonstration was supplied.
This is not a claim that Customer accepted the demonstrated behavior.
