# ReToon CE · Community Edition

ReToon CE is an independent edition of [ReToon](https://github.com/ToonSoftwareCollective/ReToon-images) for Toon thermostats. It lets you edit heating presets and the weekly schedule on the wall display and keep your most-used pages within one tap.

[Install or recover a Toon 2](INSTALL.md) · [Screenshots](#screenshots) · [2.1 release notes](RELEASE-2.1.md) · [Read the release notes for ReToon CE 2.0](#retoon-ce-20-release-notes)

| Version | Base firmware | Status |
| --- | --- | --- |
| [CE 2.0](https://github.com/Eggenhuizen/ReToon-CE/releases/tag/ce-2.0) | ReToon 1.118 | Stable release |
| [CE 2.1-rc4](#versions-and-updates) | ReToon 1.119 | Release candidate frozen for a seven-day test on Toon 2 |

[Development preview · Holiday previews and dimmed brightness](#development-web-admin)

## Thank you, Igor

This project exists thanks to [Igor](https://github.com/IgorYbema) and everyone at [ToonSoftwareCollective](https://github.com/ToonSoftwareCollective). They gave the Toon a second life and made the software open enough for others to build on. We particularly appreciate the care Igor takes with real hardware. He tested our [Classic thermostat layout fix](https://github.com/ToonSoftwareCollective/ReToon-images/pull/37) and [navigation settings](https://github.com/ToonSoftwareCollective/ReToon-images/pull/38) on both generations of the Toon. Those changes shipped in ReToon 1.109 and 1.110.

We share the same foundation and have different priorities for the display. We want someone standing at the thermostat to be able to change tomorrow’s heating schedule without reaching for a phone and thus making the display more standalone with the core features enabling this hence with the benefits of ReToon. CE gives us a place to explore that direction and take responsibility for maintaining it. We continue to follow official releases. The CE maintainers handle CE releases, support and design decisions independently.

## Screenshots

### CE Seasons · 2.1-rc4 · Toon 2

[CE Seasons Gallery · Compare all 12 holidays in day and night themes](assets/screenshots/seasons/README.md) · 24 local design previews

Christmas on the same Toon 2, awake and dimmed. The artwork follows the local date and theme. The dimmed capture shows the grayscale setting, without the physical backlight effect. Select an image for a full-size view.

| Home · Christmas | Dimmed Home · Christmas |
| --- | --- |
| [![Christmas branches and baubles around the clock and thermostat](assets/screenshots/seasons-home-rc4.png)](assets/screenshots/seasons-home-rc4.png) | [![Grayscale Christmas decorations on dimmed Home with fixed shortcuts visible](assets/screenshots/seasons-dim-rc4.png)](assets/screenshots/seasons-dim-rc4.png) |

Install **CE Seasons** from **Apps → Available** in the web admin. Open **Apps → Installed → CE Seasons**, select the holidays you want and choose **Save**. All twelve are enabled by default. You can leave the dashboard layout as it is.

<details>
<summary>Show the twelve holiday switches · local web admin preview</summary>

[![CE Seasons 1.0.0 settings with all twelve holidays enabled](assets/screenshots/seasons-options-rc4.png)](assets/screenshots/seasons-options-rc4.png)

</details>

### Earlier 2.1-rc2 captures · Toon 2

These captures show the night theme on a Toon 2. Select an image for the full 1024 × 600 view. The dimmed capture shows the layout only. Physical backlight brightness is not captured.

| Home | Dimmed Home |
| --- | --- |
| [![Home with clock, Classic thermostat and quick controls](assets/screenshots/home-rc2.png)](assets/screenshots/home-rc2.png) | [![Dimmed Home with fixed shortcuts and hidden controls](assets/screenshots/dim-rc2.png)](assets/screenshots/dim-rc2.png) |

Open the grid at the bottom right to reach **CE Settings 1.0.19**. Choose **Scherm en geluid** at the top right for brightness, dimming, theme timing and sound. Choose **Ketel** at the bottom centre for read-only boiler information. **Niet gemeld** means the boiler did not report a value.

| CE Settings | Display and sound | Boiler |
| --- | --- | --- |
| [![Six settings tiles with the new boiler shortcut](assets/screenshots/settings-rc2.png)](assets/screenshots/settings-rc2.png) | [![Day and night brightness, theme schedule, volume and tap sound](assets/screenshots/display-sound-rc2.png)](assets/screenshots/display-sound-rc2.png) | [![OpenTherm connection, burner and water temperatures with pressure unavailable](assets/screenshots/boiler-rc2.png)](assets/screenshots/boiler-rc2.png) |

### Stable 2.0

Select an image to open it at full size. The display captures show ReToon CE 2.0 on a Toon 2 with Plus Jakarta Sans. The dimmed layout excludes the physical backlight effect. The enlarged setpoint is simulated locally to avoid changing the heating. The camera examples use privacy placeholders.

| **Home** | **Dimmed Home** |
| --- | --- |
| [![Clock, Classic thermostat and quick temperature controls](assets/screenshots/home.png)](assets/screenshots/home.png) | [![The same dashboard with controls hidden and fixed shortcuts visible](assets/screenshots/dim.png)](assets/screenshots/dim.png) |

| **Temperature presets** | **Weekly schedule** |
| --- | --- |
| [![Four colour-coded heating presets with individual controls](assets/screenshots/presets.png)](assets/screenshots/presets.png) | [![Seven days of heating transitions in a timeline](assets/screenshots/week.png)](assets/screenshots/week.png) |

| **Lighting** | **Air conditioning** |
| --- | --- |
| [![Six lights with individual dimmers](assets/screenshots/lights.png)](assets/screenshots/lights.png) | [![Two room temperatures with cooling and heating controls](assets/screenshots/airco.png)](assets/screenshots/airco.png) |

| **Four cameras** | **Full-screen camera** |
| --- | --- |
| [![Four privacy placeholders in the camera grid](assets/screenshots/cameras.png)](assets/screenshots/cameras.png) | [![One masked camera filling the screen without navigation](assets/screenshots/camera-full.png)](assets/screenshots/camera-full.png) |

| **Adjusting the target temperature** | **Energy** |
| --- | --- |
| [![Enlarged target temperature while adjusting the thermostat](assets/screenshots/target.png)](assets/screenshots/target.png) | [![Energy flow and current usage readings](assets/screenshots/energy.png)](assets/screenshots/energy.png) |

| **CE Settings** | **System status** |
| --- | --- |
| [![Settings overview with six shortcuts](assets/screenshots/settings.png)](assets/screenshots/settings.png) | [![Load gauges and memory and storage usage bars](assets/screenshots/system.png)](assets/screenshots/system.png) |

| **Sound on the Toon** | **System status in the web admin** |
| --- | --- |
| [![Volume and tap sound with controls grouped around each value](assets/screenshots/sound.png)](assets/screenshots/sound.png) | [![Web load gauges, memory and data partition usage with sample readings](assets/screenshots/health.png)](assets/screenshots/health.png) |

### Display settings

[![Display settings on Stable 2.0](assets/screenshots/screen.png)](assets/screenshots/screen.png)

### Web admin

The web examples use CE 2.0 with sample data and a Home capture from the same Toon 2.

| **Screen → Pages → Enlarge** | **Screen → Theme → Colours** |
| --- | --- |
| [![Enlarged live view](assets/screenshots/enlarge.png)](assets/screenshots/enlarge.png) | [<img src="assets/screenshots/theme.png" width="480" alt="One table with seven rows of day and night colours and live previews">](assets/screenshots/theme.png) |

### Development web admin

These changes are in Development. Stable 2.0 and the frozen 2.1-rc4 package keep their original web admin. The screenshots below show the Development web files tested separately on a Toon 2.

| Screen → Brightness | Apps → Installed → CE Seasons |
| --- | --- |
| [![Day and night brightness with the night theme option above the grayscale setting](assets/screenshots/brightness-dev.png)](assets/screenshots/brightness-dev.png) | [![Twelve holiday switches, each with a separate Preview button](assets/screenshots/seasons-settings-dev.png)](assets/screenshots/seasons-settings-dev.png) |

**Dimmed screen.** Open **Screen → Brightness**, choose **Always night theme while dimmed** and save. This changes the palette while dimmed. Day and night brightness levels still follow the normal schedule. The option is hidden when Night is already selected as the permanent theme. Existing preferences carry over.

**Holiday previews.** Open **Apps → Installed → CE Seasons** and select **Preview** beside any holiday, even one that is turned off. Day and night appear side by side or stacked on narrow screens. Only the selected pair loads, directly from the Toon. Close the preview with **Close** or Escape. Previewing leaves your switches and the wall display unchanged.

[![Christmas preview dialog with the sample Home dashboard in day and night colours](assets/screenshots/seasons-comparison-dev.png)](assets/screenshots/seasons-comparison-dev.png)

The preview uses a sample dashboard. [Compare all 12 holidays in the gallery](assets/screenshots/seasons/README.md).

## What you can try

[Set up a simple Home page](examples/home-classic/README.md) with a digital clock, the Classic thermostat and a CE Settings shortcut. The example is optional and leaves the factory dashboard unchanged.

| Feature | How to use it |
| --- | --- |
| Temperature Manager | Choose **Apps → Available → Temperature Manager → Install** and grant access under **Apps → Installed**. Add an App card in the dashboard editor and choose **Temperature Manager**. Put it alone on a page after Home to open it directly. On a shared page, tap the card. |
| Presets and weekly schedule | The four presets are centered vertically below the shared header. Preset changes save immediately. Tap **Weekly schedule** next to **Close** to edit a switching time. In the weekly schedule, **Presets** occupies the same spot. The program switch is at the bottom right beside the legend. These controls affect your actual heating settings. |
| Dim now | Tap the moon in the top-right corner of Home to enter the configured dim mode. Tap again to wake. The moon appears on grid dashboards when the top-right cell is free. Night-time screen-off rules still apply. |
| Fixed shortcuts | In the page editor, choose **Page navigation → Secondary navigation**. Up to five shortcuts stay beside the system icons. Extra shortcuts from imported dashboards appear in the main bar. |
| CE Seasons (2.1-rc4) | [CE Seasons](source/retoon/toon-ui/ce-apps/retoon-seasons) adds seasonal artwork on Home. Choose individual dates in **Apps → Installed → CE Seasons**. [See the screenshots](#screenshots). |
| CE Settings | Install **CE Settings** under **Apps → Available**. The overview alone is titled **CE Settings**. Each detail page has one heading with its icon on the left. **Close** aligns with the right edge of the tiles. The nine-square grid opens presets, the weekly schedule, display and sound, WiFi, boiler information and system status. Temperature controls require Temperature Manager with permission. **Close** steps back one level. Under **Display and sound**, use − and + to adjust volume and the arrows to select a tap sound. Tap **Preview** to listen before saving. Under **System**, the load gauges and capacity bars refresh every 30 seconds while visible and resume on wake. Both interfaces show used capacity as a share of the total. Memory use excludes available memory. **Data storage** (**Dataopslag** in Dutch) covers the data partition, including apps, configuration, CE packages and backups. Reserved free blocks do not count as used. The meter excludes other partitions. The numbers stay neutral. Green, orange and red labels indicate normal, elevated and high load. The Guest WiFi QR shortcut stays separate. **WiFi → Info** reveals login details. |
| Information shortcut | The information toggle under **Screen → Other → Secondary navigation** controls the grid. Without CE Settings it controls the information icon. Hiding the icon does not restrict access. |

### Web settings

**Live display** — Under **Screen → Pages**, choose **Enlarge** to operate the display in a larger window. Press Escape or choose Close to return to the page editor. See [#31](https://github.com/Eggenhuizen/ReToon-CE/issues/31).

**Theme colours** — Choose day and night colours side by side under **Screen → Theme**. The active navigation icon and selected Classic preset use the exact accent colour. Choose a contrasting selection background for readability. Settings icons and the selection background can each follow the theme with **Auto** or use a custom colour. Check both previews and select **Save** once. See [#35](https://github.com/Eggenhuizen/ReToon-CE/issues/35).

**Boiler monitoring** — Overview → Right now shows the connection, the reported OpenTherm flame state and any active fault. On/off installations cannot report flame status. Home also shows a fault or a lost connection (after a 15-second grace period), including when dimmed.

For optional phone notifications, enter your Home Assistant mobile action (e.g. `mobile_app_my_phone`, without `notify.`) under Screen → Other → Notifications. Clear it to disable push. The display requests one notification per incident, immediately for a reported fault or after five continuous minutes offline. Recovery arms the next alert. This requires the display software and a connected Home Assistant. A full reboot resets the alert history. Monitoring never changes heat demand or resets the boiler.


Under **Screen → Theme**, select **By time** to switch at fixed local times, even when Home Assistant is connected. Enter the start of day and night in 24-hour format, for example `07:00` and `22:00`. **Automatic (Home Assistant)** follows the sun and uses the same times if sun data is unavailable. You can also select the mode in **CE Settings → Display**. Existing choices stay in place.

Under **Screen → Theme**, choose a dashboard font to preview a room name, preset and temperature in the browser. The preview loads the two font files from the Toon on demand. Only saving a different font restarts the display software.

Under **System**, start with **Overview** for the 1, 5 and 15 minute load averages, memory and data storage in use. These readings refresh every 30 seconds while visible. **Settings** groups sound, time and the network name. Changing the name requires confirmation because it replaces the certificate and briefly interrupts web and MQTT connections. **Security** contains passwords and encryption. **Maintenance** groups updates, startup and recovery.

### Moving from the built-in editor

Starting with **1.110-rc3**, [Temperature Manager](source/retoon/toon-ui/ce-apps/retoon-temperature) is an optional JavaScript app supplied in the CE image. Install it once and explicitly grant permission. The old card ID is preserved. Existing shortcuts show an uninstalled card until you install the app. You can revoke permission or remove the app without deleting presets, the schedule or the card. The web editor and thermostat continue working independently.

The restricted heating API is available only to the verified Temperature Manager package. It does not change the official app interface level. Installation starts with access off. The local package can be installed without access to GitHub.

## Development and Stable

Both channels are tracked on the local build machine. **Changing a channel never installs an update on a Toon.**

| Channel | How it changes |
| --- | --- |
| **Development** | Each day at 04:30 Amsterdam time, the build machine checks for an official ReToon release. When it finds new source, it merges the changes locally, builds for ARM and runs the automated tests. The public `development` branch can lag behind the local build. |
| **Stable** | A maintainer selects a specific candidate for review. It stays fixed even if Development advances. A Stable release requires a review of the hardware tests and monitoring results, followed by explicit approval. The first Stable release is [ReToon CE 2.0](https://github.com/Eggenhuizen/ReToon-CE/releases/tag/ce-2.0) on ReToon 1.118. |

**ReToon CE 2.0** was installed and checked on a physical Toon 2. The rc12 monitoring period ended early. Long-term stability and Toon 1 remain unverified.

CE 2.0 is based on 1.118-rc12. Screen restarts display ReToon CE. The early boot image remains unchanged. It includes the card background control, **System → Connections**, on-demand memory and storage rankings, a 30 px date on large digital clocks and an optional expand icon for app cards. The Classic thermostat keeps the temperature in place when the flame disappears at rest. The setpoint uses regular text above the next scheduled time and temperature. Classic uses round 50 px buttons and centres the target below the room temperature. The program switch stays in place when the program is off and is read-only while dimmed.

### Local installation on Toon 2

**Installing on your own Toon 2?** Follow the [installation and recovery guide](INSTALL.md)
for a settings backup, a verified full image and the [steps to return to a previous build](INSTALL.md#recovery).
GitHub source archives cannot be installed on a Toon.

**Maintainer workflow.** GitHub hosts the source and version tags. The maintainer keeps the installation package on the local build machine and transfers it directly to the Toon over SSH. The Toon needs no GitHub account or internet access for this step.

The local 2.0 package updates an existing CE installation on ReToon 1.118 with a matching previous version and an authorised Temperature Manager app. **Do not flash the package as a firmware image.** For a fresh build, see [Start contributing](#start-contributing). The local deployment tools are separate from this repository.

After a successful installation, the local installer keeps the running version and its three installed predecessors. It archives older packages off the device and verifies the copy before removal. A skipped build does not take a recovery slot. A package from an older firmware line requires its matching base for recovery.

1. Back up the configuration and confirm how to restore the previous version. Check the Toon model, base firmware and installed CE files against the package requirements.
2. Verify the package checksums and compare the display and API binaries with the selected local build.
3. After explicit approval, transfer the package and restart the display software. The heating service stays running.
4. Verify the running version, settings, boiler connection and app permissions. Test the changed controls on the display before recording the hardware test.

The upstream setup app and built-in firmware updater install official ReToon images. An official update can remove CE features. Keep automatic firmware installation off to stay on CE.

### How we track upstream changes

We verify the source commit because an official release tag can point to an earlier revision. For example, the source for 1.110 is [d321e76](https://github.com/ToonSoftwareCollective/ReToon-images/commit/d321e76bcb4ca54e9d86b9471910824f892c20ae). Merge conflicts or failed checks leave the previous CE version in place.

**Publication requires explicit owner approval.** The daily job keeps builds and test results local. It never pushes to GitHub, opens a PR, publishes a tag or installs software on a Toon.

After approval, a maintainer can push a candidate to GitHub. Functional changes require a hardware test before opening a PR. Every change to `main` goes through a PR with owner approval for the exact revision. Publishing a tag or release and installing on a Toon each require separate approval. See [the maintainer workflow](CONTRIBUTING.md#how-maintainers-release-a-change).

## ReToon CE 2.0 release notes

**Stable · 22 December 2026** · Based on [official ReToon 1.118](https://github.com/ToonSoftwareCollective/ReToon-images/releases/tag/1.118) · Toon 2

You can now change tomorrow’s heating schedule at the thermostat, check how the device is running and adjust the screen for night-time use. CE 2.0 is the Community Edition version. The underlying firmware stays at 1.118.

Thank you to Igor and the ToonSoftwareCollective contributors for bringing the Toon back to life and for testing changes on both generations of hardware. CE builds on that work. The changes below are relative to the official 1.118 release.

### Heating at the wall

- **Temperature Manager** is an optional app in the local catalogue. Adjust Comfort, Home, Sleep and Away in 0.5 °C steps. Changes save immediately and apply wherever the weekly schedule uses that preset.
- See all seven days in a colour-coded timeline. Tap a day to add, change or remove a transition. Adjust the time in five-minute steps or tap the time for exact minutes. You can undo a removal. The schedule switch sits beside the legend.
- Switch between presets and the week in the same header. A dedicated app page opens the editor directly. On a shared page, tap the card. Home retains its quick temperature controls.
- Only the verified Temperature Manager package can use the CE schedule editor interface, and only after you grant access. It checks for conflicting edits. Revoking access or removing the app leaves your presets and schedule intact.

### Classic thermostat and Home

- A target icon replaces the setpoint label. During adjustment the target shows one decimal. Three seconds later whole degrees lose the trailing zero. The next transition shows its time and target temperature beside a fixed switch. Turning the schedule off changes the text to **Program off** and keeps the switch in place.
- An orange flame indicates active heating. The idle label and flame disappear at rest. The temperature stays in place. Timer and lock indicators remain visible when relevant.
- The active preset uses the same light background tint as the selected Home icon. The lighter round buttons sit to the right of the room temperature with plus above minus and show this tint while pressed. Compact cards keep a horizontal row. Extra space separates the schedule from the preset buttons.
- Large clocks show a 30 px regular-weight date in the day theme, with blue-grey text on light cards. The night theme keeps its original date style. Large air-conditioning tile titles also use regular weight. Digits fit the available space without resizing each minute.

### Navigation, cards and dimming

- Pin up to five pages to a fixed secondary row beside the system icons. Extra shortcuts on imported dashboards remain available in the main navigation. The settings or information shortcut has its own visibility control.
- On Home grids with up to seven rows, dimming hides the primary icons and keeps the fixed shortcuts on a transparent bar. Eight-row layouts retain the full screen. The first tap normally wakes the screen. The Classic schedule switch is read-only while dimmed.
- Tap the moon to dim immediately when the upper-right Home cell is free. Set normal and dimmed brightness independently for day and night. Both columns share a timer. Theme changes can adjust brightness without waking the screen. A dim level of 0% turns the screen off and scheduled screen-off rules take priority.
- Choose a transparent background per card. App cards can hide the expand arrow while retaining tap-to-open. Existing cards keep their defaults.
- Read-only sensor cards, including air conditioner readings, can shrink from 3×2 to 3×1. Cards with working preset buttons still need two rows. Resize existing cards in the editor.

### CE Settings and system health

- The optional **CE Settings** app opens from a nine-square grid. Its six shortcuts lead to presets, the week, display and sound, WiFi, boiler information and system status. Each page has a single heading and icon. **Close** in the upper right returns one level.
- Preview a tap sound at the chosen volume before saving. Adjust brightness and theme on the device. Open **WiFi → Info** from CE Settings. The administration screen reveals login details. The guest WiFi QR shortcut stays separate.
- On the display and in the browser, gauges show 1, 5 and 15 minute load averages. Green, amber and red status words accompany neutral readings. Memory and storage bars show **used** capacity, totals and percentages. The display centers the three gauges and both usage bars as a group. Readings refresh every 30 seconds while visible.
- In the web overview, tap the information buttons to see the ten largest processes by resident memory or the largest items on the data partition. These lists load on request and omit command lines and file contents.

### Web administration and appearance

- **System** groups Overview, Settings, Connections, Security and Maintenance. Existing connection shortcuts still work. Renaming the device requires confirmation because it replaces the certificate and briefly interrupts web and MQTT connections.
- The dashboard editor checks for changes when you return and every ten seconds while visible. It refreshes clean dashboards automatically and protects unsaved edits if another session saves first.
- Preview ten locally stored dashboard fonts under **Screen → Theme**. Inter remains the default. Alternatives are Lato, Montserrat, Mulish, Noto Sans, Nunito, Plus Jakarta Sans, Roboto, Rubik and Source Sans 3. Only saving a different font restarts the display. The selected family applies to text and numbers on the Toon, including large readings, the digital clock, the date and app labels. Icons keep their symbol fonts. Web admin typography stays unchanged.
- The screen restart logo and web administration identify ReToon CE. The early boot image stays unchanged.

### Before upgrading

CE 2.0 was verified on Toon 2. Toon 1 has not been verified for CE 2.0. Back up your configuration and check the matching base firmware before following the [installation and recovery guide](INSTALL.md). The CE display package is not a full firmware image.

Install the optional apps under **Apps → Available**. For schedule editing, grant Temperature Manager permission under **Apps → Installed**. Hiding an icon is a display preference and does not restrict access to administration.

[English release notes](source/ReToon-CE-2.0.md) · [Nederlandse release notes](source/ReToon-CE-2.0-NL.md)

## Versions and updates

### 2.1-rc4 · Release candidate · ReToon 1.119

[Release notes in Dutch and English](RELEASE-2.1.md) · [CE Seasons screenshots](#screenshots)

Install **CE Seasons 1.0.0** from **Apps → Available**. In **Apps → Installed → CE Seasons**, select holidays and save. No dashboard card is needed. The app uses the local date and follows the display theme. Static artwork on Home and dimmed Home leaves the navigation bar and touch controls available.

All twelve holidays start enabled. The calendar includes Valentine’s Day, Good Friday, Easter Sunday and Monday, King’s Day (26 April if the 27th is Sunday), Liberation Day, Ascension Day, both days of Pentecost, Halloween, St Martin’s Day, Sinterklaas (5 December), Christmas (25–26 December) and New Year (31 December and 1 January). A fixed holiday takes priority if two dates coincide.

All 34 automated checks passed. On a Toon 2, the Christmas artwork appeared on Home and dimmed Home, disappeared when disabled and returned after re-enabling it. The other dates were checked in software. Toon 1 has not been tested.

The rc3 observation period ended early. The separate rc4 stability check runs from 25 December 2026 to 1 January 2027. CE 2.0 remains Stable pending review.

### 2.1-rc3 · ReToon 1.119

After a font change, the web admin now releases the settings lock before restarting the display. This lets you save further changes to your theme and other display settings. Concurrent writes remain protected.

All 33 automated checks passed. On Toon 2, two successive saves succeeded using a temporary configuration and a simulated display process. After installation, the settings lock was available and the original settings were unchanged.

The rc2 observation period ended early after the font issue. The rc3 check was superseded by rc4. CE 2.0 remains Stable pending review.

### 2.1-rc2 · ReToon 1.119

- CE Settings 1.0.19 combines display and audio controls on one page. Adjust day and night start times in 30-minute steps using the right-aligned controls.
- The new read-only Boiler page shows connection and burner status alongside available measurements. Unsupported readings such as central heating pressure are marked as unavailable.
- The ARM build passed 33 automated checks. On a Toon 2, we checked the version after a full reboot, opened the boiler overview and adjusted both times before restoring them without saving. Saving was tested in software only. Toon 1 remains untested.

### 2.1-rc1 · Development · ReToon 1.119

This local candidate combines the CE 2.0 feature set with official [ReToon 1.119](https://github.com/ToonSoftwareCollective/ReToon-images/releases/tag/1.119). Stable remains on CE 2.0 with ReToon 1.118. Hardware verification is pending.

- CE Settings 1.0.18 adds a shared dim delay and separate day and night start times to **Display**. Choose **By time**, adjust in one-hour or five-minute steps, then save. The web admin uses the same settings. Equal start times are rejected.
- The upstream changes cover MQTT reconnects, Home Assistant entity errors, meter history, tile actions, edge-to-edge app pages and repeatable settings at app API level 19.
- Upgrading from 2.0 also requires the matching 1.119 firmware. The CE display package alone cannot upgrade the base system.


### 2.0 · Stable · 22 December 2026

Built from 1.118-rc12. All 33 automated checks passed. Verified the running display binary, settings, app permissions, Home, Dimmed Home and boiler connection on Toon 2. The heating service continued running throughout the display update.

### 1.118-rc12 · tested on Toon 2

- Large digital clocks use a regular 30 px date by day. Light cards use blue-grey (#718096). The clock digits and night date keep their previous styling.
- Standard tiles with the air-conditioner icon and large names use the selected regular font at 22 px. Temperature values and touch areas stay the same.

All 33 automated checks passed. Verified the display binary, Home, Dimmed Home and boiler link on a physical Toon 2. The rc12 monitoring run ended early when 2.0 was installed.

### 1.118-rc11 · tested on Toon 2

Classic shows a larger flame slightly higher and closer to the target temperature. The target icon is lighter at rest and sits farther from the digits. During adjustment it returns to full opacity.

The separate [Afvalkalender patch](changes/2026-12-22/afval-date.patch) displays dates such as **Do 24/12** on the tile. It keeps **Vandaag** and **Morgen**. The patch applies to the previously customised app and is separate from the core UI.

Verified both changes on a physical Toon 2. The running display binary matched the build, the boiler service stayed up and the first monitoring sample passed.

### 1.118-rc10 · tested on Toon 2

Verified on a physical Toon 2. The running display software and installed files matched this build. The settings service responded and the boiler connection was healthy.

During a temperature adjustment, Classic labels the room reading “Nu” in Dutch or “Now” in English. The label disappears when the normal display returns after three seconds or the display dims. The target icon uses 70% opacity at rest and full opacity during adjustment.

### 1.118-rc9 · tested on Toon 2

Verified on a physical Toon 2. The running display software and installed files matched this build. The settings service responded and the boiler connection was healthy.

Classic now draws the enlarged target at native size with extra vertical room. Fixed digit positions keep the decimal point, degree sign and icons steady as the temperature changes. While adjusting, the value always includes one decimal. Three seconds after the last change the compact display returns and drops a trailing .0.

### 1.118-rc8 · tested on Toon 2

Verified on a physical Toon 2. The running display software and installed files matched this build. The settings service responded and the boiler connection was healthy.

Large thermostat digits, automatically sized tile values and app text including Clock Studio now use the selected dashboard font. The display measures the large font at startup to leave room for the thermostat controls. Includes all 1.118-rc7 changes.

### 1.118-rc7 · tested on Toon 2

Verified on a physical Toon 2. The running display software and installed files matched this build. The settings service responded and the boiler connection was healthy.

CE Settings 1.0.17 adds a local day and night schedule alongside Home Assistant. The digital clock and date follow the dashboard font. Classic enlarges the target digits after a temperature adjustment and softens the room reading. Both return to normal five seconds after the last change. The target and next program temperature use a degree sign without the C.

### 1.118-rc6 · tested on Toon 2

Verified on a physical Toon 2. The running display software and installed files matched this build. The settings service responded and the boiler connection was healthy.

CE Settings 1.0.16 draws smooth load gauges with a single needle on the Toon. The optional SpotEnergy 3.0.0 colour variant uses softer bars and a theme-aware price on the display.

### 1.118-rc5 · tested on Toon 2

Verified on a physical Toon 2. The running display software and installed files matched this build. The settings service responded and the boiler connection was healthy.

CE Settings 1.0.15 centres the tile grid and groups the sound controls. Temperature Manager 1.0.7 places the other view beside Close. Close aligns with the cards across apps, WiFi and web access. Both system views use Dataopslag in Dutch.

### 1.118-rc4 · tested on Toon 2

Verified on a physical Toon 2. The running display software and installed files matched this build. The settings service responded and the boiler connection was healthy.

Centre the Airco dial symbols and add 16 px outer margins to the navigation bar. Temperature Manager 1.0.6 uses round preset controls and the Classic schedule switch.

### 1.118-rc3 · tested on Toon 2

Verified on a physical Toon 2. The running display software and installed files matched this build. The settings service responded and the boiler connection was healthy.

Classic uses 50 px stacked buttons and centres the target below the room temperature. The schedule and switch sit closer to the preset buttons.

### 1.118-rc2

Use the Toon 1 sensor type when the device identifier is incomplete or too long. Temperature readings are unchanged.

### 1.118-rc1

Development includes [ReToon 1.118](https://github.com/ToonSoftwareCollective/ReToon-images/releases/tag/1.118) and the changes in 1.116 and 1.117.

- Tiles without extra controls can shrink to one column. They show a state icon or, in fill mode, the value. Tiles with usable controls keep a two-column minimum.
- The display reuses font sizes for tile values and clocks. The CE clock date and dashboard font settings remain available.
- The official system adds service monitoring, validates more settings before writing them and improves temperature recovery on Toon 1 after a restart. System services require the corresponding firmware.
- The frozen 2.0 candidate remains on 1.112-rc37. Hardware verification for this Development version is pending.

### 1.115-rc1

Development now includes [ReToon 1.115](https://github.com/ToonSoftwareCollective/ReToon-images/releases/tag/1.115) and the intervening meter, MQTT and Zigbee updates from 1.113 and 1.114.

- Choose **Fill the tile** for the state text size. The value grows with the tile. Extra controls are hidden until you select another size.
- Under **Screen → Theme**, choose **Always night theme while dimmed** to switch palettes while keeping the scheduled day and night brightness levels. The seven colour rows and single Save button remain in place.
- The frozen 2.0 candidate remains on 1.112-rc37. This Development build has not been tested on hardware.

### 1.112-rc37 · tested on Toon 2

Verified on a physical Toon 2. The running display software and installed files matched this build. The settings service responded and the boiler connection was healthy.

Combine day and night colours in one Theme table with a single Save button. The active navigation icon and Classic preset now follow the exact accent colour.

### 1.112-rc36 · tested on Toon 2

Verified on a physical Toon 2. The running display software and installed files matched this build. The settings service responded and the boiler connection was healthy.

Customize day and night colors for Settings icons, navigation, Classic presets and their lighter selection background. Enlarge the live screen in Pages and tap to control the Toon.

### 1.112-rc35 · tested on Toon 2

Verified on a physical Toon 2. The running display software and installed files matched this build. The settings service responded and the boiler connection was healthy.

Remove the duplicate Web admin button from CE Settings. Open WiFi and select Info to view the administration login details.

### 1.112-rc34

Use the exact Close button background for all six CE Settings icons. Show the active Classic preset and selected navigation icon in the full theme accent.

### 1.112-rc33 · tested on Toon 2

Verified on a physical Toon 2. The running display software and installed files matched this build. The settings service responded and the boiler connection was healthy.

Match all six CE Settings icons to the navigation bar. Adjust icon brightness for contrast against the tile background in both themes.

### 1.112-rc32 · tested on Toon 2

Verified on a physical Toon 2. The running display software and installed files matched this build. The settings service responded and the boiler connection was healthy.

Show boiler connectivity and burner status in the web overview. Show Home warnings and send optional Home Assistant phone alerts for boiler faults or five minutes offline. Use a contrast-adjusted theme accent for the active Classic preset and navigation icon.

### 1.112-rc31 · tested on Toon 2

Verified on a physical Toon 2. The running display software and installed files matched this build. The settings service responded and the boiler connection was healthy.

Move the Classic temperature, side controls and schedule up 8 px to leave more room above the presets. Keep the same readout position while dimmed.

### 1.112-rc30 · tested on Toon 2

Verified on a physical Toon 2. The running display software and installed files matched this build. The settings service responded and the boiler connection was healthy.

Place smaller light round controls to the right of the Classic room temperature with plus above minus. Keep full touch targets and a horizontal fallback on compact cards.

### 1.112-rc29 · tested on Toon 2

Verified on a physical Toon 2. The running display software and installed files matched this build. The settings service responded and the boiler connection was healthy.

Center the minus and plus symbols vertically and bring the Classic buttons closer together while keeping separate touch areas.

### 1.112-rc28 · tested on Toon 2

Verified on a physical Toon 2. The running display software and installed files matched this build. The settings service responded and the boiler connection was healthy.

Round the Classic thermostat minus and plus buttons while preserving their positions, touch areas and press feedback.

### 1.112-rc27 · tested on Toon 2

Verified on a physical Toon 2. The running display software and installed files matched this build. The settings service responded and the boiler connection was healthy.

Show only the orange flame beside the Classic setpoint during heating. Keep the target and schedule in place.

### 1.112-rc26 · tested on Toon 2

Verified on a physical Toon 2. The running display software and installed files matched this build. The settings service responded and the boiler connection was healthy.

Center the load gauges and memory and storage bars together on the System screen in CE Settings. Keep the header and refresh interval unchanged.

### 1.112-rc25 · tested on Toon 2

Verified on a physical Toon 2. The running display software and installed files matched this build. The settings service responded and the boiler connection was healthy.

Center the four temperature presets vertically and keep the explanatory line below them. Add matching icons to Settings and Temperature Manager headings.

### 1.112-rc24 · tested on Toon 2

Verified on a physical Toon 2. The running display software and installed files matched this build. The settings service responded and the boiler connection was healthy.

Align the Temperature Manager navigation with Close in a single header. Show CE Settings only on the overview and a single title on each detail page.

### 1.112-rc23 · tested on Toon 2

Verified on a physical Toon 2. The running display software and installed files matched this build. The settings service responded and the boiler connection was healthy.

Show ReToon CE during screen restarts while preserving the original early boot image. Remove the redundant Temperature Manager title.

### 1.112-rc22 · tested on Toon 2

Verified on a physical Toon 2. The running display software and installed files matched this build. The settings service responded and the boiler connection was healthy.

Add eight pixels of clearance above the Classic temperature controls. Keep the buttons in place and match the dimmed layout.

### 1.112-rc21

Keep Presets and Weekly schedule side by side in Temperature Manager. Move the program switch to the bottom right beside the legend.

### 1.112-rc20 · tested on Toon 2

Verified on a physical Toon 2. The running display software and installed files matched this build. The settings service responded and the boiler connection was healthy.

Show used memory and occupied data storage in CE Settings and the web overview. Match the bars to the used percentages and exclude reserved filesystem blocks. Match the three load gauges to the web overview.

### 1.112-rc19 · tested on Toon 2

Verified on a physical Toon 2. The running display software and installed files matched this build. The settings service responded and the boiler connection was healthy.

Use lighter blue-grey icons on the six CE Settings tiles in both themes. Preserve the status colors and neutral readings.

### 1.112-rc18

Color the System load status words green, orange or red for each theme. Keep numeric readings neutral.

### 1.112-rc17 · tested on Toon 2

Verified on a physical Toon 2. The running display software and installed files matched this build. The settings service responded and the boiler connection was healthy.

Refresh the CE Settings system gauges and capacity bars every 30 seconds while visible. Pause when dimmed and refresh on wake. Remove the manual refresh button. Keep the Classic switch anchored beside the program off label.

### 1.112-rc16 · tested on Toon 2

Verified on a physical Toon 2. The running display software and installed files matched this build. The settings service responded and the boiler connection was healthy.

Reduce the date below the large digital clock from 32 to 30 px while preserving the clock digits.

### 1.112-rc15

Make Close return one level in CE Settings, WiFi and Temperature Manager. Remove duplicate Back buttons and preserve the original dashboard when leaving the settings overview.

### 1.112-rc14

Align Close at the top right in WiFi and Web admin to match CE Settings and Temperature Manager. Show three load gauges and available memory and storage bars under System. Preview tap sounds at the selected volume before saving.

### 1.112-rc13

Center the CE Settings icons and captions with lighter day and night colors. Use regular weight for the Classic setpoint and separate it from the schedule.

### 1.112-rc12 · tested on Toon 2

Verified on a physical Toon 2. The running display software and installed files matched this build. The settings service responded and the boiler connection was healthy.

Use a nine-square grid for CE Settings next to the guest WiFi shortcut.

### 1.112-rc11

Show the next scheduled time and temperature beside the Classic program switch. Preserve warnings and temporary overrides. Enlarge the six icons in CE Settings.

### 1.112-rc10 · tested on Toon 2

Verified on a physical Toon 2. The running display software and installed files matched this build. The settings service responded and the boiler connection was healthy.

Add CE Settings for sound, display, WiFi, system status, Web admin and Temperature Manager. Classic shows a target icon, compact degrees, a neutral radiator and a week program switch beside the next transition.

### 1.112-rc9 · tested on Toon 2

Verified on a physical Toon 2. The running display software and installed files matched this build. The settings service responded and the boiler connection was healthy.

Reduce the date on large digital clocks from 34 to 32 px while keeping the time digits and layout unchanged. Shift amber selections towards yellow on Classic and the navigation bar.

### 1.112-rc8 · tested on Toon 2

Verified on a physical Toon 2. The running display software and installed files matched this build. The settings service responded and the boiler connection was healthy.

Hide the expand icon per app card without changing tap behaviour. The icon remains visible by default.

### 1.112-rc7

Show only an orange flame during heating and hide both the flame and Idle label at rest on the built-in Classic thermostat. Keep the temperature in place and preserve other status messages. Increase the date from 19 to 34 px on large digital clocks and use the main text colour.

### 1.112-rc6

Move Connections under System and keep dashboard shortcuts working. Open the top ten processes by resident memory or the largest data folders and files on demand from System overview.

### 1.112-rc5

Add Transparent background to each card in the dashboard editor. Keep the content and controls visible on normal and dimmed pages. Existing cards keep their backgrounds by default.

### 1.110-rc16 · tested on Toon 2

Verified on a physical Toon 2. The running display software and installed files matched this build. The settings service responded and the boiler connection was healthy.

Add Transparent background to each card in the dashboard editor. Keep the content and controls visible on normal and dimmed pages. Existing cards keep their backgrounds by default.

### 1.112-rc4

On the built-in Classic thermostat, the active preset uses the same background tint as the Home icon. The minus and plus buttons show this tint only while pressed. The timer and lock icons still indicate temporary and locked settings. This build includes all three system load gauges.

### 1.110-rc15 · tested on Toon 2

Verified on a physical Toon 2. The running display software and installed files matched this build. The settings service responded and the boiler connection was healthy.

On the built-in Classic thermostat, the active preset uses the same background tint as the Home icon. The minus and plus buttons show this tint only while pressed. The timer and lock icons still indicate temporary and locked settings. This build includes all three system load gauges.

### 1.112-rc3

Highlight the selected Classic thermostat preset with the Home navigation background instead of a border. Keep timer and lock indicators and the three system load gauges.

### 1.110-rc14

Highlight the selected Classic thermostat preset with the Home navigation background instead of a border. Keep timer and lock indicators and the three system load gauges.

### 1.112-rc2

Show 1, 5 and 15 minute load averages as three colour coded gauges with numerical readings and status labels under System Overview.

### 1.112-rc1

Based on [ReToon 1.112](https://github.com/ToonSoftwareCollective/ReToon-images/releases/tag/1.112). Includes the upstream tap sound and web icon changes, plus the transparent dimmed navigation bar and web settings from 1.110-rc13.

### 1.110-rc13 · tested on Toon 2

Verified on a physical Toon 2. The running display software and installed files matched this build. The settings service responded and the boiler connection was healthy.

The dimmed navigation bar now blends into the page background. Primary icons disappear, while the fixed shortcuts and WiFi stay visible. The normal bar returns on wake. This build also includes the [web settings](#web-settings) from 1.111-rc2. We verified the dimmed and awake states, the system readings and all ten preview font families on a Toon 2.

### 1.111-rc2

Preview dashboard fonts before saving under Screen / Theme. System now groups device status, settings, security and maintenance. View load, memory and data storage in use. Changing the network name requires confirmation before repla.

### 1.111-rc1

Based on [ReToon 1.111](https://github.com/ToonSoftwareCollective/ReToon-images/releases/tag/1.111). Thermostat ring mode for air conditioners, meter adapter explanation.

### 1.110-rc12 · tested on Toon 2

Verified on a physical Toon 2. The running display software and installed files matched this build. The settings service responded and the boiler connection was healthy.

Choose from ten offline dashboard fonts under Screen / Theme. Inter remains the default. Changing the font restarts the display interface. Native clocks and Clock Studio keep their fonts.

### 1.110-rc11 · tested on Toon 2

Verified on a physical Toon 2. The running display software and installed files matched this build. The settings service responded and the boiler connection was healthy.

Hide primary navigation while dimmed. Keep secondary shortcuts and WiFi in place and restore primary navigation on wake.

### 1.110-rc10 · tested on Toon 2

Verified on a physical Toon 2. The running display software and installed files matched this build. The settings service responded and the boiler connection was healthy.

Keep the navigation bar and secondary shortcuts visible on dimmed Home grids up to seven rows. The first tap wakes the screen. Eight-row layouts stay full screen.

### 1.110-rc9 · tested on Toon 2

**Screen → Brightness** now shows **Day** and **Night** side by side. Each column groups the normal and dimmed brightness levels. Both share one dim timer. Choose **Theme settings** to go straight to the theme selector.

We installed rc9 on a physical Toon 2 and verified that all four brightness values and the dim timer stayed unchanged. We also checked that the dashboard, heating and sound settings matched the pre-update backup.

All 21 automated ReToon tests passed. In a separate browser test, we checked the layout at widths of 320, 375, 768, 1024 and 1440 pixels. We also verified keyboard navigation to the theme selector and saved a 0% night dim level without changing the other values. Toon 1 hardware remains unverified for this release.

### 1.110-rc8 · tested on Toon 2

You can now set the dimmed brightness separately for day and night. Both automatic dimming and the moon shortcut follow the active theme. A theme change adjusts a dimmed display without waking it. Scheduled screen-off periods still take priority. Set a dimmed level to 0% to switch the screen off when it dims.

We installed rc8 on a physical Toon 2 and verified these settings with a 30-second dim timer. The percentages below are test values.

| Display state | Day | Night |
| --- | ---: | ---: |
| Normal | 90% | 50% |
| Dimmed | 30% | 15% |

We measured 30% on the dimmed display and 90% after waking it during the day. We verified the saved night values on the device. All 21 automated tests passed, including night dimming, theme changes while dimmed and screen-off behaviour. Toon 1 hardware remains unverified for this release.

### 1.110-rc7 · tested on Toon 2

Set **Day brightness** and **Night brightness** separately under **Screen → Brightness**. Both follow the active theme. Automatic mode follows the Home Assistant sun state and falls back to the configured times. Switching themes leaves a dimmed or sleeping screen undisturbed. Existing installations retain their previous brightness for both themes until you change it.

Tap **WiFi → Info** next to **Search again** to open the existing device information screen. Closing Info returns to the WiFi list. A long press on WiFi still opens Info directly. The separate navigation icon remains optional under **Screen → Other → Secondary navigation → Information icon**. Hiding it does not restrict access to login details. This replaces the separate status page tried in rc6.

On a physical Toon 2, we measured the backlight at 30% while dimmed and 90% after waking the display in day mode. We also confirmed that the device stored the 50% night setting and that the separate Info icon was disabled. These percentages were the test settings.

All 21 automated tests passed. They covered switching between day and night, keeping a dimmed or sleeping screen undisturbed, and the WiFi Info button’s layout and action. This release remains unverified on Toon 1 hardware.

### 1.110-rc5

The page editor checks for dashboard changes when you return to it and every ten seconds while visible. Unchanged dashboards stay in place. If someone saves a different version while you are editing, your unsaved changes stay on screen. Copy any edits you want to keep before choosing **Load latest dashboard**. The editor asks before discarding them.

### 1.110-rc4 · tested on Toon 2

- The dashboard editor and the Toon display now ignore climate preset buttons on read-only sensor tiles. This frees up the empty second row.
- To shrink a **3×2** sensor tile to **3×1**, drag the resize handle upwards and save the dashboard. Existing layouts keep their dimensions until you resize them. Tiles with working preset buttons still need two rows.

On a physical Toon 2, we used simulated taps to confirm that both 3×1 air conditioning tiles on Home opened the correct page. Temperature Manager retained its permission and heating settings stayed unchanged. All 19 automated ReToon tests passed. A separate automated drag test confirmed the resize behaviour in the editor. Toon 1 remains unverified for this release.

### 1.110-rc3 · tested on Toon 2

- Temperature Manager 1.0.0 moved out of the built-in editor into an optional app with a separate permission for presets and the weekly schedule.
- The moon shortcut on Home activates the configured dim mode with one tap.

On a physical Toon 2 we opened Temperature Manager from an existing shortcut, checked all four presets and the weekly overview, and tested dimming and waking the display. Heating settings and the schedule stayed unchanged. Automated tests covered saving changes, validation, conflicting edits and permission checks. Toon 1 remains unverified for this release.

## Start contributing

Anyone with a GitHub account can open an issue. Only repository collaborators can open pull requests. If you have a fix, describe it in an issue and remove any private details before sharing examples.

1. Read [CONTRIBUTING.md](CONTRIBUTING.md). Use [CE issues](https://github.com/Eggenhuizen/ReToon-CE/issues) for CE bugs and proposals.
2. Clone this repository and create a branch from `main`.

   ```sh
   git clone https://github.com/Eggenhuizen/ReToon-CE.git
   cd ReToon-CE
   git switch -c feature/short-description
   ```

3. Run the [quick checks](CONTRIBUTING.md#quick-checks). For a device build, install the prerequisites from [source/README.md](source/README.md). Skip its upstream clone step. From the CE repository root, prepare a dedicated build directory.

   ```sh
   cd source
   ./buildroot/setup-buildroot.sh "$HOME/retoon-ce-toon2"
   ```

4. Follow [steps 3–5 of the build guide](source/README.md#3-toon-2-only-one-firmware-file) for the SDMA firmware, checksum, build and packaging. Substitute your CE checkout and build directory wherever the guide uses upstream paths. Use a distinct local version. Back up your configuration and prepare a recovery path before installing any test image.
5. Collaborators should test the change on real hardware and open a focused pull request against **Eggenhuizen/ReToon-CE → main**. Include the model, version, test steps and results.

## Find your way around

- [Temperature editor](source/retoon/toon-ui/ce-apps/retoon-temperature/main.js), [storage adapter](source/retoon/toon-ui/src/temperature.c) and [screen navigation](source/retoon/toon-ui/src/dash.c)
- [Web editor and translations](source/retoon/toon-ui/web) and [settings API](source/retoon/toon-ui/api.sh)
- [Device tests](source/retoon/toon-ui/test) and [Buildroot integration](source/buildroot)
- [Official documentation](docs/index.md) for shared functionality. CE-specific behaviour is described above.

## Licence

ReToon CE follows [GPL-2.0-or-later](source/COPYING) unless an individual file specifies otherwise. Preserve copyright notices and check the separate terms for fonts, icons, firmware and other dependencies before redistribution.

See [third-party notices](THIRD_PARTY_NOTICES.md) for component credits, licence texts and the origins of the bundled fonts.
