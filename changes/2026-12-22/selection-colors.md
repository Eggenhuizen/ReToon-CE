# Customize Settings icons and active navigation and thermostat colors by day and night

This records rc36. From rc37, the active navigation icon and Classic preset label follow the exact accent. See [the updated theme checks](theme-colours.md).

Let users adjust the Settings icons, active navigation icon, active Classic preset text and shared selection background separately for day and night. Preserve the previous night palette by default and improve the daytime contrast of warm selections.

## Acceptance checks

- Show both palettes and a live sample under Screen → Theme. Picking a color switches that field to manual.
- Auto follows the theme for that field. Restoring automatic colors leaves the base theme and font intact.
- Check that explicit black is valid, malformed values are rejected and older clients preserve new overrides.
- Changing brightness or the inactive palette must not erase saved colors.

## Verification on ReToon CE 1.112-rc36

The 31 build tests passed, including automatic colors, black overrides, malformed input and older-client saves. The browser checks covered widths from 320 to 1440 pixels, editing, reload and reset. The running Toon 2 returned all eight settings fields. The daytime Home and Settings screens were captured on the device. Night colors were checked in software. Contrast depends on the colors chosen by the user.

Implementation in 9ad173d, 3b18a5c and 6abc630. Tracked in #32.
