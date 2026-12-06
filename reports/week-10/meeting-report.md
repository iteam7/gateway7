# Sprint 10 Customer demonstration report

## Metadata

- **Date:** 2026-12-04.
- **Format:** Final project pitch and live product demonstration with the Customer.
- **Attendees:** Team and Customer; individual attendance and duration were not supplied.
- **Presented:** Gateway7 and all three active UAT journeys.
- **Permission questions:** No recording or transcript permissions were reported for this event.
- **Transcript:** None supplied; no recording or private transcript reference for this event was provided.
- **Preparation:** The [planned Sprint 10 review script](meeting-script.md) describes the intended formal handoff, not a verified agenda for the pitch.
- **Evidence:** Team member's explicit confirmation during submission preparation on 6 December 2026; no independent recording or request logs were supplied for the 4 December event.

## Previous action points

| Action | Outcome | Decision |
| --- | --- | --- |
| [Record and show a walkthrough of adding a plugin](../week-09/meeting-report.md#previous-action-points) | A live product demonstration took place on 4 December; coverage of the specific installation and diagnosis concern was not confirmed. | None |
| [Arrange the counted UT-01 sessions and deliver the results and QR-06 verdict with the Week 8 submission](../week-09/meeting-report.md#previous-action-points) | The [sanitized results](../../docs/usability-tests/ut-01/results.md) and [QR-06 testing plan](../../docs/project-plan.md#quality-requirement-testing-plan) remain available. | None |

## Previous open questions

| Question | Answer | Decision |
| --- | --- | --- |
| [Which demonstrated stories does Customer accept or reject?](../week-09/meeting-report.md#previous-open-questions) | The Customer gave a positive acknowledgement of the 30 November video and positive feedback after the 4 December pitch. No new story-specific verdict was supplied. | None |
| [Does the plugin-add walkthrough resolve Customer's remaining concern about how a developer installs and diagnoses a plugin?](../week-09/meeting-report.md#previous-open-questions) | Not separately confirmed. | None |
| [What plugin-chain capacity, blocking behavior and secret-storage approach are required?](../week-09/meeting-report.md#previous-open-questions) | No specific capacity, blocking-behavior or storage decision was reported. | None |
| [What does Customer expect to receive at the handoff?](../week-09/meeting-report.md#open-questions) | The [handoff package](../../handoff.md) describes the available materials; additional Customer expectations and transfer arrangements were not confirmed. | None |
| [Why did the budget control consistently report that the limit was exceeded?](../week-09/meeting-report.md#open-questions) | No diagnosis or verified fix was supplied; the observation remains a limitation. | None |

## Summary

- The team sent the recording of the 30 November local UAT run to the Customer and reports receiving a positive acknowledgement.
- On 4 December the team delivered the final pitch, demonstrated Gateway7 live and included all three active UAT scenarios.
- The Customer watched the demonstration, asked questions and gave positive feedback about the product.
- This is evidence of a Customer-facing demonstration, not an explicit acceptance of the released MVP or a complete handoff.
  No further Customer meeting is planned; the [deviation](handoff-deviation.md#deviations) records the missing formal release verification.

## User acceptance tests

The 30 November local run retains its three Team-reported passes in the [Sprint 9 record](../week-09/meeting-report.md#user-acceptance-tests).
All three journeys were demonstrated again live by the Team during the 4 December pitch.
The exact build tag, commit, test environment, individual response captures and per-test Customer verdicts were not supplied for the pitch.

| Test | 4 December evidence | Runner | Formal REL-10 result |
| --- | --- | --- | --- |
| [UAT-01](../../docs/user-acceptance-tests.md#uat-01) — masking and response redaction | Scenario demonstrated live to Customer. | Team | Unverified |
| [UAT-02](../../docs/user-acceptance-tests.md#uat-02) — blocking a prohibited request | Scenario demonstrated live to Customer. | Team | Unverified |
| [UAT-03](../../docs/user-acceptance-tests.md#uat-03) — model access restriction | Scenario demonstrated live to Customer. | Team | Unverified |

The earlier detailed outcomes remain traceable to [DEC-023](../../docs/decisions.md#dec-023), [DEC-024](../../docs/decisions.md#dec-024) and [DEC-025](../../docs/decisions.md#dec-025).
The Customer's positive overall feedback does not establish a separate Pass or Fail verdict for each formal REL-10 check.
The [UAT index](../../docs/user-acceptance-tests.md#the-tests) distinguishes the two demonstrations from release acceptance.

## Decisions

None newly confirmed as binding Customer or Team decisions.
The positive feedback records the Customer's reaction to the demonstrated product, not an explicit acceptance of the complete handoff or a particular release.

## Action points

None newly agreed with the Customer in the supplied account.
The outstanding handoff items are tracked in the [repository issues](https://github.com/iteam7/gateway7/issues) and the [handoff document](../../handoff.md).

## Open questions

| Question | What it would change | Follow-up |
| --- | --- | --- |
| Is the exact released build accepted with its documented limitations? | Formal handoff acceptance and release verification. | Retain as unconfirmed; no further Customer meeting is planned. |
| Were the plugin installation concern and operating limits settled? | Documentation, limitations and backlog scope. | Preserve the earlier open questions without inferring answers from positive feedback. |
| What caused the budget rejection? | Whether the behavior is a configuration problem or a product defect. | Keep the observation and its diagnosis open. |
| What private access and deployed-data transfer arrangements were agreed? | Completion of the handoff package. | Keep unconfirmed details in the handoff record; put private values in the Moodle wrapper only. |

## Disagreements

None reported.
This does not imply that every requirement or limitation was explicitly accepted.
