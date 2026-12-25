# 🎛️ DAW Plugin Duplicate Manager v1.0

Afrikaanse selfstandige Python 3.10+ hulpmiddel vir die inventarisering en versigtige opskoning van dubbele DAW-plugins.

## Vinnige begin

1. Maak `daw_plugin_manager.py` in VS Code oop.
2. Kies 'n Python 3.10+-interpreter en klik **Run Python File**. Gebruik die geïntegreerde terminaal, nie 'n nie-interaktiewe uitvoervenster nie.
3. Kies **01** om die bekende pluginliggings te skandeer.
4. Kies **03** om duplikate te wys en **04** of **05** om presiese duplikate te kies.
5. Kies **09** om 'n dry-run te sien. Indien korrek, kies **16** en tik `AKTIVEER`, daarna weer **09**. Die program vra vir uitvoering en bevestiging dat die DAW's gesluit is.
6. Toets jou DAW's en bestaande projekte. Indien nodig herstel via **13**, of vanuit rugsteun via **12**.

Geen werklike verwydering is die verstek nie. As enige rugsteunverifikasie misluk, word die verskuiwing geblokkeer. Kwarantynjoernale word ná elke suksesvolle verskuiwing aangedui.

## Terminaal

```sh
python3 daw_plugin_manager.py --help
python3 daw_plugin_manager.py --diagnose
python3 daw_plugin_manager.py --self-test
python3 daw_plugin_manager.py --scan --report ./verslae
python3 daw_plugin_manager.py --scan --path "$HOME/Library/Audio/Plug-Ins" --report ./verslae
python3 daw_plugin_manager.py --config config.example.json
```

Op Windows: gebruik `py -3` as `python3` nie bestaan nie. Pas die voorbeeld se rugsteunliggings aan vir jou platform.

## Skill-installasie

Plaas die volledige skill-gids in jou assistent se skill-directory. Vir die gebruiker se Mac, wanneer jy self in die projekgids is:

```sh
mkdir -p "$HOME/.agents/skills/daw-plugin-manager"
cp -n SKILL.md daw_plugin_manager.py config.example.json README.md LICENSE "$HOME/.agents/skills/daw-plugin-manager/"
```

`cp -n` beskerm bestaande lêers teen oorskryf. As die assistent net `~/.codex/skills` skandeer, gebruik daardie directory eerder. Herlaai die assistent se skill-lys. Aanroep: **Soek duplikaat plugins** of **Lys duplikaat Logic Pro plugins**.

## Platforms en veiligheid

- macOS: leesalleen-skandering, 7z-rugsteun, kwarantyn en herstel; kernprosesse is op kunsmatige data getoets.
- Linux/Raspberry Pi: bekende pluginliggings en tar-metadataondersteuning; nog nie op die werklike Pi getoets nie.
- Windows: leesalleen-inventaris; rugsteun, herstel en verwydering word veiligheidsgeblokkeer totdat NTFS-metadata en recuperasie op Windows getoets is.
- Slegs presiese, onafhanklike duplikate is kiesbaar. Dieselfde naam of ander pluginformaat is nie genoeg nie.
- Moenie scans in jou samplebiblioteek, hele skyfwortel of rugsteungids afdwing nie.
- Die program wys logiese lêergroottes; APFS-klone en kwarantyn verskil van fisiese skyfherwinning.
- Die program verifieer inhoud, eienaar, modus en beskikbare xattrs van rugsteun. ACL/flags word aan native tar versoek, maar volledige ACL/flags-semantie en alle DAW's is nie universeel geverifieer nie.
- Geen plugin-uninstaller, cache-wysigings, SIP/Gatekeeper-wysigings of telemetrie nie. Daar is geen belofte dat elke DAW se projekte 'n verwyderde pad outomaties sal vervang nie.
- Die interaktiewe installer bied Homebrew/APT/WinGet aan indien 7-Zip ontbreek. Geen pakketinstallasie sonder eksplisiete toestemming nie.
- Rugsteunformaat is een .7z met manifest en tar-lede. Gebruik die program se herstelopsie in plaas van handmatige uitpak in aktiewe pluginliggings.
- Daar is geen betroubare generiese manier om elke plugin se vendor/weergawe/argitektuur uit te lees sonder om pluginkode te laai nie. Onbekend beteken onbekend.

## Lêers

- daw_plugin_manager.py – volledige program
- SKILL.md – KI-werkvloei en aanroepfrases
- config.example.json – opsionele instellings
- LICENSE – MIT
