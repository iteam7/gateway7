# REL-09 release preparation

This is preparation for the remaining Sprint 9 release steps, not a published release record.
The source package already reports `0.5.0`; no version, tag, release date or publication is created by this document.
The product baseline used for this preparation is [ee7afa0eb31c670460ad1da116eb8e8ec13ac4fb](https://github.com/iteam7/gateway7/commit/ee7afa0eb31c670460ad1da116eb8e8ec13ac4fb), not an identified commit from the local recording.

## Upgrade preparation

The curated [Unreleased changelog](../../CHANGELOG.md#unreleased) includes the operator administration/plugin workspace and the managed OpenCode native Responses option.
The native profile remains opt-in; its synthetic interoperability checks do not promise a live account's capabilities.

An operator upgrading an earlier plugin-authoring project must account for the breaking authoring contract:

1. Review the current [authoring guide](../../docs/authoring.md#update-an-earlier-authoring-project) before replacing a working installation.
2. Generate a fresh starter separately, then port the reviewed policy and synthetic cases to project manifest schema 1 and fixture schema 2.
3. Run the documented inspect, fixture, unit and installed-wheel checks for the selected profiles before installing the reviewed package into the gateway environment.
4. Update automation that used the removed `plugin test --config ... --fixtures ...` form or schema-1 fixtures.
5. Follow the [deployment procedure](../../docs/deployment.md) and preserve the existing private configuration, credentials and durable administration data through the documented backup/deployment process.

The generated dependency range is `gateway7>=0.5.0,<0.6`; it describes compatibility with the reviewed build, not proof that a particular package index has published it.
Middleware API 2 and provider transport API 1 are unchanged.
Arbitrary Python plugin installation remains a trusted server/deployment operation; the supported declarative activation workflow is described in the [administration guide](../../docs/admin-controls.md).

## Evidence still needed

- The [UAT record](../../docs/user-acceptance-tests.md) contains the contributor-confirmed local passes and their uncaptured-build limitation.
- Recipient feedback, a Customer verdict, handoff expectations and any selected same-sprint rework have not been supplied in the [demonstration record](meeting-report.md).
- University-VM/build verification and the budget configuration/request diagnosis are not established by the local recording.
- The final release target must be checked on `main`; the existing successful baseline CI does not identify the recording's build.

### Budget diagnosis boundary

The reported limit-exceeded response is not enough to identify its cause.
The existing [budget rules](../../docs/admin-controls.md#pricing-and-budgets) deliberately reserve a conservative request bound; a hard cost rule also needs model pricing and sufficiently known usage.
A large nominal limit alone does not establish that those prerequisites were met.
The follow-up needs the enabled rule's mode, UTC period, user/model scope and token/cost caps; the request protocol and output cap; the canonical model's pricing; and the period's used, reserved and unknown-usage status.
Collect only that non-secret configuration and numeric metadata; provider credentials and message content are not needed for this diagnosis.
No product fix or production-budget verification is claimed in this documentation change.

## Publication sequence

The [course release requirements](https://github.com/inno-itpd/itpd/blob/33e889a8617d04a1c31c4ab395c75cf15224ad4e/requirements/releases-requirements.md#cutting-a-release) and [release-block requirements](https://github.com/inno-itpd/itpd/blob/33e889a8617d04a1c31c4ab395c75cf15224ad4e/requirements/planning-requirements.md#releases) own this sequence.
These steps remain uncompleted by this preparation:

1. Record the available Customer response and actual outcomes, triage any selected rework, and merge the changes included in the release into `main` with their required checks.
2. Choose the SemVer tag against the actual package and existing tags, then cut the protected tag on the reviewed final product commit on `main`.
3. Move the included `Unreleased` entries into the tag-linked, actually dated released section and merge that changelog update before publishing a body that links it.
4. Publish the GitHub release with the tag as its title and an operator upgrade note. Its final line must be the absolute `Full changelog` link to the now-existing released section, with nothing after it.
5. Complete [REL-09](../../docs/project-plan.md#rel-09) only after publication, with the real release date/tag, checked QR index and testing-plan link, and the checked UAT index with its actual evidence boundaries.
6. Finalize the retrospective, compute Actual Velocity from completed stories, and record where unfinished work will go in the plan and final report.
7. Merge the final report and its repository evidence into `main`.
8. Return unfinished Sprint 9 issues to the unscheduled backlog with their assignments cleared and priorities retained, then close the milestone. Take the full main-commit report permalink and downloaded ZIP from the same final commit for the private PDF and actual Moodle submission.

The `REL-09` heading stays empty until publication.
No private wrapper, recording access confirmation, tag or Moodle submission is implied by merging this preparation.
