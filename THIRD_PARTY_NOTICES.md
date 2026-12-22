# Third-party notices for ReToon CE

ReToon CE builds on [ReToon](https://github.com/ToonSoftwareCollective/ReToon-images)
by Igor Ybema and the ToonSoftwareCollective contributors. The default licence
is [GPL-2.0-or-later](source/COPYING). Retain the original copyright notices,
file-specific licence identifiers and dated notices of CE changes.

## Dashboard fonts

The ten text families in [fonts](source/retoon/toon-ui/fonts/) use the
[SIL Open Font License 1.1](https://openfontlicense.org/open-font-license-official-text/).
Each linked file contains the copyright statement and full licence for its family.
Keep these files with the fonts when redistributing them.

| Family and upstream project | Credit | Bundled licence |
| --- | --- | --- |
| [Inter and Inter Display](https://github.com/rsms/inter) | The Inter Project Authors | [OFL](source/retoon/toon-ui/fonts/Inter-LICENSE.txt) |
| [Lato](https://fonts.google.com/specimen/Lato) | tyPoland, Łukasz Dziedzic | [OFL](source/retoon/toon-ui/fonts/lato-LICENSE.txt) |
| [Montserrat](https://github.com/JulietaUla/Montserrat) | The Montserrat.Git Project Authors | [OFL](source/retoon/toon-ui/fonts/montserrat-LICENSE.txt) |
| [Mulish](https://github.com/googlefonts/mulish) | The Mulish Project Authors | [OFL](source/retoon/toon-ui/fonts/mulish-LICENSE.txt) |
| [Noto Sans](https://github.com/notofonts/latin-greek-cyrillic) | The Noto Project Authors | [OFL](source/retoon/toon-ui/fonts/notosans-LICENSE.txt) |
| [Nunito](https://github.com/googlefonts/nunito) | The Nunito Project Authors | [OFL](source/retoon/toon-ui/fonts/nunito-LICENSE.txt) |
| [Plus Jakarta Sans](https://github.com/tokotype/PlusJakartaSans) | The Plus Jakarta Sans Project Authors | [OFL](source/retoon/toon-ui/fonts/plusjakartasans-LICENSE.txt) |
| [Roboto](https://github.com/googlefonts/roboto-classic) | The Roboto Project Authors | [OFL](source/retoon/toon-ui/fonts/roboto-LICENSE.txt) |
| [Rubik](https://github.com/googlefonts/rubik) | The Rubik Project Authors | [OFL](source/retoon/toon-ui/fonts/rubik-LICENSE.txt) |
| [Source Sans 3](https://github.com/adobe-fonts/source-sans) | Adobe | [OFL](source/retoon/toon-ui/fonts/sourcesans3-LICENSE.txt) |

### Reserved font names

The Lato and Source Sans 3 licences reserve “Lato” and “Source” respectively.
CE uses the following unmodified Google Fonts downloads under local filenames.
The links identify the exact files checked on 2026-12-22. No font download
is needed at runtime.

| Local file | Google Fonts file |
| --- | --- |
| `lato-Regular.ttf` | [Lato Regular 400](https://fonts.gstatic.com/s/lato/v25/S6uyw4BMUTPHvxk.ttf) |
| `lato-Heading.ttf` | [Lato Bold 700](https://fonts.gstatic.com/s/lato/v25/S6u9w4BMUTPHh6UVew8.ttf) |
| `sourcesans3-Regular.ttf` | [Source Sans 3 Regular 400](https://fonts.gstatic.com/s/sourcesans3/v20/nwpBtKy2OAdR1K-IwhWudF-R9QMylBJAV3Bo8Ky461EN.ttf) |
| `sourcesans3-Heading.ttf` | [Source Sans 3 SemiBold 600](https://fonts.gstatic.com/s/sourcesans3/v20/nwpBtKy2OAdR1K-IwhWudF-R9QMylBJAV3Bo8Kxm7FEN.ttf) |

Before modifying a font, check its licence for reserved names. A modified
version may use a reserved primary font name only with the copyright
holder’s explicit written permission.

## Material Design Icons

The icon font `materialdesignicons-webfont.ttf` matches the file distributed
by Austin Andrews and the Pictogrammers contributors in
[@mdi/font 7.4.47](https://www.npmjs.com/package/@mdi/font/v/7.4.47).
The font is distributed under the [Apache License 2.0](source/retoon/toon-ui/fonts/Apache-2.0.txt).
Keep the [Pictogrammers licence](source/retoon/toon-ui/fonts/MDI-LICENSE.txt)
alongside it for the terms covering individual icons and other components.
The npm archive contains no separate NOTICE file. Recheck this when updating.

## Web maps

[Leaflet 1.9.4](https://leafletjs.com/) powers the location picker.
Copyright 2010–2023 Volodymyr Agafonkin and 2010–2011 CloudMade.
See the [BSD 2-Clause licence](source/retoon/toon-ui/web/leaflet/LICENSE)
and [package provenance](source/retoon/toon-ui/web/leaflet/README).

## Building and distributing firmware

[Buildroot](source/buildroot/setup-buildroot.sh) downloads additional software.
The [display build](source/retoon/toon-ui/toon-ui.mk) and
[board packages](source/buildroot/package/) use the following projects.
The licence labels below follow the Buildroot 2025.02.12 recipes and CE
package definitions. Keep the licences and credits in board sources and patches.

| Project | Licence information |
| --- | --- |
| [LVGL 9.2.2](https://github.com/lvgl/lvgl/tree/v9.2.2), [cJSON](https://github.com/DaveGamble/cJSON), [QuickJS](https://bellard.org/quickjs/) | MIT |
| [Eclipse Mosquitto](https://mosquitto.org/) | EPL 2.0 or Eclipse Distribution License 1.0 |
| [OpenSSL](https://openssl-library.org/) | [Apache 2.0](source/retoon/toon-ui/fonts/Apache-2.0.txt) |
| [libcurl](https://curl.se/libcurl/) | [curl licence](https://curl.se/docs/copyright.html) |
| [libjpeg-turbo](https://libjpeg-turbo.org/) | IJG, BSD 3-Clause and zlib, depending on the component |
| [OpenThread Border Router](https://github.com/openthread/ot-br-posix) | BSD 3-Clause |
| [RTL8192SU driver](https://github.com/IgorYbema/rtl8192su) | GPL 2.0 |
| [ENS210 driver](source/buildroot/package/ens210/src/ens210.c) | GPL 2.0 |

For a firmware distribution, review the exact packages selected for each model.
Collect their notices and corresponding source where required. Check the
[separate firmware requirements](source/README.md#3-toon-2-only-one-firmware-file)
before distributing device firmware. This inventory covers the source repository.
A compiled image needs its own review.

<!-- ReToon CE, 2026-12-22. Added third-party credits and licence references. -->
