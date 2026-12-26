---
name: zangman-guitar-midi
description: Gebruik vir klank na kitaar-MIDI, “converteer naam.mp3”, “hybrid convert”, “transkribeer hierdie liedjie”, “maak ’n tab hiervan”, “wat speel die kitaar hier?”, oefenfragmente en beginner- of gevorderde verwerkings.
---
# ZangMan 2.2.0

## Besluit en voer uit

1. Werk uit die skillgids. Begin met `python3 -B scripts/zangman.py --doctor --json` (Windows gebruik python). Kontroleer version 2.2.0, python_version, venv, model, ffmpeg, config, volume_ready, output_policy en output_writable. By ’n ander weergawe of ontbrekende version, lees die werklike --help en gebruik slegs bevestigde opsies. Meld die verskil.
2. Gebruik die presiese aangelewerde lêer of `python3 -B scripts/zangman.py --find "naam" --json`. Hou elke pad in een argument. By nul treffers vra vir die bron, by meer as een wys die keuses. ’n Vraag oor kitaarspel gee toestemming vir ontleding van die aangeduide materiaal. Vra voor uitvoer as die gebruiker net ’n verduideliking soek. Vir tab verduidelik dat die CLI MIDI maak en bied MIDI-invoer in Guitar Pro aan. Moenie ’n tab of GP-lêer belowe nie.
3. Toon kortliks bron, omvang, metode, moontlike rolle, vlak, tempo, maat, doel en beperkings. ’n Direkte omskakelopdrag met een bron en duidelike of verstekinstellings geld as akkoord. Gaan onmiddellik voort. Vra net vir ’n ontbrekende besluit, dubbelsinnige bron, uitdruklike voorafreview of toestemming vir oordrag. MCP gebruik approved=true slegs met dié akkoord. Die GUI het sy eie bevestiging.
4. Verstek is die volledige opname, albei vlakke, plaaslik, beraamde BPM, 4/4 en MIDI. Voorbeeld vir ’n kort toets
   `python3 -B scripts/zangman.py convert --input "lied.mp3" --preview 30 --both --json`
   Vir een lêer gebruik --beginner of --advanced met --output "pad/naam.mid". Met --both kry die naam - Beginner.mid en - Advanced.mid. Gebruik --bpm 90 of --meter 6/8 indien versoek. Sonder argumente begin die GUI. --menu bied tekskeuses.
5. Toon die vyf fases van stderr. Lees files en warnings op stdout. Bevestig elke pad, lêergrootte, nootpare, duur en werklike spore met mido. Vergelyk met die plan. Meld ontbrekende rolle en onsekerheid. Bewaar die bron. Geen oorskryf, installasie, pip, nuwe venv of nuwe tuisgidse nie.

## Wat die instellings beteken

ZM_CONFIG kies ’n bestaande persoonlike JSON, anders config.json langs SKILL.md, dan ~/.zangman.json. Versprei net config.example.json. Relatiewe paaie in JSON gebruik die werkmap. Kies absolute paaie vir persoonlike gebruik.

- roots is rekursiewe soekgidse en die MCP-brongrens. CLI kan ’n eksplisiete leesbare bron elders gebruik.
- volume is die opsionele vereiste monteerpunt vir uitvoer, werkdata en verslag. Dit moet gemonteer wees. block_home (standaard true) verbied uitvoer onder die werklike tuisgids. Albei toetse geld ná skakeloplossing. Lees vanaf die tuisgids bly moontlik. Moet nooit ’n konflik omseil deur elders te skryf nie.
- output is die doelmap. ’n Uitdruklike --output kry voorrang binne dieselfde grense. Die toepassing toets skryfreg met ’n tydelike lêer. output_writable kan vals wees vir ’n nog ontbrekende map.
- Getoets met Python 3.12.15 op macOS. Sien requirements.txt vir pakketweergawes. FFmpeg dekodeer, NumPy en SciPy ontleed, ONNX Runtime gebruik Basic Pitch ICASSP 2022 nmp.onnx, mido skryf MIDI. PySide6 vir GUI en mcp vir stdio. Geen DAW nodig nie. model_family beskryf die verwagte model en bewys nie die gewigte se identiteit nie.

## Wat word gespeel?

Die hoë en lae rolle kom uit dieselfde mengsel met die verdeling by MIDI 55 voor oktaafverskuiwing. Dit kan ook klavier of sang wees. Geen instrumentklassifikasie of geïsoleerde stemme nie. MIDI bevat ’n tempospoor en slegs rolle met note. Tromme op kanaal 10 is moontlike aanslae uit drie frekwensiebande. Ander instrumente kan vals treffers veroorsaak. Geen tromme sonder treffers nie. Geen kitaarrol met speelbare note beteken geen suksesvolle kitaaruitvoer nie.

| Toets per rol | Beginner | Advanced |
|---|---|---|
| Frets in standaardstemming | 0–4 | 0–12 |
| Gelyktydige note hoog / laag | 1 / 2 | 3 / 3 |
| Nuwe aanslae hoog / laag | 1/16 en 1/8 | albei 1/16 |
| Minimum gemiddelde nootsterkte | 0,42 | 0,34 |

Albei gebruik unieke snare, hoogstens drie fretnommers verskil tussen ingedrukte note en hoogstens ’n oktaaf per greep. Laer frets en oop snare kry voorkeur. Geen waarborg teen barrés, moeilike oorgange of ’n ander snaarkeuse by MIDI-invoer nie. Eenvoudige bronne kan dieselfde resultaat lewer. Die trompatroon bly dieselfde. Aanhoudende note kan saamvloei op die vaste rooster.

## Privaatheid

local verwerk klank plaaslik. --mode hybrid gebruik dieselfde enjin met agentbeheer. Geen ingeboude frontier-omskakeling nie. Slegs die gebruiker kan ’n eksterne metode verpligtend maak. Bevestig eers vermoë, ontvanger, doel en presiese omvang. Geen bykomende oordrag van metadata, paaie, fragmente of volledige opname sonder spesifieke toestemming nie. Toestemming vir ’n fragment dek net daardie tydvak. Indien frontier vereis en onbeskikbaar is, vra of plaaslik aanvaarbaar is. Moet nooit plaaslike uitvoer as frontier beskryf nie.

## Foutbesluite

| Kode of simptoom | Optrede |
|---|---|
| VENV_DEPENDENCIES of VENV_RESTART | Lees die getoetste paaie. Probeer ’n bestaande geskikte ZM_VENV of venvs-inskrywing met sy eie bin/python of Scripts/python.exe. |
| MODEL_NOT_FOUND | Kontroleer ZM_MODEL, model, model_dir/basic-pitch/nmp.onnx, model_dir/nmp.onnx en die gekose venv se basic_pitch/saved_models/icassp_2022. Gebruik ’n bestaande geldige kopie. Geen ingeboude aflaaier nie. |
| MODEL_LOAD of MODEL_OUTPUT | Kontroleer die model en die twee 172 × 88 uitsette. Probeer ’n bekende geldige kopie. Verwerp konstante, nie-eindige of ongeldige waardes. |
| VOLUME_MISSING, SSD_ONLY, HOME_WRITE_BLOCKED of ACCESS_DENIED | Kontroleer monteerpunt, opgeloste pad en skryfreg. Gebruik slegs ’n toegelate doel. |
| OUTPUT_EXISTS | Behou die bestaande lêer en kies ’n vrye naam tensy ’n presiese naam vereis word. |
| AUDIO_DECODE of AUDIO_EMPTY | Kontroleer FFmpeg, leesreg, duur en klank met ffprobe. Vra ’n werkende bron as dit korrup of stil is. |
| NO_PLAYABLE_NOTES | Meld onvoldoende nootbewyse. Moenie aflei dat daar geen kitaar is nie. Probeer ’n duideliker aangelewerde fragment of geïsoleerde spoor. |
| MIDI_INVALID of onwaarskynlike note | Merk die resultaat as onbetroubaar. Vergelyk ’n kort fragment met die bron en kontroleer BPM en model voordat jy weer probeer. |
| ERROR of ander fout | Rapporteer die presiese boodskap en fase. Herhaal net ná ’n relevante verandering. |
