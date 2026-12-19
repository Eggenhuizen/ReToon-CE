# ReToon CE · Community Edition

ReToon CE is an independent edition of [ReToon](https://github.com/ToonSoftwareCollective/ReToon-images) for Toon thermostats. It lets you edit heating presets and the weekly schedule on the wall display and keep your most-used pages within one tap.

## Thank you, Igor

This project exists thanks to [Igor](https://github.com/IgorYbema) and everyone at [ToonSoftwareCollective](https://github.com/ToonSoftwareCollective). They gave the Toon a second life and made the software open enough for others to build on. We particularly appreciate the care Igor takes with real hardware. He tested our [Classic thermostat layout fix](https://github.com/ToonSoftwareCollective/ReToon-images/pull/37) and [navigation settings](https://github.com/ToonSoftwareCollective/ReToon-images/pull/38) on both generations of the Toon. Those changes shipped in ReToon 1.109 and 1.110.

We share the same foundation and have different priorities for the display. Official ReToon keeps detailed schedule editing in the browser and favours a single navigation bar. We want someone standing at the thermostat to be able to change tomorrow’s heating schedule without reaching for a phone. CE gives us a place to explore that direction and take responsibility for maintaining it. We continue to follow official releases. The CE maintainers handle CE releases, support and design decisions independently.

## What you can try

| Feature | How to use it |
| --- | --- |
| Temperature Manager | In the web dashboard editor, add an App card and choose **Temperature (built-in)**. Put it alone on a page after Home to open it directly. On a shared page, tap the card. |
| Presets and weekly schedule | Adjust a preset on the display. Preset changes save immediately. Open the weekly schedule to edit a switching time and apply the change. These controls affect your actual heating settings. |
| Fixed shortcuts | In the page editor, choose **Page navigation → Secondary navigation**. Up to five icons stay next to WiFi. Extra shortcuts from imported dashboards appear in the main bar. |
| Information shortcut | Under **Screen → Other → Secondary navigation**, toggle **Information icon**. Holding WiFi still opens device information, including web login details. Hiding the icon does not restrict access. |

Temperature Manager is built into CE. It uses the same thermostat configuration as the web editor. It does not grant third-party JavaScript apps access to the schedule.

## Versions and updates

The initial CE build, **1.110-rc2**, was tested on a Toon 2. Toon 1 compatibility is unverified. This repository contains source code. The upstream setup app and the built-in firmware updater download official ReToon images. An official update can remove CE features. Keep automatic firmware installation off if you want to stay on CE.

We check official releases daily on a separate build machine. We verify the source commit because the release tag can point to an earlier revision. For example, the source for 1.110 is [d321e76](https://github.com/ToonSoftwareCollective/ReToon-images/commit/d321e76bcb4ca54e9d86b9471910824f892c20ae). Clean merges go through an ARM build and tests. Conflicts or failures leave the previous CE branch in place. After all automated checks pass, the build machine pushes the CE source to `main` and creates a matching version tag in this private repository. If `main` has independent contributions, publication pauses for review. A failed push is retried during the next daily check. Firmware installation on the Toon remains manual.

## Start contributing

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
5. Test the change on real hardware and open a focused pull request against **Eggenhuizen/ReToon-CE → main**. Include the model, version, test steps and results.

## Find your way around

- [Temperature editor](source/retoon/toon-ui/src/temperature.c) and [screen navigation](source/retoon/toon-ui/src/dash.c)
- [Web editor and translations](source/retoon/toon-ui/web) and [settings API](source/retoon/toon-ui/api.sh)
- [Device tests](source/retoon/toon-ui/test) and [Buildroot integration](source/buildroot)
- [Official documentation](docs/index.md) for shared functionality. CE-specific behaviour is described above.

## Licence

ReToon CE follows [GPL-2.0-or-later](source/COPYING) unless an individual file specifies otherwise. Preserve copyright notices and check the separate terms for fonts, icons, firmware and other dependencies before redistribution.
