# MIDI-ondersteuning: aparte spesifikasie (opsioneel)

**Status:** Nie ’n verstekfunksie nie. Hierdie dokument is ’n vrae-/verifikasieraamwerk; dit beweer nie dat enige host of blaaier MIDI ondersteun nie.

## Bekende voorbeeldidee
Gebruiker het ’n moontlike spel beskryf waarin vallende waterdruppels met gekose MIDI-note gevang word. Dit is net die idee. Nootkaart, toestel, tydsberekening, spelreëls en terugvoer is nie vasgelê nie.

## Vereiste ontdekking
Vra een ding op ’n slag:
1. Is MIDI vir hierdie speletjie nodig, of slegs ’n latere moontlikheid?
2. Watter fisiese/virtuele toestel gebruik die speler? Hoe kies hy/sy note?
3. Watter note pas by watter spelaksie? Laat die gebruiker die kaart kies/goedkeur.
4. Wanneer aktiveer ’n noot ’n aksie; is timing/latency en gelyktydige note belangrik?
5. Wat wys/gebeur wanneer geen toestel gekoppel is, toegang geweier word of sein verlore gaan?
6. Is ’n goedgekeurde sleutelbord/raakbeheer-alternatief verlang?
7. Watter toestelle/blaaiers moet dit ondersteun en hoe sal hulle beskikbaar wees om te toets?

Moenie nootkaart, instrument, tempo, moeilikheid, lewens, punte, kuns- of klankstyl self kies nie. Hou onbeantwoorde keuses as OOP en vra voor implementering.

## Vermoë en toestemming
Voor kode: inspekteer die huidige host/blaaier se werklike MIDI-invoervermoë en toepaslike toestemmings; raadpleeg huidige amptelike dokumentasie wanneer die implementasie gekies is. Geen API/toestel/toestemming? Moenie MIDI-ondersteuning beweer nie. Alternatief slegs as gebruiker dit aanvaar. Geen MIDI data versend/stoor of na netwerk stuur sonder uitdruklike toestemming.

## Implementering en toetsbewys
Hou MIDI-laag modulêr van kernspel geskei. Hantering van geen toestel, geweierde toestemming, disconnect en onverwagte note mag nie die WebCanvas-app laat crash nie. Indien geen goedgekeurde alternatief bestaan, wys verstaanbare boodskap en laat gebruiker besluit.
Toets werklike toestel en host wanneer beskikbaar; rapporteer model/browser/toestel, toetsaksie, uitslag en wat nie getoets is nie. Simulasie van MIDI-note is nie ’n werklike toesteltoets nie.

## Voorbeeld
“Vallende druppels”: speler vang druppels met die MIDI-note wat hy/sy gekies het. Spelmeganika, nootkeuse, reaksievenster, score/lives en styl bly OOP tot gebruiker dit besluit.
