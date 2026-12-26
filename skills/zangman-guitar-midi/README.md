# ZangMan • Plaaslike proefweergawe
Open scripts/zangman.py in VS Code. Kies die Python-omgewing met die pakkette en klik Run Python File sonder argumente. Kies ’n opname, uitvoermap, KI-model en maat. Klik Toets 30 sekondes of Volledige liedjie en bevestig. Die venster toon die werklike nuwe subgids. Die program skryf nooit oor ’n vorige omskakeling nie.
## Opstelling op ’n ander rekenaar
Kies ’n bestaande venv met ZM_VENV of config.json se venvs-lys. Geen outomatiese installasie nie. Kies ’n uitvoergids buite die tuisgids. Installeer FFmpeg met ffprobe op PATH. Gebruik ’n plaaslike Spotify Basic Pitch nmp.onnx (https://github.com/spotify/basic-pitch) in models/nmp.onnx of kies dit in die venster. Die model word nie versprei nie. Geen DAW word vereis nie. Installasie op ’n skoon rekenaar is nie getoets nie.
Kopieer config.example.json na config.json en pas paaie aan. Gebruik ZM_MODEL vir ’n ander model. Standaardmusiekuitvoer is altyd MIDI. Direkte GP-uitvoer is gedeaktiveer. Geen direkte PT2 of TG-uitvoer nie.
## Opdragte
    python scripts/zangman.py
    python scripts/zangman.py --menu
    python scripts/zangman.py --doctor --json
    python scripts/zangman.py --find "liedjie"
    python scripts/zangman.py "liedjie.mp3" --preview 30 --both
    python scripts/zangman.py "liedjie.mp3" --beginner --output "volledige-pad-na-uitvoermap"
    python scripts/zangman.py --mcp
MCP gebruik stdio. Stel die kliënt se command op die venv se python en args op die volledige skrippad en --mcp. Gebruik check_dependencies, find_audio en transcribe_audio. Stel approved eers ná toestemming op true. MCP beperk bronlêers tot roots.
## Toetse
Voeg scripts by PYTHONPATH. Voer python -m unittest -v, python toets_mcp.py en python toets_gui.py "volle-pad-na-toets.wav" uit. Die laaste toets skryf uitvoer in die ingestelde doelmap.
Beperkings: vaste sestiendenootrooster, vaste aanslagsterkte, geen akkurate nootduurherstel, geen tempokaart, outomatiese maatopsporing of afsonderlike stemme nie. Luister veral vir herhaalde note en valse tromslae. Geen wolkverskaffer, outomatiese installeerder of stelselkortpaaie is ingesluit nie.

## Een pakket, eie voorkeure
Gebruik jou bestaande interpreter met ZM_VENV of config.json se venvs. Die program skep geen venv nie. ZM_CONFIG verwys na ’n bestaande konfigurasielêer buite die skill. Behou daardie lêer by opgradering. Geen persoonlike config.json is in die ZIP nie. Kies ’n skryfbare uitvoerplek buite die tuisgids. Stel volume op die vereiste monteerpunt om ander volumes te blokkeer. block_home is standaard waar. Windows gebruik Scripts/python.exe. Ander platforms gebruik bin/python.
Gebruik --mode hybrid vir agentbeheer en plaaslike verwerking. Geen afsonderlike frontier-enjin, werklike stemskeiding, outomatiese modelinstallasie, hervatting of TG/PT2-skrywer is ingesluit nie. Die tempo word beraam, die maat is verstelbaar. Gebruik bestaande modelgewigte. Toets eers --doctor --json.
