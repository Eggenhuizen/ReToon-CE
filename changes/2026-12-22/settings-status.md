# Live system readings and accessible CE Settings colors

System displays load averages, memory in use and storage in use at entry and every 30 seconds while visible. Dimming pauses sampling. Waking resumes it. The numbers stay neutral. Status words use green below 0.70, orange from 0.70 and red from 1.00. The six menu icons support separate day and night colours.

## Verification

Run `test-ce-settings.py` for interval boundaries, timer wraparound, hidden screens, theme colors and numeric labels. Verify the readings change without pressing a refresh button. Check both day and night contrast and confirm the screen still dims normally.

## History

See [issue #29](https://github.com/Eggenhuizen/ReToon-CE/issues/29) and [dc2d3aa](https://github.com/Eggenhuizen/ReToon-CE/commit/dc2d3aa), [eba31aa](https://github.com/Eggenhuizen/ReToon-CE/commit/eba31aa), [d505750](https://github.com/Eggenhuizen/ReToon-CE/commit/d505750), [d1a7a72](https://github.com/Eggenhuizen/ReToon-CE/commit/d1a7a72).
