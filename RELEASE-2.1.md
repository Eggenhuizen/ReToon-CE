# ReToon CE 2.1

**ReToon 1.119 · CE Seasons 1.0.0 · CE Settings 1.0.19**

**2.1-rc4** is de bevroren kandidaat voor de meetweek van 25 december 2026 tot 1 januari 2027. [ReToon CE 2.0](https://github.com/Eggenhuizen/ReToon-CE/releases/tag/ce-2.0) blijft Stable tot de resultaten zijn beoordeeld en de release is goedgekeurd.

**2.1-rc4** is frozen for the stability check from 25 December 2026 to 1 January 2027. CE 2.0 remains Stable pending review and approval.

## Nieuw in 2.1

### CE Seasons

Installeer de losse app via **Apps → Beschikbaar**. Ga naar **Apps → Geïnstalleerd → CE Seasons**, vink de gewenste feestdagen aan en kies **Opslaan**. De versiering verschijnt automatisch op Start en in de dimstand. De app volgt de lokale datum en het thema, werkt zonder internet en heeft geen eigen dashboardkaart nodig.

Alle twaalf feestdagen staan standaard aan. Je kunt kiezen voor Valentijnsdag, Goede Vrijdag, Pasen, Koningsdag, Bevrijdingsdag, Hemelvaart, Pinksteren, Halloween, Sint Maarten, Sinterklaas, Kerst en Oud en nieuw. De app berekent de bewegende feestdagen en verschuift Koningsdag naar 26 april als de 27e op zondag valt. Pasen, Pinksteren en Kerst gelden voor beide dagen. Oud en nieuw geldt op 31 december en 1 januari.

### Bediening en instellingen

Na het wisselen van lettertype kun je het thema en andere scherminstellingen opnieuw opslaan. De schermsoftware hield voorheen de opslagvergrendeling vast na de herstart.

Open het raster rechtsonder op de Toon. In **Scherm en geluid** rechtsboven stel je de helderheid, dimtijd, het volume en het tikgeluid op één pagina in. Kies **Op tijd** om dag en nacht in stappen van 30 minuten te laten beginnen. De webadmin gebruikt dezelfde instellingen.

De nieuwe tegel **Ketel** middenonder toont de verbinding, brander, het cv-circuit, warm water en storingen. Beschikbare metingen zijn onder meer aanvoer, retour, modulatie en cv-druk. *Niet gemeld* betekent dat de ketel de waarde niet doorgeeft. Op dit scherm kun je alleen gegevens bekijken.

**Overstappen vanaf 2.0** vereist de bijbehorende firmware [ReToon 1.119](https://github.com/ToonSoftwareCollective/ReToon-images/releases/tag/1.119). Maak eerst een back-up. Het CE-schermpakket alleen werkt de basisfirmware niet bij.

## What’s new in 2.1

### CE Seasons

Install this optional app from **Apps → Available**. In **Apps → Installed → CE Seasons**, select the holidays you want and choose **Save**. Seasonal artwork appears on Home and dimmed Home using the local date and theme. It works offline without an extra dashboard card.

All twelve holidays start enabled. Choose from Valentine’s Day, Good Friday, Easter, King’s Day, Liberation Day, Ascension Day, Pentecost, Halloween, St Martin’s Day, Sinterklaas, Christmas and New Year. The app calculates movable dates and observes King’s Day on 26 April when the 27th falls on a Sunday. Easter, Pentecost and Christmas cover both days. New Year covers 31 December and 1 January.

### Controls and settings

After changing fonts you can save the theme and other display settings again. The display process used to retain the settings lock after restarting.

Open the grid at the bottom right of the Toon. **Display and sound** brings brightness, dim delay, volume and tap sound together. Choose **By time** to adjust the start of day and night in 30-minute steps. The web admin shares these settings.

The new read-only **Boiler** tile shows the connection, burner, central heating circuit, hot water and faults. Readings include flow and return temperatures, modulation and pressure when available. An unavailable reading means the boiler did not report it.

**Upgrading from 2.0** requires the matching ReToon 1.119 firmware. Back up your configuration first. The CE display package alone cannot update the base firmware.

## CE Seasons Gallery

[Alle 12 feestdagen bij dag en nacht · All 12 holidays by day and night](assets/screenshots/seasons/README.md) · 24 lokale ontwerpen / local design previews

## CE Seasons · Toon 2 · 2.1-rc4

| Start · Home | Dimstand · Dimmed Home |
| --- | --- |
| [![Kerst op Start · Christmas on Home](assets/screenshots/seasons-home-rc4.png)](assets/screenshots/seasons-home-rc4.png) | [![Kerst in de dimstand · Dimmed Christmas layout](assets/screenshots/seasons-dim-rc4.png)](assets/screenshots/seasons-dim-rc4.png) |

**Webadmin · lokaal voorbeeld met standaardinstellingen / Local preview with default settings**

[![Twaalf feestdagen · Twelve holiday switches](assets/screenshots/seasons-options-rc4.png)](assets/screenshots/seasons-options-rc4.png)

### CE Settings · Toon 2 · 2.1-rc2

| Instellingen · Settings | Scherm en geluid · Display and sound | Ketel · Boiler |
| --- | --- | --- |
| [![CE Settings](assets/screenshots/settings-rc2.png)](assets/screenshots/settings-rc2.png) | [![Scherm en geluid](assets/screenshots/display-sound-rc2.png)](assets/screenshots/display-sound-rc2.png) | [![OpenTherm](assets/screenshots/boiler-rc2.png)](assets/screenshots/boiler-rc2.png) |

## Controle · Verification

Alle 34 automatische tests zijn geslaagd. Op een Toon 2 is de kerstversiering op Start en in de dimstand gecontroleerd. De versiering verdween na uitschakelen en kwam na inschakelen terug zonder herstart. De overige feestdagen zijn in software getest. Toon 1 is niet getest.

All 34 automated checks passed. On a Toon 2, Christmas artwork appeared on Home and dimmed Home. Disabling and re-enabling it removed and restored the artwork without a restart. The other holidays were tested in software. Toon 1 remains untested.

Met dank aan Igor en ToonSoftwareCollective voor ReToon 1.119. Thanks to Igor and ToonSoftwareCollective for the underlying firmware.

[Issue #45](https://github.com/Eggenhuizen/ReToon-CE/issues/45) · [PR #46](https://github.com/Eggenhuizen/ReToon-CE/pull/46)
