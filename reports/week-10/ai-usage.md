# AI usage — Week 10

This report records actual tool use, verification, limitations and outcomes. No separate team-wide assessment was recorded; the session-specific observations below are the available evidence, not a collective endorsement.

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

## Initial Week 10 documentation and issue triage

### Tools

OpenAI Codex was used in ChatGPT Work Mode, including its browser and local Git tools.

### How we used them

| Work session | Use and verification | Boundary |
| --- | --- | --- |
| Week 10 issue triage | Checked both pages of the native Responsible filter, then read issue acceptance criteria, dependencies and linked pull requests. Compared course requirements against the live course repository. | Used issue and documentation evidence. No operational outcome or team decision was inferred from a task title. |
| Week 10 README preparation | Used Codex to preserve the documented startup and plugin commands, draft limitations and support text, and create the report headings in [PR #372](https://github.com/iteam7/gateway7/pull/372). Checked the current setup and deployment references and reviewed the two-file comparison on GitHub. | Review approval and documentation CI are separate from the manual comparison. The report placeholder contains headings only. |
| Week 10 link cleanup | Used Codex to locate current public references to private usability evidence, verify the sanitized results destination, and review the four-file diff in [draft PR #374](https://github.com/iteam7/gateway7/pull/374). | The work covered public document links. Retention and deletion still require private verification. |
| Week 10 disclosure | Used Codex to draft this record from work observed in the same session and compare its structure with the course AI Usage Report requirements. | Covers this recorded session only. Add later sessions and any other tool use before final submission. |

### What worked

The native GitHub field and the issue pages gave direct evidence of ownership and dependencies. The GitHub comparison showed the README and its linked report placeholder together.

### What did not work

The local checkout and its cached remote branch predated the upstream README. A terminal attempt to reach GitHub failed, so Codex used the signed-in browser to inspect the current branch and its diff.

## Responsible issue audit and disclosure reconciliation

- Tool: OpenAI Codex in ChatGPT Work Mode with the GitHub connector and local Git.
- Work: Compared the open issue and assignee lists against documented Responsible assignments, checked dependencies and reviewed existing pull requests.
  Reconciled the Codex disclosure in this pull request with the OpenCode disclosure already on `main`.
  Used the native GitHub Responsible filter to confirm the 13 open issues, then traced a failing link check in [draft PR #374](https://github.com/iteam7/gateway7/pull/374) to two remaining references in the Week 7 submission addendum.
  Replaced those references with the public results and removed the explicit private-store name from the consent template.
- What worked: GitHub's issue and pull request records showed which tasks already had review branches and which still needed release, deployment or team evidence.
- What did not work: The local checkout's cached `main` was behind GitHub, and the terminal could not reach GitHub to fetch it.
  Used the connector to read the current repository files and pull request changes.
- Boundary: Used public project and course records.
  Verified the public results path exists and the follow-up commit touched only the addendum and consent template.
  The review did not verify a production rollout, Customer acceptance, private data deletion or a Moodle submission.

## 2026-11-30 — Sprint 9 release and retrospective preparation

- Tool: OpenAI Codex in ChatGPT Work Mode with separate agents for retrospective drafting and evidence checks.
- Work: Compared outstanding Responsible tasks with the GitHub evidence and course rules.
  Curated the Unreleased changelog and aligned the authoring and CLI guides with the package metadata and generated dependency bound in [PR #380](https://github.com/iteam7/gateway7/pull/380).
  Compiled public Sprint 9 evidence and proposed Week 10 actions in [draft PR #381](https://github.com/iteam7/gateway7/pull/381).
- Verification: Compared the branch diffs and read back every changed file from GitHub.
  Confirmed the released changelog sections stayed identical and traced retrospective observations and proposed owners to merged changes and issue assignments.
- What did not work: The exact Week 8 source archive could not be downloaded from the terminal, and its commit was absent from the local Git cache.
  Verified the report permalink through GitHub. The private wrapper, instructor access and Moodle submission are still open.
- Boundary: Used public repository evidence for the PRs.
  The retrospective still needs team confirmation and actual velocity. No release, rollout, Customer acceptance or VM shutdown was verified.

## 2026-12-06 — Final Customer demonstration and handoff evidence

- Tool: ChatGPT with the GitHub connector.
- Work: Reconciled the team member's confirmation of the 30 November recording acknowledgement and the 4 December pitch with the Sprint 9 UAT record and the course's handoff, meeting and UAT requirements.
  Drafted the demonstration report and updated the handoff, deviation declaration, UAT index and Sprint 10 plan in [PR #391](https://github.com/iteam7/gateway7/pull/391).
- Verification: Read the original evidence and course requirements, preserved the historical local UAT results and kept the planned meeting script unchanged.
  Compared the branch files and linked the new report and deviation to their committed versions.
  The PR's automated checks were triggered; their final outcome still requires review.
- What worked: Direct GitHub reads and the member's clarification distinguished the live demonstration from the still-unverified release-specific acceptance checks.
- What did not work: An initial exact-text replacement did not match the existing handoff paragraph; it was stopped before writing, the file was read again, and the replacement was corrected.
- Boundary: The member's account is the source of the Customer feedback.
  No independent pitch recording, exact tested commit, formal handoff acceptance, deployment or private access transfer was verified.
  No private recording links or credentials were committed.

## 2026-12-06 — REL-09 and final release preparation

- Tool: ChatGPT with the GitHub connector.
- Work: Compared the historical Sprint 9 product baseline against the current main commit, checked the package version and existing releases, and retried the failed Windows authoring job.
  Prepared the dated 0.5.0 changelog and upgrade note in [PR #392](https://github.com/iteam7/gateway7/pull/392) and documented the release dependencies on the corresponding issues.
- What worked: The comparison showed that the later main changes were documentation and evidence only.
  All seven workflows on main succeeded after the failed-job rerun; the handoff PR also had seven passing workflows.
- What did not work: The available GitHub connector does not provide tag creation or release publication operations, and a local Git network check could not resolve GitHub.
  Left the changelog PR in draft and identified the manual publication steps instead of claiming nonexistent release tags.
- Boundary: No release publication, VM deployment, final release-specific UAT, team approval or repository closeout is claimed by this preparation.

## 2026-12-06 — Published REL-09 record and final package metadata

- Tool: ChatGPT with the GitHub connector, and the member's local GitHub CLI.
- Work: Verified the published v0.5.0 release and created [PR #393](https://github.com/iteam7/gateway7/pull/393) for the actual release date, evidence boundaries and Sprint 9 velocity.
  Prepared the package and runtime version bump in [draft PR #394](https://github.com/iteam7/gateway7/pull/394) without changing functionality.
- Verification: Checked the release through GitHub, the original task-only milestone, and the repository's package-version and lock regeneration instructions.
- What worked: The member's authenticated CLI supplied the release-publication operation that the connector lacks.
- What did not work: Local network access could not resolve GitHub, and the connector cannot run uv against the checkout.
  The generated lock and final product checks remain pending; no hand-edited lock was committed.
- Boundary: The final tag, final release publication and university-VM deployment were not established by this preparation.

## 2026-12-06 — Regenerate the final release lock in CI

- Tool: ChatGPT with the GitHub connector, GitHub Actions and the member's local uv CLI.
- Work: The member's online lock regeneration repeatedly timed out at PyPI; offline resolution lacked cached package metadata.
  Created an isolated, read-only-permission Actions workflow on a temporary branch to run the pinned uv version against the release candidate.
- Verification: [The generation run](https://github.com/iteam7/gateway7/actions/runs/47664787503) passed both `uv lock` and `uv lock --check`, resolved 61 packages, and asserted that the generated lock differs only in the root package version.
  Applied the generated diff to the release branch after matching the old and new Git blob identifiers.
  [PR #394](https://github.com/iteam7/gateway7/pull/394) contains the package metadata and generated lock, not the temporary workflow.
- What worked: GitHub's runner resolved the unchanged dependency set when the member's local network and cache could not.
- Boundary: The final release and deployment still need their own verification.

## 2026-12-06 — Final release and submission evidence

- Tool: ChatGPT with the GitHub connector, GitHub Actions and the member's local GitHub CLI.
- Work: Verified the published v0.5.1 release, protected tag, all seven successful workflows on the tagged commit, and the documentation-only changes after the tag.
  Merged the independently reviewed final release and handoff record in [PR #396](https://github.com/iteam7/gateway7/pull/396).
  Closed the eight remaining Dependabot pull requests without merging to preserve the code freeze.
  Prepared the [reflection](https://github.com/iteam7/gateway7/pull/397), [retrospective](https://github.com/iteam7/gateway7/pull/398) and [final report](https://github.com/iteam7/gateway7/pull/399) from existing project records and course requirements.
- Verification: Checked the actual release and commit history, preserved the existing threshold verdicts and distinguished Customer feedback on the pitch from a formal final-release UAT.
  Used existing issue ownership and actual review and contribution records; the retrospective's action ratings and next-project practices await human confirmation.
  Confirmed that the private usability repository still exists without inspecting its private contents.
- What worked: Direct repository evidence supported the release, code freeze, previous test outcomes and the final documentation index.
- What did not work: The available evidence does not establish a separate final retrospective, the private data deletion, VM shutdown or release deployment.
  Those facts and final tracker cleanup remain open rather than being inferred.
- Boundary: The report is a review draft, not a claim that the final submission was uploaded or that all requirements were met.

## 2026-12-06 — Confirm final retrospective, VM removal and data deletion

- Tool: ChatGPT with the GitHub connector.
- Work: Recorded the team member's confirmations that the Sprint 10 retrospective took place, the university VM was removed and the private usability repository, recordings and all team-controlled copies were deleted.
  Updated the cleanup, handoff, retrospective and final report drafts.
- Verification: The former private repository returned 404 through the connection that had previously verified access.
  Retained the sanitized UT-01 results and removed the private link-check exclusion in [PR #374](https://github.com/iteam7/gateway7/pull/374).
  The public documents distinguish the date of member confirmation from the actual deletion dates required in the private wrapper.
- Boundary: The member's statements support the closeout confirmation, not independent verification of every local or cloud copy.
  No final-tag deployment or per-test customer acceptance is inferred from the VM removal; the specific retrospective discussion and adopted actions still require team review.

## 2026-12-06 — Correct the final pitch date

- Tool: ChatGPT with the GitHub connector.
- Work: A team member explicitly corrected the final pitch date to Friday, 4 December 2026. Updated the meeting report, handoff, UAT record, release plan, final report, reflection and retrospective to use that date; linked maintained documentation to the corrected evidence revision.
- Verification: Reviewed the date-only correction and the corresponding evidence links. The 30 November local recording and 6 December release, VM removal and data-deletion dates are unchanged.
- Boundary: No product code, release tag, customer verdict, deployment or UAT result was changed. The Moodle wrapper and snapshot must use the final merged commit.

## 2026-12-06 — Final documentation closeout audit

- Tool: ChatGPT with the GitHub connector.
- Work: Compared Assignment 10 and its linked report and retrospective requirements with the merged Week 10 documents. Reconciled the final report and retrospective with the completed [repository closeout](https://github.com/iteam7/gateway7/issues/364#issuecomment-7461781949). Removed unfilled assessment fields from this AI usage report without inventing team feedback. After a team member supplied the retrospective's shared professional-development goal, updated the retrospective and final report to record it; no training plan or deadline was inferred.
- Verification: Checked the seven successful push workflows on [the reviewed main commit](https://github.com/iteam7/gateway7/commit/3c56e7d493d0c63766ee278e49bfe0896cfd0f08), the protected release tag, the absence of open pull requests before this documentation change, and the absence of milestones and assignees on all 27 open issues. Read the closeout issue, its confirmation and the Sprint 9 retrospective before reconciling action outcomes.
- What worked: Direct GitHub evidence exposed stale closeout statements while preserving the distinction between historical demonstrations and formal release acceptance.
- What did not work: The available connector did not independently expose the milestone listing or GitHub Projects ownership and priority fields; those facts are attributed to the recorded team confirmation instead.
- Boundary: The change is limited to final documentation. It does not establish a new customer verdict, final-tag deployment, a separate team assessment, the exact deletion dates or a Moodle upload. Final checks must pass on the merged submission commit.
