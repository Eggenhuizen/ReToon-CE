# Limit local CE recovery packages to three previous installations

The local installer keeps the active package plus its three most recent installed predecessors. Installation history determines the order. Skipped release numbers and prepared builds that never ran do not consume recovery slots.

After a successful activation the installer copies older packages to private storage off the device and verifies the archive before removal. If verification fails, preserve the originals and investigate. Keep private backups outside GitHub. Packages from a previous firmware line require the matching firmware for recovery.

## Verification

Check the planned retention list against the actual installation history. Verify the archive and confirm that the active package and the three previous installations remain available. No cleanup should follow a failed install.

## History

See [issue #4](https://github.com/Eggenhuizen/ReToon-CE/issues/4) and [41fae95](https://github.com/Eggenhuizen/ReToon-CE/commit/41fae95).
