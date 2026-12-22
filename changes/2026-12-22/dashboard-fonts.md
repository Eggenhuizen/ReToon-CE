# Preview offline dashboard fonts before applying them

The web theme selector previews the bundled fonts locally. Inter remains the default. Applying a different display font requires a screen restart.

## Verification

Run `test-dashboard-font.py`. Inspect accented characters, clock digits and degree signs in preview. Verify that cancelling leaves the active font unchanged.

## History

See [issue #17](https://github.com/Eggenhuizen/ReToon-CE/issues/17) and [1407461](https://github.com/Eggenhuizen/ReToon-CE/commit/1407461), [e6e0a9c](https://github.com/Eggenhuizen/ReToon-CE/commit/e6e0a9c).
