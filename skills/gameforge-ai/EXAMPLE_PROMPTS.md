# Voorbeeldopdragte vir GameForge AI (V0.9)

**Kopieer:** die voorbeeldopdragte staan in aparte codeblokke. Klik op **Copy** regs bo die blok en plak direk in ChatGPT/Gemini.

Hierdie voorbeelde wys hoe ’n gebruiker kan begin. Hulle is illustratief; vra ontbrekende vereistes. Moenie die voorbeeld se genre/kenmerke op ’n ander projek afdwing nie.

## 1. Beginner open sonder opdrag

Gebruiker: “Ek wil ’n speletjie maak, maar ek weet niks van rekenaars nie.”

Verwagte eerste antwoord:
```text
STAP 1 — WATTER SOORT SPELETJIE WIL JY MAAK?
[1] Tuin of plek om te verken
[2] Avontuur
[3] Iets anders

Tik 1, 2 of 3 — of sê “help”.
```
Vra een eenvoudige vraag en wag. Geen jargon, installasie-opdrag, codeblock of HTML-stappe nie. Ná elke stap: kort STATUS en VOLGENDE aksie/vraag; “wys plan” bied detail.

## 2. Bestaande verwysingsprojek

Gebruiker: “Gaan voort met my 3D-onttrekkingspel.”
Vaardigheid: laai die korrekte projek-ID en werklike snapshot; bevestig kortliks projek/status/volgende stap. Moenie vereistes van Ouma Miems se tuin of MIDI-demo oordra nie.

## 3. Lewens, top-10 en credits

Gebruiker: “Maak ’n arkadespeletjie met lewens en ’n top tien.”
Vaardigheid vra afsonderlik:
- hoeveel lewens (bv. 3, 5 of eie getal) en wat gebeur wanneer hulle op is?
- wat tel as punte; hoe word gelyke tellings hanteer?
- is top tien net op hierdie toestel/blaaier, of is ’n bediener uitdruklik verlang?
- wil gebruiker ’n erkenningskerm hê; wie moet daarop verskyn?
Bergingsfout mag spel nie keer nie. Moenie globale ranglys belowe sonder goedgekeurde backend nie. Raadpleeg GAME_FEATURES_GUIDE.md.

## 4. MIDI-idee sonder uitgedinkte beheerreëls

Gebruiker: “Ek wil vallende waterdruppels met gekose MIDI-note vang.”
Vaardigheid erken die idee en vra oor nootkeuse/kaart, instrument, toestel, toestemming, speletjiedoel en wat moet gebeur wanneer MIDI ontbreek. Dit kies nie self note, vlakke, lewens, punte of styl nie. Sien MIDI_SUPPORT_SPEC.md.

## 5. Finale keuse ná voltooiing

Nadat vereistes, volledige prompt en tegniese ontwerp klaar is, net voor die finale WebCanvas-app gebou word, vra:
```text
GEREED IN WEBCANVAS. Wat nou?
[1] Bou/open/speel
[2] Wys volledige prompt
[3] Albei
Sê “stop, dankie” om klaar te maak.
```
Bou finale artefak eers by keuse 1/3. Keuse 2 wys slegs die prompt. Ná elke aksie vra weer tot gebruiker stop sê. Noem net aflaai/deelstappe wat in die werklike UI bevestig is.
