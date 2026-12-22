# Install Temperature Manager separately and grant heating access

The packaged app needs explicit permission to read and write heating settings. Presets save immediately. Weekly edits use five-minute steps and require Apply. Existing dashboard links and the CE Settings shortcuts open the same editor.

## Verification

Run `test-temperature-manager.py`. Check denied access, conflict handling and duplicate times with fixtures. Open both entry points on a test device. Close an unapplied edit and verify that the schedule stays intact.

## History

See [issue #11](https://github.com/Eggenhuizen/ReToon-CE/issues/11) and [272383e](https://github.com/Eggenhuizen/ReToon-CE/commit/272383e), [9f1084b](https://github.com/Eggenhuizen/ReToon-CE/commit/9f1084b), [b181d40](https://github.com/Eggenhuizen/ReToon-CE/commit/b181d40).
