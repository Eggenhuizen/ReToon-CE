# Allow compact one-row read-only sensor tiles

The editor and renderer agree on the minimum tile height. A read-only sensor may shrink to 3×1. A tile with usable preset buttons retains space for its controls.

## Verification

Run `test-sensor-tile.py`. Resize a read-only tile and reload the editor. Compare it with a climate tile that has working preset buttons.

## History

See [issue #21](https://github.com/Eggenhuizen/ReToon-CE/issues/21) and [b23cfd1](https://github.com/Eggenhuizen/ReToon-CE/commit/b23cfd1).
