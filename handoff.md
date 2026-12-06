# Gateway7 customer handoff

Gateway7 lets an application send text chat through a team's model-access rules and ordered Python middleware.
Start with the [synthetic quickstart](docs/quickstart.md) to see the request and answer filters without a provider account.

The [Week 9 preparation](reports/week-09/README.md#handoff-preparation) records the starting point.
The team sent the Customer the recording of its 30 November 2026 local UAT run and reports receiving a positive acknowledgement.
On 4 December 2026 the team presented its final pitch and demonstrated all three active UAT journeys live to the Customer, who asked questions and gave positive feedback.
See the [Sprint 10 demonstration report](reports/week-10/meeting-report.md#user-acceptance-tests).
The exact demonstration commit, a separate run on deployed REL-10 and explicit acceptance of the release and handoff remain unconfirmed.
No further Customer meeting is planned; see the [handoff deviation](reports/week-10/handoff-deviation.md#deviations).

| Item | Status | Where it lives |
| --- | --- | --- |
| MVP and REL-10 | Published on 6 December; protected tag v0.5.1 on commit `47784fb31b779a5dad4483394f4abd494e55bb4d`. All seven CI workflows passed on the tagged commit. Deployment of this exact revision remains unconfirmed; the team confirmed on 6 December that the university VM had been removed. | [Release v0.5.1](https://github.com/iteam7/gateway7/releases/tag/v0.5.1), [release record](docs/project-plan.md#rel-10), [tagged source](https://github.com/iteam7/gateway7/tree/v0.5.1) |
| Repository | Source, configuration examples and change history are public. | [Gateway7 repository](https://github.com/iteam7/gateway7) |
| Deployment instructions | Operator guide available. | [Deployment](docs/deployment.md) |
| Handoff UAT results | All three journeys passed locally on 30 November and were demonstrated again at the 4 December pitch; the Customer gave positive feedback. No verified run on deployed REL-10 or explicit per-test verdict was supplied. | [Test definitions and run history](docs/user-acceptance-tests.md#the-tests), [pitch evidence](reports/week-10/meeting-report.md#user-acceptance-tests) |
| Deployed data | Export, access, retention and deletion arrangements have not been confirmed. | Record agreed handling in the handoff decision. Private transfer details belong in the Week 10 Moodle wrapper under **For customer**. |
| Product documentation | Run a synthetic example, configure a provider or write a plugin. | [User README](README.md), [setup](docs/setup.md) and [plugin authoring](docs/authoring.md) |
| Dashboards and access | Operator instructions available. The university VM has been removed; previous VM endpoints must not be presented as live. Private access delivery awaits confirmation. | [Monitoring](docs/observability.md) and **For customer** in the Week 10 Moodle wrapper |
| Credentials | Production address, test access and backend credentials are exchanged privately. Delivery awaits confirmation. | **For customer** in the Week 10 Moodle wrapper |
| Limitations | Each instance uses one configured provider. These UATs cover text chat. Streaming requires the OpenAI provider, and early delivery depends on the active middleware. See the [API](docs/api.md) and [provider setup](docs/setup.md). Middleware runs in process and must be trusted. Protect monitoring endpoints and configure TLS for shared use. The Week 9 budget rejection remains unexplained. | [Supported usage](README.md), [budget rules](docs/admin-controls.md#pricing-and-budgets) and [budget observation](reports/week-09/meeting-report.md#user-acceptance-tests) |
| Open issues | Outstanding work is tracked here. | [Repository Issues](https://github.com/iteam7/gateway7/issues) |
| Private usability-data deletion | A team member confirmed on 6 December 2026 that the private repository and all team-controlled copies of usability data were deleted. The former repository is no longer accessible through the previously authorized GitHub connection. | Dated confirmation belongs under **For customer** in the Week 10 Moodle wrapper; the [sanitized results](docs/usability-tests/ut-01/results.md) remain public. |
| Usability results | Sanitized findings from three counted sessions are available. | [UT-01 results](docs/usability-tests/ut-01/results.md) |
