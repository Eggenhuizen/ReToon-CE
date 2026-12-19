# Temperature Manager 1.0.0

This optional CE package contains a QuickJS editor and a manifest. CE builds copy these two files to the read-only local catalogue. No GitHub token is needed on the device. Standard ReToon does not provide the CE heating interface.

## Installation

1. On a matching CE build, open **Apps → Available** and install **Temperature Manager**. Installation and removal restart the display software.
2. Open **Apps → Installed**. Read the heating permission and tick the checkbox if you want to grant access. Reopen the app on the display.
3. Reuse an existing Temperature card or add an App card with **Temperature Manager**. A dedicated page after Home opens directly. A shared page shows a tile.
4. To withdraw access, untick the permission. New reads and writes are refused. Close the screen to clear previously displayed values. Removing the app preserves the shared configuration and dashboard references.

## Scope of the CE interface

The loader checks the folder, identifier, manifest and exact JavaScript bytes against the packaged copy. A matching name alone cannot request access. Each app has a separate JS context. The host checks the active editor and the permission before returning configuration or committing a change.

- `retoon.heating.settings()` returns the four heating presets, seven days of transitions and the schedule switch. It returns `null` if unavailable.
- `retoon.heating.settings(key, JSON.stringify(value))` edits one preset, the week or the switch. Allowed keys are `comfort`, `home`, `sleep`, `away`, `program` and `program_enabled`. The app reloads after a successful change. A conflict requires reviewing the new values.
- The editor uses 0.5 °C steps from 6 to 30 °C and five-minute time buttons. The keypad accepts exact minutes. A week starts on Monday and has at most 84 transitions. Times must be unique and ascending per day. An enabled schedule requires at least one transition.

The thermostat service still executes the schedule. The editor cannot change boiler parameters, hot water or cooling settings through this interface. The standard app controls for temporary targets remain unchanged.

## Maintainers

Keep the ID `retoon-temperature` for existing cards. If the bundled package changes, remove and reinstall the previous copy, then grant permission again. Use the same CE source for the display binary, API, catalogue files, app installer and web assets. A screen-only binary swap is insufficient.

Run [the integration test](../../test/test-temperature-manager.py) with BusyBox on PATH, host cJSON, and QUICKJS_DIR pointing to a native QuickJS build. Before deployment verify both themes, the shortcut, conflict handling and revocation on real hardware.
