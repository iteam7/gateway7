# Project plan

Corrected on 25 October 2026 under [task #95](https://github.com/iteam7/gateway7/issues/95), using the current tracker and the [SPRINT-04 retrospective](https://github.com/iteam7/gateway7/blob/main/reports/week-04/sprint-retrospective.md).
The correction records the work's current placement and the missing planning evidence; it does not reconstruct earlier team commitments.
Due dates follow [Assignment 4, Part 1](https://github.com/inno-itpd/itpd/blob/main/assignments/assignment-4.md#part-1-plan-the-sprint-refine-the-backlog-and-set-the-fields) and the [course syllabus](https://github.com/inno-itpd/itpd/blob/main/course/syllabus.md#3-weekly-curriculum--milestones): Weeks 4–9 are due on Saturday at 23:59, with no soft deadline.
The corrected SPRINT-04–09 dates below match the GitHub milestone due dates, updated and checked on 25 October.
The monitoring cadence and the unplanned sprint goals remain proposals for team review.
Updated on 30 October 2026 under [task #138](https://github.com/iteam7/gateway7/issues/138): the user delegated the new milestone choices and the remaining SPRINT-05 scope to AI-assisted planning.
This late planning update is dated when it was made; it does not reconstruct the original numerical commitment.
The [31 October contributor follow-up](https://github.com/iteam7/gateway7/blob/7fa1eced4183c17f2cac9df41bb970a0075ef65f/reports/week-05/meeting-follow-up.md) confirms that planning took place and records Customer acceptance separately.

## Milestones

### MLS-03

- **Due:** 2026-10-17
- **Sprints:** [SPRINT-03](#sprint-03)
- **Advances:** [TOS-01](threshold-of-success.md#tos-01), [TOS-02](threshold-of-success.md#tos-02), [TOS-04](threshold-of-success.md#tos-04)

A client sends a chat request through a phone-masking plugin and receives an actual model's answer, with company plugins installable without changing the gateway core.
The candidate is [US-01](https://github.com/iteam7/gateway7/issues/30), [US-02](https://github.com/iteam7/gateway7/issues/31) and [US-03](https://github.com/iteam7/gateway7/issues/32), approved for building by [DEC-012](decisions.md#dec-012).
The deterministic upstream allowed by [DEC-011](decisions.md#dec-011) supports initial plugin checks; the actual-provider choice is clarified by [DEC-021](decisions.md#dec-021).
The contributor reported Customer acceptance of US-01, US-02 and US-03 in [DEC-020](decisions.md#dec-020), recorded on 31 October for the 30 October demonstration.
The published release below is delivery evidence, not proof that the milestone's acceptance gates have all passed.

### MLS-05

- **Due:** 2026-10-31
- **Sprints:** [SPRINT-05](#sprint-05)
- **Advances:** [TOS-02](threshold-of-success.md#tos-02), [TOS-03](threshold-of-success.md#tos-03)

An operator can diagnose a failing or slow company plugin without exposing the request's content, and a reviewer can reproduce the gateway's request and response policy checks.
The remaining response-pipeline checks and the new per-request diagnostic record make the plugin boundary observable rather than treating the release as proof of correct composition.
The carried delivery, architecture and quality checks remain gates for the increment; their planned scope does not assert a passing result.

### MLS-07

- **Due:** 2026-11-14
- **Sprints:** [SPRINT-06](#sprint-06), [SPRINT-07](#sprint-07)
- **Advances:** [TOS-02](threshold-of-success.md#tos-02), [TOS-03](threshold-of-success.md#tos-03)

A company engineer can check a plugin on synthetic examples before enabling it, reproduce its configured gateway behavior and inspect usage by developer and model without reading payloads.
Configured access checks establish who can use each model; the usage record distinguishes their calls without introducing developer identities into aggregate metric labels.
The independent plugin workflow and offline examples provide repeatable evidence for the policy and plugin-extension goals; they do not change those goals' existing measures or deadlines.

## Sprints

The backlog links open the existing GitHub sprint milestones; the 30 October update selects remaining SPRINT-05 work without creating duplicate milestones or closing the ongoing sprint.
The available records do not reconstruct the original story-point estimates for US-01–US-09.
[DEC-020](decisions.md#dec-020) now records the contributor-reported acceptance of US-01–US-05 and US-12; unmentioned stories receive no inferred verdict.
The new estimates confirmed by azamatbayramov on 25 October concern remaining future verification and rework; they do not reconstruct earlier estimates or velocity.
Closed story issues therefore do not establish accepted completion or a measurable velocity under the [Definition of Done](definition-of-done.md#story).
Unselected future candidates stay in the unscheduled product backlog; legacy milestone placement does not establish that earlier refinement or sprint planning happened.

### SPRINT-03

A clean checkout runs the candidate's chat flow, phone masking and configurable company plugin, with the real-provider criterion and each Customer verdict recorded against its story.

- **Due:** 2026-10-17
- **Sprint Backlog:** [the issues assigned to SPRINT-03](https://github.com/iteam7/gateway7/milestone/1)

The candidate stories now have the acceptance recorded in [DEC-020](decisions.md#dec-020); their original estimates and earlier sprint velocity are not reconstructed.
The release date remains delivery evidence, separate from this later validation.

#### REL-03

Released as [v0.1.0](https://github.com/iteam7/gateway7/releases/tag/v0.1.0) on 2026-10-18.

### SPRINT-04

Proposed goal: a company engineer can run three interacting plugins and follow the instructions to add another without core edits, while the team explains and demonstrates the selected execution and failure behavior.

- **Due:** 2026-10-24
- **Sprint Backlog:** [the issues assigned to SPRINT-04](https://github.com/iteam7/gateway7/milestone/2)
- **Planned Velocity:** N/A — missing; the available records supply no pre-work planning or story-point total.
- **Actual Velocity:** N/A — historical story estimates are missing; the later acceptance of US-04 in DEC-020 does not reconstruct SPRINT-04's original completed-point total.

The proposed outcome advances [TOS-03](threshold-of-success.md#tos-03) and responds to [DEC-014](decisions.md#dec-014) and [DEC-015](decisions.md#dec-015): justify the runner's design, make plugin failures diagnosable, and demonstrate composition beyond one masking plugin.
The [retrospective's planning finding](https://github.com/iteam7/gateway7/blob/main/reports/week-04/sprint-retrospective.md#what-did-not) reports that SPRINT-04 started without planning, an agreed backlog, planned velocity or agreed owners.
The goal above preserves the earlier proposal, and the backlog link records the current tracker state; neither supplies the missing pre-work agreement.
Assignment 4 follow-ups were created on 25 October and placed in SPRINT-05 as carryover, while existing unfinished SPRINT-04 issues remain in their original milestone pending a recorded rescheduling decision.

The Windows follow-ups have distinct evidence: the [25 October report on #84](https://github.com/iteam7/gateway7/issues/84#issuecomment-6401505160) records the deadline fix on `main` and 50 successful repetitions of its three deadline tests on Windows 11, with Accountable verification still pending.
[Task #77](https://github.com/iteam7/gateway7/issues/77) and [PR #78](https://github.com/iteam7/gateway7/pull/78) cover the Windows CI job, blocked by two other Windows failures in that report.
The two tasks remain separate, and this correction does not move or close either one.

#### REL-04

Released as [v0.2.0](https://github.com/iteam7/gateway7/releases/tag/v0.2.0) on 2026-10-26, without a Week 4 Customer Review; it is a technical release and establishes no Customer acceptance.

### SPRINT-05

An operator can identify a failing or slow company plugin without exposing request content, while a reviewer can reproduce the gateway's delivery and policy checks.

- **Due:** 2026-10-31
- **Sprint Backlog:** [the issues assigned to SPRINT-05](https://github.com/iteam7/gateway7/milestone/3)
- **Planned Velocity:** The contributor confirms that planning took place, but its original selected scope and point total were not supplied; the 30 October remaining-scope forecast is **8 SP**, calculated by hand as US-05 `3` + US-12 `5` from their current native `Story Points` values.
- **Actual Velocity:** **8 SP for the currently estimated selected scope**, US-05 `3` + US-12 `5`, accepted under [DEC-020](decisions.md#dec-020); tasks [#138](https://github.com/iteam7/gateway7/issues/138) and [#139](https://github.com/iteam7/gateway7/issues/139) were moved from SPRINT-05 to SPRINT-06 on 31 October, with their role, assignee and Priority values preserved.

Planning update: 30 October 2026, through the user's delegated AI-assisted refinement and selection under [task #138](https://github.com/iteam7/gateway7/issues/138) and [task #139](https://github.com/iteam7/gateway7/issues/139).
The milestone is the selection record; this plan does not duplicate its issue list.
The remaining scope is the verification and resulting fixes for [US-05](https://github.com/iteam7/gateway7/issues/34), plus the new diagnostic story [US-12](https://github.com/iteam7/gateway7/issues/140).
Their estimates compare prospective scope with the already estimated backlog; they are not inferred from completed code or substituted for missing start-of-sprint estimates.
The historical [US-06](https://github.com/iteam7/gateway7/issues/35) remains in its existing milestone with no recorded estimate; its closed state supplies neither story points nor Customer acceptance, so the `8 SP` subtotal is not a reconstructed total for the original sprint.

All eight Assignment 4 carryover tasks created on 25 October retain their placement, as required by [task #95](https://github.com/iteam7/gateway7/issues/95); no unfinished historical work is silently moved or closed by this update.
New selection sets the sprint milestone, distinct native Responsible and Accountable values and exactly those two assignees together; scheduled tasks also carry native Priority.
Unselected refined stories retain their estimates without a milestone, role values or assignees.

The [31 October confirmation](https://github.com/iteam7/gateway7/blob/7fa1eced4183c17f2cac9df41bb970a0075ef65f/reports/week-05/meeting-follow-up.md#customer-verdicts) establishes acceptance of both currently estimated selected stories.
The `8 SP` result is the known SPRINT-05 scope, not a recreated original commitment or a point total for accepted stories still placed in older sprint milestones without estimates.
The remaining open SPRINT-05 issues, tasks #138 and #139, were explicitly moved to SPRINT-06; SPRINT-05 now has zero open issues.
Tracker correction, 8 November 2026: [SPRINT-05](https://github.com/iteam7/gateway7/milestone/3) is closed, with its closure recorded on 31 October at 13:50:52 UTC and all 11 issues closed.
This live check supersedes the earlier statement that milestone closure remained blocked; it does not supply the missing original planning commitment.
The [SPRINT-04 actions](https://github.com/iteam7/gateway7/blob/main/reports/week-04/sprint-retrospective.md#actions) still require the tracker and review records to show their outcome, including the Customer review and remaining Windows work.
The completed [testing-plan task #137](https://github.com/iteam7/gateway7/issues/137) is preserved in the testing rows below; no new result is claimed by the planning update.

#### REL-05

- **Released:** [v0.3.0](https://github.com/iteam7/gateway7/releases/tag/v0.3.0) on 2026-10-31.
- **Checked QRs:**
  - [QR-01](quality-requirements/qr/QR-01.md).
  - [QR-02](quality-requirements/qr/QR-02.md).
  - [QR-03](quality-requirements/qr/QR-03.md).

The [Quality Requirement Testing Plan](#quality-requirement-testing-plan) records the result and sprint of each test.
This sprint index includes the 31 October cross-platform reliability check performed after publication; it does not change the published v0.3.0 tag or backdate that check to the release cut.

### SPRINT-06

Provisional goal: a reviewer can verify configured model permissions and assess gateway usage and failures without recording raw prompts, responses or provider secrets.

- **Due:** 2026-11-08
- **Sprint Backlog:** [Current SPRINT-06 milestone](https://github.com/iteam7/gateway7/milestone/4)
- **Planned Velocity:** The original planning commitment was not recorded; the later scheduled-scope estimate below does not reconstruct it.
- **Current scheduled scope:** 21 SP: [US-04](https://github.com/iteam7/gateway7/issues/33) (5), [US-14](https://github.com/iteam7/gateway7/issues/174) (8) and [US-15](https://github.com/iteam7/gateway7/issues/175) (8).
  This tally is not evidence of the original planning commitment or planned velocity.
- **Completed-story checkpoint, 8 November:** 5 SP, US-04 (5), following its unchanged-criterion reconciliation in [PR #209](https://github.com/iteam7/gateway7/pull/209) and the earlier Customer acceptance in [DEC-020](decisions.md#dec-020).
- **Closeout status, 20 November:** The sprint milestone remains open and still contains both 8 SP stories.
  US-14 is open. US-15 was closed on 13 November by team-lead instruction, and the [closure record](https://github.com/iteam7/gateway7/blob/main/reports/week-07/ai-usage.md#2026-11-13--issue-housekeeping-for-previous-sprints) identifies no recorded Customer acceptance.
  The 5 SP completed-story checkpoint stands. The team still needs to record the disposition of open work and final Actual Velocity at closeout.
- **Future candidates:** [US-07](https://github.com/iteam7/gateway7/issues/36), [US-08](https://github.com/iteam7/gateway7/issues/37) and [US-13](https://github.com/iteam7/gateway7/issues/141) total 16 SP; the team has not confirmed the scope for the next two sprints.

The [Week 6 readiness record](https://github.com/iteam7/gateway7/blob/main/reports/week-06/release-readiness.md) links the prepared package candidate, upgrade note and remaining operator handoff.
The [Week 6 retrospective](https://github.com/iteam7/gateway7/blob/main/reports/week-06/sprint-retrospective.md) already records the held retrospective, its four actions and the outcomes of the Week 5 carried actions.
The [REL-06 release](#rel-06) and formal sprint closeout remain pending.

#### REL-06

### SPRINT-07

Proposed goal, pending team confirmation: UT-01 has a runnable, instrumented usability-test design and a prepared recruitment and private-data path for counted sessions.

- **Due:** 2026-11-15
- **Sprint Backlog:** [the issues scheduled into SPRINT-07](https://github.com/iteam7/gateway7/milestone/5)
- **Planned Velocity:** 0; manually summed on 2026-11-13 from the milestone's selected work: seven tasks and no stories, so the story-point sum is 0.
- **Actual Velocity:** 0; the sprint carried tasks only, so there are no completed stories to sum. The design, instrumentation and Customer-review work completed, and the counted sessions, results and verdict moved to SPRINT-08.

The current selection and dependency order are recorded in [planning issue #266](https://github.com/iteam7/gateway7/issues/266), not copied here.
The 2026-11-13 tracker audit found native Priority High, distinct Responsible and Accountable values and exactly those two assignees on each of the seven selected tasks.
These existing allocations are preserved; they do not appoint the later execution tasks' unconfirmed roles.
This records the dated tracker audit, not a reconstructed planning ceremony or an agreed goal.
Instrumentation implementation belongs to this sprint; the teammate pilot is non-counted and supplies no usability result or QR verdict.

Before planning is complete, the team must confirm the proposed sprint goal and future execution allocations.
The confirmed UT-01 design records the SPRINT-08 session arrangement window and session roles; exact private appointments and an actual Customer execution agreement remain outstanding.
The design review must settle the execution agreement with Customer; no such agreement is asserted here.
The proposed execution candidates and outstanding decisions stay in #266 until they can be opened from the task form and selected with native scheduling fields.

Reconcile the planning and refinement criteria in [#176](https://github.com/iteam7/gateway7/issues/176), [#138](https://github.com/iteam7/gateway7/issues/138) and [#139](https://github.com/iteam7/gateway7/issues/139) against their original scope before any reschedule; this plan neither closes them nor reconstructs their past velocities or story estimates.
The Week 6 release and closeout remain [#189](https://github.com/iteam7/gateway7/issues/189) and [#190](https://github.com/iteam7/gateway7/issues/190), with no duplicate Week 7 completion claim.

#### REL-07

- **Released:** [v0.4.0](https://github.com/iteam7/gateway7/releases/tag/v0.4.0) on 2026-11-14.
- **Checked QRs:** None.

The [Quality Requirement Testing Plan](#quality-requirement-testing-plan) records the result and sprint of each test.

### SPRINT-08

Goal pending team confirmation: establish what representative users can complete in UT-01, triage the evidence, and use the configuration evaluation to make REL-08 easier to verify and hand off.

- **Due:** 2026-11-21
- **Sprint Backlog:** [SPRINT-08 milestone](https://github.com/iteam7/gateway7/milestone/6)
- **Planned Velocity:** The six tasks recorded at the 20 November 2026 tracker checkpoint contribute 0 SP.
  The checkpoint also contains [US-09](https://github.com/iteam7/gateway7/issues/38), already closed before Week 8, with no native Story Points value.
  The original story-point total is unverified.
  No new story points are forecast for the selected task work.

- **Actual Velocity:** 0; the sprint carried tasks only, so there is no completed story to sum.
  The counted UT-01 sessions, the results and the `QR-06` verdict, the configuration inventory and its evaluation, and the sprint's documentation tasks completed; the remaining planning confirmation in [#320](https://github.com/iteam7/gateway7/issues/320) and the final evidence, report and submission in [#322](https://github.com/iteam7/gateway7/issues/322) move to `SPRINT-09`.

The 20 November 2026 tracker checkpoint records the task selection, priorities and roles before the documentation and execution work was split.
All six tasks in that checkpoint had matching Responsible and Accountable assignees.
Use the live milestone for later changes, including follow-up tasks that carry no Story Points.
The completed configuration inventory [#302](https://github.com/iteam7/gateway7/issues/302) is linked as evidence from [PR #306](https://github.com/iteam7/gateway7/pull/306) and remains outside the milestone.

**Usability evidence.** Reuse the [UT-01 design](usability-tests/ut-01/README.md#schedule) and reconcile instructor access, consent, recording storage and recruitment in [#269](https://github.com/iteam7/gateway7/issues/269).
Before the first counted session, verify the tested staging commit and date, the participant-code/request-ID link, routing to the test-only store and exclusion from product metrics.
If still pending, this check is due by the start of SPRINT-09 on 2026-11-22.
The Week 7 pilot does not establish Week 8 readiness.

Run the fixed UT-01 sessions, keep raw records private and add same-day sanitized notes.
Update the [UT-01 record](usability-tests/ut-01/README.md) and [usability index](usability-tests/README.md) from the actual private session dates.
Use SPRINT-07 only if every counted session was before 15 November 2026 at 23:59, SPRINT-08 for Week 8 sessions, and both when counted sessions straddle the two sprints.
If sessions slip beyond Week 8, record the actual run sprint and the delay.
Results, finding triage and [QR-06 QRT-01](quality-requirements/qr/QR-06.md#qrt-01) remain Week 8 deliverables.
Record a sample shortfall without a quantitative verdict if fewer than three sessions count.

**Configuration evidence.** Use the [inventory](configuration-plan.md) as the source for the [goal-based evaluation](https://github.com/iteam7/gateway7/blob/main/reports/week-08/cm-evaluation.md).
The evaluation's recommendation informs the handoff and carries no implementation commitment.

**Review, release and submission.** Bring sanitized results and the QR-06 outcome to the Customer Review.
Select a fix only against a triaged finding with a linked acceptance criterion and verification.
The Review, configuration evidence and verified fixes feed REL-08.
Record any fixes moved out of release and finish the retrospective and report before freezing the full main SHA for the separate Week 8 Moodle submission.
Carry forward [#272](https://github.com/iteam7/gateway7/issues/272) as a separate Week 7 submission with its own evidence and checkpoint.

#### REL-08

### SPRINT-09

The Customer checks `UAT-01` to `UAT-03` on the deployed build, the team reports the quality plan results and settles the threshold goals the evidence supports, and `REL-09` records the sprint's close.

- **Due:** 2026-11-29
- **Sprint Backlog:** [the issues scheduled into SPRINT-09](https://github.com/iteam7/gateway7/milestone/7)
- **Planned Velocity:** 0; the sprint carries tasks only, so no selected story adds points.

The plan calls for three user acceptance tests defined before the review and run on the deployed build.
The sprint's tasks cover the review, the UAT runs, the quality plan results, the threshold review, `REL-09`, the report, the retrospective and the AI usage.
The open product candidates stay unscheduled: [US-07](https://github.com/iteam7/gateway7/issues/36) (3 SP), [US-08](https://github.com/iteam7/gateway7/issues/37) (5 SP) and [US-13](https://github.com/iteam7/gateway7/issues/141) (8 SP).
A finding-driven fix stays conditional on actual triage, a linked story and acceptance criterion, and a regression check.

**30 November evidence checkpoint.** The contributor reported three successful real-request checks in a local recorded demonstration sent to the professor for review.
The [UAT record](user-acceptance-tests.md) distinguishes those Team-reported results from university-VM execution and Customer acceptance.
The local build's commit was not captured; recipient feedback was pending at that checkpoint.
The [Week 9 report](https://github.com/iteam7/gateway7/blob/a0a00a1f560650aa154b159771e83a9f456d0aa0/reports/week-09/README.md) records the execution differences and remaining evidence.
**Actual Velocity:** 0; SPRINT-09 contained tasks only and no completed scheduled story points.

The [release preparation](https://github.com/iteam7/gateway7/blob/a0a00a1f560650aa154b159771e83a9f456d0aa0/reports/week-09/release-preparation.md) records the historical upgrade preparation.
REL-09 was published on 6 December, after the Sprint 9 deadline, on the verified main commit `95200caf17ff858ef79fd32a61bc50891f73716b`.
Its exact revision is not established as the build used in the 30 November local UAT.
The later Customer acknowledgement is recorded in the Sprint 10 demonstration report.
Unfinished work remains open; its final unscheduling and milestone closure are separate closeout steps.

#### REL-09

- **Released:** [v0.5.0](https://github.com/iteam7/gateway7/releases/tag/v0.5.0) on 2026-12-06.
- **Checked QRs:** None; no new Sprint 9 quality requirement test result was recorded. See the [Quality Requirement Testing Plan](#quality-requirement-testing-plan).
- **Checked UATs:**
  - [UAT-01](user-acceptance-tests.md#uat-01), SPRINT-09.
  - [UAT-02](user-acceptance-tests.md#uat-02), SPRINT-09.
  - [UAT-03](user-acceptance-tests.md#uat-03), SPRINT-09.

The three UAT results are Team-reported local passes on 30 November, not verification of deployed v0.5.0.

### SPRINT-10

The Customer takes over the MVP on a tagged release, with its limitations, verification evidence and open issues documented for independent operation.

- **Due:** 2026-12-06
- **Sprint Backlog:** [the issues scheduled into SPRINT-10](https://github.com/iteam7/gateway7/milestone/8)
- **Planned Velocity:** 0; the sprint schedules tasks only, with no selected story points.

The contributor confirmed that the Customer positively acknowledged the 30 November recording and watched the final pitch and live product demonstration on 4 December.
All three active UAT journeys were demonstrated, and the Customer asked questions and gave positive feedback.
See the [Sprint 10 demonstration report](https://github.com/iteam7/gateway7/blob/b50d2bd4788b93a374b3908e777874c3ed929770/reports/week-10/meeting-report.md).
The exact pitch build, a formal UAT re-run on deployed REL-10 and explicit handoff acceptance remain unverified.
No further Customer meeting is planned; see the [handoff deviation](https://github.com/iteam7/gateway7/blob/b50d2bd4788b93a374b3908e777874c3ed929770/reports/week-10/handoff-deviation.md#deviations).
The final MVP release was published on 6 December 2026 after the pitch. It is not the build identified by the earlier demonstration.
The final product source is frozen at the protected tag `v0.5.1`.
The deployment of that exact build to the university VM has not been confirmed.

**Actual Velocity:** 0; SPRINT-10 scheduled tasks only, with no completed scheduled story points. There is no later sprint. Unfinished work remains open in the product backlog; final unscheduling and tracker closure are separate closeout steps.

#### REL-10

- **Released:** [v0.5.1](https://github.com/iteam7/gateway7/releases/tag/v0.5.1) on 2026-12-06.
- **Checked QRs:** None; no new Sprint 10 requirement-specific result was recorded in the quality plan. See the [Quality Requirement Testing Plan](#quality-requirement-testing-plan).
- **Checked UATs:** None; all three journeys were demonstrated on 4 December, but a formal re-run on deployed v0.5.1 was not verified. See the [UAT record](user-acceptance-tests.md#the-tests).

The protected final release identifies [commit 47784fb31b779a5dad4483394f4abd494e55bb4d](https://github.com/iteam7/gateway7/commit/47784fb31b779a5dad4483394f4abd494e55bb4d). The release candidate passed all seven CI workflows, including [Python checks](https://github.com/iteam7/gateway7/actions/runs/47665865401), [quality requirements](https://github.com/iteam7/gateway7/actions/runs/47665865430), and [installed plugin authoring](https://github.com/iteam7/gateway7/actions/runs/47665865361). These automated checks do not substitute for a customer acceptance test or VM deployment.

## Quality Requirement Testing Plan

Each row is one quality requirement test and what it found at its last check; the test itself is defined in its requirement's file.

| QR | QRT | Status | Checked | Planned for sprint | Evidence |
| --- | --- | --- | --- | --- | --- |
| [QR-01](quality-requirements/qr/QR-01.md) | [QR-01 QRT-01](quality-requirements/qr/QR-01.md#qrt-01) | Passes | [SPRINT-05](#sprint-05) | [SPRINT-05](#sprint-05) | [Main native Windows/Linux CI, 31 October](https://github.com/iteam7/gateway7/actions/runs/41193629459) |
| [QR-02](quality-requirements/qr/QR-02.md) | [QR-02 QRT-01](quality-requirements/qr/QR-02.md#qrt-01) | Passes | [SPRINT-05](#sprint-05) | [SPRINT-05](#sprint-05) | [Main CI check job, 31 October](https://github.com/iteam7/gateway7/actions/runs/41130602373/job/124320199306) |
| [QR-03](quality-requirements/qr/QR-03.md) | [QR-03 QRT-01](quality-requirements/qr/QR-03.md#qrt-01) | Passes | [SPRINT-05](#sprint-05) | [SPRINT-05](#sprint-05) | [Main CI check job, 31 October](https://github.com/iteam7/gateway7/actions/runs/41130602373/job/124320199306) |
| [QR-03](quality-requirements/qr/QR-03.md) | [QR-03 QRT-02](quality-requirements/qr/QR-03.md#qrt-02) | Passes | [SPRINT-05](#sprint-05) | [SPRINT-05](#sprint-05) | [Operator-reported staging check, 31 October](https://github.com/iteam7/gateway7/blob/5d64cf6d96e6842b991df0569f740cf14ce2e382/reports/week-05/quality-checks.md#staging-check) |
| [QR-05](quality-requirements/qr/QR-05.md) | [QR-05 QRT-01](quality-requirements/qr/QR-05.md#qrt-01) | Not verified | None | [SPRINT-06](#sprint-06) | None |
| [QR-06](quality-requirements/qr/QR-06.md) | [QR-06 QRT-01](quality-requirements/qr/QR-06.md#qrt-01) | Passes | [SPRINT-08](#sprint-08) | [SPRINT-08](#sprint-08) | [UT-01 results](usability-tests/ut-01/results.md#results) |

The QR-02 and QR-03 CI results were checked on 31 October at `main` commit `a15b1cd14618ee7b5ac423f4aed5ed2f496f405d`.
The job logs show both testability tests and the confidentiality test passing; the suite completed in 46.82 seconds and the separate HTTP demonstration step in 12 seconds.
A separate [Linux QR-01 run](https://github.com/iteam7/gateway7/blob/7fa1eced4183c17f2cac9df41bb970a0075ef65f/reports/week-05/quality-checks.md#qr-01-linux-execution) completed 50 repetitions of each of four failure cases, with exit 0 and no upstream calls.
The later [native Windows/Linux CI record](https://github.com/iteam7/gateway7/blob/5d64cf6d96e6842b991df0569f740cf14ce2e382/reports/week-05/quality-checks.md#qr-01-native-ci-execution-on-31-october) checks the same four cases 50 times on each operating system at `main` commit `6d3555247bfe8007a9963b14394434643dde0652`.
QR-01 QRT-01 now runs at CI level with the original cross-platform pass criterion; both jobs returned exit 0 and zero upstream calls.
The contributor identified `a15b1cd14618ee7b5ac423f4aed5ed2f496f405d` in both OpenAI environments and confirmed successful health, readiness and chat checks on 31 October.
These operational results are member-reported, not an independent image inspection.
The contributor later explicitly reported `PASS QR-03 QRT-02` on staging and confirmed that this run used the same deployed `a15b1cd14618ee7b5ac423f4aed5ed2f496f405d` revision.
The [dated operator record](https://github.com/iteam7/gateway7/blob/5d64cf6d96e6842b991df0569f740cf14ce2e382/reports/week-05/quality-checks.md#staging-check) identifies its source and the measured predicate implied by that reported PASS; no raw counter lines or independent VM inspection are claimed.
On 31 October, azamatbayramov subsequently clarified that campus HTTP access is available, superseding the earlier SSH-only description.
This is a member-reported access clarification, not an independent network check or a substitute for the separately recorded QRT results.
The published release targets the confirmed production commit `a15b1cd14618ee7b5ac423f4aed5ed2f496f405d` and its actual passing CI; the later QR-01 check on `6d3555247bfe8007a9963b14394434643dde0652` is not an exact-tag execution record.
The initial automated approval-review blocker was resolved by the contributor's subsequent informed authorisation; the REL-05 block records the actual published tag, not a documentation-only revision.

## Progress Monitoring

- **Review:** proposed team review every Thursday at 18:00 Europe/Moscow, before Saturday's 23:59 deadline and separate from the Customer meeting; the team still needs to confirm this cadence.
- **Checked by:** each scheduled issue's Responsible member presents implementation evidence, its distinct Accountable member checks the acceptance criteria, and the whole team compares the sprint goal with completed work and unresolved gates.
- **Review inputs:** read the [threshold of success](threshold-of-success.md) and [risk register](risks.md), review each trigger and response, and record outcomes in the artifact they change; a threshold change or candidate removal requires the Customer's recorded decision.
- **Testing plan:** read every row of the [Quality Requirement Testing Plan](#quality-requirement-testing-plan) that is not `Passes`, and keep its result and planned sprint until a new check is recorded.
- **Visible at:** the [Sprints table view](https://github.com/orgs/iteam7/projects/1/views/3) and [GitHub sprint milestones](https://github.com/iteam7/gateway7/milestones), with the table's reported configuration described in [CONTRIBUTING.md](https://github.com/iteam7/gateway7/blob/main/CONTRIBUTING.md#project-views-and-scheduling).
- **Refinement:** the SPRINT-06/07 horizon retains the previously refined configured-access and offline-plugin candidates, [US-07](https://github.com/iteam7/gateway7/issues/36) at `3 SP` and [US-08](https://github.com/iteam7/gateway7/issues/37) at `5 SP`, and adds [US-13](https://github.com/iteam7/gateway7/issues/141) at `8 SP` for SPRINT-06 consideration on 30 October under [task #139](https://github.com/iteam7/gateway7/issues/139).
  Refinement stays in the issues through runnable criteria, dependencies, owning-specification links and native estimates; none exceeds `13 SP`, so this pass requires no split and produces no separate refinement document.
  US-13 remains a future candidate with its owning [FR-012](functional-requirements/fr/FR-012.md) on main; [task #139](https://github.com/iteam7/gateway7/issues/139) retains the refinement and selection checks.
  The future candidates remain without a milestone, Responsible, Accountable or assignees until selected; a horizon is not a capacity commitment.
- **Scheduling gate:** actual selection sets the existing sprint milestone, two distinct native Responsible/Accountable values and exactly the same two assignees together, plus Priority for a task.
  The SPRINT-05 backlog preserves the carryover placement while the new US-12 selection and prospective US-05 estimate are recorded on 30 October; this update does not certify every legacy issue's fields.
- **Velocity check:** sum selected stories' native estimates by hand and distinguish the new remaining-scope forecast from the unavailable original commitment.
  At close, count only completed, Customer-accepted stories with recorded estimates and document actual rescheduling; absent historical estimates or acceptance evidence do not imply zero velocity.
- **Tracker reconciliation:** the 30 October pass checks the existing SPRINT-05 milestone, native estimates and the new story's scheduling against the plan; the legacy US-06 estimate and its unreported Customer verdict remain unresolved evidence gaps, while DEC-020 records the accepted stories.
  The Accountable reviewer checks the live tracker before accepting [task #138](https://github.com/iteam7/gateway7/issues/138); a local plan edit alone does not settle those gaps.
- **Release check:** verify the tag on `main`, changelog, Customer decisions and remaining work before closing a sprint; reschedule unresolved issues explicitly and protect published tags from movement and deletion.
