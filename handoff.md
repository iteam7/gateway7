# Gateway7 customer handoff

Gateway7 lets an application send text chat through a team's model-access rules and ordered Python middleware.
Start with the [synthetic quickstart](docs/quickstart.md) to see the request and answer filters without a provider account.

The [Week 9 preparation](reports/week-09/README.md#handoff-preparation) records the starting point.
The Sprint 10 release tag, deployed commit, session results and customer decision are pending confirmation.

| Item | Status | Where it lives |
| --- | --- | --- |
| MVP and REL-10 | Release identification pending. Confirm the protected SemVer tag and its full commit against the deployed revision before testing. | [Release record](docs/project-plan.md#rel-10) and [published releases](https://github.com/iteam7/gateway7/releases) |
| Repository | Source, configuration examples and change history are public. | [Gateway7 repository](https://github.com/iteam7/gateway7) |
| Deployment instructions | Operator guide available. | [Deployment](docs/deployment.md) |
| Handoff UAT results | Masking and redaction, request blocking and model access each await a Sprint 10 result, actual runner and tested revision. Customer acceptance is pending. | [Test definitions and run history](docs/user-acceptance-tests.md#the-tests) |
| Deployed data | At handoff agree what needs export, who receives access, and who retains or deletes each copy and when. Arrangements await confirmation. | Record agreed handling in the handoff decision. Private transfer details belong in the Week 10 Moodle wrapper under **For customer**. |
| Product documentation | Run a synthetic example, configure a provider or write a plugin. | [User README](README.md), [setup](docs/setup.md) and [plugin authoring](docs/authoring.md) |
| Dashboards and access | Operator instructions available. Private access delivery awaits confirmation. | [Monitoring](docs/observability.md) and **For customer** in the Week 10 Moodle wrapper |
| Credentials | Production address, test access and backend credentials are exchanged privately. Delivery awaits confirmation. | **For customer** in the Week 10 Moodle wrapper |
| Limitations | Each instance uses one configured provider. These UATs cover text chat. Streaming requires the OpenAI provider, and early delivery depends on the active middleware. See the [API](docs/api.md) and [provider setup](docs/setup.md). Middleware runs in process and must be trusted. Protect monitoring endpoints and configure TLS for shared use. The Week 9 budget rejection remains unexplained. | [Supported usage](README.md), [budget rules](docs/admin-controls.md#pricing-and-budgets) and [budget observation](reports/week-09/meeting-report.md#user-acceptance-tests) |
| Open issues | Outstanding work is tracked here. | [Repository Issues](https://github.com/iteam7/gateway7/issues) |
| Private usability-data deletion | Completion, date and any approved repository privatisation await confirmation from the custodian. | Dated confirmation belongs under **For customer** in the Week 10 Moodle wrapper. |
| Usability results | Sanitized findings from three counted sessions are available. | [UT-01 results](docs/usability-tests/ut-01/results.md) |

After the review, link the actual meeting report, each failed or unrun check and its reason, and the customer's handoff decision here.
If the handoff ultimately cannot take place, record its absence here and link the final report's declaration.
