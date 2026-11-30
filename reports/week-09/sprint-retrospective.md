# Sprint 09 retrospective

**Draft for team review.** This document collects public evidence for the retrospective.
Finalize it after [#345](https://github.com/iteam7/gateway7/issues/345) records Actual Velocity and the team confirms the observations, root causes and actions.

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
| The public tracker lacks a verified Sprint 9 deployment and recorded Customer UAT results, so the release closeout cannot cite them. | [Deployment #341](https://github.com/iteam7/gateway7/issues/341) and [UAT evidence #344](https://github.com/iteam7/gateway7/issues/344) remain open. The team still needs to establish the underlying cause. |

## Actions

These proposals use the owners and due week already listed in the linked tasks.
The team still needs to confirm the priorities and decide which actions to carry into the Sprint 10 retrospective.

| Action | Owner | Impact | Reason | Carried |
| --- | --- | --- | --- | --- |
| Verify that the university VM serves the tagged `REL-10` build before the handoff and record the deployed commit privately by Week 10 ([#352](https://github.com/iteam7/gateway7/issues/352)). | iceberkut | High (proposed) | The Customer needs the build that the release identifies. | Pending |
| Run the three active acceptance tests on `REL-10` and record the actual runner and result by Week 10 ([#355](https://github.com/iteam7/gateway7/issues/355)). | azamatbayramov | High (proposed) | The handoff needs evidence for each Customer journey. | Pending |
| Update the handoff and test record from the actual outcomes by Week 10 ([#357](https://github.com/iteam7/gateway7/issues/357)). | DeniBorsh | High (proposed) | The handoff needs to show what passed and what remains open. | Pending |

## Carried Actions

The [Week 8 report](../week-08/README.md#deviations) records that there was no Sprint 08 retrospective.
