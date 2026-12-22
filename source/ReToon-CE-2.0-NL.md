# ReToon CE 2.0

**Concept voor de eerste stabiele versie** · Toon 2 · Gebaseerd op [ReToon 1.118](https://github.com/ToonSoftwareCollective/ReToon-images/releases/tag/1.118)

Met ReToon CE 2.0 kun je op de thermostaat zelf het weekprogramma aanpassen, het scherm voor dag en nacht instellen en zien hoe zwaar de Toon wordt belast. De Community Edition krijgt een eigen versienummer. De onderliggende firmware blijft ReToon 1.118.

Dank aan Igor en de andere ontwikkelaars van ToonSoftwareCollective. Dankzij hun werk heeft de Toon een tweede leven gekregen. We waarderen in het bijzonder de zorg waarmee Igor verbeteringen op beide generaties hardware test. Hieronder staan de aanvullingen van CE ten opzichte van de officiële versie 1.118.

## Nieuw sinds 1.118-rc6

- **Dag en nacht** kunnen op vaste lokale tijden wisselen met de 24-uursklok. Automatisch wisselen via Home Assistant blijft mogelijk. De optie voor een donker dimscherm geldt alleen tijdens het dimmen.
- **Temperatuur aanpassen** met + of − vergroot de doeltemperatuur. De kamertemperatuur krijgt het label ‘Nu’ en wordt kleiner en lichter. Vaste cijferposities en één decimaal houden de waarde rustig. Drie seconden na de laatste tik keert de compacte weergave terug.
- **Thermostaat Classic** toont een groter vlammetje dichter bij de ingestelde temperatuur. Het doelicoon is in rust lichter. De doeltemperatuur en de volgende programmastap gebruiken alleen het gradenteken.
- **Start** toont overdag een dunnere datum van 30 px, blauwgrijs op lichte kaarten. De nachtstijl blijft gelijk. Grote Airco-kopjes gebruiken het normale lettergewicht. De losse [Afvalkalender-aanpassing](../changes/2026-12-22/afval-date.patch) toont bijvoorbeeld ‘Do 24/12’ en behoudt ‘Vandaag’ en ‘Morgen’.

## Documentatie en licenties

Deze proefbuild behoudt de functionaliteit van 1.118-rc12. De versieaanduiding van de proefbuild is 2.0. De hardwaretest van rc12 geldt alleen voor die kandidaat.

- De [installatie- en herstelgids](../INSTALL.md) beschrijft voor Toon 2 met ReToon 1.118 de back-up, een eigen firmwarebuild, de controle van het pakket en de terugweg. Het voorbeeld gebruikt de rc6-broncode.
- Het [licentieoverzicht](../THIRD_PARTY_NOTICES.md) vermeldt de herkomst van de lettertypen en pictogrammen. De volledige Apache 2.0-tekst is toegevoegd. De bestanden van Lato en Source Sans 3 zijn gelijk aan de distributies van Google Fonts. Acht bronbestanden hebben een gedateerde wijzigingsvermelding.
- De [bijdragehandleiding](../CONTRIBUTING.md) en het PR-sjabloon beschrijven hardwaretests, compatibiliteit met ReToon en goedkeuring door de eigenaar.
- De [galerij](../assets/screenshots/README.md) bevat ook de stroomtarieven op Start en een afgeschermd voorbeeld van één camera op volledig scherm.

## Getest op Toon 2 met 1.118-rc6

- **Systeem** toont drie vloeiende bogen met elk één wijzer. De grenswaarden blijven 0,70 en 1,00.
- **SpotEnergy** toont op Start en op volledig scherm zachtere balken, het huidige uur in blauw en de titel en het tarief in oranje. Links staan de prijzen onderaan en halverwege de schaal in euro per kWh. De losse [appvariant](optional/spotenergy/README.md) is na de rc6-tag bijgewerkt en apart getest.
- **CE Settings 1.0.16** plaatst de tegels iets lager en lijnt Sluiten uit met de rechterrand van de tegels. Bij Geluid staan de knoppen voor volume en geluidskeuze dichter bij elkaar.
- **Temperature Manager 1.0.7** toont naast Sluiten alleen de knop voor het andere scherm. Vanuit Temperatuurstanden ga je naar Weekprogramma en omgekeerd.
- **Dataopslag** geeft in Systeem op de Toon en in de webadmin het gebruik van de datapartitie aan. De totale capaciteit van het apparaat kan groter zijn.

### Andere verbeteringen

- **Temperature Manager** heeft ronde plus- en minknoppen van 50 px met een aanraakvlak van 72 × 64 px. Rechtsonder in het weekprogramma staat dezelfde schakelaar als op Start. Tekst en schakelaar zijn beide aanraakbaar.
- **Airco** toont de plus en min 4 px hoger, gecentreerd in de bestaande ronde knoppen. De aanraakvlakken blijven gelijk.
- **Navigatie** heeft links en rechts 16 px marge op Toon 2. Ook in de dimstand houden de vaste snelkoppelingen rechts die ruimte.

## Basisversie ReToon 1.118

Met ReToon 1.118 kun je kaarten zonder extra bediening tot één kolom verkleinen, een waarde de kaart laten vullen en bij dimmen altijd het nachtthema gebruiken. De basis bevat ook verbeteringen voor meters, MQTT, Zigbee en de bewaking van systeemdiensten. CE voegt de grotere knoppen en aangepaste indeling van Classic toe.

## Temperatuur en weekprogramma

- **Temperature Manager** is een losse app in de lokale catalogus. Stel Comfort, Thuis, Slapen en Weg in stappen van 0,5 °C in. De wijziging wordt direct opgeslagen en geldt voor alle momenten waarop die stand in het weekprogramma voorkomt.
- Het weekoverzicht toont alle zeven dagen in kleur. Tik op een dag om een schakelmoment toe te voegen, aan te passen of te verwijderen. Met − en + verspringt de tijd vijf minuten. Tik op de tijd om de exacte minuut in te voeren. Je kunt een verwijdering ongedaan maken.
- De knop naast Sluiten wisselt tussen Temperatuurstanden en Weekprogramma. De vier temperatuurblokken staan verticaal gecentreerd. De programmaschakelaar staat rechtsonder naast de legenda.
- Op een eigen pagina opent de app direct. Op een gedeelde pagina open je de app via de kaart. Op Start blijven de knoppen voor snelle, tijdelijke wijzigingen beschikbaar.
- Alleen de geverifieerde Temperature Manager krijgt na toestemming toegang tot de CE-functies voor standen en het weekprogramma. De app controleert of iemand anders intussen iets heeft gewijzigd. Bij intrekken van de toestemming of verwijderen van de app blijven de instellingen behouden.

## Thermostaat Classic en Start

- Een doelpictogram vervangt het woord ‘Doel’. In rust bij hele graden vervalt de decimaal. Naast de programmaschakelaar staat bijvoorbeeld ‘Om 07:00 op 19.5°’. Bij uitschakelen verschijnt ‘Programma uit’. De schakelaar blijft op zijn plek.
- Een oranje vlam geeft warmtevraag aan. In de webadmin zie je of de ketel branderactiviteit meldt. In rust verdwijnen de vlam en het woord ‘Rust’. De temperatuur blijft staan. Timer en vergrendeling blijven zichtbaar wanneer ze van toepassing zijn.
- De ronde knoppen van 50 px staan rechts van de kamertemperatuur, met + boven en − onder. Bij indrukken lichten ze op. Op compacte kaarten blijven ze naast elkaar staan.
- De doeltemperatuur staat gecentreerd onder de kamertemperatuur. De programmaregel staat dichter bij de vier standen, met meer ruimte onder het doel. Bij dimmen blijven de waarden en de programmaregel op hun plek.

## Navigatie en kaarten

- Plaats maximaal vijf vaste snelkoppelingen naast de systeempictogrammen. Deze rij scrolt niet. Bij geïmporteerde dashboards blijven extra snelkoppelingen via de hoofdnavigatie bereikbaar.
- Het instellingen- of informatiepictogram is apart aan en uit te zetten. De QR-code voor gastwifi blijft een afzonderlijke snelkoppeling.
- Elke kaart kan een transparante achtergrond krijgen. Bij appkaarten kun je ook het uitklappijltje verbergen. Tikken blijft de app openen. Bestaande kaarten behouden standaard hun uiterlijk.
- Sensorkaarten die alleen informatie tonen, zoals een aircotemperatuur, kun je verkleinen van 3×2 naar 3×1. Kaarten met werkende standknoppen houden twee rijen. Bestaande kaarten verklein je zelf in de editor.

## Helderheid en dimmen

- Voor dag en nacht kun je zowel de gewone als de gedimde helderheid instellen. Beide kolommen delen één dimtimer. De actieve themakeuze bepaalt welke waarden gelden.
- Tik op het maantje om direct te dimmen. Het verschijnt als de cel rechtsboven op Start vrij is. Een themawisseling past de helderheid aan zonder het scherm te wekken. Bij 0% gaat het gedimde scherm uit. Geplande uitschakeltijden houden voorrang.
- Bij maximaal zeven rijen verdwijnen de primaire pictogrammen in de dimstand. De vaste snelkoppelingen blijven op een transparante balk staan. Bij acht rijen blijft de hele schermruimte voor het dashboard beschikbaar. Standaard wekt de eerste tik het scherm. De programmaschakelaar in de gedimde Classic-kaart blijft alleen-lezen.

## CE Settings en systeemstatus

- Via het raster met negen blokjes open je de optionele app **CE Settings**. De zes tegels leiden naar Temperatuurstanden, Weekprogramma, Geluid, Wifi, Scherm en Systeem. Je kunt de kleur van de zes pictogrammen voor dag en nacht apart instellen. De aparte knop Webbeheer is vervallen.
- Elke pagina heeft één titel met een passend pictogram. Sluiten staat rechtsboven en gaat één niveau terug.
- Beluister een tikgeluid op het gekozen volume voordat je opslaat. Stel helderheid en thema in op de Toon. Via **Wifi → Info** open je de beheerinformatie met inloggegevens. Het verbergen van een snelkoppeling beperkt de toegang niet.
- Op de Toon en in de webadmin tonen drie meters de gemiddelde belasting over 1, 5 en 15 minuten. Normaal is groen, Verhoogd oranje en Hoog rood. De getallen blijven neutraal.
- De balken voor werkgeheugen en opslag tonen hoeveel er **in gebruik** is, met totaal en percentage. Op de Toon staan de drie meters en beide gebruiksbalken als groep verticaal gecentreerd. De waarden verversen iedere 30 seconden zolang de pagina zichtbaar is.
- Via de informatieknoppen in de webadmin zie je op aanvraag de tien processen met het meeste werkgeheugen of de grootste bestanden en mappen op de datapartitie. Commandoregels en bestandsinhoud blijven buiten beeld.

## Ketelbewaking

- In **Overzicht → Nu** zie je de ketelverbinding, de door OpenTherm gemelde branderstatus en bij een actieve storing de beschikbare foutcode. Bij een aan/uit-ketel is de branderstatus niet beschikbaar.
- Start toont een ketelstoring ook in de dimstand. Bij verbindingsverlies verschijnt de waarschuwing na 15 seconden.
- Stel onder **Scherm → Overig → Meldingen** de mobiele actie van Home Assistant in zonder het voorvoegsel `notify.`. Laat het veld leeg om pushmeldingen uit te zetten. Bij een ketelstoring volgt direct een melding, bij aanhoudend verbindingsverlies na vijf minuten. Na herstel kan een nieuw incident opnieuw een melding geven.
- Voor pushmeldingen moeten de schermsoftware en Home Assistant actief en verbonden zijn. Een volledige herstart wist de meldingshistorie. De bewaking verandert de verwarmingsregeling niet.

## Webbeheer en vormgeving

- Kies bij **Scherm → Pagina’s** voor **Vergroten** om het livebeeld van de Toon groter te bekijken. Tik in de vergrote weergave om de Toon te bedienen.
- **Scherm → Thema → Kleuren** toont zeven rijen met Dag en Nacht naast elkaar en één knop **Opslaan**. Het actieve navigatie-icoon en de tekst van de gekozen Classic-stand volgen exact de accentkleur. Eerdere afzonderlijke kleurkeuzes voor deze twee elementen vervallen.
- Voor de instellingeniconen en de selectieachtergrond kun je per thema een kleur kiezen of **Auto** gebruiken. Controleer in de twee voorbeelden of het contrast voldoende is voordat je opslaat.
- Systeem groepeert Overzicht, Verbindingen, Instellingen, Beveiliging en Onderhoud. Bestaande snelkoppelingen naar Verbindingen blijven werken. Een naamswijziging vraagt bevestiging omdat het certificaat wordt vervangen en web- en MQTT-verbindingen kort worden onderbroken.
- De dashboardeditor controleert bij terugkeer en elke tien seconden zolang hij zichtbaar is of er wijzigingen zijn. Zonder lokale wijzigingen wordt het dashboard automatisch bijgewerkt. Bij gelijktijdige bewerking blijven je eigen wijzigingen behouden totdat je kiest wat je wilt doen.
- Bekijk onder Scherm → Thema een voorbeeld van tien lokale lettertypen. Inter blijft standaard. Daarnaast zijn er Lato, Montserrat, Mulish, Noto Sans, Nunito, Plus Jakarta Sans, Roboto, Rubik en Source Sans 3. Alleen het opslaan van een ander lettertype herstart de schermsoftware. De digitale klok, datum, grote waarden en apps zoals Clock Studio volgen de gekozen letterfamilie. Pictogrammen en de webadmin behouden hun eigen lettertypen.
- De webadmin en het laadscherm bij een schermherstart tonen ReToon CE. Het eerste opstartbeeld van de firmware blijft ongewijzigd.

## Installatie en teststatus

De eerste Stable wacht op beoordeling van de meetweek en expliciete vrijgave. Kandidaat 1.118-rc12 draait op Toon 2. De 2.0-proefbuild is nog niet op hardware geïnstalleerd. Voor CE 2.0 is Toon 1 nog niet geverifieerd. Het lokale schermpakket vereist de bijbehorende basisversie. Maak vooraf een back-up en controleer de herstelmogelijkheid.

Installeer de optionele apps via Apps → Beschikbaar. Geef Temperature Manager afzonderlijk toestemming via Apps → Geïnstalleerd als je standen en het weekprogramma wilt bewerken.
