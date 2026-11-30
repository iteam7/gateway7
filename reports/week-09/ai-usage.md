# AI usage — Week 09

## 2026-11-27 — Prepare the Sprint 9 record, script and plan

- Tool: DeepSeek Harness coding agent with repository file tools, `npx markdownlint-cli2` and the GitHub CLI.
- Work: Wrote `docs/user-acceptance-tests.md` with `UAT-01` to `UAT-03` against the deployed `config/claude.yaml`, wrote `reports/week-09/meeting-script.md`, planned `SPRINT-09` and added the provisional `SPRINT-10` in `docs/project-plan.md`, and corrected the milestone inventory in `CONTRIBUTING.md`.
- Verification: markdownlint-cli2 reported 0 issues on every changed Markdown file; each expected result was traced to its source — `policy_denied` in `gateway7/errors.py`, `model_forbidden` in `docs/authentication.md` and the masking outputs in `config/claude.yaml`; no product code ran and no deployment was checked.
- Boundary: No meeting, decision, UAT run or Customer verdict was created; the script leaves every role `to confirm` and the UAT record has no run rows. Only synthetic values appear: a fake address, a fake number and a test term.
- Team assessment: TODO

## 2026-11-23 — Correct five PR #336 review findings

- Tool: OpenAI Codex with separate implementation, architecture review and verification agents.
- Work: Corrected session publication during cancellation, unrelated-session authentication failures, cancellation-safe management cleanup, mobile keyboard/accessibility navigation and email-preview match counts in the existing pull request.
- Verification: Session and cleanup regressions passed 48 checks on SQLite and disposable PostgreSQL; an independent reviewer repeated 16 backend cases. Console checks passed 34 cases including eight real Chromium journeys and accessibility-tree checks. Email preview/protected-field checks passed 11 cases and the reference middleware suite passed 264 cases; independent policy/console checks passed 102 cases.
- Full suite: 4,656 passed and nine optional/browser cases skipped on the final frozen sources with isolated PostgreSQL; the eight browser journeys passed separately in Chromium.
- Artifacts: A fresh installed wheel outside the checkout matches all 72 shipped sources/assets and passes the ordinary account/session/policy/restart/bearer flow; an independent installed check confirms valid concurrent sessions remain usable and two-address preview counts two matches. Format, lint, types and the strict 99-page site passed. The final full-suite and exact-head CI results are recorded with PR #336.
- Boundary: Only local synthetic accounts and disposable databases were used. No live target, real credential, additional feature, dependency, package version or workflow change was involved.
- Team assessment: TODO

## 2026-11-23 — Administration workspace for #335

- Tool: OpenAI Codex with separate implementation, architecture review and verification agents; GitHub CLI, pytest, Chromium, Docker Compose and the repository documentation tools.
- Work: Implemented password accounts and durable browser sessions, declarative policy administration, and a routed responsive console; updated configuration inventory, architecture and guides.
- Verification: The initial PostgreSQL-backed full suite passed 4,628 cases and skipped five browser/optional cases; two authentication-order regressions and stale local distribution metadata failed. The authentication fix preserved the original strict assertions and passed both previously failing cases plus all session cases on SQLite and PostgreSQL (29 passed); locked environment refresh made the release metadata check pass. Format, lint and package types passed.
- Independent checks: Reviewed access, CSRF, revocation and policy boundaries; exercised a disposable PostgreSQL deployment through a certificate-verified local HTTPS proxy. Secure cookies survived reload, gateway restart and container recreation; logout invalidated the session. Direct HTTP login was rejected. Browser and final artifact results are recorded with the pull request.
- Final artifacts: Built a fresh wheel and compared all 72 package sources/assets with the checkout and installed files. From an isolated environment outside the checkout, exercised account creation, cookie/CSRF authentication, real policy denial, restart, logout, bearer precedence and new asset serving. The demo, 21-file Markdown check and 808-link check passed; the final console run passed 33 cases including seven real Chromium journeys. TechLead independently approved the final browser journey and settled desktop/mobile captures. A repeat Docker build hit the local disk limit; the exact final image and monitoring stack are checked by CI.
- Boundary: Only synthetic accounts, credentials, messages and disposable databases were used. Existing bearer recovery remains available; no custom policy code, dependency, workflow or release changes were introduced. The current course assignment URL returned 404, so no Week 09 assignment-completion claim is made.
- Team assessment: TODO

## 2026-11-23 — Fix Markdown lint errors for #77

- Tool: Codex.
- Work: Added the missing blank line before the Week 8 report heading and restored the final newline in this file.
- Verification: Ran markdownlint on both affected AI-use reports; 0 issues.
- Boundary: Documentation formatting only; no tests or product code changed.
- Team assessment: TODO

## 2026-11-22 — Repair failed Windows checks for #77

- Tool: Codex.
- Work: Inspected the latest Windows CI failures, mapped the 21 failed pytest cases, and corrected the isolated Windows subprocess environment and a platform-dependent path assertion in tests/test_smoke_codex.py.
- Verification: Ran only the 21 cases that failed in the latest Windows CI run; all 21 passed locally in 8.36 seconds. Ruff formatting and lint checks passed for the changed test file. The full suite was not run.
- Boundary: Test-only changes; no product behavior or customer data changed. The Windows CI workflow has not yet rerun on this local change.
- Team assessment: TODO

## 2026-11-30 — Reconcile the Sprint 9 evidence for one aggregate review

- Tool: OpenAI Codex with the GitHub connector and local Markdown editing tools.
- Work: Reviewed the existing Sprint 9 script and retrospective drafts, the published Week 7 and Week 8 records, and merged PRs #337, #376 and #379; prepared an attributed account of the owner's 30 November local demonstration for the requested aggregate pull request, then recorded the three Team-reported Pass outcomes after the owner explicitly confirmed the request results.
- Verification: Compared the owner-supplied date, environment, delivery, request outcomes and budget observation with the public evidence and the current Assignment 9 rules; the assignment is unchanged between course commits 33e889a8617d04a1c31c4ab395c75cf15224ad4e and 218b23acbda91ce24f1fab9023d7103a0a81344a.
- What worked: Reading the source artifacts kept the planned live Review, local technical checks, reported video execution and pending Customer acceptance distinct instead of treating them as the same evidence.
- What needed correction: The initial evidence draft treated the professor who received the video as Customer; the source supports only delivery to the professor and earlier Customer approval of the asynchronous format, so the recipient and acceptance statements were corrected without inventing an identity or a verdict.
- Limits: The recording and private delivery receipt were not inspected; an exact demonstrated build, independent HTTP/counter captures, the budget rejection's cause and Customer verdicts were not supplied. The owner confirmed that the retrospective took place recently and went well, but its exact date, detailed conclusions and adopted actions were not recorded in the supplied summary.
- Additional read-only review: A separate agent used Python 3.12 and Pydantic 2.13.4 for seven passing in-memory assertions against the real AccountingService, the module-level reserve_locked function and request DTOs, covering exact token thresholds, pending reservations, the bounded Responses default and canonical-model pricing requirements for cost limits. No database, server, API or tracked-file write was involved; this was not the locked pytest suite, a Customer UAT or a reproduction of the owner's configuration, and no budget fix is claimed.
- Boundary: No private recording URL, address, credential or raw usability data was added; the Team-reported UAT records do not claim a live meeting, permission exchange, Customer acceptance, deployment, release publication, Moodle submission or product-code change.
- Aggregate preparation and verification: Formater integrated the five existing documentation proposals in an isolated checkout, preserved their source references, and published the reviewed artifact snapshot as `a0a00a1f560650aa154b159771e83a9f456d0aa0` with the existing main commit as its only parent. Maintained-document citations use that immutable snapshot so new evidence is reachable before this aggregate reaches main. Markdownlint checked 168 files with no issues; strict MkDocs and the site checker passed 100 maintained pages and 16,655 links/assets; the offline link check passed for all 168 tracked Markdown inputs. The external check identified only unpublished-main evidence destinations; final publication and CI results belong to the aggregate pull request. Product files, lock files and workflows are unchanged, so no new full product-suite execution is claimed.
- Team assessment: TODO — not recorded in the supplied summary.
