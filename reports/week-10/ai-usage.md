# AI usage — Week 10

## 2026-11-29 — Managed PostgreSQL and OpenCode Responses ([#378](https://github.com/iteam7/gateway7/issues/378))

- Tool: OpenCode (GPT-6.2 Sol Fast), with separate agents for ingress, Responses compatibility, the smoke harness, documentation and review.
- Work: Combined the managed setup draft with the [#377](https://github.com/iteam7/gateway7/issues/377) parser work, documented the size limits, and extended the synthetic fixture to exercise the larger request and narrowly supported wire metadata together.
- What worked in the earlier drafts: Responses regressions exercised fragmented tool arguments, usage accounting and policy denial.
  Provider probes with synthetic input confirmed the two wire additions and checked tool delivery at the gateway.
  The earlier managed smoke ran the real OpenCode V2.3.2 CLI against the Gateway7 adapter and disposable PostgreSQL with synthetic upstream responses.
  It checked readiness, scoped authentication, key persistence across a gateway restart, complete tool-result replay and denial of a same-named file in a subdirectory.
  The earlier Chat smoke with OpenCode V2.2.5, Bash checks on inherited project names, and optimized-Python checks on Docker socket and loopback binding rejection also passed.
- What did not work: The first synthetic stream omitted required event fields; the fixture was corrected without weakening validation.
  An earlier end-to-end provider probe timed out, and a separate gateway image build timed out while fetching a locked dependency.
- Unified verification: The real OpenCode v2.3.2 CLI ran against a local gateway process with disposable PostgreSQL and an injected synthetic upstream.
  Its two streamed native Responses requests were 70,038 and 70,512 bytes and used the configured 1024-token output cap.
  An invalid request of exactly 10 MiB reached payload validation; one extra byte received HTTP 413 before provider work.
  The scoped client token and model restriction survived a gateway restart against the same PostgreSQL store.
  The smoke passed with fragmented provider metadata, a matching tool-result replay and the final `GATEWAY7_AGENT_OK` marker.
  The exact file read succeeded, the same-named nested read was denied, and the smoke removed only its disposable database project and volume.
  Negative controls confirmed that restoring either the 64 KiB cap or the old parser breaks the same scenario.
  The independent TechLead check passed 965 tests; package format, lint, types, demo, wheel build and Markdown lint also passed.
  The standalone confidentiality probe passed against mocked endpoints; no staging check ran.
  A fresh wheel installed outside the checkout with hash-locked dependencies passed configuration validation and both plugin-authoring smokes.
  All seven shipped Gateway7 YAMLs and the demo and live Compose definitions validated.
  The full locked pytest suite with disposable PostgreSQL 17 finished with 4,715 passed and 25 skipped in 194.65 seconds; its database was removed.
  The strict site build and validation covered 99 pages and 16,390 links and assets; all 248 links in touched public documents passed.
- Container verification: After the package-index connection recovered, the exact final image built from the unchanged Dockerfile and ran `gateway7 --help` as UID:GID `10001:10001`.
  An isolated Compose run on that image passed gateway readiness, authentication, policy, usage, both APIs, and safe metrics checks.
  The PostgreSQL-backed administration smoke verified operator authentication, scoped tokens, policy and usage persistence across gateway restarts, and export.
  Promtool validated four rules, Prometheus scraped the gateway, and the Grafana dashboard and query checks passed.
  These container checks were separate from the pinned OpenCode smoke, which ran the gateway as a local process with disposable Compose PostgreSQL.
- Boundary: The managed smoke uses synthetic credentials and no live inference.
  No live rollout, live inference through the managed setup, or changes to home OpenCode configuration are claimed.
- Team assessment: TODO
