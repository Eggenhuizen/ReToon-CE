# Move the Toon 2 candidate to ReToon 1.112 and restart stability monitoring

The original migration candidate was **1.112-rc9** on the official ReToon 1.112 base. It includes the earlier 1.112-rc6 and rc7 changes. The device moved directly from 1.110-rc16 to rc8. The follow-up rc9 adjusted the date size and selection colour. The current review covers 1.112-rc37 with its own observation period.

Firmware and CE packages have different roles. Use the matching firmware and preserve a private recovery backup. CE installation and Stable promotion each require a separate decision. Development can advance while a candidate remains under observation.

## Verification

After reboot verify the running version, dashboard, Temperature Manager permission and boiler connection. Start a fresh seven-day observation period and review measurement coverage, restarts and memory trends before considering Stable.

## History

See [issue #5](https://github.com/Eggenhuizen/ReToon-CE/issues/5) and [6155301](https://github.com/Eggenhuizen/ReToon-CE/commit/6155301), [41fae95](https://github.com/Eggenhuizen/ReToon-CE/commit/41fae95), [050409b](https://github.com/Eggenhuizen/ReToon-CE/commit/050409b).
