# Keep secondary shortcuts fixed and simplify dimmed navigation

Up to five secondary shortcuts stay visible without scrolling. Overflow returns to primary navigation. On grids with up to seven rows, dimmed Home hides the primary icons and uses a transparent bar. The moon appears when the top-right cell is available.

## Verification

Exercise `test-dim-nav.py` and `test-manual-dim.py`. Import a dashboard with six shortcuts. Verify overflow and that the first tap wakes the display without opening a page.

## History

See [issue #13](https://github.com/Eggenhuizen/ReToon-CE/issues/13) and [4083aa4](https://github.com/Eggenhuizen/ReToon-CE/commit/4083aa4), [9065611](https://github.com/Eggenhuizen/ReToon-CE/commit/9065611), [e6b5959](https://github.com/Eggenhuizen/ReToon-CE/commit/e6b5959), [3f126a2](https://github.com/Eggenhuizen/ReToon-CE/commit/3f126a2), [0e541d0](https://github.com/Eggenhuizen/ReToon-CE/commit/0e541d0).
