# Open CE Settings from the grid and close one level at a time

Six tiles open presets, weekly scheduling, sound, WiFi, display settings and system status. WiFi → Info opens web administration details. Close goes back one level. Sound preview plays the pending tap selection without saving it.

## Verification

Run `test-ce-settings.py` and `test-wifi-info.py`. Open Sound, preview a selection, close without saving and verify the original values. Check navigation from a day editor to the schedule and then to Settings.

## History

See [issue #25](https://github.com/Eggenhuizen/ReToon-CE/issues/25) and [9f1084b](https://github.com/Eggenhuizen/ReToon-CE/commit/9f1084b), [4811d0a](https://github.com/Eggenhuizen/ReToon-CE/commit/4811d0a), [1fb7021](https://github.com/Eggenhuizen/ReToon-CE/commit/1fb7021), [dc2d3aa](https://github.com/Eggenhuizen/ReToon-CE/commit/dc2d3aa), [b181d40](https://github.com/Eggenhuizen/ReToon-CE/commit/b181d40).
