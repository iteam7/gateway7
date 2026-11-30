# Sprint 09 retrospective

**Status:** On 30 November the owner confirmed that the team had held its retrospective recently, discussed and analyzed the sprint, reached conclusions, and felt the discussion went well.
The retrospective's exact date, detailed conclusions and adopted actions were not recorded in the supplied summary.
This evidence draft separates repository observations and the owner's demonstration account from those unrecorded team details.
The tables below are material for reconciliation, not a reconstruction of what the team said.
Actual Velocity remains to be finalized through [#345](https://github.com/iteam7/gateway7/issues/345) at close; that future calculation cannot supply unrecorded retrospective details.

## What Went Well

| What went well |
| --- |
| [PR #337](https://github.com/iteam7/gateway7/pull/337) merged plugin draft editing and synthetic previews with 11 passing Chromium scenarios and an explicit activation step. |
| [PR #376](https://github.com/iteam7/gateway7/pull/376) tested a response-phase email mask from fixture generation through preview in Chromium. |
| [PR #379](https://github.com/iteam7/gateway7/pull/379) exercised the pinned OpenCode CLI with a synthetic provider and disposable PostgreSQL, including a restart and a policy denial. |

## What Did Not

| Problem | Root cause |
| --- | --- |
| Generating a case for a newly added response-only email mask could produce a phone sample in request preview, as reproduced in [PR #376](https://github.com/iteam7/gateway7/pull/376). | Generation read the default editor template after the form reset instead of the selected draft item. |
| The 30 November demonstration account identifies only the latest local build, so it cannot establish the exact reviewed revision or a university-VM run. | The owner reports recording locally because university-VM access did not work from outside the university network; an exact local commit was not supplied. This does not diagnose a VM outage. |
| The owner reports that the budget control returned a limit-exceeded result for every allowance tried, including a large value. | Not established from the available account: the configuration, observed usage, exact response and recording have not been independently examined, so no product defect or accounting explanation is asserted. |

## Actions

These proposals are retained from [the retrospective draft](https://github.com/iteam7/gateway7/pull/381), using the owners and due week listed in its linked tasks.
They are not presented as the held retrospective's adopted actions.
The team's actual action text, owners, impact ratings and carry decisions were not recorded in the supplied summary; a proposed High impact or Pending carry value below is not a confirmed team assessment.

| Action | Owner | Impact | Reason | Carried |
| --- | --- | --- | --- | --- |
| Verify that the university VM serves the tagged `REL-10` build before the handoff and record the deployed commit privately by Week 10 ([#352](https://github.com/iteam7/gateway7/issues/352)). | iceberkut | High (proposed) | The Customer needs the build that the release identifies. | Pending |
| Run the three active acceptance tests on `REL-10` and record the actual runner and result by Week 10 ([#355](https://github.com/iteam7/gateway7/issues/355)). | azamatbayramov | High (proposed) | The handoff needs evidence for each Customer journey. | Pending |
| Update the handoff and test record from the actual outcomes by Week 10 ([#357](https://github.com/iteam7/gateway7/issues/357)). | DeniBorsh | High (proposed) | The handoff needs to show what passed and what remains open. | Pending |

## Carried Actions

The [Week 8 report](../week-08/README.md#deviations) records that there was no Sprint 08 retrospective.
