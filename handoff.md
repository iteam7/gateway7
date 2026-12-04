# Gateway7 customer handoff

Gateway7 lets an application send text chat through a team's model-access rules and ordered Python middleware.
Start with the [synthetic quickstart](docs/quickstart.md) to see the request and answer filters without a provider account.

The [Week 9 preparation](reports/week-09/README.md#handoff-preparation) records the starting point.
The team reports sending the customer the recording of its 30 November 2026 local UAT run. The formal Sprint 10 handoff did not take place and no further meeting is planned. The local tag and commit were not captured. A separate deployed REL-10 run, customer receipt and acceptance remain unconfirmed. See the [Sprint 10 deviation](reports/week-10/handoff-deviation.md#deviations).

| Item | Status | Where it lives |
| --- | --- | --- |
| MVP and REL-10 | Release identification pending. Confirm the protected SemVer tag and its full commit against the deployed revision. | [Release record](docs/project-plan.md#rel-10) and [published releases](https://github.com/iteam7/gateway7/releases) |
| Repository | Source, configuration examples and change history are public. | [Gateway7 repository](https://github.com/iteam7/gateway7) |
| Deployment instructions | Operator guide available. | [Deployment](docs/deployment.md) |
| Handoff UAT results | No verified REL-10 run for any of the three journeys. The 30 November local passes belong to Week 9. No customer verdict was supplied. | [Test definitions and run history](docs/user-acceptance-tests.md#the-tests) |
| Deployed data | Export, access, retention and deletion arrangements have not been confirmed. | Record agreed handling in the handoff decision. Private transfer details belong in the Week 10 Moodle wrapper under **For customer**. |
| Product documentation | Run a synthetic example, configure a provider or write a plugin. | [User README](README.md), [setup](docs/setup.md) and [plugin authoring](docs/authoring.md) |
| Dashboards and access | Operator instructions available. Private access delivery awaits confirmation. | [Monitoring](docs/observability.md) and **For customer** in the Week 10 Moodle wrapper |
| Credentials | Production address, test access and backend credentials are exchanged privately. Delivery awaits confirmation. | **For customer** in the Week 10 Moodle wrapper |
| Limitations | Each instance uses one configured provider. These UATs cover text chat. Streaming requires the OpenAI provider, and early delivery depends on the active middleware. See the [API](docs/api.md) and [provider setup](docs/setup.md). Middleware runs in process and must be trusted. Protect monitoring endpoints and configure TLS for shared use. The Week 9 budget rejection remains unexplained. | [Supported usage](README.md), [budget rules](docs/admin-controls.md#pricing-and-budgets) and [budget observation](reports/week-09/meeting-report.md#user-acceptance-tests) |
| Open issues | Outstanding work is tracked here. | [Repository Issues](https://github.com/iteam7/gateway7/issues) |
| Private usability-data deletion | Completion, date and any approved repository privatisation await confirmation from the custodian. | Dated confirmation belongs under **For customer** in the Week 10 Moodle wrapper. |
| Usability results | Sanitized findings from three counted sessions are available. | [UT-01 results](docs/usability-tests/ut-01/results.md) |
