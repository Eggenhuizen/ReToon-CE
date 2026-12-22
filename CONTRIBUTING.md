# Contributing to ReToon CE

You can help by reporting a problem, comparing layouts or testing a change on a Toon.
Anyone with a GitHub account can submit feedback through [CE issues](https://github.com/Eggenhuizen/ReToon-CE/issues).
Only repository collaborators can open pull requests. Target **main**. Keep CE discussions and changes in this
repository. We use official ReToon repositories and other forks as read-only sources.

## Before you start

- Search existing issues. For a bug, include the Toon model, CE version, underlying
  ReToon version, shortest reproduction steps, expected result and actual result.
  Report security concerns privately to a maintainer.
- Discuss larger features in a CE issue before coding. Before extending the app
  interface or raising `APPS_API`, explain how existing apps will keep working.
  For a dashboard specific to one household, consider a configurable app.
- Follow [Start contributing](README.md#start-contributing) to branch from `main`
  and build from CE sources. If you use an AI assistant, read the
  [shared instructions](AGENTS.md). Claude imports them through [CLAUDE.md](CLAUDE.md).

## Upstream compatibility and future reunification

We want to keep future collaboration with official ReToon possible. Preserve
shared Git history and author credits. Isolate CE-specific behaviour in modules
or apps where practical. Keep unrelated refactors separate so maintainers can
review, reuse or merge a change independently.

Explain how the change affects future upstream merges, existing dashboards and
installed apps. Document any unavoidable divergence and migration steps.
Sharing changes upstream or reuniting the projects would require agreement
between the CE owner and official maintainers. Submit proposals here in CE.

## Quick checks

From the repository root, with Git, Node.js and a POSIX shell installed, run the
following before committing.

```sh
git diff --check
git diff --cached --check
cd source/retoon/toon-ui
sh -n api.sh
node --check web/app.js
node --check web/i18n.js
node test/ce-navigation.cjs
```

The navigation check covers visibility settings, legacy defaults, the shortcut
limit and page duplication. Run the [tests](source/retoon/toon-ui/test/) relevant
to your change too. For example, from `source/retoon/toon-ui`, run
`python3 test/test-boiler-schedule.py` with Python 3 and a host C compiler.
Some tests also require BusyBox, cJSON, Mosquitto, QuickJS or LVGL.
See each test's header for dependencies.

## Review a layout locally

Compare the existing and proposed layouts side by side at device size. Show both
light and dark themes. Check contrast, spacing, long labels and touch targets.
Group approved refinements into the next release candidate (RC).

For web changes, check keyboard focus, phone and tablet widths, and English and
Dutch labels. For documentation changes, check links, headings and examples.

## Hardware checks

Before opening a functional PR, confirm that you or an authorised tester ran
the proposed change on **at least one physical Toon 1 or Toon 2**. Test both
generations when possible. A build, simulator or automated test alone cannot
satisfy this requirement. If you lack hardware, arrange a test through the CE
issue first. Documentation-only PRs need no hardware test.

| Change | Required verification |
| --- | --- |
| General functionality or display | Exercise the changed behaviour on a physical Toon 1 or Toon 2. |
| Generation-specific behaviour | Test on the affected generation. |
| Heating control | Use a physical Toon connected to a working boiler in a controlled test window. |
| Web admin | Use a browser connected to a physical Toon and verify the result on the device. |

Apply all relevant rows. For each device, record the tested commit, model,
CE version, base firmware, steps, expected and actual results. List known
regressions or state that none were observed. Identify untested cases and
report automated checks separately. Include sanitised screenshots for visual
changes following the [privacy guidance](#screenshots-and-privacy).

Obtain the owner's explicit approval for each installation. Explain any restart
and possible heating interruption first. Back up the configuration, confirm the
recovery route and check the model, base firmware, installed version and package
checksums. Follow the [local installation procedure](README.md#local-installation-on-toon-2)
for CE display packages. Never flash a display package as a firmware image.

- **Display** — Check dimming, wake-up, touch controls and behaviour after restart.
- **Navigation** — Try zero and five secondary shortcuts, a duplicated page and
  an older dashboard. Keep WiFi and the information screen reachable.
- **Heating** — Use a test setup or a controlled test window. Record the original
  settings privately, verify that web and display agree, then restore the settings.

## Pull requests

Keep each PR focused on one subject. Use the [PR template](.github/pull_request_template.md)
to link the issue, describe the user-visible change and give reproducible steps.
Include trade-offs, tested models and versions, limitations, and any migration or
recovery steps. Tick only the checks you completed.

Preserve licence notices and mark modified files with the change and date.
Upstream regenerates `docs/`. Put CE guidance in the README or contribution guide.

**Every PR requires explicit approval from the repository owner, @Eggenhuizen,
before merge**, including documentation-only PRs. Request review once the
evidence is complete. Approval must be recorded on the PR for the current
revision. After new commits, repeat affected checks and request approval again.
Passing checks, technical reviews and permission to install do not authorise a merge.

## Screenshots and privacy

Use sample data unless the owner explicitly approves sharing the details shown.
Replace camera feeds with opaque placeholders before saving shareable images.
Exclude credentials, QR codes, addresses, tokens and private identifiers.
Inspect exported files before staging them. Label mock-ups, identify the build
shown and provide descriptive alt text.

Keep raw captures, private logs, device backups, deployment scripts, build
directories, firmware images and installation packages out of commits and PRs.

## How maintainers release a change

1. **Development** — The daily job checks official releases and verifies the
   source commit before merging. Review conflicts against CE behaviour.
   If a merge or check fails, keep the last working build. Integrate independent
   changes on `main` and retest before retrying publication. Never force-push.
2. **Release candidate** — Describe user-visible changes in English in the release
   commit. The daily job keeps builds and test results local. After the ARM
   build and automated tests pass, obtain explicit owner approval before
   pushing a candidate and its notes to GitHub. Installation requires separate
   approval. Every change to `main` requires a PR, including documentation
   and screenshots.
3. **Hardware verification** — After an approved installation, verify the running
   version, settings, boiler link and app permissions. Confirm the README shows
   “tested on Toon 2” only after the hardware verifier and feature checks pass.
   Open a draft PR after hardware verification. Add feature test evidence,
   refresh affected [screenshots](README.md#screenshots) and check links.
   Request owner approval for the final revision. Use a merge commit to preserve
   the tested commit. Once it reaches `main`, obtain separate owner approval
   before publishing an RC tag on that commit. Never move a published tag.
4. **Stable review** — Freeze the selected candidate by tag, commit and package
   checksum while Development continues. Monitor it for seven days. Review gaps,
   planned interruptions, unexpected restarts, boiler connectivity, memory trends
   and physical controls. Keep results from different builds separate.
5. **Stable release** — Align the preview, release notes, screenshots and GitHub
   draft with the selected candidate. Distinguish the CE version from the base
   firmware. Review the evidence and obtain explicit approval before promotion
   or publication. Installing Stable requires separate owner approval.

<!-- ReToon CE, 2026-12-22. Clarified mandatory hardware evidence, owner approval and upstream compatibility. -->
