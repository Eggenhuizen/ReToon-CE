# Contributing to ReToon CE

Welcome! We value small changes that people can understand and use on a wall display. Reports with exact steps are useful even if you have no build environment.

## Before you start

Search [CE issues](https://github.com/Eggenhuizen/ReToon-CE/issues). For a larger feature or a change to the app interface, discuss the use case and compatibility there first. Keep each pull request focused on one subject. For a dashboard specific to one household, consider an app with its own settings.

Include the CE version, Toon model, expected behaviour, actual behaviour and the shortest steps that reproduce the problem. Remove passwords, QR codes, addresses, tokens, private entity names and household schedules from all examples. Report security concerns privately to a maintainer.

## Quick checks

From the repository root, with Git, Node.js and a POSIX shell installed, run the following before committing.

```sh
git diff --check
git diff --cached --check
cd source/retoon/toon-ui
sh -n api.sh
node --check web/app.js
node --check web/i18n.js
node test/ce-navigation.cjs
```

The navigation check exercises the web editor’s visibility settings, legacy defaults, shortcut limit and page duplication. The Python scripts in [test/](source/retoon/toon-ui/test) compile selected C functions for host-side checks. Run the tests relevant to your change. For example, with Python 3 and a host C compiler, run `python3 test/test-boiler-schedule.py` from the same directory. Some other tests also need BusyBox, cJSON, Mosquitto, QuickJS or LVGL. See the individual test headers.

## Hardware checks

Use the [CE build instructions](README.md#start-contributing). Test on a real Toon 2 and a Toon 1 when possible. A successful host build alone does not establish that the screen or heating controls work. Record any untested models and limitations.

- For display changes, check light and dark themes, dimming, wake-up, touch targets and behaviour after a restart.
- For web changes, check keyboard focus, phone and tablet widths, and English and Dutch labels.
- For heating changes, use a test setup or a controlled test window. Record the original settings privately, verify the web and display agree, then restore the original settings.
- For navigation changes, try zero and five shortcuts, a duplicated page, and an older dashboard. Keep WiFi and the information screen reachable.

## Pull requests

Target `main` in **Eggenhuizen/ReToon-CE**. Describe the problem, user-visible behaviour, trade-offs, hardware tests and any migration or recovery steps. Link the CE issue if applicable. Include sanitised screenshots when they clarify a layout change.

Keep generated images, device backups, local automation, credentials and build directories out of commits. Preserve licence notices and mark modified files with the change and date. The upstream project regenerates `docs/`. Put CE-specific guidance in the CE README or the pull request instead.
