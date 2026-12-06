# Sprint 10 customer handoff record

## Deviations

The team sent its 30 November 2026 local UAT recording to the Customer and received a positive acknowledgement, as confirmed by a team member during submission preparation.
On Thursday, 3 December 2026, the team delivered the final pitch and demonstrated all three active UAT journeys live to the Customer.
The Customer asked questions and gave positive feedback about the product.
The [Sprint 10 demonstration report](meeting-report.md) records the available evidence and its limits.

The [Week 9 review record](../week-09/meeting-report.md#user-acceptance-tests) records three Team-reported local passes for [masking and redaction](../../docs/decisions.md#dec-023), [request blocking](../../docs/decisions.md#dec-024) and [model access](../../docs/decisions.md#dec-025).
The later acknowledgement updates the earlier record of pending feedback without changing the historical local test results.

The 3 December pitch provided live Customer-facing demonstration evidence but was not a separate formal Sprint 10 handoff.
The exact tested tag and commit, university-VM environment, full per-test assertions, explicit per-test verdicts and acceptance of the complete handoff were not confirmed.
No further Customer meeting is planned.
The three formal REL-10 UAT checks therefore remain unverified; the [UAT record](../../docs/user-acceptance-tests.md#the-tests) preserves this distinction.
REL-10 was published on 6 December as [v0.5.1](https://github.com/iteam7/gateway7/releases/tag/v0.5.1), after the 3 December pitch. The final tagged commit passed all seven automated CI workflows, but the exact release was not established as the demonstrated build. The [release record](../../docs/project-plan.md#rel-10) therefore records Checked UATs as None. University-VM deployment of the tagged version remains unconfirmed.
The [handoff document](../../handoff.md) lists the available deliverables and outstanding evidence.
