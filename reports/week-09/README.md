# Week 09 report

Project: **Gateway7**, team **7**.
This is the Assignment 9 evidence checkpoint prepared on 30 November 2026; release publication and Moodle submission are still pending.
The report follows [Assignment 9](https://github.com/inno-itpd/itpd/blob/33e889a8617d04a1c31c4ab395c75cf15224ad4e/assignments/assignment-9.md).

## Summary

The increment adds the operator plugin draft/test/activation workflow, corrects generated fixture targeting, and provides an opt-in managed OpenCode native Responses profile.
The merged implementation evidence is [PR #337](https://github.com/iteam7/gateway7/pull/337), [PR #376](https://github.com/iteam7/gateway7/pull/376) and [PR #379](https://github.com/iteam7/gateway7/pull/379).
Their automated and synthetic checks establish source behavior; they do not establish a university-VM deployment or a Customer verdict.

On 30 November, the contributor reported recording the local demonstration and sending it to the professor for review.
The earlier Customer permission to use a recorded demonstration is recorded separately; the supplied account does not establish that the recipient and the Customer are the same person.
The contributor subsequently confirmed the real-request results for all three [UATs](../../docs/user-acceptance-tests.md): masking/redaction, blocked-input refusal, and forbidden-model refusal followed by allowed-model recovery.
The [demonstration record](meeting-report.md#user-acceptance-tests) identifies them as Team-reported passes, with the exact local build commit not captured, recipient feedback pending and no Customer verdict supplied.
The separate budget demonstration reportedly always returned a limit-exceeded response; its cause is not established by that observation.
The contributor also confirmed that a retrospective was held recently, but supplied no exact date, detailed conclusions or adopted actions.

The historical quality results below are retained without turning this demonstration into a new QRT run.
The two open threshold goals still need an assessment against their original Week 3 measures.
The [release preparation](release-preparation.md) curates the existing `0.5.0` source-tree upgrade, but `REL-09` is not published.
Sprint 10 still needs the Customer's handoff expectations, the matched university-VM/release evidence, the three tests on `REL-10`, and disposition of the reported budget behavior.

## Quality plan results

The maintained [Quality Requirement Testing Plan](../../docs/project-plan.md#quality-requirement-testing-plan) is the source for these six defined QR/QRT pairs.
Rows are grouped by result and ordered by identifier within each group.
No new Sprint 9 quality-test execution is claimed.

| QR/QRT pair | Result | Last check |
| --- | --- | --- |
| [QR-01 QRT-01](../../docs/quality-requirements/qr/QR-01.md#qrt-01) | Passes | [SPRINT-05](../../docs/project-plan.md#sprint-05) |
| [QR-02 QRT-01](../../docs/quality-requirements/qr/QR-02.md#qrt-01) | Passes | [SPRINT-05](../../docs/project-plan.md#sprint-05) |
| [QR-03 QRT-01](../../docs/quality-requirements/qr/QR-03.md#qrt-01) | Passes | [SPRINT-05](../../docs/project-plan.md#sprint-05) |
| [QR-03 QRT-02](../../docs/quality-requirements/qr/QR-03.md#qrt-02) | Passes | [SPRINT-05](../../docs/project-plan.md#sprint-05) |
| [QR-06 QRT-01](../../docs/quality-requirements/qr/QR-06.md#qrt-01) | Passes | [SPRINT-08](../../docs/project-plan.md#sprint-08) |
| [QR-05 QRT-01](../../docs/quality-requirements/qr/QR-05.md#qrt-01) | Not verified | None |

There are no recorded `Fails` or `Dropped` pairs in that table.
[QR-04](../../docs/quality-requirements/qr/QR-04.md) is active but has no defined QRT or testing-plan row; this is an uncovered requirement, not a passing test.
The [Week 8 usability results](../../docs/usability-tests/ut-01/results.md#results) already support QR-06; the UAT recording does not replace or repeat that study.

## Threshold review

The two goals below are the ones still recorded as `Open` when this checkpoint was prepared.
No Customer threshold discussion or new historical proof was supplied, so this table records the unresolved assessment rather than inventing a completed review.

| Goal | Existing measure | Observed evidence and limit | Recorded status |
| --- | --- | --- | --- |
| [TOS-01](../../docs/threshold-of-success.md#tos-01) | A reviewer runs a clean checkout through the setup guide and obtains the filtered minimum-candidate answer by Week 3. | The reported local demonstration is dated 30 November and has no captured commit; it does not establish the original Week 3 condition. | Open; historical assessment pending |
| [TOS-02](../../docs/threshold-of-success.md#tos-02) | Phone-mask positive, negative and error fixtures pass without raw default audit payload by Week 3. | Current fixtures and the local real-request result do not alone establish when the original offline measure was met. | Open; historical assessment pending |

The existing measures and deadlines have not been changed.
The assessment must settle each against its historical evidence, recording `Achieved` only when the original measure was met and `Missed` when non-achievement is established; a later demonstration does not silently move the bar.
The already settled TOS-03 and TOS-04 are not re-adjudicated here.

## Handoff preparation

The [demonstration record](meeting-report.md) records that recipient feedback and the Customer's handoff expectations have not been supplied.
The readiness rows below describe available team artifacts, not a newly agreed Customer package.

| Item | Ready evidence | Missing or limited evidence |
| --- | --- | --- |
| Product and operator instructions | [Setup](../../docs/setup.md), [administration](../../docs/admin-controls.md), [deployment](../../docs/deployment.md) and [plugin authoring](../../docs/authoring.md) guides. | Customer confirmation of the handoff contents and any additional instructions. |
| Acceptance journeys | Three definitions and Team-reported local passes in the UAT record. | Exact tested commit/account/model IDs, university-VM execution and Customer judgement. |
| Release and upgrade | Curated `Unreleased` and the release-preparation record. | Protected tag, released changelog section, published release and final `REL-09` block. |
| Runtime access | The contributor explained that the university VM was not reachable from their off-campus location. | Current campus/deployed-build verification and private access details in the Moodle wrapper; no general VM-outage claim is made. |
| Budget behavior | A reported limit-exceeded result from the local demonstration. | A reproducible configuration/request/accounting diagnosis and the resulting fix or operating limitation. |
| Recording and submission | Recording and delivery to the professor for review were reported on 30 November. | Instructor-access confirmation, the private recording reference, final PDF/ZIP and actual Moodle submission. |

## Coverage

| Deliverable | Artifact and state |
| --- | --- |
| Sprint plan | [docs/project-plan.md#sprint-09](../../docs/project-plan.md#sprint-09) and [docs/project-plan.md#sprint-10](../../docs/project-plan.md#sprint-10). |
| UAT record | [docs/user-acceptance-tests.md](../../docs/user-acceptance-tests.md). |
| Sprint 9 UAT run | [reports/week-09/meeting-report.md#user-acceptance-tests](meeting-report.md#user-acceptance-tests); Team-reported local outcomes, with the stated deviations. |
| REL-09 | [docs/project-plan.md#rel-09](../../docs/project-plan.md#rel-09) remains empty; [reports/week-09/release-preparation.md](release-preparation.md) prepares the remaining sequence. No release is claimed. |
| Meeting script | [reports/week-09/meeting-script.md](meeting-script.md); original preparation, not a claim that its in-person agenda occurred. |
| Meeting report | [reports/week-09/meeting-report.md](meeting-report.md); contributor-supplied recording facts and pending recipient feedback. |
| Meeting transcript | No transcript was supplied; the meeting report records its absence without claiming a refusal to publish. |
| Sprint retrospective | [reports/week-09/sprint-retrospective.md](sprint-retrospective.md); the reported retrospective and the available evidence are distinguished from unconfirmed conclusions. |
| AI usage | [reports/week-09/ai-usage.md](ai-usage.md); tool disclosure is separate from the team's own assessment. |

## Contribution

| GitHub username | Evidence-backed contribution |
| --- | --- |
| azamatbayramov | Authored the merged product changes in PR #337, PR #376 and PR #379; the linked PRs state their implementation and verification boundaries. |
| ExFuseMe | Prepared the original UAT record, review script and Sprint 9/10 plan in [PR #367](https://github.com/iteam7/gateway7/pull/367), [PR #368](https://github.com/iteam7/gateway7/pull/368) and [PR #369](https://github.com/iteam7/gateway7/pull/369). |
| iceberkut | Prepared release/upgrade documentation in [PR #380](https://github.com/iteam7/gateway7/pull/380) and the evidence-based retrospective draft in [PR #381](https://github.com/iteam7/gateway7/pull/381). |
| DeniBorsh | No additional completed contribution is attributed in the evidence supplied for this package; team confirmation remains pending. An assignment alone is not evidence of completed work. |

## Repository evidence

The product PRs linked in the summary are merged.
The prepared documentation PRs named above are source material for this consolidation, not a claim that those standalone PRs have been merged or that this report has already been submitted.

For the existing [main baseline ee7afa0eb31c670460ad1da116eb8e8ec13ac4fb](https://github.com/iteam7/gateway7/commit/ee7afa0eb31c670460ad1da116eb8e8ec13ac4fb), the checked successful runs are [link check](https://github.com/iteam7/gateway7/actions/runs/46303592183), [Markdown check](https://github.com/iteam7/gateway7/actions/runs/46303592200), [workflow check](https://github.com/iteam7/gateway7/actions/runs/46303592211), [Python checks](https://github.com/iteam7/gateway7/actions/runs/46303592245), [documentation site](https://github.com/iteam7/gateway7/actions/runs/46303592227), [quality requirements](https://github.com/iteam7/gateway7/actions/runs/46303592218) and [installed plugin authoring](https://github.com/iteam7/gateway7/actions/runs/46303592232).
That baseline is not identified as the local recording's build.
The consolidated documents still need their own PR checks and merge into `main`; the final submission must use one full main-commit permalink and its matching downloaded repository ZIP.
The existing link-check exclusion covers only the authenticated private UT-01 usability-data repository, whose raw contents must not be made public to satisfy an anonymous link checker.
Actual team/instructor access is a private verification step and was not rechecked by this documentation consolidation; no new link exclusion is introduced.

## Deviations

- The contributor reported Customer permission to send a recording instead of the planned in-person review. The recording was made and sent on 30 November, after the Assignment 9 deadline of 29 November; no earlier review or submission date is asserted.
- The demonstration ran locally because the contributor could not reach the university VM from outside the university network. It therefore does not establish the required university-VM run or live Customer observation.
- The contributor described the tested version as the latest local build, but its commit was not captured. The exact source, account and model IDs cannot be independently reconstructed from the supplied facts.
- The three passes are explicit contributor confirmations of the real requests, not an independent review of the recording. They are not Customer acceptance; no recipient feedback or new Customer story verdict was supplied.
- No transcript or actual handoff-expectations answer was supplied. The threshold assessment, quality-coverage gap and unverified quality check remain explicit in their sections above.
- The retrospective event was confirmed, but its date, detailed conclusions and adopted actions were not recorded in the supplied account. Evidence-backed proposals in the retrospective artifact are not presented as team-adopted actions.
- The local budget behavior remains a reported limitation under diagnosis. A generic limit-exceeded result alone does not prove that the implementation is faulty or that a configured budget was sufficient.
- `REL-09`, final Actual Velocity, unfinished-issue disposition and milestone closure remain pending. The report does not manufacture the missing release or closeout.
- The PDF and matching ZIP have not been submitted through Moodle. The private recording reference and instructor access still need to accompany that submission; sending a video to the professor is a different action.

## Privacy

No private-only material is included in this report or its supporting changes: recording links and timecodes, real deployment/dashboard addresses, credentials, personal data and raw usability material remain outside the public repository.
