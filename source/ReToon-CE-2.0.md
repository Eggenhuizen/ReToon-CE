# ReToon CE 2.0 release notes

**Draft for the first Stable release** · Based on [official ReToon 1.118](https://github.com/ToonSoftwareCollective/ReToon-images/releases/tag/1.118) · Toon 2

You can now change tomorrow’s heating schedule at the thermostat, check how the device is running and adjust the screen for night-time use. CE 2.0 is the Community Edition version. The underlying firmware stays at 1.118.

Thank you to Igor and the ToonSoftwareCollective contributors for bringing the Toon back to life and for testing changes on both generations of hardware. CE builds on that work. The changes below are relative to the official 1.118 release.

## Changes since 1.118-rc6

- **Day and night** can follow local times on a 24-hour clock or switch automatically through Home Assistant. The night theme override for dimming applies only while the display is dimmed.
- **Adjusting the temperature** with + or − enlarges the target and shows a smaller, lighter room reading labelled “Now”. Fixed digits and one decimal keep the value steady. The compact view returns three seconds after the last tap.
- **Classic** places a larger flame closer to the target and softens the target icon at rest. The setpoint and upcoming schedule use the degree symbol alone.
- **Home** shows a regular-weight 30 px date in the day theme, blue-grey on light cards. The night style remains unchanged. Large air-conditioning tile titles use regular weight. The separate [Afvalkalender patch](../changes/2026-12-22/afval-date.patch) shows dates such as “Do 24/12” and retains “Vandaag” and “Morgen”.

## Documentation and licences

This preview retains the functionality of 1.118-rc12 and displays version 2.0. Hardware results for rc12 apply only to that candidate.

- The [installation and recovery guide](../INSTALL.md) covers backups, building and verifying a full image and recovery on Toon 2 running ReToon 1.118. Its example uses the rc6 source.
- The [third-party notices](../THIRD_PARTY_NOTICES.md) document font and icon provenance. The full Apache 2.0 licence is included. The Lato and Source Sans 3 files match the Google Fonts distributions. Eight source files now record dated CE changes.
- The [contribution guide](../CONTRIBUTING.md) and PR template explain hardware evidence, upstream compatibility and owner approval.
- The [gallery](../assets/screenshots/README.md) includes the electricity rate chart on Home and a masked full-screen camera example.

## Tested on Toon 2 with 1.118-rc6

- **System status** draws three smooth arcs with one needle each. The thresholds remain 0.70 and 1.00.
- **SpotEnergy** uses softer bars, blue for the current hour and orange for the heading and price. Home and the full-screen chart show euros per kWh at the bottom and midpoint of the scale. The optional [app variant](optional/spotenergy/README.md) was updated after the rc6 tag and tested separately.
- **CE Settings 1.0.16** moves the settings tiles down slightly and aligns Close with their right edge. The volume and sound selection controls sit closer together.
- **Temperature Manager 1.0.7** places the shortcut to Weekly schedule next to Close on the presets screen. The schedule offers the reverse shortcut in the same position.
- **Data storage** identifies the data partition in System on the display and in the web admin. The device may have more storage on other partitions.

### Other improvements

- **Temperature Manager** uses round 50 px preset buttons with 72 × 64 px touch targets. The weekly schedule now has the same switch as Home in the lower right. Tap the label or the switch to change the program state.
- **Air conditioning** moves the plus and minus signs up 4 px to centre them in the round buttons. The touch targets stay in place.
- **Navigation** has 16 px outer margins on both sides on Toon 2. The fixed shortcuts keep their right margin while dimmed.

## ReToon 1.118 base

ReToon 1.118 lets you shrink tiles without extra controls to one column, expand a value to fill a tile and always use the night theme while dimmed. It also brings improvements to meters, MQTT, Zigbee and service monitoring. CE adds the larger controls and revised Classic layout.

## Heating at the wall

- **Temperature Manager** is an optional app in the local catalogue. Adjust Comfort, Home, Sleep and Away in 0.5 °C steps. Changes save immediately and apply wherever the weekly schedule uses that preset.
- See all seven days in a colour-coded timeline. Tap a day to add, change or remove a transition. Adjust the time in five-minute steps or tap the time for exact minutes. You can undo a removal. The schedule switch sits beside the legend.
- Switch between presets and the week in the same header. A dedicated app page opens the editor directly. On a shared page, tap the card. Home retains its quick temperature controls.
- Only the verified Temperature Manager package can use the CE schedule editor interface, and only after you grant access. It checks for conflicting edits. Revoking access or removing the app leaves your presets and schedule intact.

## Classic thermostat and Home

- A target icon replaces the setpoint label. At rest, whole degrees lose the trailing zero. The next transition shows its time and target temperature beside a fixed switch. Turning the schedule off changes the text to **Program off** and keeps the switch in place.
- An orange flame indicates a heat request. Check the boiler status in the web admin to confirm burner activity. The idle label and flame disappear at rest. The temperature stays in place. Timer and lock indicators remain visible when relevant.
- The round 50 px controls sit to the right of the room temperature, with plus above minus. They light up when pressed. Compact cards keep a horizontal row. The target is centred below the room temperature. The schedule sits closer to the presets, leaving more space below the target. Dimming keeps the readings and schedule in place.

## Navigation, cards and dimming

- Pin up to five pages to a fixed secondary row beside the system icons. Extra shortcuts on imported dashboards remain available in the main navigation. The settings or information shortcut has its own visibility control.
- On Home grids with up to seven rows, dimming hides the primary icons and keeps the fixed shortcuts on a transparent bar. Eight-row layouts retain the full screen. The first tap normally wakes the screen. The Classic schedule switch is read-only while dimmed.
- Tap the moon to dim immediately when the upper-right Home cell is free. Set normal and dimmed brightness independently for day and night. Both columns share a timer. Theme changes can adjust brightness without waking the screen. A dim level of 0% turns the screen off and scheduled screen-off rules take priority.
- Choose a transparent background per card. App cards can hide the expand arrow while retaining tap-to-open. Existing cards keep their defaults.
- Read-only sensor cards, including air conditioner readings, can shrink from 3×2 to 3×1. Cards with working preset buttons still need two rows. Resize existing cards in the editor.

## CE Settings and system health

- The optional **CE Settings** app opens from a nine-square grid. Its six shortcuts lead to presets, the week, sound, WiFi, display settings and system status. You can choose separate day and night colours for the six icons. WiFi provides access to administration, so the duplicate Web admin button is gone. Each page has a single heading and icon. **Close** in the upper right returns one level.
- Preview a tap sound at the chosen volume before saving. Adjust brightness and theme on the device. Open **WiFi → Info** in Settings. The administration screen reveals login details. The guest WiFi QR shortcut stays separate.
- On the display and in the browser, gauges show 1, 5 and 15 minute load averages. Green, amber and red status words accompany neutral readings. Memory and storage bars show **used** capacity, totals and percentages. The display centers the three gauges and both usage bars as a group. Readings refresh every 30 seconds while visible.
- In the web overview, tap the information buttons to see the ten largest processes by resident memory or the largest items on the data partition. These lists load on request and omit command lines and file contents.

## Boiler monitoring

- **Overview → Right now** shows the boiler connection, the flame state reported by OpenTherm and any active fault with its code when available. On/off installations cannot report flame status.
- Home shows boiler faults even when dimmed. A lost connection triggers a warning after 15 seconds.
- Under **Screen → Other → Notifications**, enter your Home Assistant mobile action without the `notify.` prefix. Leave it blank to disable push. A fault triggers an immediate notification. Continuous connection loss triggers one after five minutes. Recovery arms the next notification.
- Push requires the display software and a connected Home Assistant. A full reboot clears alert history. Monitoring leaves heating controls unchanged.

## Web administration and appearance

- In **Screen → Pages**, choose **Enlarge** to see a larger live view of the Toon. Tap the enlarged view to operate the display directly.
- **Screen → Theme → Colours** shows seven rows with Day and Night side by side and one **Save** button. The active navigation icon and selected Classic preset label use the exact accent colour. Previous overrides for these two elements no longer apply.
- Choose a colour or select **Auto** for the Settings icons and selection background in each theme. Check contrast in both live previews before saving.
- **System** groups Overview, Settings, Connections, Security and Maintenance. Existing connection shortcuts still work. Renaming the device requires confirmation because it replaces the certificate and briefly interrupts web and MQTT connections.
- The dashboard editor checks for changes when you return and every ten seconds while visible. It refreshes clean dashboards automatically and protects unsaved edits if another session saves first.
- Preview ten locally stored dashboard fonts under **Screen → Theme**. Inter remains the default. Alternatives are Lato, Montserrat, Mulish, Noto Sans, Nunito, Plus Jakarta Sans, Roboto, Rubik and Source Sans 3. Only saving a different font restarts the display. The digital clock, date, large readings and apps including Clock Studio use the selected family. Icons and the web admin keep their own fonts.
- The screen restart logo and web administration identify ReToon CE. The early boot image stays unchanged.

## Before upgrading

The first Stable release is pending hardware review and approval. Candidate 1.118-rc12 is running on Toon 2. The 2.0 preview has not been installed on hardware. Toon 1 has not been verified for CE 2.0. Back up your configuration and check the matching base firmware before using the [installation and recovery guide](../INSTALL.md). The CE display package is not a full firmware image.

Install the optional apps under **Apps → Available**. For schedule editing, grant Temperature Manager permission under **Apps → Installed**. Hiding an icon is a display preference and does not restrict access to administration.
