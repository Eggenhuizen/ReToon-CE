# Refresh the dashboard editor and protect concurrent edits

The editor checks for changes with conditional requests while visible. A stale save triggers a conflict. A clean editor can adopt the new dashboard without a manual reload.

## Verification

Run `test-dashboard-sync.py`. Open two editor tabs and save a card change. Confirm the clean tab refreshes. Repeat with a pending edit and check that the stale write is refused.

## History

See [issue #19](https://github.com/Eggenhuizen/ReToon-CE/issues/19) and [c913610](https://github.com/Eggenhuizen/ReToon-CE/commit/c913610).
