# Keep the Classic program switch fixed beside the next temperature

A target icon precedes the setpoint. Whole degrees omit the decimal. An orange flame indicates a heat request. The radiator icon was removed in rc27. The switch stays in place in normal and dimmed layouts. Frost protection takes priority.

## Verification

Run `test-next-setpoint.py` and `test-classic-flame.py`. Compare the position of the switch for different label widths. Exercise program-off readings in a fixture and verify a missing reading does not masquerade as confirmed off.

## History

See [issue #27](https://github.com/Eggenhuizen/ReToon-CE/issues/27) and [9f1084b](https://github.com/Eggenhuizen/ReToon-CE/commit/9f1084b), [f0a0cf5](https://github.com/Eggenhuizen/ReToon-CE/commit/f0a0cf5), [1fb7021](https://github.com/Eggenhuizen/ReToon-CE/commit/1fb7021), [eba31aa](https://github.com/Eggenhuizen/ReToon-CE/commit/eba31aa).
