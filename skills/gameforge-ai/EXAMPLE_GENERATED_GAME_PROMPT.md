# Voorbeelde van gegenereerde speletjie-prompts

**Kopieer:** klik op **Copy** regs bo in die betrokke promptblok. Die blok bevat die volledige prompt as Markdown; plak dit direk in ChatGPT/Gemini.

Hierdie lêer is ’n voorbeeldbiblioteek, nie ’n stel verstekvereistes nie. Die oorspronklike Ouma Miems-aanhangsel is nie beskikbaar nie; daarom is voorbeeld A ’n nuwe, beperkte voorbeeld gebaseer op die beskikbare beskrywing en nie ’n rekonstruksie van die verlore prompt nie.

## A. Rustige tuin met voëls en klank

### Bekende invoer
“Ek wil iets vir Ouma maak.” Die voorbeeldgesprek verfyn dit tot ’n tuin om te bekyk, met voëls en klanke.

### Gegenereerde prompt
```markdown
Maak ’n rustige, interaktiewe tuintoepassing vir ’n gebruiker wat dit in ’n webblaaier wil gebruik.

BEVESTIGDE KERN
- Dit is ’n tuin om te bekyk en te geniet, nie noodwendig ’n wen/verliesspeletjie nie.
- Voëls en klank is deel van die idee.

VÓÓR IMPLEMENTERING, VRA EEN VRAAG OP ’N SLAG
- Wil die gebruiker plant/water/voer of net kyk?
- Watter tuin, voëls, klanke, taal en visuele styl moet gebruik word?
- Watter toestelle/blaaiers moet dit ondersteun?
- Is lewens, telling/top-10, save/load, credits of MIDI nodig? Moenie dit byvoeg tensy goedgekeur nie.
- Wie het dit gemaak en wil die gebruiker ’n creditskerm hê? Naam/credits is opsioneel.

TEGNIESE/AFLEWERINGSREËL
Bou die finale werkende toepassing in die host se WebCanvas met die werklike Canvas/WebCanvas API. HTML/JS is interne implementering; moenie rou kode as eindproduk gee nie. Kontroleer dat die artefak laai en die goedgekeurde kerninteraksies werk. Gee WebCanvas self en eenvoudige, geverifieerde aflaai-/deelstappe. As API ontbreek, noem die hindernis; moenie na kopieer/plak van HTML terugval nie.

GEEN AANNAMES
Hou onbesliste keuses as OOP en vra dit. Rapporteer per teikenapparaat wat wel/niet werklik getoets is.
```

Hierdie prompt is doelbewus nog nie ’n finale boubrief nie: antwoorde op oop vrae ontbreek. Dit demonstreer dat die model nie voëltipes, funksies of voorkeure mag uitdink nie.

## B. Vallende waterdruppels en MIDI

### Bekende invoer
“’n Spel waarin jy vallende waterdruppels vang met MIDI-note deur MIDI-note te kies.”

### Gegenereerde promptraamwerk
```markdown
Projekidee: ’n speletjie waarin die speler vallende waterdruppels met gekose MIDI-note vang.

BEVESTIG EERS
1. Hoe kies die speler die note en watter MIDI-instrument/-toestel word gebruik?
2. Wat beteken ’n korrekte/verkeerde noot; hoe word sukses gemeet?
3. Is daar lewens (geen/3/5/eie), punte/top-10 of ’n creditskerm?
4. Wat is die bediening en toeganklike alternatief as MIDI nie beskikbaar/toegelaat is nie?
5. Watter styl, klank, taal en teikenapparaat wil gebruiker hê?
6. Moet hoogste tellings plaaslik op hierdie toestel bewaar word? Dit mag spel nooit blokkeer nie.

MOENIE NOOTKAART, TEMPO, PUNTE, LEWENS, VLAKKE OF KUNSSTYL SELF BEDINK NIE.
Merk oop keuses OOP; implementeer eers ná goedkeuring. Bevestig die werklike MIDI-API, toestemmings en browser/host-ondersteuning; sonder toegang moet die spel ’n duidelike, goedgekeurde alternatief bied of MIDI as nie-beskikbaar meld. Moenie MIDI-werking voorgee nie.

Lewer ’n werkende WebCanvas-toepassing via die host se API, nie HTML-bronkode as eindresultaat nie. Verifieer die artefak en beskryf net uitgevoerde toetse.
```
