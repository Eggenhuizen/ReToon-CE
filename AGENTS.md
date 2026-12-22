# Working on ReToon CE

Read [CONTRIBUTING.md](CONTRIBUTING.md) and the [CE build instructions](README.md#start-contributing).
Use [source/README.md](source/README.md) for toolchain requirements. Start from the CE source tree.

## Issues and pull requests

- Verify the repository before writing. Open issues and pull requests only in
  [Eggenhuizen/ReToon-CE](https://github.com/Eggenhuizen/ReToon-CE). Target `main`.
  Treat official ReToon repositories and other forks as read-only sources.
- Search existing CE issues first. Discuss larger features and app interface
  changes in a CE issue before coding. Explain compatibility with installed apps
  before extending the interface or raising `APPS_API`.
- Keep each PR focused on one subject. Prefer a configurable app for a
  household-specific feature. Preserve licence notices and mark modified files
  with the change and date. Leave upstream-generated `docs/` alone.

## Local review and testing

1. For visual changes, show the current and proposed layouts side by side at
   device size. Check both themes, contrast, touch targets, dimming and wake-up.
   Group approved refinements into the next release candidate (RC).
2. Run the [quick checks](CONTRIBUTING.md#quick-checks) and tests relevant to
   the change. For web changes, check mobile and tablet widths, keyboard focus
   and Dutch and English labels.
3. Before opening a PR for a device change, test the affected behaviour on a
   physical Toon 2 and on a Toon 1 when possible. If hardware testing is
   pending, report the gap and arrange an authorised test first. Record the
   version, models tested, limitations and recovery steps. Keep host checks
   and hardware results separate.

## Development and official releases

- The daily build checks official releases. Verify the source commit for the
  release, merge it into Development and review conflicts against CE behaviour.
  Preserve CE-specific files, including these instructions and the Claude import.
- The pipeline publishes tested CE source to `main` and creates a
  `ce-<base>-rc<number>` tag after the ARM build and automated checks pass.
  On conflict or failure, keep the last working build. If GitHub has independent
  commits, integrate them and retest. Never force-push or move a published RC tag.
- Describe user-visible changes in English in the release commit. Verify the
  automatic [README update](README.md#versions-and-updates) on GitHub for every
  RC. Mark a version as tested on Toon 2 only after the hardware verifier and
  feature checks pass. Confirm the README reflects that result.

## Installation and Stable

- Keep deployment local. Obtain explicit owner approval for each installation.
  Follow the [installation procedure](README.md#local-installation-on-toon-2).
  Check the base firmware, previous version, package integrity, backup and
  rollback route. Explain any restart and heating interruption before proceeding.
  A CE display package cannot be flashed as a firmware image.
- Freeze the chosen candidate by tag, commit and package checksum while
  Development continues. Monitor that build for seven days. Record planned
  interruptions and review gaps, unexpected restarts, boiler connectivity,
  memory trends and physical controls. Keep results from different builds separate.
- Keep the preview, release notes and GitHub draft aligned with the selected
  candidate. Identify the CE version and underlying ReToon version separately.
  Review the evidence with the maintainer and obtain explicit approval before
  promoting or publishing Stable. Installation requires separate approval.

## Screenshots and private data

Refresh affected [gallery images](README.md#screenshots) after approved hardware
tests. Label the build shown, identify mock-ups and use descriptive alt text.
Verify links in the README and draft. Replace camera feeds with opaque
placeholders before saving shareable images. Exclude credentials, QR codes,
addresses and private identifiers. Use sample data unless the owner explicitly
approves sharing the details shown. Check the exported files before staging.

Keep raw captures, device backups, private test records, deployment scripts,
build outputs and installation packages out of Git and public discussions.
Report security concerns privately to a maintainer.

<!-- ReToon CE, 2026-12-22. Adapted upstream guidance for CE development and releases. -->
