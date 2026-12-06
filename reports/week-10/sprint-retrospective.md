# Sprint 10 retrospective

**Status:** Sprint 10 retrospective held, as confirmed by a team member on 6 December 2026.
The actual velocity is zero because the sprint scheduled tasks only; see [SPRINT-10](../../docs/project-plan.md#sprint-10).
The observations and closeout outcomes below are based on the available repository records and the team member's confirmation. A team member also confirmed the shared professional-development decision recorded under Actions. The exact meeting date was not supplied.

## What Went Well

| What went well |
| --- |
| The team demonstrated all three active acceptance journeys at the final pitch and received positive customer feedback ([Sprint 10 demonstration report](meeting-report.md)). |
| The v0.5.0 and v0.5.1 releases were published with protected tags, curated changelog entries and a distinct record of the final MVP ([REL-10](../../docs/project-plan.md#rel-10)). |
| The isolated [lock-regeneration run](https://github.com/iteam7/gateway7/actions/runs/47664787503) overcame local registry failures and verified that the dependency set did not change. |
| All seven automated workflows passed on the final tagged commit, and the final handoff record reached main through [PR #396](https://github.com/iteam7/gateway7/pull/396). |
| The final repository closeout was completed: both sprint milestones were closed, unfinished issues were unscheduled, and the reviewed main commit passed all seven workflows ([#364](https://github.com/iteam7/gateway7/issues/364#issuecomment-7461781949)). |

## What Did Not

| Problem | Root cause |
| --- | --- |
| The formal REL-10 handoff and release-specific UAT results could not be established. | The final release was published after the 4 December pitch; the exact demonstrated build and explicit release-specific customer verdicts were not captured. |
| Local lock regeneration failed repeatedly. | Requests to the package registry timed out, and offline resolution lacked required cached metadata. |
| Release and sprint-closeout work accumulated near the submission deadline. | The recorded Sprint 9 release preparation was not published until 6 December; release, evidence and tracker-closeout dependencies were still open after the pitch. The underlying scheduling decisions were not recorded. |

## Actions

**Agreed team development goal:** Each team member will develop their skills in product promotion and marketing, communicating the product's value to the Customer, and IT product development more broadly. The team identified these areas as individual priorities for future professional growth. No specific training plan or completion date was supplied; this shared goal is not a task carried into another course sprint.

The following issue-backed closeout actions retain their original owners and due date and record their latest known outcomes. Impact ratings reflect the importance of the closeout requirements, not a separately recorded team vote.
There is no subsequent sprint; every new action has Carried: No.

| Action | Owner | Impact | Reason | Carried |
| --- | --- | --- | --- | --- |
| Record the confirmed usability-data deletion and retire public references by 2026-12-06 ([#363](https://github.com/iteam7/gateway7/issues/363)). | iceberkut | High | Deletion was confirmed by 6 December and public references were cleaned in [#374](https://github.com/iteam7/gateway7/pull/374); the actual deletion date belongs in the private wrapper. | No |
| Record the confirmed VM removal date and account for deployment verification by 2026-12-06 ([#365](https://github.com/iteam7/gateway7/issues/365)). | iceberkut | High | VM removal was confirmed by 6 December; record the actual date privately without inferring deployment of the final tag. | No |
| Reconcile open issues, milestones and final main checks by 2026-12-06 ([#364](https://github.com/iteam7/gateway7/issues/364)). | DeniBorsh | High | Completed according to the [closeout record](https://github.com/iteam7/gateway7/issues/364#issuecomment-7461781949); the submission must still use the post-merge main commit and its successful checks. | No |
| Assemble and submit the private wrapper and matching repository snapshot by 2026-12-06 ([#366](https://github.com/iteam7/gateway7/issues/366)). | ExFuseMe | High | Submission remains unconfirmed; the PDF and ZIP must identify the same final main commit. | No |

## Carried Actions

The [Sprint 9 retrospective](../week-09/sprint-retrospective.md#actions) recorded three proposed actions with Pending carry status. Their outcomes are reconciled below against the available evidence; prior adoption was not confirmed.
Unfinished previous actions are not repeated as new actions.

| Action | Outcome |
| --- | --- |
| [Verify that the university VM serves the tagged REL-10 build before the handoff and record the deployed commit privately by Week 10](../week-09/sprint-retrospective.md#actions). | Not done: the tag exists and the VM was subsequently reported removed, but deployment of the tagged revision has not been confirmed. |
| [Run the three active acceptance tests on REL-10 and record the actual runner and result by Week 10](../week-09/sprint-retrospective.md#actions). | Not done: the three journeys were demonstrated on 4 December, before the final release, and no separate run on deployed REL-10 was verified. |
| [Update the handoff and test record from the actual outcomes by Week 10](../week-09/sprint-retrospective.md#actions). | Done for the available evidence: [PR #396](https://github.com/iteam7/gateway7/pull/396) records the release, earlier results and limitations. Missing release-specific acceptance remains explicitly unverified. |
