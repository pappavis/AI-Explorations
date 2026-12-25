---
name: daw-plugin-manager
description: "Soek, vind, lys, vergelyk en rapporteer duplikaat-DAW-plugins op macOS, Linux/Raspberry Pi en Windows. Ook: Zoek duplicaat plugins; soek duplikaat plugins; lys duplikaat daw plugins; lys duplikaat logc plugins; dubbele Logic Pro plugins; duplicate VST/AU/CLAP plugins; DAW-plugin cleanup. Maak geverifieerde rugsteun, kwarantyn of herstel slegs ná afsonderlike toestemming."
---

# DAW Plugin Duplicate Manager

## 1. Doel

Gebruik die selfstandige Afrikaanse Python-program in hierdie skill se gids om klankplugins te inventariseer, duplikate op te spoor en veilige opskoning te fasiliteer. Moenie die gebruiker se DAW-konfigurasie, presets, lisensies, projeklêers of samples wysig nie. Die program is nie 'n plugin-uninstaller of 'n DAW-host nie: dit laai nooit uitvoerbare pluginkode nie.

Die primêre gebruiker het 'n Mac mini M4 (MuziekM4), maar die program moet ook vir ander gebruikers bruikbaar wees. Moenie die gebruiker se rekeningnaam, hardeware of privaat gidse as universele vereiste hanteer nie.

## 2. Aanroepfrases

Die volgende frases en soortgelyke variasies aktiveer hierdie skill:
- Zoek duplicaat plugins
- Soek duplikaat plugins
- Lys duplikaat DAW plugins
- Lys duplikaat Logc plugins (tikfout vir Logic)
- Lys duplikaat Logic Pro plugins
- Vind dubbele Logic Pro plugins
- Zoek dubbele VST3 plugins
- Skandeer my klankplugins
- Wys identiese AU, VST, CLAP of LV2 plugins
- Watter DAW-plugins is dubbel geïnstalleer?
- Hoeveel skyfspasie kan ek deur dubbele plugins herwin?
- Maak 'n rugsteun van my gekose duplikaatplugins
- Plaas goedgekeurde duplikaatplugins in kwarantyn
- Herstel my DAW-plugins vanuit 'n rugsteun
- Find duplicate audio plugins / List duplicate DAW plugins
- DAW Plugin Duplicate Manager / daw-plugin-manager

'n Versoek om te vind, soek, lys of skandeer beteken **leesalleen**, nie toestemming om enigiets te installeer, rugsteun, verskuif of verwyder nie. 'n Versoek om op te skoon lei eers tot 'n skandering en 'n gebruikerskeuse, nie tot onmiddellike vernietiging nie. Hierdie skill is nie bedoel vir die verwydering van gewone dokumentduplikate of die maak van musiek nie.

## 3. Uitvoerbare hulpmiddel

Vind die lêer `daw_plugin_manager.py` langs hierdie SKILL.md. Gebruik sy bestaande gedrag. Moenie 'n tweede skanderings- of verwyderingsimplementering skryf indien die program die taak reeds dek nie.

- Help: `python3 daw_plugin_manager.py --help`
- Omgewingsdiagnose: `python3 daw_plugin_manager.py --diagnose`
- Selftoets: `python3 daw_plugin_manager.py --self-test`
- Leesalleen-skandering: `python3 daw_plugin_manager.py --scan`
- Met verslae: `python3 daw_plugin_manager.py --scan --report /pad/buite/pluginliggings`
- Spesifieke gids: `python3 daw_plugin_manager.py --scan --path "/pad/na/plugins" --report /pad/na/verslae`
- Meerdere gidse: herhaal `--path` vir elke gids.
- JSON-konfigurasie: `python3 daw_plugin_manager.py --config config.json`
- Interaktiewe hoofspyskaart (werklike TTY benodig): `python3 daw_plugin_manager.py`
- Windows: gebruik `py -3` of die plaaslike Python 3.10+ uitvoerbare lêer.

Konfigurasie is opsioneel. `config.example.json` is 'n voorbeeld. Kopieer dit na `config.json` langs die program of gebruik --config. Wanneer 'n KI-agent op afstand werk, moet die agent nie aanneem dat die uitvoeringsomgewing die gebruiker se Mac is nie. Diagnoseer die plaaslike platform; gebruik 'n reeds gemagtigde verbinding of vra die gebruiker om die program op die betrokke toestel uit te voer. Geen outomatiese SSH-, netwerk- of administratortoegang nie.

## 4. Invariant: presiese duplikate

'n Plugin met dieselfde basiese naam, maar 'n ander formaat, weergawe, identiteit, argitektuur of inhoud is nie outomaties 'n verwyderbare duplikaat nie. AU is in Logic Pro relevant; VST3 of CLAP kan in ander DAW's benodig word. Bestaande projekte kan selfs 'n spesifieke installasiepad benodig.

- Presiese kopie: selfde formaat, naam, metadata-identiteit waar beskikbaar en volledige SHA-256 van die relatiewe bundelstruktuur en inhoud.
- Onseker, weergaweverskil, argitektuurverskil of ander formaat: rapporteer, maar moenie kies vir verwydering nie.
- Simboliese skakels, fisiese aliase, hardlinks, onleesbare lêers, stelsel- en pakketbestuurde Linux-plugins, AUv3 en beheerde AAX word beskerm.
- Bewaar minstens een onafhanklike, weer geverifieerde kopie. Duplikaatklassifikasie alleen is nie bewys dat die gebruiker se projekte sal werk nie.
- Logiese grepe is nie noodwendig werklik herwinbare skyfspasie nie (APFS-klone, kompressie, harde skakels en kwarantyn beïnvloed dit).
- Onbekende argitektuur of metadata moet eerlik vermeld word; geen geraaide fabrikaat of weergawes nie.

## 5. Werkvloei vir 'n KI-agent

1. Bepaal die gevraagde doel, toestel en liggings uit die gesprek; vra slegs ontbrekende inligting wat die taak blokkeer.
2. Begin met diagnose of leesalleen-skandering. Moenie 'n skandering laat oorskryf na 'n aktiewe pluginpad nie. Gebruik die program se --report met 'n veilige verslaggids.
3. Lees report.json vir die telling, groepe, paaie, status en foute. Wys 'n Afrikaanse, kleurvolle oorsig met werklike waardes en die afbakening van die skandering. Vermeld ontoeganklike gidse.
4. Wys die behoue kopie per groep, plus kandidaatpaaie. Bied keuses: individuele presiese kopieë, alle presiese kopieë, slegs rugsteun, kwarantyn, rugsteun plus kwarantyn (aanbeveel), rugsteun plus permanente verwydering, verwydering sonder rugsteun.
5. Die interaktiewe program beheer alle lêermutating. Indien die agent nie 'n interaktiewe terminaal met gebruikersbevestiging kan aanbied nie, laat die gebruiker die program plaaslik oopmaak en gee die presiese keusevolgorde. Moenie toetsbevestiging vervals of die bevestigingsmetode monkeypatch om werklike data te muteer nie.
6. Verduidelik dat die dry-run verstek aan is. Die gebruiker kan dit net vir die sessie afskakel via spyskaart [16]. Die program vereis steeds bevestiging. Gebruik geen outomatiese sudo nie. Moenie toestemming vir een groep na 'n ander groep uitbrei nie.
7. Maak alle DAW's en pluginhostprosesse toe voordat verskuiwing plaasvind. Indien 'n bekende DAW loop of die gebruiker nie kan bevestig dat hulle gesluit is nie, stop.
8. Rugsteun word as een 7z-argief met 'n manifest en metadata-behoudende tar-lede geskep; die program toets die argief en 'n geïsoleerde herstel. As enige verifikasie faal, stop. Moenie ZIP voorstel as 'n stil plaasvervanger vir 7z nie.
9. Kwarantyn is buite die geskandeerde pluginpaaie en op dieselfde lêerstelsel. Dit is nie 'n permanente verwydering nie, en dit bevry nie noodwendig fisiese skyfspasie nie. Die program skryf 'n hersteljoernaal.
10. Permanente verwydering vereis sy eie eksplisiete bevestiging. Verkies dat die gebruiker eers bestaande DAW-projekte en pluginlaai toets; doen dit nooit as deel van 'n leesalleen-versoek nie.
11. Herstel slegs na 'n bestaande, toegelate plugingids, sonder om bestaande lêers of gidse te oorskryf. Geen herstel van vreemde of onbetroubare argiewe nie.
12. Rapporteer wat werklik gedoen is: aantal geskandeer, groepe, rugsteun, kwarantyn, verwyder, herstel, foute, argief- en manifestliggings. Moenie 'n suksesvolle skuif as permanente verwydering beskryf nie.

## 6. Spyskaart en veilige gebruik

| Keuse | Funksie |
|---|---|
| 01 | Alle bekende pluginliggings skandeer |
| 02 | Spesifieke gidsskandering |
| 03 | Toon duplikate; sorteer volgens naam, tipe of ligging |
| 04 | Kies individuele presiese duplikate |
| 05 | Kies alle kwalifiserende presiese duplikate |
| 06 | Ontkies alles |
| 07 | Slegs rugsteun |
| 08 | Slegs kwarantyn |
| 09 | Rugsteun + kwarantyn (aanbeveel) |
| 10 | Rugsteun + permanente verwydering |
| 11 | Verwyder sonder rugsteun |
| 12 | Herstel uit 7z-rugsteun |
| 13 | Herstel uit kwarantynmanifest |
| 14 | Voer HTML, CSV, JSON en Markdown-verslae uit |
| 15 | Wys sessiestatistiek |
| 16 | Dry-run vir hierdie sessie verander |
| 17 | Selfdiagnose |
| 18 | Geïsoleerde rooktoetse |
| 19 | Hulp |
| 00 | Afsluit |

Vir 'n beginner: gebruik 01, 03 en 04 of 05; bekijk 09 as dry-run; bevestig eers wanneer die beoogde lys reg is. Gebruik 16 en 09 vir werklike rugsteun en kwarantyn. Bewaar die rugsteunpad en elke kwarantynmanifest.

## 7. Paaie en afhanklikhede

macOS: gebruikers- en stelselgids `Library/Audio/Plug-Ins`, Avid en bekende eksterne volume-pluginliggings. `/Volumes/data1/Library/Audio/` word waar beskikbaar herken. Beskermde stelselgidse word slegs geïnventariseer.

Linux/Raspberry Pi: bekende VST/VST3/CLAP/LV2/LADSPA/DSSI-gidse, ook onder multiarch-gidse. Moenie algemene /usr/lib as 'n verwyderbare pluginwortel hanteer nie.

Windows: bekende Common Files/VST3, VSTPlugins, CLAP, Avid en gebruikerspaaie. Windows-inventaris word ondersteun; werklike mutasies en rugsteun/herstel is veiligheidsgeblokkeer totdat behoud van NTFS ACL/ADS en die volledige herstelproses op Windows getoets is.

Verstek-rugsteunbestemming op macOS: eers `/Volumes/data1/backups` indien die werklike volume gemonteer en skryfbaar is; anders `~/Downloads`. Op ander platforms: `~/Downloads`; aangepaste gidse is opsioneel. Nooit 'n vals volume-monteerpunt skep nie.

7-Zip, tar en opsioneel zip: die program kyk eers vir die reeds geïnstalleerde hulpmiddel. Installasie is interaktief en eksplisiet, deur Homebrew, APT of WinGet. Homebrew self mag slegs vanaf sy amptelike installasieskrip afsonderlik goedgekeur word; indien die pakketbestuurder of netwerk ontoeganklik is, stop. Die program is vanlyn bruikbaar wanneer vereistes reeds beskikbaar is.

## 8. Kwaliteit en grense

- Python se standaardbiblioteek sover moontlik; een uitvoerbare Python-lêer, klasse, geen globale veranderlikes of slim decorators nie.
- Verslae is privaat en kan rekeningname en plaaslike paaie bevat. Kry toestemming voordat dit openbaar gedeel word.
- Toetse gebruik tydelike kunsmatige pluginbundels. 'n Maklike rooktoets bewys nie universele platformondersteuning nie.
- macOS-rugsteun toets lêerinhoud, modus, eienaar en xattrs; tar vra vir ACL/flags, maar volledige OS-spesifieke metadata-gelykheid en DAW-versoenbaarheid moet nog getoets word.
- Veranderde of verdagte inhoud, foute en mislukte rugsteun blokkeer mutasie. Moenie die beskerming omseil om 'n telling te verbeter nie.
- Geen stil installeerder, telemetrie, ongevraagde DAW-cache skoonmaak, Gatekeeper-wysiging, deaktivering van SIP of prosesbeëindiging nie.
- Verduidelik enige beperkings, gedeeltelike resultate en platformtoetse eerlik.
