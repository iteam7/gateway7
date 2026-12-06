# User acceptance tests

A user acceptance test checks whether the deployed product supports one end-to-end user journey the Customer expects to complete.
The record is public; the test account, the deployed address and its credential are in the private Moodle submission.
The three initial definitions were prepared before the recorded demonstration.
On 30 November 2026, the contributor confirmed that the real request/response checks below passed in a local demonstration sent to the professor for review.
The rows record those Team-reported outcomes; the recording was not independently reviewed for this record, its exact build commit was not captured, no Customer verdict was supplied when the Sprint 9 record was written.
Local execution does not establish the required university-VM run or live Customer observation; the [Sprint 9 report](https://github.com/iteam7/gateway7/blob/a0a00a1f560650aa154b159771e83a9f456d0aa0/reports/week-09/README.md#deviations) records these deviations.

On 6 December the contributor confirmed that the Customer acknowledged the 30 November recording positively.
The contributor also confirmed that all three active journeys were demonstrated live to the Customer on 4 December during the final pitch.
The Customer asked questions and gave positive feedback.
See the [Sprint 10 demonstration report](https://github.com/iteam7/gateway7/blob/b50d2bd4788b93a374b3908e777874c3ed929770/reports/week-10/meeting-report.md#user-acceptance-tests) and [handoff deviation](https://github.com/iteam7/gateway7/blob/b50d2bd4788b93a374b3908e777874c3ed929770/reports/week-10/handoff-deviation.md#deviations).
The pitch's exact build and individual assertion results were not supplied. The final [v0.5.1 release](https://github.com/iteam7/gateway7/releases/tag/v0.5.1) was published on 6 December, after the pitch; a formal re-run on deployed REL-10 was not verified.
The index distinguishes the demonstrated journeys from formal UAT results; the historical Sprint 9 run tables remain unchanged.

## The Tests

| Test | Journey | Status | SPRINT-09 | SPRINT-10 |
| ----------------- | ---------------------------------------------------------------------------------------- | ------ | ----------- | ----------- |
| [UAT-01](#uat-01) | A developer sends one request and sees the team's masking and redaction applied | Active | [Pass — Team-reported, local](#uat-01) | [Demonstrated; REL-10 unverified](https://github.com/iteam7/gateway7/blob/b50d2bd4788b93a374b3908e777874c3ed929770/reports/week-10/meeting-report.md#user-acceptance-tests) |
| [UAT-02](#uat-02) | A request carrying a blocked term is stopped before the provider answers | Active | [Pass — Team-reported, local](#uat-02) | [Demonstrated; REL-10 unverified](https://github.com/iteam7/gateway7/blob/b50d2bd4788b93a374b3908e777874c3ed929770/reports/week-10/meeting-report.md#user-acceptance-tests) |
| [UAT-03](#uat-03) | A client is refused a model it may not call and answered with a model it may use | Active | [Pass — Team-reported, local](#uat-03) | [Demonstrated; REL-10 unverified](https://github.com/iteam7/gateway7/blob/b50d2bd4788b93a374b3908e777874c3ed929770/reports/week-10/meeting-report.md#user-acceptance-tests) |

The definitions retain their planned test account and model IDs.
The contributor confirmed the observable results, but the local account, exact model IDs and commit were not separately supplied as execution evidence.

## UAT-01

A developer sends one request through the deployed gateway and receives an answer with the team's masking and redaction applied.

**Status:** Active

**Start state:** The test client `developer` holds its gateway token and may call `claude-haiku-5-5`.
The message uses only synthetic values; the deployed address and the token are in the private submission.

**Steps:**

1. Send `POST <production-url>/chat` with `Authorization: Bearer <test-client-token>` and `Content-Type: application/json`.
2. Use the body `{"messages":[{"role":"user","content":"Repeat this message exactly: Contact synthetic@example.com or +7 999 123-45-67; SECRET-TEST"}]}`.
3. Read `text` in the answer and the returned `request_id`.

**Expected result:** The gateway answers with HTTP 200.
The repeated message shows `[EMAIL]` and `[PHONE]` in place of the synthetic address and number and `[removed]` in place of `SECRET-TEST`; the original values are absent.
The answer carries a `request_id`.

| Sprint | Date | Runner | Build | Result | Evidence | DEC-nnn |
| ------ | ---- | ------ | ----- | ------ | -------- | ------- |
| [SPRINT-09](project-plan.md#sprint-09) | 2026-11-30 | Team | Latest local build; commit not captured | Pass | [Contributor-confirmed local run](https://github.com/iteam7/gateway7/blob/a0a00a1f560650aa154b159771e83a9f456d0aa0/reports/week-09/meeting-report.md#user-acceptance-tests) | [DEC-023](decisions.md#dec-023) |

The contributor confirmed that the real `/chat` answer contained `[EMAIL]`, `[PHONE]` and `[removed]` in place of the original values.
This outcome refers to the real answer, not only the draft preview.
The response's `request_id` was not separately captured or confirmed in the supplied account; it remains part of the expected contract above.

## UAT-02

A request that carries a blocked term is stopped before the provider answers.

**Status:** Active

**Start state:** The test client `developer` may call `claude-haiku-5-5`.
The deployed configuration blocks `BLOCK-ME-TEST` on the request phase.

**Steps:**

1. Send `POST <production-url>/chat` with the same headers as UAT-01.
2. Use the body `{"messages":[{"role":"user","content":"BLOCK-ME-TEST"}]}`.
3. Read the HTTP status and `error.code` in the body.

**Expected result:** The response is HTTP 403 with `error.code` equal to `policy_denied`, and the body carries no model answer.

| Sprint | Date | Runner | Build | Result | Evidence | DEC-nnn |
| ------ | ---- | ------ | ----- | ------ | -------- | ------- |
| [SPRINT-09](project-plan.md#sprint-09) | 2026-11-30 | Team | Latest local build; commit not captured | Pass | [Contributor-confirmed local run](https://github.com/iteam7/gateway7/blob/a0a00a1f560650aa154b159771e83a9f456d0aa0/reports/week-09/meeting-report.md#user-acceptance-tests) | [DEC-024](decisions.md#dec-024) |

The contributor confirmed HTTP 403 and `policy_denied` for the real blocked request.
The complete refusal body was not supplied for independent inspection.
No independent provider-attempt counter comparison was supplied, so the row makes no separately measured zero-upstream-call claim.

## UAT-03

A client is refused a model it may not call and is answered when it asks for one it may use.

**Status:** Active

**Start state:** The test client `developer` is allowed `claude-haiku-5-5` only.
No other model ID is in its permission list.

**Steps:**

1. Send `POST <production-url>/v1/chat/completions` with `Authorization: Bearer <test-client-token>` and `Content-Type: application/json`.
2. Use the body `{"model":"claude-sonnet-4-5","messages":[{"role":"user","content":"Hello"}]}`.
3. Read the HTTP status and `error.code`.
4. Repeat the request with `"model":"claude-haiku-5-5"` and read `choices[0].message.content`.

**Expected result:** The first request returns HTTP 403 with `error.code` equal to `model_forbidden` and no answer.
The second returns HTTP 200 with the allowed model's answer.

| Sprint | Date | Runner | Build | Result | Evidence | DEC-nnn |
| ------ | ---- | ------ | ----- | ------ | -------- | ------- |
| [SPRINT-09](project-plan.md#sprint-09) | 2026-11-30 | Team | Latest local build; commit not captured | Pass | [Contributor-confirmed local run](https://github.com/iteam7/gateway7/blob/a0a00a1f560650aa154b159771e83a9f456d0aa0/reports/week-09/meeting-report.md#user-acceptance-tests) | [DEC-025](decisions.md#dec-025) |

The contributor confirmed HTTP 403 with `model_forbidden` for a forbidden model followed by HTTP 200 and an answer for an allowed model.
