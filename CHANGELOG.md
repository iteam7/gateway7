# Changelog

All notable changes to Gateway7 are recorded here.
The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow [Semantic Versioning](https://semver.org/spec/v2.0.0.html) with tags prefixed by `v`.

## [Unreleased]

## [0.5.1] - 2026-12-06

### Changed

- Publish the final Gateway7 package as version 0.5.1. Product behavior and dependencies are unchanged from 0.5.0.

## [0.5.0] - 2026-12-06

### Added

- An operator plugin workspace for editing, previewing and explicitly activating draft chains, with optional local-model suggestions and editable synthetic cases.
- Password sign-in for administrator-created operator accounts, durable revocable browser sessions, a seven-day remembered-login option and a task-focused administration sidebar.
- No-code literal guard/redaction and email/phone masking policies with bounded plain-text preview and live global or per-client assignments that retain the configured middleware baseline.
- Named expiring application keys and administrator/viewer operator credentials, searchable user metadata and defaults, revision-checked edits and attributable audit history.
- Precise UTC usage history with hourly/daily series, captured model prices, estimated costs, durable daily/monthly token and cost budget reservations, protected request diagnostics and configurable retention.
- Live single-provider settings and model aliases with write-only encrypted credentials, connection checks and safe draining of replaced adapters.
- Installed same-backend backup/restore commands for private, versioned management snapshots, with validation and empty-target recovery.
- Readiness/database and exporter delivery metrics, Responses-aware Grafana panels and operational Prometheus alert rules.
- Project-aware plugin scaffolding with request-guard and two-way-redactor starters, a public typed text-policy helper, local agent contracts, editable unit tests and generated Ruff/strict mypy configuration.
- Schema-2 synthetic fixtures for Chat, typed tools, native Responses and eligible early streams, with per-profile evidence, source-aware inspection and safe actionable diagnostics.
- One-command loopback plugin development with owned synthetic HTTP services, scrubbed credentials, automatic ports and cross-platform cleanup.
- Opt-in durable user administration in the operator console: create, edit, suspend and delete accounts, issue or revoke one-time client tokens, and apply model access, limits and additional middleware without restarting.
- PostgreSQL-backed administration through a health-checked Compose service and durable volume, with explicit local SQLite storage retained as an alternative.
- An opt-in OpenCode V2 Responses profile and [local managed PostgreSQL workflow](docs/setup.md#local-managed-postgresql-and-opencode).

### Changed

- Raise the default Gateway7 request-body cap to 10 MiB and bound the shared ingress payload buffer to 64 MiB per worker; explicitly configured lower body caps still apply.
- Managed writes now require the current `If-Match` revision, and new usage reports use precise UTC `[start, end)` intervals; historical daily totals retain their original precision.
- Prometheus token totals preserve independently known input and output counts when the other direction is unavailable.
- **Breaking plugin-authoring change:** Project manifests now require schema 1 under `[tool.gateway7.plugin]`, and synthetic fixtures now require schema 2.
  Generate a fresh starter and port reviewed policies and cases to the declared profiles before testing or serving them.
  The middleware API stays at version 2 and the provider transport API stays at version 1.

### Fixed

- Accept native Responses function-call delta padding and cache-write token details without replaying padding or changing token accounting.
- Generate draft test cases for the selected plugin and select its request or response phase for preview.
- Keep early Chat responses bound to the selected model while live provider defaults change.
- Release unused durable budget reservations when cancellation occurs before an upstream call.
- Preserve the replacement credential and authenticated session when an operator rotates their own key.

### Removed

- Remove support for schema 1 synthetic fixtures and the old `plugin test --config ... --fixtures ...` flags.

## [0.4.0] - 2026-11-14

### Added

- Explicit private JSON credential loading for local `gateway7 serve` startup, with existing environment values taking precedence and no automatic file discovery.
- Optional provider/client model restrictions and an authenticated, bounded cached OpenAI model catalog; catalog membership neither gates authorization nor certifies endpoint compatibility.
- A read-only operator web console displays safe client configuration, limits, usage and startup middleware capabilities with isolated authentication and packaged local assets.
- An opt-in operator-only client usage snapshot reports known and unknown directional source usage and terminal provider outcomes without retaining request or response content.
- Optional additional per-client middleware chains retain all global policies, isolate client rules and validate references before plugin construction.
- Optional per-client request-rate quotas with monotonic refill, safe Retry-After responses and no charge for pre-admission rejects or task-creation rollback.
- Optional per-client concurrency limits with isolated 429 admission and leases held through response delivery and cancellation cleanup.
- Stable configured client identities independent of token rotation and restart-based account suspension with enabled: false.
- Opt-in early Chat Completions text via `X-Gateway7-Stream-Mode: early` for compatible request-only middleware, with backpressure and delayed validated tool calls; full-response checked delivery remains the default.
- A bounded `gateway7_http_request_outcomes_total` counter separates terminal stream failures and cancellations from the HTTP status sent, including requests ending without a response.
- A closed native `/v1/responses` HTTP subset with native policy hooks, ordered structured tool turns, default checked JSON/SSE and independent opaque-content/hosted-tool consent; this does not establish full Responses or live Codex compatibility.
- A typed native early-text opt-in contract preserves native identity/order for a bounded leading assistant prefix; complex profiles retain final checked output without an all-profile first-token latency promise, and end-to-end/container verification remains pending.
- Optional privacy-safe chat start/completion events for OpenPanel, with server-owned traffic source, staging/production isolation and the four-metric analytics plan.
- A staging analysability check for per-request log visibility and a five-minute P95 failure series, plus telemetry backend and dashboard setup instructions.
- Optional OpenTelemetry export of one structured log record and one request-duration histogram observation per API request to an OpenObserve organization per environment, switched by `TELEMETRY_ENABLED`, with the SLI-01 and per-request log queries in the observability plan.

### Fixed

- Complete local startup cancellation when middleware suppresses cancellation, retaining the original cancellation and restoring the credential overlay before cleanup.
- Reject ambiguous native and Chat HTTP JSON, including duplicate members, nonfinite numbers and invalid Unicode, before middleware or provider calls.
- Bound final native and nonstreaming Chat JSON delivery by the request deadline, including blocked ASGI sends.
- Preserve safe route-owned Allow headers on HTTP 405 errors without reflecting arbitrary exception headers.
- Complete owned Chat provider stream cleanup after cancellation, sharing the cancellation-safe close behavior with Responses.
- Preserve timeout and external-cancellation precedence when a Chat provider suppresses cancellation, while retaining known source usage.
- Validate required middleware topology and all factory signatures before constructing any plugin instance.
- Bound YAML configuration files and validate aliases, duplicate keys, node counts and nesting before constructing configuration values.
- Reject ambiguous, nonfinite, invalid-Unicode or excessively nested Chat SSE event JSON before delivering any of its text.
- Revalidate nested Chat middleware object state so copied extra fields, invalid descendants and cycles cannot bypass boundary validation.
- Reject partial Responses usage whose reported directional or detail counts exceed a reported total while preserving unknown counts.
- Generate middleware package dependencies for the running Gateway7 minor release instead of the incompatible pre-0.2 range.
- Exclude ambient OpenTelemetry resource attributes and automatic detectors from exported log and metric resources.
- Retain observed provider-reported Chat usage when response cleanup fails, with strict JSON validation and unknown usage for malformed or oversized bodies.
- Reject ambiguous buffered provider JSON with duplicate members, invalid UTF-8, nonfinite numbers or excessive nesting before Chat response delivery.
- Normalize valid OpenAI `stop` tool turns to `tool_calls`, preserve call-free `length` responses and usage, accept nullable optional SSE tool fields, and use a native OpenCode V2 compatibility profile for the bounded Chat Completions subset.
- Name the denying middleware in policy errors on both chat APIs and report bounded unsupported content-policy actions before startup.
- Align the package, runtime and public OpenAPI version with the next release candidate instead of reporting `0.1.0` for newer release tags.

## [0.3.0] - 2026-10-31

### Added

- OpenAI upstream SSE consumption and checked client SSE with guarded function-tool turns, plus a reproducible OpenCode V2 tool-cycle smoke check.
- Reproducible middleware diagnostics and an offline pipeline-overhead benchmark, with a complete synthetic authoring walkthrough.
- A ready-to-copy OpenAI `.env.example` for one-command live Compose startup and an in-container smoke check.
- Optional startup transport extensions for provider calls, with an HTTP(S) forward-proxy module and environment-referenced proxy credentials.
- An installed `gateway7 smoke` command for bounded live readiness, client access and one chat check, with safe diagnostic reports.
- A concise features guide linking each capability to its stories, behavior and design decisions.

### Fixed

- Generated middleware installation instructions use `uv pip` in the documented environment.
- Live Compose forwards the configured proxy environment variable, with an OpenAI launch and rehearsal recipe.

## [0.2.0] - 2026-10-26

### Added

- Component and numbered request-sequence diagrams, with a code map and lifecycle explanation in the maintained architecture guide.
- A configurable per-process limit of 64 active pipelines by default, with immediate safe HTTP 503 responses when capacity is full.
- Late Week 4 report linking the delivered artifacts and remaining evidence, with the release and submission sequence documented for the team.
- OpenAI-compatible chat completions and model discovery with an explicitly supported non-streaming API subset.
- Gateway client Bearer tokens and per-client access to configured models, enforced before company middleware or provider calls.
- Middleware starter generation and offline fixture checks with expected/actual results and automation-friendly exit codes.
- Server-held OpenAI Chat Completions and Gemini generateContent adapters alongside Claude, with bounded non-streaming calls, normalized token usage and safe provider errors.
- Reference middleware for email masking, configurable block/log content policy and response redaction, with synthetic fixtures and strict settings.
- An installed `gateway7` CLI for configuration validation, serving, a key-free demo and model requests.
- A non-root Docker image and Docker Compose pilot stack with readiness checks, Prometheus and provisioned Grafana dashboards.
- Bounded-label request, provider and middleware metrics, including latency, policy outcomes, errors and reported token usage without prompt or response text.
- Async middleware execution traces with instance, direction, request identifier, outcome and timing.
- Synthetic demonstration of phone masking, a policy guard and response transformation together, plus request-side error/timeout and response-side failure cases.
- Quality requirements priority matrix with four scenarios, and ten functional requirements with their containers and acceptance criteria.
- Container architecture diagram with a reproducible source, responsibilities and state ownership, and three architectural decision records linked to the functional and quality requirements.
- Project glossary of request-flow, plugin and demonstration terms, linked from the documentation site.
- Week 5 Customer Review script covering the missing Week 4 review, Week 3 carry-over and story verdicts for US-01 to US-09.

### Changed

- Customer documentation now starts with a short quickstart and clear paths for application developers, middleware authors and operators, with tested synthetic examples.
- Known canonical token usage is counted when a decoded provider response is rejected, while invalid or unavailable usage remains unknown.
- Upstream failures expose bounded diagnostic reasons in safe logs and a separate metric while retaining existing client errors and provider-call metrics.
- Sprint plan dates and backlog links reconciled with the Assignment 4 calendar, with missing planning, estimation and review evidence stated explicitly.
- Breaking plugin API version 2: replace independent request/response hooks with `handle(request, context, call_next)` and one YAML `middleware` list; responses unwind in reverse order.
- Middleware time budgets cover their own preprocessing and postprocessing, excluding downstream waits, while the complete request remains under one deadline.
- Task and user story issue forms follow the Week 4 shape: the task form applies the `Task` type and requires `Requirements`, the story form adds `Specified by` and checkbox criteria, and neither applies labels.
- The story form applies the `User Story` type, documentation finds stories by that type, and the `task`, `user-story` and `moscow:*` labels are retired.
- Agent instructions in `AGENTS.md` describe the repository layout, checks, conventions and files agents must not edit.
- Demonstration acceptance checklist covers US-01 to US-09 and separates automated mock checks, known gaps and evidence still needed.

### Fixed

- Interrupted `gateway7 chat` requests return exit status 130 and close the pending client connection instead of reporting success.
- Gateway shutdown attempts every initialized middleware and closes the provider even when a plugin shutdown hook cancels or fails.
- Oversized upstream responses are rejected at the first overflowing transport chunk, without consuming later chunks or appending the overflowing chunk to the response buffer.

## [0.1.1] - 2026-10-19

### Added

- Project plan for SPRINT-03 to SPRINT-09, with the first release and weekly progress monitoring.
- Week 3 customer meeting report and decisions reconstructed from the privately supplied transcript, with unresolved story verdicts and Week 4 follow-ups.

### Changed

- Week 3 report links the published documentation, release, merged work and current checks, and identifies the remaining validation and scheduling gaps.
- Assignment 3 follow-up clarifies setup, release and submission steps, plugin timeout limits, and the remaining evidence needed to assess the success threshold.

## [0.1.0] - 2026-10-18

### Added

- Python text-chat gateway with server-held provider credentials, strict input validation and safe error responses.
- Trusted modules installed by restart, separate ordered request and response hooks, and fail-closed execution.
- Phone masking over conversation history and a one-file sample company plugin.
- Deterministic HTTP upstream and repeatable customer demonstration with locked setup instructions.
- Windows PowerShell commands for running the two services manually.
- Definition of Done and contribution guide with task/review standards and setup navigation.
- Locked documentation build with local Mermaid assets, pull-request validation and a main-only GitHub Pages workflow; first deployment pending.

### Fixed

- The one-command demonstration's plugin-installation check now passes on Windows, where it compared backslash paths with POSIX paths.
- The documented test command no longer errors on Windows, where one case's generated test ID exceeded the environment-variable size limit.

[Unreleased]: https://github.com/iteam7/gateway7/compare/v0.5.1...HEAD
[0.5.1]: https://github.com/iteam7/gateway7/tree/v0.5.1
[0.5.0]: https://github.com/iteam7/gateway7/tree/v0.5.0
[0.4.0]: https://github.com/iteam7/gateway7/releases/tag/v0.4.0
[0.3.0]: https://github.com/iteam7/gateway7/releases/tag/v0.3.0
[0.2.0]: https://github.com/iteam7/gateway7/releases/tag/v0.2.0
[0.1.1]: https://github.com/iteam7/gateway7/releases/tag/v0.1.1
[0.1.0]: https://github.com/iteam7/gateway7/releases/tag/v0.1.0
