# Project reflection — Gateway7

## Lessons learned

The project records five lessons about validating a product, integrating its dependencies, measuring real use, preserving reproducibility and closing a release.
The observations below come from the public project record.
The proposed next-project practices are for the team to review and endorse; they are not a claim that a separate reflection meeting has already taken place.

## Lesson 1

**What happened:** During the [Week 5 customer review](../week-05/meeting-report.md#summary), a narrated walkthrough did not make individual story verdicts sufficiently clear.
Customer asked for three or four substantial scenarios with visible stories, exact criteria and explicit verdicts ([DEC-018](../../docs/decisions.md#dec-018)).
By the final pitch, the team could demonstrate the three defined acceptance journeys, but explicit release-specific verdicts were still absent.

**Lesson:** A working demonstration is useful feedback, but it does not replace acceptance against a particular criterion and a particular build.

**Next time:** Agree on the observable results while refining each story, prepare the three or four representative journeys before each review, and capture a separate verdict and exact build identifier for every tested journey.

## Lesson 2

**What happened:** The [Week 5 review](../week-05/meeting-report.md#summary) exposed a real harness integration requirement when streaming was not yet supported.
The team later verified the pinned OpenCode CLI with a synthetic upstream and disposable PostgreSQL in [PR #379](https://github.com/iteam7/gateway7/pull/379).

**Lesson:** A service that works in isolation can still fail at the protocol boundary.
A real client paired with a controlled upstream makes interoperability failures reproducible without depending on live inference or credentials.

**Next time:** Add a real-client smoke test as soon as the first integration is selected.
Keep the upstream deterministic, and verify request/response semantics, tool replay, authorization and restart behavior before expanding the feature set.

## Lesson 3

**What happened:** All three counted participants completed the first-request task unaided, with median SEQ 6/7; however, two did not recover from a denied model within the task's time limit.
The [Week 8 report](../week-08/README.md#usability-test) separates the human observations from telemetry, whose online event pairs matched.

**Lesson:** A functional success metric and reliable instrumentation do not establish that a user can recover from a failure.
A small usability study can expose a specific recovery problem even when the main journey meets its criterion.

**Next time:** Design both the happy path and one failure-and-recovery task before the first usability session.
Retain sanitized outcome evidence, state sample-size limitations, and schedule a follow-up check for each agreed improvement.

## Lesson 4

**What happened:** The final package-version bump initially could not regenerate its dependency lock locally because of repeated registry timeouts and insufficient offline cache.
An [isolated GitHub Actions run](https://github.com/iteam7/gateway7/actions/runs/47664787503) regenerated the lock using the pinned tool, verified it, and confirmed that only the root package version changed.
The result passed the checks for [PR #394](https://github.com/iteam7/gateway7/pull/394).

**Lesson:** Versioned toolchains, locked dependencies and a portable build environment reduce reliance on one developer's machine.
They also make a release-metadata change auditable without accidental dependency upgrades.

**Next time:** Test the release procedure early using the same pinned environment as CI.
Keep a reproducible lock-regeneration procedure and check that its diff contains only the intended changes.

## Lesson 5

**What happened:** The 30 November local recording and 4 December pitch gave useful customer feedback, but the exact demonstrated commit was not recorded.
The [Sprint 10 demonstration report](meeting-report.md) and [handoff deviation](handoff-deviation.md#deviations) distinguish these demonstrations from the final v0.5.1 release, which was published afterwards.

**Lesson:** A release, its deployment and the customer-facing evidence form one chain.
If the chain is not captured while a demonstration occurs, later documentation cannot reconstruct the tested version or an explicit acceptance decision.

**Next time:** Reserve the release, customer review and evidence-closeout windows at sprint planning.
Record the tag, deployed commit, acceptance results and private-data retention decisions during the review; leave enough time to verify the final submission before the cutoff.
