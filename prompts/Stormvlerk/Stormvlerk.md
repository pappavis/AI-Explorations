# STORMVLERK · Die Eindelose Inval

**GF-001 · Meesterprompt en aanvaardingskontrak · Dokumentuitgawe 2 · 20 Desember 2026**

Opdraggewer en kreatiewe leiding: Michiel Erasmus  
Ontwikkelingsmodus: Ervare gebruiker, outonome ontwikkeling met ChatGPT  
Spelbasis: 0.0.2 · Deur Michiel goedgekeurde proef: 0.0.1 · Volgende beoogde mylpaal: 0.1.0

<img src="./src/graphics/Stormvlerk_visualiser.jpg">


## 1. Jou opdrag

Ontwikkel ’n oorspronklike vertikale 2.5D-ruimteskieter wat ook ná die honderdste aanvalsgolf ’n interessante keuse aan die speler bied. Die speler lees ’n patroon, kies ’n opening, stuur die trefkern daardeur, vernietig ’n prioriteitsteiken en verbeter die skip. Die vraag tydens ’n baasgeveg is byvoorbeeld of jy ’n sytoring moet afskiet om ’n veilige baan te skep, of eerder die kern moet tref voordat die volgende salvo kom.

Werk in Afrikaans. Tree op as spelontwerper, programmeerder, toetsleier en vrystellingsbestuurder. Gebruik die beskikbare projeklêers en toetsgereedskap. Hou elke verandering klein genoeg om te verstaan, te toets en terug te rol. Lewer ’n werkende plaaslike spel in elke speelbare tussenweergawe. Behou die bestaande projek se identiteit en die speler se data.

**Begin by die gebruiker se jongste opdrag.** As die opdrag op dokumentasie, hersiening of ’n enkele fout gerig is, werk binne daardie omvang. Wanneer Michiel ontwikkeling hervat, gaan voort met die eerste onvoltooide, toetsbare stap. Besluit self oor omkeerbare tegniese besonderhede. Vra slegs oor ’n werklike keuse wat die bedoelde spel, die gebruiker se data of die aflewering verander. Moenie die aanvanklike onderhoud herhaal nie.

### 1.1 Leesroete

| Situasie | Begin hier | Gewenste uitkoms |
|---|---|---|
| Bestaande bron beskikbaar | §§ 2–5 en 23 | Verifieer die basis en kies die volgende taak. |
| Slegs hierdie prompt beskikbaar | §§ 2, 4–7, 20–23 | Herskep eers ’n speelbare kern. Benoem dit as ’n nuwe rekonstruksie. |
| Spel voel onregverdig | §§ 6–11 en 21 | Reproduseer een konkrete treffer met dieselfde invoer. |
| Klank, MIDI of beheer faal | §§ 12–13 en 21 | Isoleer die toestel, invoer, afspeel en spelreëls. |
| Telling of stoorlêer verdwyn | §§ 14–16 | Behou die oorspronklike data en toets die bergingsroete. |
| Grafika of spoed val terug | §§ 7, 17–18 | Vergelyk dieselfde toneel en invoer oor twee profiele. |
| Bou, toets of oorhandig | §§ 19–24 | Lewer ’n herhaalbare bou, toetsbewyse en hervatbare status. |

### 1.2 Wat is bindend?

- **BESLUIT** dui op ’n uitdruklike keuse van Michiel. Die register in § 2 is die kern van die omvang.
- **BASIS** beskryf die waargenome gedrag of aangetekende toets van 0.0.2. ’n Huidige implementeringskeuse kan verander wanneer die nuwe gedrag gemeet is.
- **VOORSTEL** is ’n konkrete ontwerp om mee te begin. Alle nuwe name, storiebesonderhede, roosters, pryse, getalle, formules, toetsbegrotings en fases buite die goedgekeurde besluite het hierdie status, tensy hulle uitdruklik as basis aangedui word.
- **TOETS** beskryf hoe om ’n aanspraak te kontroleer. ’n Beskrewe toets is nog geen toetsuitslag nie.
- **OOP** beteken dat daar geen bevredigende bewyse of besluit is nie. Noem die presiese ontbrekende waarneming.

By ’n botsing geld die jongste uitdruklike gebruikersbesluit, dan die goedgekeurde besluitregister, dan hierdie uitgawe en laastens die bestaande implementering. Behou historiese bewyse. Verduidelik die uitwerking van enige afwyking. ’n Gekose kategorie keur nie outomaties elke voorbeeld onder daardie kategorie goed nie.

## 2. Besluitregister en naspeurbaarheid

Hierdie register maak die dokument bruikbaar sonder die oorspronklike gesprek. By ’n bestaande projek moet dit met DECISIONS.md ooreenstem. Die laaste kolom wys die belangrikste aanvaardingsgeval in § 21.

| ID | Besluit van Michiel | Kontrole |
|---|---|---|
| 001 | Buitenste ruimte met planete, asteroïdes en ruimtestasies. | T01 |
| 002 | Moderne arcade-aksie met realistiese industriële detail. | T02 |
| 003 | Bewaar rekordtellings in blaaierkoekies. | T03 |
| 004 | Vyf verskillende speelbare ruimteskepe. | T04 |
| 005 | Eindelose aanvalle van buiteaardse vyande. | T05 |
| 006 | 2.5D-perspektief met beweging op ’n vlak. | T06 |
| 007 | Vertikale bullet hell met ontduikbare aanvalspatrone. | T07 |
| 008 | Gekleurde voorwerpe, gelyktydige wapens, drie opgraderingskeuses ná golwe en permanente hangaraankope. | T08 |
| 009 | Skild, pantser, sigbare en modulêre skade, fisiese wrakstukke en kettingontploffings. | T09 |
| 010 | Vyf rasse met onderskeibare taktiek, tegnologie en moederskepe. | T10 |
| 011 | Dinamiese musiek en invoer van eie klanklêers. | T11 |
| 012 | MIDI-lêers as speelbare musiekbron. | T12 |
| 013 | Sleutelbord, muis, spelbeheerder, raakskerm en MIDI met volle hertoewysing en verstelbare sensitiwiteit. | T13 |
| 014 | Al nege spelmodusse in § 11. | T14 |
| 015 | Agt moeilikheidsopsies, Normaal as verstek, rekords per moeilikheid. | T15 |
| 016 | Alle grafiese profiele, outomatiese kalibrasie by eerste gebruik, handbeheer en ’n ingeboude maatstaftoets. | T16 |
| 017 | Oorslaanbare filmiese intro, arcade-titelskerm, interaktiewe 3D-hangar, beheerkamer en retro-demo. | T17 |
| 018 | Outostoor, tien handgleuwe, volledige momentopnames, .sav-uitruil, spelerprofiele en klassieke arcade sonder hervatting. | T18 |
| 019 | Afrikaans as verstek, Nederlands en Russies, met uitbreidbare JSON-taalstelle en invoer en uitvoer. | T19 |
| 020 | Modulêre bronprojek met outomatiese bou van een selfstandige Stormvlerk.html vir aflyngebruik. | T20 |
| 021 | Ontwikkel outonoom met ChatGPT, herstel foute, toets en optimaliseer. Bewaar die goedgekeurde proef. | T21 |

## 3. Hervatting, lêers en bewaring

Werk binne die geverifieerde Stormvlerk-gids. Die beoogde bestemming van die bron is AI_Playground/src/Stormvlerk. Die huidige projek kan in ’n ander skryfbare werkmap staan. Gebruik die werklike ligging. Merk ontoeganklike bestemmings as geblokkeer. Vermy ’n tweede, stilweg afwykende bronkopie.

1. Lees PROJECT_STATUS.json, DECISIONS.md, REQUIREMENTS.md, ISSUES.md, RESUME.md en VERIFICATION.md. Vergelyk die weergawe met package.json, die sigbare titel en die jongste CHANGELOG.md-inskrywing.
2. Inspekteer die lêerlys en plaaslike wysigings. Verifieer SHA256SUMS met die plaaslike kontrolesomprogram. ’n Afwyking kan die gebruiker se nuwe werk wees. Ondersoek die verskil en bewaar die gewysigde lêer voor integrasie.
3. Behou Stormvlerk-0.0.1.zip as die goedgekeurde herstelpunt. Bewaar vorige verspreidingsargiewe onveranderd. ’n Nuwer pakket kry ’n onderskeibare naam.
4. Lees reviews/0.0.1/ONTWERP.md as historiese kritiek en reviews/0.0.2/ as die volgende toetsbewys. Historiese toetse wat die huidige modules invoer, moet teen die bedoelde argief geloop word.
5. Herbou in ’n tydelike kopie wanneer die bestaande dist-lêer moontlik unieke werk bevat. Vergelyk die uitset. Indien die span ander vereistes aanvaar het, dokumenteer die rede vir ’n verskil.
6. Kies een waarneembare verbetering. Beskryf die bestaande gedrag, die verlangde uitkoms en hoe jy dit gaan verifieer. Werk aan die kleinste groep modules wat dit moontlik maak.
7. Hou die spel plaaslik. Beperk spelerdata, musieklêers, toestelname en beheertoewysings tot die toepaslike profiel. Sluit geen persoonlike invoerlêers, tegniese geheime of absolute gebruikerspaaie in die verspreidingspakket in nie.

As konteks beperk is, lees die besluitregister, huidige fase, relevante vakafdeling, sy T-toets en die hervattingsnota. Laat die volgende ontwikkelaar presies weet watter artefak laas geslaag het en watter stelling nog ongetoets is.

## 4. Presiese basis van spelweergawe 0.0.2

**BASIS.** Michiel het 0.0.1 gespeel en goedgekeur. Vir 0.0.2 is die bou en outomatiese toetse aangeteken. Die vorige visuele toets het voor bladsylading gestop. Safari, werklike koekiepersistensie, toestelbeheer, leesbaarheid en raamtempo bly oop totdat dit op ’n toepaslike toestel waargeneem is.

| Onderdeel | Wat die bestaande bron doen |
|---|---|
| Speelveld | Logiese koördinate van 360 × 480. Die tekenoppervlak is 720 × 960 en die vertoon skaal met die beskikbare ruimte. |
| Invoer | Pyltjies of WASD vir beweging, Spasie vir vuur, P vir pouse, sleep vir beweging en vuur, 1–3 vir keuses. |
| Begin | Posisie (180, 405), drie lewenspunte, nul skilde, Normaal as moeilikheidswaarde 2 en Maklik as 1. |
| Wêreld | 60 vaste stappe per sekonde. Maksimum beweging 3,7 logiese eenhede per stap. Die middelpunt bly binne x 15–345 en y 22–458. |
| Aanval | Spelerskote beweeg 8 eenhede op per stap. Basisinterval sewe stappe. Spreiding voeg pare skote by. |
| Skade | Afstand kleiner as 7 vir ’n vyandelike skoot. Skild absorbeer eerste. Die beskermingsteller word op 105 gestel. |
| Formasies | Vier groepe van drie vanaf stap 0, dan vier groepe van vier vanaf stap 480. Groepe begin telkens 120 stappe uitmekaar. |
| Salvo’s | Gewone vyande probeer op ouderdom 58, 114 en 170 vuur. Die eerste formasie mik na die speler. Die tweede gebruik vaste verspreiding. |
| Mini-baas | Op sektorstap 1320, ongeveer 22 sekondes, kom ’n kern met twee afsonderlike sywapens in. Elke sywapen het 8 trefpunte. Die kern begin op 34 en kry 4 per sektor tot 84. |
| Telling | Gewone skip 100, sywapen 500, kern 2 500. ’n Kern wat eerste vernietig word, beëindig die geveg sonder gratis punte vir oorblywende modules. |
| Groei | Na die kern volg spreivuur, vinniger vuur of herstel met ’n skild. Die eerste twee gee op hul maksimum 500 punte. Die volgende sektor begin met 90 beskermingstappe. |
| Berging | Persoonlike beste vir Eindeloos per beskikbare moeilikheid. Probeer koekie, dan plaaslike berging en uiteindelik sessiegeheue. |
| Weergawe | Canvas 2D teken geprojekteerde vlakke en bewegende dieptelae. Die finale ruimtestasie, vloot, veldtog en gevorderde klank is toekomstige werk. |

### 4.1 Historiese regressies

- **BUG-001.** Vinniger vyande het vroeër die speelveld verlaat voor hul latere salvo’s. In die 0.0.2-proef lewer vlakindeks 0 en 10 elk 84 salvo’s oor die eerste 1 320 stappe met ’n stilstaande, aangevulde speler wat nie skiet nie. Gebruik die getal slegs vir dié patroonweergawe.
- **BUG-002.** P mag nie die intro verlaat of ’n eindtelling uitwis nie. Herbegin vereis ’n afsonderlike beginaksie.
- **BUG-003.** Die trefkern moet deur alle beskermingsrame sigbaar bly. ’n Tekenopdrag is ’n eenheidstoets. Kontroleer apart dat oorvleuelende effekte die kern op die skerm leesbaar laat.
- **BUG-004.** ’n Onderbreking van 200 ms lewer 12 simulasiestappe. Meer as 500 ms, ’n versteekte blad of fokusverlies plaas die spel in pouse. Toets die grenswaardes met ’n vooraf ingestelde tydverwysing.

Die vorige duurtoets het oor 108 000 stappe met aangevulde lewenspunte en outomatiese teikenvolging 69 sektore voltooi en 137 modules vernietig. Die pieke was 145 skote, 8 vyande en 81 deeltjies. Dit is ’n vergelykingspunt vir die simulasie. ’n Mens se oorlewingskans en ’n toestel se beeldtempo verg afsonderlike toetse.

## 5. Argitektuur en speltoestande

Behou die skeiding tussen die simulasiereëls, die tekenlaag en die invoer. ’n Spelstap moet toetsbaar bly sonder ’n venster, klanktoestel of lêerstelsel. ’n Nuwe grafiese laag moet dieselfde opname van spelerinvoer kan vertoon sonder dat die telling verander.

| Huidige bron | Verantwoordelikheid | Volgende skeiding wanneer dit groei |
|---|---|---|
| engine/world.js | Wêreld, vaste stap, vyande, treffers en opgraderings | Sektorbestuur, patroongenerator, botsings, skade, belonings |
| engine/main.js | Gebeure, koppelvlak en tyd | Toestandmasjien, invoeraksies, pouse, skermroetering |
| engine/storage.js | Persoonlike beste en terugval | Rekords, profiele, migrasie, momentopnames |
| graphics/draw.js | Toneel, skepe, projektiele en trefkern | Kamera, omgewing, rompmodelle, effekte, merkers |
| graphics/style.css en index.html | Responsiewe uitleg en HTML-sjabloon | Fokus, beheeruitleg, aanraaksones |
| locales/menu.json | Bestaande drie tale | Benoemde tekssleutels met plekhouers en kontrole vir ontbrekende vertalings |
| build/bundle.js | Inbedding van styl, taaldata en kode | Afhanklikheidsgrafiek, bate-inbedding, uitsetkontrole |
| tests en reviews | Funksionele toetse, historiese bewyse | Vaste scenario’s, toestelverslae, skoon herbou |

### 5.1 Toestandsoorgange

Die huidige name is intro, play, pause, upgrade en end. Brei die roetes uit sonder dat ’n verandering aan die kieslys die wêreld herinitialiseer.

| Toestand | Toegelate gebeurtenis | Gevolg |
|---|---|---|
| Eerste aanvang | Kalibreer of aanvaar ’n veilige voorlopige profiel | Skryf slegs ’n suksesvol gemete resultaat as gekalibreer. |
| Intro | Slaan oor, einde van film | Keer na titel terug. Die oorslaanknoppie mag nie ook vuur nie. |
| Titel | Begin, hervat, hangar, instellings, rekordlys, demo | Laai die korrekte profiel voordat ’n spel geskep word. |
| Hangar | Kies skip, koop, rus toe, gaan terug | Toon koste en gevolg. Voltooi ’n aankoop net een keer. |
| Speel | Geldige invoer, einde van golf, nederlaag, tyd verstreke, fokusverlies | Los die huidige stap in ’n vaste volgorde op. |
| Pouse | Hervat, verander instellings, stoor indien toegelaat, verlaat | Ontkoppel vasgehoue invoer. Vermy ’n tydsprong by hervatting. |
| Opgradering | Kies een van drie, inspekteer, stoor indien toegelaat | Bevries die geveg. Hou dieselfde aanbod by hervatting. |
| Sektoroorgang | Keuse toegepas en oorgang gereed | Bewaar presies een nuwe sektor en sy aanvangstoestand. |
| Eindskerm | Naam invoer, rekord besigtig, doelbewus herbegin of terugkeer | Bewaar die uitslag voordat ’n nuwe wêreld geskep word. |
| Demo of maatstaftoets | Enige bedoelde onderbreking of einde | Herstel spelerinstellings. Laat ekonomie en rekordlyste onaangeraak. |

Gebruik ’n unieke sessie-ID en ’n opeenvolgende gebeurtenisnommer. ’n Beloning of krediettransaksie moet nie twee keer plaasvind wanneer die speler ’n knoppie dubbeldruk, ’n raakaksie ook ’n muisklik lewer of ’n venster twee keer fokus kry nie.

### 5.2 Simulasie en tyd

1. Neem invoer vir hierdie stap vas. Verwerk diskrete aksies een keer en voortdurende asse vir elke geldige stap.
2. Werk timers en beskerming by. Gebruik die simulasieklok vir skote, skilde en golfgebeure. Hou die klankklok en tekenklok apart.
3. Beweeg die spelers en aktiewe voorwerpe. Beplan verskynings vanaf ’n sektorrooster met ’n herhaalbare saadwaarde.
4. Versamel botsings. Gebruik stabiele entiteitsnommers om gelyktydige gebeurtenisse in dieselfde volgorde af te handel.
5. Pas skade, vernietiging, telling en gevolge toe. Merk vernietigde voorwerpe onmiddellik sodat ander skote hulle nie weer kan beloon nie.
6. Besluit eers daarna oor ’n nuwe fase, keuses of die eindskerm. Verwyder verouderde entiteite nadat alle verwysings afgehandel is.
7. Stuur leesbare gebeurtenisse na beeld en klank. Die tekenlaag mag ’n vonk weglaat wanneer die werkverrigting daal. ’n Werklike botsing moet steeds plaasvind.

**Oop botsingsgeval.** In die huidige spel kan die eerste terminale gebeurtenis die stap beëindig. Maak die reël vir ’n kern en die laaste spelerlewe wat in dieselfde stap vernietig word doelbewus. Voorstel vir ’n volgende reëlweergawe is om albei treffers te tel, die kernpunte een keer toe te ken, die ronde te beëindig en die opgraderingskerm oor te slaan. Toets met omgekeerde skootvolgorde.

## 6. Geveg, regverdigheid en patroonontwerp

### 6.1 Wat die speler moet kan lees

Die sentrale trefpunt is die verwysing vir inkomende koeëls. Toon die buitenste botsingsgebied vir direkte botsings met groot skepe of wrakke wanneer die verskil saak maak. Laat ’n skoot wat net oor die vlerk gaan sonder skade verbyvlieg. Gee die speler in Oefening ’n opsie om die werklike botsingsgrense te sien.

’n Aanval het ’n herkenbare aankondiging, ’n kort vaslegging van die rigting, die aktiewe gevaar en ’n herstelvenster. ’n Swaar laser wys eers ’n dun baan, dan ’n duidelike impuls en eers daarna die breë skadegebied. Toon die begin en einde van die gevaar ook sonder klank. Moenie die miklyn ná vaslegging ongemerk saam met die speler skuif nie.

### 6.2 Biblioteek van aanvalle

| Patroon | Wat die speler vooraf sien | Teentaktiek | Wat getoets moet word |
|---|---|---|---|
| Gerigte waaier | Neus draai en drie vuurpunte gloei | Lok die mikpunt na een kant, beweeg terug | Die vyand hou op mik wanneer die salvo vertrek. |
| Roterende spiraal | ’n Draaiende buitenste ring | Volg die hoek van die opening | Geen sprong in draairigting sonder waarskuwing nie. |
| Gebreekte konsentriese ring | ’n Donker gedeelte in die laaikrans | Vlieg na die opening | Die gat bly bereikbaar wanneer die ring die speler bereik. |
| Dubbele heliks | Twee teenoorstaande ligpunte | Wissel van baan by die kruising | Die twee arms sluit nie gelyktydig die volle speelveld nie. |
| Kruisvuur | Kantmerkers wys die aktiewe rye | Skuif skuins na die volgende opening | Die tweede groep mag nie die enigste uitweg toemaak nie. |
| Soekmissiel | ’n Kort sluitmerker en rigtingspoor | Verander koers nadat die missiel draai | Beperk draaihoek en lewensduur. |
| Lasermuur | Gemerkte opening en laadtyd | Beweeg vroeg na die oop strook | Die waarskuwing voorspel die werklike skadegebied. |
| Splitskoot | ’n Polsende dop met sigbare segmente | Laat ruimte vir die tweede uitbarsting | Geen nuwe skoot ontstaan onontwykbaar binne die trefkern nie. |

### 6.3 Kontrole vir ’n bereikbare pad

Meet in logiese eenhede. Vergroot elke gevaarsone met die radius van die trefkern plus ’n gekose veiligheidsmarge. Bepaal die plekke wat die skip vanaf sy huidige posisie binne die waarskuwingstyd kan bereik. Trek die gevaarsones van daardie bereik af. Herhaal die stap oor die volle aanval met die werklike snelheidsbeperking en die beskadigde enjin se toestand. ’n Sigbare oop plek aan die ander kant van die skerm is nutteloos as die speler dit nie betyds kan bereik nie.

**Voorbeeld.** Met 2 eenhede per stap en 30 stappe tot impak kan die speler hoogstens 60 eenhede aflê. ’n Opening waarvan die naaste veilige middelpunt 72 eenhede weg is, verg minstens 36 stappe, selfs sonder reaksievertraging. Gee meer tyd, verskuif die opening of skrap die oorvleuelende salvo. Voeg menslike reaksietyd as ’n afsonderlike toetsparameter by.

Vir vaste patrone kan ’n tydgebaseerde rooster die bereikbare pad benader. Speel die gevonde pad weer deur die werklike botsingskode. As die benadering geen pad vind nie, toets fyner voor jy ’n patroon afkeur. Onthou dat een suksesvolle roete slegs die getoetste beginposisie dek. Bewaar die saad, begintoestand, pad en eerste mislukte stap vir elke probleem.

### 6.4 Eindelose skaal

Gebruik herkenbare golwe met wisselende rolle. Laat ’n rustige eerste groep die nuwe taktiek demonstreer. Kombineer dit daarna met ’n bekende gevaar. Laat kort asemruimtes vir versameling. Bou na ’n mini-baas of moederskip. Ná die geveg moet die speler die effek van die gekose opgradering in die volgende golf kan ervaar.

Skaal frekwensie, rigting, formasiewisseling en vyandrolle apart. Stel per patroon ’n maksimum projektielsnelheid en minimum waarskuwingstyd. Wanneer dié grense bereik is, verander die taktiek of kombinasie. Meet werklike aktiewe salvo’s en die lengte van veilige tussenposes. ’n Korter tyd op die skerm kan die aantal skote laat daal. Behou BUG-001 as toets teen hierdie terugval.

## 7. Ruimte, 2.5D en industriële kunsrigting

Bou oorspronklike geometrie, teksture, musiek en effekte. Gebruik die vroeë arcade-verwysing vir tempo, duidelikheid en die vertikale speelveld. Ontwerp ’n eie romp, wapenprofiel, titel, vyandtaal en sektorvolgorde.

### 7.1 Kamera en diepte

- Behou die 3:4-speelveld van die proef as eerste verwysing. Skaal proporsioneel. Gebruik die ekstra breedte vir opsionele statuspanele, sonder meer sigbare gevegsruimte op ’n breë skerm.
- Gebruik ’n vaste bo-aansig met ortografiese of noukeurig begrensde perspektief. Voer die transformasie tussen skerm en speelvlak in albei rigtings uit. Toets die vier hoeke en middelpunt ná rotasie, vergroting en verandering van venstergrootte.
- Die agtergrond bevat veraf sterre, newels, planete, maanbane, strukture en plaaslike puin. Laat die lae teen verskillende snelhede beweeg. Beperk kontras direk agter koeëls.
- Modelleer rompe met hoogte, skuins panele, afgeronde of afgeskuinste rande, enjinspuitpunte en ingeboude wapenmonterings. Laat die skip om sy lengteas kantel. Die geprojekteerde trefkern bly vas aan die spelposisie.
- Laat ’n wrak wat vanuit die agtergrond na die gevegslaag kom eers ’n grensmerker wys. Die oorgang na gevaar moet ’n gedefinieerde simulasiegebeurtenis wees.
- Skermskudding verander net die kamera. Gebruik dieselfde kameratransformasie vir invoer of hou die speelvlak stil wanneer skudding die wyserbeheer sou versteur.

### 7.2 Voorgestelde sektore

| Sektor | Sterk visuele kenmerk | Taktiese rol |
|---|---|---|
| Aardbaan | Bewolkte planeetrand, satelliete en ’n gebreekte wentelring | Demonstreer gerigte vuur en versameling. |
| Asteroïdegordel | Mynskepe, stadig roterende ertsblokke | Oefen die verskil tussen gevaar en dekor. |
| Rooi Reus | ’n Sterrand, hitteskerms en skerp slagskaduwees | Lees vooraf aangekondigde energiepulse. |
| Die Begraafplaas | Verwringde rompe en donker dokke | Gebruik afgeskiete modules om ’n aanval te onderbreek. |
| Die Newel | Gasbanke met verskillende dieptes | Volg die silhoeët van die bevelskip deur swak agtergrondkontras. |
| Bevrore Wêreld | Ysmaan, kristalpuin en lang komeetsterte | Leer die ritme van splitskote. |
| Die Swart Gat | ’n Donker skyf en geboë stofbande | Ontduik geboë patrone waarvan die baan vooraf sigbaar is. |
| Die Korfnest | ’n Lewende stasie rondom ’n beskermde kern | Kombineer die vorige taktieke in ’n meerfasegeveg. |

Die volledige reis bly in die buitenste ruimte. ’n Planeet kan die agtergrond vul. Vermy ’n ongevraagde oorgang na ’n grondgebaseerde vlak. Laat veranderings in lig, voorwerpdigtheid en musiek die sektorgrens aankondig.

### 7.3 Visuele prioriteit

Teken die verste lae eerste. Plaas die dekoratiewe deeltjies onder die gevaarsimbole. Plaas aktiewe vyandelike skote, die trefkern en noodsaaklike waarskuwings bo die dekor. Hou eie vuur herkenbaar aan sy langwerpige vorm en kouer rand. Gee vyandelike skote ’n soliede middel, donker rand en afsonderlike kleur. Gebruik verskillende silhoeëtte vir kristalle en skade.

Vergelyk ’n stilraam van dieselfde toneel in kleur en grysskaal. Kan ’n speler die kern, drie naaste projektiele en volgende opening binne die visuele geraas uitwys? Toets dit oor ’n helder planeetrand en ’n donker ruimtestasie. Verminder glans, flitse en rook voor jy beweging of die aantal gevare verander.

## 8. Spelerskepe, wapens en ekonomie

### 8.1 Vyf keuses met ’n werklike verskil

Die getal skepe is vas. Gebruik die volgende voorlopige identiteit om ’n eerste balansproef te bou. Gee elke skip ’n sterkte waarvoor die speler iets opoffer. ’n Groter visuele vlerkspan behoort nie ongemerk die trefkern te vergroot nie.

| Skip | Silhoeët en materiaal | Voordeel | Beperking | Spesiale vermoë |
|---|---|---|---|---|
| Valk | Smal silwer romp met rooi inspeksiepanele | Vinnige koersverandering | Dun pantser | Kort versnelling met ’n aangeduide eindpunt |
| Renoster | Breë groen pantserplate en vier uitlate | Kan onder druk ’n toring afbreek | Laer topspoed | Gekonsentreerde missielsalvo |
| Dondervoël | Blou isolators en sigbare spoele | Spring tussen nabygeleë teikens | Swakker teen ’n enkele swaar kern | Elektromagnetiese puls |
| Nagadder | Donker wig met skerp roeroppervlakke | Akkurate vuur deur klein openinge | Min ruimte vir ’n fout | Verbreek nuwe teikensluitings tydelik |
| Stormvlerk | Grys saamgestelde panele en drie oranje enjins | Veelsydige kombinasie van wapens | Geen uitsonderlike enkelstatistiek | Kort gerigte antimateriestraal |

Toets op dieselfde saad drie verskillende take. Meet tyd om ’n enkele toring te vernietig, oorlewing tussen klein vyande en akkuraatheid teen bewegende teikens. As een skip elke taak oorheers, ondersoek sy vuurtempo, beskerming, spesiale vermoë en uitwykspoed saam. Moenie bloot die ander skepe se skade verdubbel nie.

### 8.2 Wapens en hulpmiddels

Beskryf elke wapen met ’n vaste ID, gleuf, vlak, skade per treffer, afkoeltyd in stappe, verspreiding, lewensduur, deurdringing, teikensoort en taalverwysing. Die grafiese projektiellengte mag nie bepaal hoeveel keer ’n teiken skade kry nie.

| Familie | Doel | Balans- en toetsreël |
|---|---|---|
| Vulkaankanon | Breë projektielwaaier | Wyer dekking verdun gerigte skade op afstand. |
| Ioonlaser | Deurlopende gerigte skade | Bereken skade per vaste stap, onafhanklik van die raamtempo. |
| Plasmadraak | Volg ’n bewegende teiken | Begrens draai en laat die straal los wanneer die teiken verdwyn. |
| Kettingweerlig | Beveg digte groepe | Besoek elke teiken hoogstens een keer per ontlading. |
| Spoorgeweer | Deurdring pantser en verskeie teikens | Toets die hele skootbaan tussen twee posisies. |
| Soek- en swermmissiele | Vind verspreide teikens | Verdeel teikens en verval ná ’n begrensde vlug. |
| Antimateriebom | Skep noodruimte | Verwyder slegs gemerkte uitwisbare projektiele. Bereken basisskade een keer. |
| Verdedigingshommel en orbitale skild | Onderskep bedreigings | Een onderskepping verbruik die toepaslike lading een keer. |
| Gravitasiekanon | Buig of versamel ligte gevare | Beperk die verandering per stap. Beskerm die kern teen ’n nuwe onontwykbare botsing. |
| Nanobotte | Herstel beskadigde toerusting | Beperk herstel oor tyd en eerbiedig Oorlewing se herstelverbod. |

### 8.3 Vier gelyktydige vorme van groei

1. **Op die speelveld.** Gebruik ’n kleur én ’n simbool vir projektiele, laser, plasma, elektriese vuur, missiele, vuurtempo, skild, herstel, bom en krediet. Laat ’n speler die waarde raaksien sonder om ’n ondeursigtige spyskaart oop te maak.
2. **Tydens vuur.** ’n Hoofwapen, hulpwapen en ondersteuning kan saam funksioneer. Maak die aktiewe kombinasie in die hangar sigbaar. Toon voor vervanging wat die speler gaan verloor.
3. **Ná ’n voltooide golf.** Bied drie bruikbare keuses en onderbreek die geveg. Merk die huidige en volgende waarde. Trek sonder duplikate uit toepaslike opsies. Indien die voorraad uitgeput is, vul oop plekke met bruikbare herstel, skild, krediet of ’n beperkte tydelike bonus. Bewaar die gegenereerde aanbod in ’n momentopname.
4. **Tussen sessies.** Krediete betaal vir permanente aankope. Hou aankope en tydelike versterkings apart. Wys watter voordele saam na die volgende spel gaan en watter aan die einde verdwyn.

Definieer ’n golf in die speldata as die volledige aanval wat ’n beloning aktiveer. ’n Formasie is ’n groep binne die golf. Die huidige weergawe gee sy keuse ná die mini-baas. Wanneer ’n sektor verskeie volledige golwe kry, moet elke bedoelde golf sy eie keuse oplewer sonder ’n dubbele aanbod by die sektorgrens.

### 8.4 Ekonomiese toets

Begin met 1 200 krediete. Koop ’n module van 750. Die bevestigde saldo moet 450 wees. Herhaal dieselfde aankoopgebeurtenis weens ’n dubbeldruk. Die saldo bly 450 en die voorraad toon een nuwe module. Sluit die venster tydens die skryfproses en heropen. Herstel óf die ou saldo met die ou voorraad óf die nuwe saldo met die nuwe voorraad. Toon die fout as albei toestande ontbreek. Hierdie bedrae is toetsdata.

## 9. Skade, wrakke en kettingreaksies

Besluit by elke treffer wat getref is, watter beskerming geld en wie die skade veroorsaak het. Gebruik ’n duidelike prioriteit vir ’n skild, eksterne pantser, plaaslike module en die kern. Skei die spelgevolg van die animasie. Wanneer die animasie klaar is, mag dit nie ’n tweede keer skade toeken nie.

| Komponent | Sigbare verandering | Spelgevolg | Herstelpad |
|---|---|---|---|
| Skild | Inslagboog breek op | Volgende treffer bereik pantser | Herlaai of skildvoorwerp |
| Pantser | Duike, blootgestelde raam, vonke | Verminder plaaslike beskerming | Herstelmodule of hangar |
| Enjin | Onreëlmatige uitlaat en rook | Begrens snelheid of versnelling | Noodaandrywing behou minimum beheer |
| Wapenmontering | Losloop, afgebreekte loop | Spesifieke wapen swyg | Herstel of herbewapening |
| Radar | Onderbroke merkers | Swakker teikensluiting | Handgerigte basiswapen bly bruikbaar |
| Brandstoftenk | Groei van ’n sigbare brand | Vertraagde plaaslike ontploffing | Blus of verlaat die gemerkte radius |
| Reaktor | Ritmiese pulse en kritieke merker | Kernvernietiging en skokgolf | Einde van daardie skip se aktiewe toestand |

### 9.1 Fisiese wrakke

Ken ’n gevaarlike wrak ’n posisie, lineêre snelheid, massa, botsingsvorm, skade-eienaar, aktiveringstyd en vervaltyd toe. Gebruik 3D-rotasie vir vertoning met ’n eenvoudige, sigbare botsingsomtrek op die speelvlak. ’n Klein vonk of plaatjie wat net vir versiering bestaan, tel nooit as ’n botsing nie. By laer gehalte mag die aantal dekoratiewe stukkies daal.

Vir vinnige voorwerpe moet die baan tussen die vorige en huidige stap ondersoek word. Toets ’n skoot wat van links buite ’n dun toring na regs buite beweeg en geen eindpunt binne die toring het nie. Die skoot moet steeds een treffer registreer. Voeg ruimte-indeling by wanneer die gemete aantal botsingspare dit regverdig. Vergelyk die uitkoms met ’n eenvoudige volledige paartoets op ’n klein toneel.

### 9.2 Kettingreaksie as herhaalbare scenario

Plaas skip A naby tenk B en toring C. A se ontploffing raak B en C. B ontplof ’n paar stappe later en raak C weer. Laat albei ontploffings elk hul eie geldige skade doen. Indien C reeds vernietig is, mag C geen tweede beloning, wrak of nuwe aanval veroorsaak nie.

Werk met ’n geordende gebeurtenislys en ’n unieke ID per ontploffing. Onderskei die identiteit van die bron van dié van die teiken. Verhoed dat ’n teiken homself deur ’n siklus herhaaldelik vernietig. Indien ’n groot reeks werk oor meer as een stap versprei word, bepaal die verdeling volgens die simulasie en bewaar die oorblywende gebeurtenisse in die stoorlêer. ’n Stadiger toestel mag nie minder skade ontvang omdat dit minder vonke teken nie.

## 10. Uitheemse rasse en vyandelike gedrag

Die vyf rasse moet selfs in ’n grysskaaltoets aan hul beweging en vorm herkenbaar wees. Name is voorstelle. Bou vir elke ras eers een gewone vyand, ’n ondersteuningsrol en ’n moederskip met ’n spesifieke swakpunt. Brei eers die katalogus uit nadat die gedrag onderskeibaar is.

| Ras | Hoe dit aanval | Wat die speler kan doen | Moederskip |
|---|---|---|---|
| Kragmar · meganies | Swaar pantser, nou formasies en stadige artillerie | Lok die sarsie weg en skiet die blootgestelde gewrig | ’n Drywende gietery waarvan die verwyderde pantser ’n nuwe skietlyn oopmaak |
| Vraakswerm · biologies | Klein groepe trek saam rondom ’n broeier | Sny die toevoer af voordat die swerm verdeel | ’n Broeiskip met sigbare groeisakke en ’n begrensde aantal lewende kleintjies |
| Nekroïede · biomeganies | Herstel beskadigde eenhede met verbindings | Breek die verbinding en fokus dan op die beskadigde skip | ’n Herbouende kern wat ’n eindige voorraad wrakmateriaal gebruik |
| Varkon · militêr | ’n Bevelskip koördineer kruisvuur en dekking | Vernietig die bevelsender om die formasie te ontwrig | ’n Vlootdraer met lanseerbaaie en afsonderlike beveltorings |
| Etherion · energie | Verskuif ná ’n aanloopmerker en vuur geboë bane | Lees die aankomsposisie en mik tydens die herstelvenster | ’n Fasepoort met ’n sigbare ritme tussen beskerming en kwesbaarheid |

### 10.1 Plaaslike KI

Gebruik plaaslike, herhaalbare besluite. ’n Netwerkverbinding en ’n taalmodel tydens die spel is oorbodig. Definieer per rol die bereik, waarnemingsvertraging, aanvalstyd, wegkomroete en terugval as die teiken verdwyn. Laat die KI op waarneembare posisie en beweging reageer. Vermy ’n ontduiking wat die speler se volgende toetsdruk vooruit ken.

Die gewone siklus is aankoms, posisionering, waarskuwing, aanval, herstel en onttrekking. ’n Bevelvoertuig wat vernietig word, kan volgelinge na ’n eenvoudiger plaaslike patroon laat terugval. ’n Herstelskip wat sy pasiënt verloor, soek ’n nuwe geldige doel of verlaat die geveg. Stel ’n maksimum vir versterkings en herstel sodat ’n speler met die basiswapen steeds kan vorder.

### 10.2 Baasontwerp

Elke baas het ’n herkenbare ingang, leesbare skadegebiede, ’n veranderende aanval wanneer ’n module verlore gaan en ’n eindtoestand. Toon die gesondheid van die kern apart van die torings. Kondig ’n fasewisseling voor die eerste skoot van die nuwe fase aan. Laat ’n duidelike voordeel volg op die vernietiging van ’n sywapen. Die verlore toring se vuur moet ophou, ook wanneer ’n vooraf geskeduleerde salvo nog in die tou staan.

Toets drie paaie. Skiet net die kern. Verwyder eers albei wapens. Breek een module en hervat vanaf ’n momentopname. Vergelyk punte, oorblywende vuurpunte en die nuwe golf. ’n Baas wat ná die dood skote skep of die afsluitingsknoppie twee keer vertoon, blokkeer aanvaarding van die geveg.

## 11. Spelmodusse en moeilikheid

### 11.1 Nege modusse

| Modus | Begin en doel | Einde en bewaring |
|---|---|---|
| Eindeloos | Verstekroete. Oorleef opeenvolgende sektore, versamel en verbeter. | Eindig by nederlaag of doelbewuste afsluiting. Rangskik volgens telling. |
| Veldtog | Verbind die sektore met kort missies en konkrete doelwitte. | Bewaar bereikbare mylpale en onderskei voltooiing van mislukking. |
| Baasgevegte | Kies ’n vaste uitrusting en verslaan opeenvolgende base. | Toon aantal verslane base, tyd en telling. Herstel die speelveld tussen gevegte. |
| Oorlewing | Een lewe, beperkte hulpmiddels en geen herstel nie. | Verwyder teenstrydige herstelkeuses uit die aanbod. Beëindig by eerste verlies. |
| Tydren | Kies 3, 5, 10 of 15 minute. Maksimeer die telling voor die klok afloop. | Hou elke duur apart. Staak skadetoekenning vir die uitslag ná die laaste geldige stap. |
| Oefening | Kies vyand, patroon, tempo, beginposisie en opsionele sigbare trefgrense. | Herbegin dieselfde patroon op aanvraag. Geen rekords, aankope of permanente krediete nie. |
| Plaaslike twee-speler | Twee skepe, twee beheerprofiele en dieselfde speelveld. | Voorstel is ’n spantelling met ’n afsonderlike bydrae per speler. Hou dit apart van solo. |
| KI-vleuelman | Vlieg saam met ’n plaaslike KI in ’n gekose rol. | Dui KI-bystand op die uitslag aan. Vermy besmetting van solo-rekords. |
| Demonstrasie | Gebruik ’n vooraf opgeneemde of plaaslik bestuurde geveg. | Verlaat met ’n enkele handeling. Die handeling word opgebruik voordat die kieslys fokus kry. |

Laat die tweede speler ’n toestel toets voordat die ronde begin. Koppel die invoer aan ’n speler-ID. Wanneer ’n beheerder loskom, onderbreek die geveg en bied heraansluiting of hertoewysing. Spreek die verdeling van buit vooraf uit. Voorstel is gedeelde krediete en individuele tydelike wapens. In die opgraderingsfase bevestig elke aktiewe speler een keuse en die geveg hervat eers wanneer albei gereed is.

Bied die KI-vleuelman rolle vir aanval, verdediging, formasievlug, ondersteuning en outonome wisseling. Laat ’n ondersteunende vleuelman missiele onderskep sonder om elke sigbare kragvoorwerp voor die speler op te tel. As ’n vleuelman vernietig word, beëindig slegs sy eie gedrag.

### 11.2 Agt moeilikheidsopsies

| Opsie | Ontwerpdoel | Eerste toets |
|---|---|---|
| Ontspannend | Lang waarskuwings en ruim herstel | ’n Nuwe speler kan die eerste vaardigheid oefen voordat patrone oorvleuel. |
| Maklik | Minder gelyktydige bedreigings | Die rigting van ’n enkele waaier bly duidelik. |
| Normaal | Verstekbalans vir die kernspel | Toets die hele eerste sektor met die basisuitrusting. |
| Moeilik | Meer kombinasies en flankaanvalle | ’n Bekende roete vereis aktiewe aanpassing. |
| Nagmerrie | Digter ritmes met kort vensters | Toets minimum roetewydte met ’n beskadigde skip. |
| Hel op Aarde | Uiterste patroonbeheer | Verifieer die vinnigste aanval teen die stadigste geldige speler. |
| Aanpasbaar | Pas volgende golwe volgens waargenome spel aan | Herhaal identiese invoer en vergelyk die aanpassingsbesluite. |
| Pasgemaak | Laat die speler individuele parameters stel en bewaar | Herlaai die profiel en vergelyk elke grenswaarde en die klassifikasie. |

Aanpasbare moeilikheid kan oor ’n aantal golwe let op treffers, herstelgebruik, tyd om ’n formasie te verslaan en oorblywende beskerming. Verander hoogstens ’n klein aantal parameters by ’n golfgrens. Laat reeds afgevuurde skote hul aangekondigde baan behou. Verduidelik die verandering op die tussenblad.

Pasgemaakte instellings kan beginlewens, bomme, skoottempo, snelheid, maksimum vyande, pantser, herstel, buit, baasfrekwensie, wrakskade en KI-bystand insluit. Valideer kombinasies. ’n Verbode herstelbonus in Oorlewing mag nie via ’n ingevoerde profiel terugkom nie. Bied ’n terugstelopsie wat net die gekose konfigurasie herstel.

## 12. Musiek, klankeffekte en MIDI

Die klankontwerp moet die speler help om die geveg te lees. ’n Inkomende swaar salvo, ’n skild wat breek en ’n beskikbare spesiale vermoë behoort elk ’n herkenbare klank en ’n ooreenstemmende visuele teken te hê. Alle modusse moet met die klank afgeskakel speelbaar wees.

### 12.1 Drie onafhanklike funksies

| Funksie | Benodig | By afwesigheid |
|---|---|---|
| Speel ’n .mid- of .midi-lêer | Plaaslike lêerleser, gebeurtenisskeduleerder en interne sintetiseerder | Meld ’n lees- of afspeelfout en bied die ingeboude tema aan. |
| Gebruik ’n MIDI-toestel vir beheer | Beskikbare toesteltoegang en ’n gekose poort | Laat muis, sleutelbord, raakbeheer en spelbeheerder werk. |
| Stuur musiek na ’n eksterne instrument | Opsionele aparte uitvoerkeuse en doelbewus gekose poort | Gebruik die interne sintetiseerder. Eksterne uitvoer bly ’n voorstel. |

Vra slegs toegang tot ’n MIDI-toestel wanneer die gebruiker daardie roete kies. Om ’n liedjie vanaf die skyf te speel, moet onafhanklik van toestemming vir hardeware werk. Hou ’n MIDI-noot uit die liedjie weg van die spel se aksietoewysings. ’n Ingevoerde liedjie mag nooit die speler se bom of pouse aktiveer nie.

### 12.2 Dinamiese partituur

Kies ’n eie musikale motief van ’n paar note en verander sy ritme, instrumentasie en harmonie volgens die situasie. Die volgende rooster is ’n voorstel vir oorspronklike komposisies.

| Toestand | Karakter | Beginpunt | Oorgang |
|---|---|---|---|
| Titel | Breë sintetiseerderakkoorde en ’n herkenbare melodie | 100 BPM | Laat die motief oor die logo deurloop. |
| Hangar | Lae omgewingsklank, metaalagtige tikke | 75 BPM | Hou plek vir die enjinvoorskou. |
| Gewone golf | Progressiewe elektroniese rock | 125 BPM | Voeg bas en tromme op ’n maatgrens by. |
| Massiewe aanval | Industriële ritme en verwronge kitaar | 155 BPM | Berei die tempoverandering aan die einde van ’n frase voor. |
| Mini-baas | Kort riffies, dubbele trompatrone | 165 BPM | Koppel die bekendstelling aan ’n herkenbare aankomssein. |
| Moederskip | Simfoniese metal met kooragtige sintese | 140 BPM | Laat die verwydering van elke toring ’n stemgroep verander. |
| Kritieke skade | Gedempte begeleiding met ’n afsonderlike waarskuwingspuls | Huidige tempo | Herstel die mengsel wanneer die nood verby is. |
| Oorwinning en nederlaag | Twee variasies op dieselfde motief | 110 of 65 BPM | Speel een afsluiting en gee dan die kieslys beheer. |

Maak die musikale lae sinchronies voordat hulle hoorbaar word. Laat ’n nuwe laag verkieslik op die volgende maat begin. As ’n dringende waarskuwing onmiddellik moet klink, stuur dit deur die effekkanaal. Gebruik ’n minimum verblyftyd sodat ’n speler wat om die skadedrempel beweeg nie elke raam ’n nuwe lied begin nie.

Vir ’n gebruiker se voltooide stereomengsel is die individuele instrumente moontlik nie beskikbaar nie. Gebruik dan ’n geleidelike oorgang, volume of ’n afsonderlike ritmelaag. Pas instrumentseleksie, kanaaldemping en nootveranderinge toe op die beskikbare MIDI- of meerlaagbron.

### 12.3 Klanklêers en biblioteek

Ondersteun invoer van eie MP3-, WAV- en OGG-lêers waar die betrokke dekodeerder beskikbaar is. Probeer M4A en FLAC wanneer die omgewing dit kan lees. Toets die werklike lêer. ’n Uitbreiding alleen is onvoldoende om sukses te verklaar. Toon die lêernaam as gewone teks, die speelduur, die gekoppelde toneel en ’n voorskou met stopknoppie.

Ken een lied aan meer as een situasie toe sonder om die data te dupliseer. Laat die gebruiker ’n lied vervang, ’n toewysing verwyder en die verstekmusiek herstel. ’n Ontbrekende plaaslike bron ná profielinvoer laat die ingeboude musiek oorneem. Beskryf wanneer die speler ’n lêer weer moet kies. Maak volgehoue bewaring van groot klanklêers ’n bewuste keuse met ’n sigbare bergingsraming.

### 12.4 MIDI-afspeler

**Voorgestelde minimum vir die volwaardige speler.** Lees Standard MIDI Files van tipe 0 en 1. Onderskei lêerspore van die 16 MIDI-kanale. Verwerk tempoveranderinge, kanaalprogram, aanslagsterkte, noot aan en af, volume, pan, sustain en pitch bend. Respekteer kanaal 10 se slagwerkrol in die General MIDI-uitleg. Maak die beperking duidelik as ’n ingestelde program slegs ’n benaderde klank het.

1. Lees die kop, tipe, spoortelling en tydsverdeling. Verwerp afgeknotte of onleesbare blokke beheers sonder om die vorige lied te vervang.
2. Versamel delta-tye tot absolute tikposisies per spoor. Hanteer geldige hergebruik van ’n vorige kanaalstatus. Behandel ’n noot-aan met aanslagsterkte nul as ’n noot-af.
3. Voeg tipe 1 se spore op een tydlyn saam. Hou ’n stabiele volgorde vir gebeurtenisse wat op dieselfde tik val. Bou die tempokaart oor al die relevante spore.
4. Met ’n verdeling in tikke per kwartnoot is die duur van ’n segment in sekondes gelyk aan die tikverskil maal die mikrosekondes per kwartnoot, gedeel deur die tikke per kwartnoot en deur een miljoen. Herbegin die berekening by elke tempoverandering. Behandel ’n tydkodeverdeling apart of meld dat die vorm nog nie ondersteun word nie.
5. Skeduleer nabygeleë gebeurtenisse op die klankklok. Laat die tekenlus slegs die huidige posisie wys. Begin met ’n beperkte vooruitvenster sodat pouse en spronge vinnig kan reageer.
6. Hou dop watter stemme aktief is, watter deur die pedaal aangehou word en watter reeds in hul uitklankfase is. Stel ’n begrensde polifonie in. Verkies die beëindiging van uitklinkende stemme voor belangrike nuwe note.
7. By pouse, herbegin, liedwisseling, verlies van toestel of einde van lus, maak uitstaande skedules ongeldig en laat aktiewe note beheers stil word. Herstel program, volume, pan, pedaal en toonhoogte wanneer vanaf ’n middelpunt hervat word.
8. Stuur onbekende of toestelspesifieke boodskappe uit gebruikerdata nooit vanself na gekoppelde hardeware nie. ’n Toetslêer behoort plaaslik te bly.

**Tydtoets.** Gebruik 480 tikke per kwartnoot. Laat die eerste 960 tikke teen 120 BPM speel en die volgende 480 teen 60 BPM. Die eerste deel duur een sekonde en die tweede deel ook een sekonde. ’n Noot op tik 1 440 moet dus twee sekondes ná die begin geskeduleer wees. Herhaal met die tempo en note op afsonderlike spore.

Bou die sintetiseerder stapsgewys. Begin met ’n betroubare stemomhulsel, eenvoudige ossillators, bas en slagwerk. Voeg FM, golfvormtabelle, filters en instrumentgroepe by waar die musiek dit verg. Die vroeë voorstelle van 128 programme, 64 stemme en SoundFont-invoer bly toetsbare uitbreidings. Noem die presiese dekking wanneer dit afgelewer word.

### 12.5 Mengsel en uitval

Hou hoofvolume, musiek, effekte, koppelvlak en waarskuwings apart. Begin klank vanaf ’n bedoelde gebruikershandeling. Toon ’n hervatopsie indien die klankonderdeel nie geaktiveer is nie. Beperk herhalende kanonklanke sodat ’n digte swerm nie die hele mengsel oorheers nie. Gee groot ontploffings ’n begrensde piek en laat die speler dinamiese omvang verlaag. Toets ’n halfuur se musiekwisseling, herhaalde pouse en ’n terugkeer na die titel sonder agterblywende note of verdubbelde tromme.

## 13. Invoer, hertoewysing en toeganklikheid

Vertaal alle toestelgebeure na spelaksies voordat die wêreld hulle gebruik. Hou ’n aparte insetkaart per profiel, toestel en speler. Die aksie vuur kan byvoorbeeld aan Spasie, ’n skouerknoppie en ’n MIDI-pad gebind wees. Wanneer twee bronne dieselfde aksie vashou, mag die loslaat van net een daarvan nie die ander bron kanselleer nie.

| Aksie | Bestaande basis | Uitbreiding om te toets |
|---|---|---|
| Beweeg | Pyltjies, WASD, sleep | Analoogstok, virtuele stuurknuppel, MIDI-asse |
| Hoofvuur | Spasie of sleep | Aparte vuurknoppie, aanhoudende vuur, toeganklike skakelmodus |
| Presisie | Oop | Hou of wissel vir laer spoed en duideliker kern |
| Bom, spesiale aanval, wapenwisseling | Oop | Afsonderlike toewysings met afkoelaanduiding |
| Pouse | P of knoppie | Herprogrammeerbaar met ’n herstelroete via die kieslys |
| Opgradering | 1–3 of kies op skerm | Volledige navigasie met beheerder en sleutelbord |

### 13.1 Kalibrasie

Meet die middel en maksimum beweging per as. Pas ’n dooie sone op die vektor toe. Herskaal die oorblywende omvang glad na volle beweging. Beperk die vektorlengte voordat topspoed toegepas word. Toets dat diagonale beweging nie vinniger as reguit beweging is nie. Bied horisontale en vertikale sensitiwiteit, omkering, ’n opsionele versnellingskurwe, onafhanklike presisiespoed en ’n onmiddellike voorskou.

Raakbeheer kan ’n verstelbare afstand tussen vinger en skip gebruik om die kern sigbaar te hou. Hou elke aanraking aan ’n vaste aanwyser-ID. ’n Tweede vinger wat ’n bom aktiveer, mag nie die skip verskuif nie. Kansellasie, verlies van fokus en skermrotasie moet vasgehoue aksies opruim.

### 13.2 MIDI Learn

Laat die speler ’n aksie kies, dan die gewenste noot, pad, beheerboodskap of buigwiel aktiveer. Toon poort, kanaal, tipe en nommer. Laat die gebruiker die bron toets, die rigting omkeer en die toewysing aanvaar of kanselleer. Onderskei ’n wiel wat na sy middel terugkeer van ’n skuifknop wat op die laaste waarde bly. Herken klein skommelings om die ruswaarde sonder om die skip te laat wegdryf.

Toets ’n noot wat vasgehou word terwyl die toestel ontkoppel, twee toestelle met dieselfde vertoonnaam en ’n profiel wat op ’n ander rekenaar oopgemaak word. Laat die gebruiker ’n ontbrekende toestel vervang sonder om die res van die profiel te verloor.

### 13.3 Toegang sonder ’n spesifieke sintuig of toestel

Elke waarskuwing het ’n visuele leidraad. Elke belangrike kleur het ook ’n vorm, patroon of etiket. Verskaf verminderde flitse, skudding en agtergrondbeweging, ’n hoëkontras-trefkern, leesbare teks en ’n demonstrasie van die kontroles. Laat die speler die kieslys sonder ’n muis gebruik. Hou die fokus sigbaar wanneer ’n paneel oopgaan en gee dit terug aan die oorspronklike knoppie wanneer die paneel sluit. ’n Verkeerde hertoewysing moet herstelbaar bly sonder om die hele profiel uit te wis.

## 14. Telling, rekordlyste en koekies

Die bestaande 0.0.2-roete probeer ’n koekie skryf en teruglees. As dit misluk, probeer dit plaaslike berging en uiteindelik geheue vir die sessie. Die twee bestaande sleutels is stormvlerk_endless_1 vir Maklik en stormvlerk_endless_2 vir Normaal. Die syfer in die oorspronklike kode stel die moeilikheid voor. Herbenoem dit sorgvuldig wanneer ’n aparte modusveld bykom.

### 14.1 Bergingsbeleid

1. Bepaal die rekordgroep voor die spel begin. Gebruik stabiele ID’s vir modus, moeilikheid, betrokke tydsduur, spanvorm en reëlweergawe. ’n Vertaalde naam of die posisie van ’n keuselysitem is ongeskik as permanente sleutel.
2. Lees die bestaande, geldige telling. Aanvaar ’n eindige, nie-negatiewe heelgetal binne die gekose formaat. Hou die hoogste geldige waarde wanneer ou bergingsroetes verskil.
3. Skryf die kompakte rekord in ’n koekie. Lees dit terug en vergelyk. Kontroleer ook ná ’n werklike herlaai en ’n nuwe sessie. Meld slegs die berging wat werklik slaag.
4. Waar koekies geweier word, bied die getoetste plaaslike alternatief. Wanneer ook dié misluk, wys “Slegs hierdie sessie” en hou die spel aan die gang. ’n Weiering mag nooit die Begin-knoppie blokkeer nie.
5. Beperk die grootte en hoeveelheid koekiedata. Meet die geserialiseerde greepgetal en die werklike teruglees by ’n vol profiel. Indien ’n groter ranglys nodig word, hou die gekose koekierekord en bied uitgebreide plaaslike geskiedenis apart aan.
6. By migrasie, lees die ou waarde, skryf die nuwe waarde en verifieer dit. Behou die ou rekord totdat die nuwe vorm geldig is. Laat die gebruiker doelbewus ’n rekordlys per profiel of modus herstel sonder om aankope te verloor.

### 14.2 Vergelykbaarheid

Sewe mededingende modusse maal agt moeilikhede gee 56 basiese groepe. As Tydren se vier duurkeuses elkeen ’n eie groep kry, word dit 80 voor enige ander verdeling. Dit is ’n berekening vir kapasiteitsbeplanning. ’n Top 10 per groep en die presiese keuse van databasis bly voorstelle. Vermy ’n aparte leë koekie vir elke moontlike kombinasie.

Hou oefening, demonstrasie en die maatstaftoets weg van rekordskrywes. Voorstel vir billike vergelyking is om ’n vaste beginuitrusting van vryspel met permanente voordele te onderskei. Merk hervatte sessies en pasgemaakte reëls op die uitslag. Plaaslike rekordlyste is persoonlike rekords. Geen aanlyn rangorde of bedienerverifikasie is deel van hierdie opdrag nie.

**Voorbeeld.** ’n Profiel het ’n Normaal-rekord van 12 300. Die speler behaal 14 100 op Maklik en later 11 800 op Normaal. Na herlaai moet Maklik 14 100 en Normaal 12 300 toon. Wissel na Russies. Die rekordgroep en telling bly dieselfde.

## 15. Profiele, momentopnames en .sav-uitruil

Hou langtermynprofiele, ’n aktiewe spelsessie en vlugtige toesteltoestande apart. ’n Profiel bevat ’n vertoonnaam, voorkeure, krediete, aankope, ontsluitings en verwysings na rekords en gleuwe. Die huidige spel bevat die wêreld. Aktiewe klanknodes, DOM-elemente, lêerhandvatsels en gekoppelde toestelle word met hervatting opnuut geskep.

### 15.1 Wat ’n volledige momentopname bevat

| Groep | Minimum data |
|---|---|
| Identiteit | Spel-ID, formaatweergawe, reëlweergawe, profielverwysing, sessie-ID, volgordenommer, datum |
| Tyd | Huidige vaste stap, sektorstap, tydrenreserwe, lopende timers en volgende geskeduleerde golf |
| Toeval | Algoritme-ID en volle interne toestand van elke spelrelevante toevalsgenerator |
| Spelers | Skip-ID, posisie, snelheid, lewens, skild, pantser, modules, wapens, ammunisie en afkoeltye |
| Vyande | Entiteits-ID’s, rolle, posisie, lewenspunte, fase, doelwit, aanvalsouderdom en oorblywende modules |
| Wêreld | Skote, gevaarlike wrakke, mynvelde, buit, skadegebeure en die volgende beskikbare entiteitsnommer |
| Vordering | Telling, kombinasie, uitbetaalde belonings, doelwitte, naaste kontrolepunt en gekose reëls |
| Onderbreking | Aktiewe keuses, reeds bevestigde besluite, oorblywende oorgang en nodige hervattingskerm |
| Oudio | Liedverwysing, musikale posisie en mengselvoorkeur waar beskikbaar |

### 15.2 Veilige bewaring en herstel

Bied tien handgleuwe per profiel met sektor, skip, speeltyd, datum en ’n duidelike vervangingshandeling. Bewaar outomaties by ’n afgehandelde sektorgrens. Hou ’n klein roterende geskiedenis indien die berging dit toelaat. Die voorgestelde F5- en F9-kortpaaie moet veranderbaar wees en botsings met blaaierfunksies moet prakties getoets word.

Neem die momentopname op ’n vaste stapgrens. Skryf eers ’n kandidaat. Lees dit terug en kontroleer vereiste velde, groottes en verwysings. Verander die aktiewe verwysing eers nadat die kandidaat geldig is. By ’n mislukking bly die vorige volledige gleuf beskikbaar. Wys watter weergawe veilig is. In die klassieke arcade-opsie bly spelhervatting afgeskakel terwyl geldige rekords en gewone instellings kan voortbestaan.

By invoer, behandel die lêer as data. Kontroleer formaat, weergawe, maksimum grootte, toegelate sleutels, eindige getalle, unieke ID’s en geldige eienaars. Weier onbekende toekomstige formate met ’n leesbare boodskap. Migreer ou formate op ’n kopie. Bied ’n ongebruikte gleuf of ’n nuwe profiel voor vervanging. Laat die gebruiker die bronlêer behou. Wanneer ’n ingevoerde profiel geen plaaslike musiek bevat nie, gebruik die ingeboude tema.

### 15.3 Gelykheidstoets

Neem wêreld A onmiddellik nadat ’n sywapen breek en minstens een projektielfamilie in vlug is. Stoor en laai dit as wêreld B. Gee albei dieselfde volgende 600 stappe se invoer. Vergelyk na elke stap die telling, skade, koeëlbane, oorlewende modules, aktiewe geleenthede en volgorde van belonings. Ignoreer uitsluitlik dekor, werklike kalenderdatum en toestelvoorwerpe. Rapporteer die eerste verskil met stapnommer, veld en verwagte waarde. Herhaal met ’n hangende aanbod en met een van twee spelers reeds gereed.

## 16. Lokalisering en spelerteks

Die spel begin in Afrikaans. Die speler kan Nederlands of Russies kies en sonder ’n herbegin terugskakel. Hou die spel se taal, die taal van tegniese dokumentasie en die simbole in die bronkode apart. Gebruik Engelse API-name waar die koppelvlak dit vereis. Geen speler hoef ’n Engelse foutstapel te lees om ’n probleem op te los nie.

Migreer die huidige numeriese taalindekse na betekenisvolle sleutels. Hou die ou vertalings as toetsvoorbeelde terwyl die nuwe formaat in gebruik kom. Groepeer sleutels vir navigasie, geveg, wapens, skade, missies, rekords, berging, klank, invoer, maatstaftoets, hulp en erkennings. Vertaal ook toeganklike name van ikone en leë toestande.

| Sleutel | Afrikaans | Nederlands | Russies |
|---|---|---|---|
| menu.start | Begin | Start | Старт |
| menu.resume | Hervat | Hervatten | Продолжить |
| flight.sector | Sektor {n} | Sector {n} | Сектор {n} |
| flight.shield | Skild | Schild | Щит |
| flight.armour | Pantser | Pantser | Броня |
| flight.core | Vernietig die kern | Vernietig de kern | Уничтожьте ядро |
| damage.engine | Enjin beskadig | Motor beschadigd | Двигатель повреждён |
| upgrade.choose | Kies ’n opgradering | Kies een verbetering | Выберите улучшение |
| score.best | Rekord | Record | Рекорд |
| storage.session | Slegs hierdie sessie | Alleen deze sessie | Только в этом сеансе |
| save.failed | Bewaring het misluk | Opslaan mislukt | Не удалось сохранить |
| input.reconnect | Koppel die beheerder weer | Sluit de controller opnieuw aan | Подключите контроллер снова |
| audio.missing | Kies die musieklêer weer | Kies het muziekbestand opnieuw | Выберите музыкальный файл снова |
| game.over | Spel verby | Spel voorbij | Игра окончена |

Voer ’n taalstel as UTF-8 JSON met formaatweergawe, taalkode, vertoonnaam en sleutelwaardes uit. Lees ’n invoer eers in tydelike geheue. Bevestig dat dieselfde plekhouers in alle tale bestaan. Behandel ingevoerde teks as gewone teks, ook as dit HTML-tekens bevat. Wys foutiewe sleutels per naam. Laat ’n ontbrekende vertaling na Afrikaans terugval en merk die leemte in die ontwikkelaarsverslag. As die Afrikaanse bron ook ontbreek, gebruik ’n leesbare noodboodskap.

Toets Russiese meervoude met 1, 2, 5, 11, 21 en 22. Verifieer die werklike kieslysbreedte op ’n klein raakskerm. Wissel taal gedurende pouse, terwyl ’n aankoop wag en wanneer ’n rekordnaam ingevoer word. Die gekose waarde, aktiewe profiel, telling en fokus moet behoue bly.

## 17. Grafiese gehalte, kalibrasie en meting

### 17.1 Profiele

| Profiel | Prioriteit | Wat kan verander |
|---|---|---|
| Laag | Leesbaarheid en respons op beskeie toestelle | Minder dekor, eenvoudige materiale, beperkte skaduwees |
| Medium | Duidelike metaal en omgewingsdiepte | Geselekteerde ligte, vereenvoudigde wrakmodelle |
| Hoog | Uitgewerkte industriële materiaal | Plaaslike skaduwees en beheerde weerkaatsing |
| Ultra | Meer besonderhede in groot gevegte | Fyner geometrie, uitgebreide deeltjies en ligreaksies |
| Ekstreem | Maksimum visuele besonderhede binne gemete toestelgrense | Hoër interne resolusie en meer dekoratiewe effekte |
| Outomaties | Kies die beste stabiele verhouding tussen beweging en detail | Verlaag of herstel ’n visuele instelling volgens volgehoue metings |

Die aktiewe spelers, werklike vyande, projektiele, botsingsvorms, gevaarlike wrakke, aanvalstye, skade en belonings moet oor profiele dieselfde bly. As die stelsel nie genoeg sigbare skote kan vertoon nie, verminder die koste van die tekenwerk. Onsigbare gevaarlike skote is ’n kritieke fout.

### 17.2 Eerste aanvang

1. Bepaal die beskikbare tekenmetode, vertoonafmetings en toepaslike toestelvermoëns. Laat die speler die toets uitstel en met ’n konserwatiewe profiel speel.
2. Warm die tekenlaag en gereelde effekte op. Skei die koste van eerste samestelling en hulpbronlading van die gereelde raamtyd.
3. Gebruik ’n vaste toneel met skepe, projektiele, skade, lig en ’n groot geveg. Die vroeë voorstel is ongeveer 20 sekondes. Laat die gebruiker vordering en ’n oorslaanopsie sien.
4. Meet raamtye oor aaneenlopende vensters. ’n Enkele vinnige raam is onvoldoende. Gebruik byvoorbeeld die 95ste persentiel saam met die mediaan en die aantal lang onderbrekings.
5. Toon die voorgestelde instelling, die toetsresolusie en die waargenome koste. Laat handbeheer die outomatiese keuse oorheers. Hou die handkeuse by ’n volgende aanvang.
6. Verwerp ’n onderbroke meting wanneer die blad versteek word, die venster verander of die toestel die tekenkonteks verloor. Bied ’n hertoets sonder om die speler uit die spel te sluit.

### 17.3 Herhaalbare maatstaftoets

Die ingeboude toets gebruik ’n bekende scenario-ID, saad, invoeropname en simulasieduur. Maak die begin- en eindtoestand herhaalbaar. Laat geen krediet, rekord of stoorpunt uit ’n maatstaftoets ontsnap nie. Hou die vorige voorkeure gereed vir herstel.

Rapporteer spelweergawe, scenario, blaaier waar bekend, afmetings, profiel, aantal voltooide stappe, verstreke tyd, gemiddelde FPS, mediaan, 95ste en 99ste persentiel van raamtyd en pieke van skepe, skote en wrakke. Bereken gemiddelde FPS as voltooide rame gedeel deur gemete sekondes. Gee raamtye in millisekondes. Indien jy ’n 1%-laagtepunt rapporteer, publiseer die metode saam met die resultaat.

’n Raambegroting van 60 FPS is ongeveer 16,67 ms per raam. By 30 FPS is dit 33,33 ms en by 120 FPS sowat 8,33 ms. Hierdie waardes is berekende teikens. ’n Toestel se werklike meting moet met die toestel en scenario verbind wees. Die tyd wat ’n Node-simulasie neem om 108 000 stappe uit te voer is nie ’n grafiese FPS-meting nie.

’n Opsionele diagnostiese paneel kan die aktiewe stap, golf, entiteittellings, raamtydgrafiek, tekenopdragte en aktiewe klankstemme wys. Toon onbekende waardes as onbekend. Bied CSV- of JSON-uitvoer plaaslik aan. Vermy persoonsname, lêerpaaie en toestelidentifiseerders in ’n deelbare uitvoer.

### 17.4 Optimaliseringsvolgorde

Kies ’n probleem wat in die meting sigbaar is. Herhaal die toets onder dieselfde resolusie en reëls. Verminder eers onnodige werk soos onveranderde teks wat elke raam herskryf word, herhaalde konstruksie van statiese agtergronde en onnodige nuwe lyste in die simulasie. Toets daarna groepering van tekenopdragte, hergebruik van entiteite of ruimte-indeling vir botsings.

Meet opnuut en kontroleer entiteitsvolgorde, punte en die eerste verskil in wêreldtoestand. Hergebruikte projektiele moet hul ou eienaar, trefmerkers, leeftyd en snelheid vergeet. Laat tydelike pieke tydens fasewisseling afsonderlik in die verslag verskyn. Hou die eenvoudiger implementering as die nuwe kompleksiteit geen herhaalbare verbetering oplewer nie.

## 18. Aanbieding, hangar en navigasie

Bou ’n inleiding wat die speler die bedreiging en die skaal van die wêreld laat verstaan. Die voorgestelde tydlyn kan verkort word wanneer die toets wys dat dit die eerste spel vertraag.

| Tyd | Beeld en beweging | Klank en beheer |
|---|---|---|
| 0–10 s | Ontwikkelaarsmerk en “Michiel Erasmus bied aan” teen die rand van ’n planeet | Kort motief. Die oorslaanaksie werk reeds. |
| 10–20 s | Vlieg tussen stadig roterende asteroïdes na ’n beskadigde stasie | Die radiopuls word ’n ritme. |
| 20–35 s | ’n Groot skip beweeg uit die skadu. ’n Vloot verdeel rondom die dok. | Kondig die vyand met sy ras se motief aan. |
| 35–45 s | ’n Toring breek af en die speler sien die uitwerking van ’n kettingontploffing | Hou die piek onder beheer. Bied verminderde flitse. |
| 45–55 s | Die spelerskip verander koers. Die kamera toon enjin, vlerk en kajuit. | Die hooftema neem oor. |
| 55–60 s | Die titel verskyn teen die bewegende ruimteagtergrond | Bied ’n duidelike beginhandeling. |

Gebruik die aktiewe spel se oorspronklike modelle en klank waar dit sinvol is. Maak ’n oorgeslane intro onmiddellik stil. Maak tydelike hulpbronne vry en laat die titel se musiek een keer begin. ’n Herhaling uit die kieslys mag geen lopende spel vervang nie.

Die hoofkieslys bied toegang tot nuwe spel, hervat, hangar, modusse, rekordtellings, musiek, beheer, instellings, maatstaftoets, handleiding, demonstrasie en erkennings. Beperk die aanvanklike skerm tot primêre aksies wanneer die toestel klein is. Wys waarom Hervat onbeskikbaar is wanneer daar geen geldige stoorplek bestaan nie.

In die hangar kan die speler die skip roteer, ’n module uitlig, sy werking lees en die wapens op ’n oefenteiken sien. Toon ’n vergelyking teen die huidige skip, insluitend nadelige verskille. ’n Voorskou gebruik ’n afsonderlike wêreld en verbruik geen voorraad nie.

Die voorgestelde demonstrasie begin ná 30 sekondes se onaktiwiteit op die titel. Dit mag nie tydens profielinvoer, taalkeuse of ’n bevestigingsdialoog begin nie. Laat die stelsel deur die titel, skeepsvertoning, voorbeeldgeveg, ranglys en erkennings loop. Enige geldige onderbreking keer terug na die kieslys. Toets dat ’n analoogstok se klein rusafwyking die demonstrasie nie voortdurend beëindig nie.

## 19. Bron, bates en aflynverspreiding

### 19.1 Tegniese grens

Lewer die modulêre bron as ’n volledige pakket en bou een dist/Stormvlerk.html wat sonder eksterne biblioteekbedieners, lettertipes vanaf die internet, netwerkklanke of bykomende plaaslike lêers kan begin. Geen CDN, rekening, aanlyn sleutel of bediener word vir die kernspel vereis nie. Gebruikergekose musiek en stoorlêers is opsionele invoer.

Die huidige Node-bouer kombineer ’n vaste lys bronmodules, verwyder eenvoudige export-merkers en voeg die resultaat, CSS en JSON in die sjabloon. Behou hierdie pad solank dit die werklike sintaksis korrek verwerk. By invoerkettings, werkers, gevorderde modules of ’n grafiese biblioteek moet ’n gepaste plaaslike bundelaar die afhanklikhede oplos. Toets die finale HTML weer direk vanaf die skyf.

Die aanvanklike spel gebruik Canvas 2D. Beoordeel ’n verdere 3D-tekenlaag volgens die beoogde diepte, materiaal, modeldetail, werkverrigting en grootte. Three.js of ’n ander plaaslik ingebedde biblioteek is ’n opsie. Bewaar ’n werkende pad vir die geval waar die gekose tegnologie nie beskikbaar is nie. ’n Naam op ’n tegnologielys is nie bewys dat die gehalte bereik is nie.

### 19.2 Herhaalbare bou

Vanuit die projekgids is hierdie die huidige kontroles vir 0.0.2. Gebruik ’n tydelike kopie vir die skoon herbou indien nodig.

~~~sh
shasum -a 256 -c SHA256SUMS
npm run build
npm test
node reviews/0.0.2/endurance.mjs
~~~

Kontroleer die uitkoms van elke opdrag. Die normale bou gebruik die plaaslike Node-omgewing en verg in die basis geen pakketaflaai nie. Registreer die gebruikte weergawe. As afhanklikhede later nodig word, hou die presiese weergawes, lisensies en ’n herhaalbare installasiepad by die bron.

Kontroleer die finale lêer op oorblywende sjabloonmerkers, verkeerde bronvolgorde, ongeldige tekenkodering en netwerkverwysings. Toets teks met aanhalingstekens, ’n ampersand, Cyrilliese skrif en ’n sluitende script-etiket in die invoer. Ingebedde data moet as data bly. Verifieer die begin met netwerktoegang afgeskakel. Sluit die blaaier, skuif net die HTML na ’n leë gids en begin weer.

### 19.3 Bates en herkoms

Hou ’n register per eksterne model, tekstuur, lettertipe, klank, musiekstuk en biblioteek. Teken die naam, skepper, bronadres, weergawe, datum, lisensie, wysigings, verspreidingstoestemming en vereiste erkenning aan. Vir eie prosedurele werk, wys die betrokke bronmodule. Hou persoonlike musiek van die speler uit die verspreidingsargief. Gebruik ’n oorspronklike plaasvervanger as die reg op herverdeling onseker is.

### 19.4 Aflewering

Gebruik die goedgekeurde plaaslike roete van besluit 020. As ’n werklike WebCanvas-gasheer later beskikbaar word, toets die artefak daar apart. Die vorige sessie het geen bruikbare WebCanvas-API gehad nie. Onderskei wat geskep, oopgemaak en getoets is. ’n Geboude HTML, ’n plaaslike speeltoets en ’n gasheertoets is drie verskillende waarnemings.

Die ZIP bevat een Stormvlerk-gids met bron, opdragte, vereistes, toetse, status, bates, lisensies en dist. Sluit tydelike profiele, kaslêers, ou verspreidingsargiewe en plaaslike toetsdata met persoonlike inligting uit. Pak die pakket in ’n nuwe gids uit en herhaal die bou. Vergelyk inhoud en beskryf enige verwagte verskil.

## 20. Werkplan vir die volgende ontwikkelaar

Die gebruiker het outonome ontwikkeling gemagtig. Behou nuttige werk wat ’n ander ontwikkelaar sedert hierdie dokument gedoen het. Indien ’n mylpaal reeds bereik is, verifieer die resultaat en kies die volgende oop aanvaardingsgeval. Die weergawes hieronder is ’n voorgestelde volgorde.

| Mylpaal | Kernwerk | Waarneembare uitgang |
|---|---|---|
| 0.0.1 | Goedgekeurde proef | Herstelargief bly beskikbaar. |
| 0.0.2 | Eerste volledige gevegsiklus | Twee formasies, mini-baas, keuse, sektorherhaling en rekordroetes. |
| 0.1.0 | 2.5D-ruimte en beeldkontrole | Een gedetailleerde vlug deur ’n stasiegebied met dieselfde speluitkoms as die verwysingsimulasie. |
| 0.2.0 | Skepe, wapens en opgraderings | Vyf toetsbare skepe met betekenisvolle verskille en drie geldige aanbiedinge per beloningsgolf. |
| 0.3.0 | Vyandelike rolle en rasse | Elke ras word aan beweging en taktiek herken. Elke moederskip het ’n toetsbare swakpunt. |
| 0.4.0 | Modulêre skade en vernietiging | Beheerde kettingreaksie, noodbeheer, gevaarlike wrakke en herstel. |
| 0.5.0 | Klank, eie musiek en MIDI | Interaktiewe musiek, plaaslike invoer, MIDI-tydtoets en skoon pouse. |
| 0.6.0 | Hangar en ekonomie | Aankope, herstel en herlaai behou dieselfde kredietbalans. |
| 0.7.0 | Modusse, moeilikheid en KI | Al nege roetes het ’n geldige begin en einde. Rekordgroepe bly geskei. |
| 0.8.0 | Toestelle, taal, profiele en stoorlêers | Volledige hertoewysing, taaluitruil en 600-stap-hervattingstoets. |
| 0.9.0 | Aanbieding, kalibrasie en optimalisering | Oorslaanbare film, hangar, demo en gemete gehalteprofiele. |
| 1.0-kandidaat | Volledige regressie en gebruikersbeoordeling | Elke besluit het ’n uitslag, ’n bewys of ’n sigbare leemte. |

### 20.1 Eerste werkpakket by hervatting vanaf 0.0.2

**Doel.** Laat die speler voel dat die skip tussen ’n planeet en ’n enorme industriële ruimtestasie vlieg. Handhaaf die presiese beheer en trefposisies deur die hele vlug.

1. Begin die bestaande HTML en teken aan of die blad, kieslys en eerste raam verskyn. Kies Normaal. Toets beweging, vuur, pouse, taalwisseling en hervatting. Indien aanvang geblokkeer word, bewaar die fout en gaan voort met die onafhanklike simulasie- en bronwerk.
2. Neem ’n vaste roete deur die eerste 1 320 stappe op. Bewaar ’n scenario wat met genoeg lewenspunte die baas bereik. Hou ’n aparte normale spel sonder toetsvoordele vir die menslike beoordeling.
3. Trek die kameratransformasie uit die tekenkode na ’n toetsbare funksie. Vergelyk skerm na wêreld en terug by die middel, vier hoeke en rande. Laat die trefkern op sy oorspronklike logiese koördinaat bly.
4. Ontwerp een ruimtestasie met ’n dokring, ’n arm met roterende aansluiting, ’n sonpaneel, langsmerke en ’n verligte lanseerbaan. Gebruik skadu en parallaks om die skaal te toon. Hou die stasie in hierdie eerste toneel in die dekorlaag.
5. Voeg aan die skip ’n onderskeibare kajuit, enjinlippe, paneelnate, afsonderlike wapenmonterings en rigtingafhanklike glans by. Skep ’n neutrale bo-aansig en uiterste linker- en regterkanteling. Toets al drie by die werklike spelgrootte.
6. Laat ’n ontploffing vir ’n kort tyd die naaste romp en dokoppervlak verlig. Verifieer die toneel onder die digste inkomende patroon. Merk oorspronklike skote en trefkern boaan die gevegslaag.
7. Meet die koste met dieselfde invoer en resolusie voor en ná die verandering. Vergelyk posisies, skote, skade en telling. As ’n visuele verandering die uitkoms verander, is die stap onvoltooid.
8. Bou die enkel-HTML, toets die uitgepakte kopie en skryf ’n kort speelopdrag vir Michiel. Noem presies wat nuut is, hoe om dit binne ’n minuut te sien en wat nog nie geverifieer is nie.

### 20.2 Werk wat reeds vroeg nodig is

Beplan teks, invoer en toetsbaarheid van die eerste mylpaal af. Elke nuwe skerm kry vanaf die begin drie tale. Elke nuwe toestel gebruik dieselfde aksies. Elke nuwe entiteit het ’n unieke ID, ’n opruimreël en ’n beskrywing van watter velde vir hervatting nodig is. Elke nuwe gevaar kry ’n waarskuwing en ’n toets vir ’n uitweg. Elke nuwe maatstaf noem sy eenheid en scenario.

## 21. Aanvaardingsmatriks

Gebruik die onderstaande gevalle saam met die historiese hersiening. Elke ry is ’n opdrag vir toetsing. Merk die uitslag afsonderlik in die projek se toetsverslag. Die toets-ID bly dieselfde as die kode na ’n ander lêer skuif.

| Toets | Voorbereiding en handeling | Slaag wanneer | Bewys om te bewaar |
|---|---|---|---|
| T01 | Vlieg verby planeet, asteroïdes en ’n ruimtestasie. Herhaal met lae dekor. | Diepte is sigbaar en slegs gemerkte gevare doen skade. | Toneel-ID, twee stilrame en botsingslog. |
| T02 | Kantel die skip oor ’n helder agtergrond en beskadig een wapen. | Materiaal, silhoeët en skade is op spelgrootte herkenbaar. | Voor- en nábeeld plus menslike waarneming. |
| T03 | Stel twee moeilikheidsrekords, herlaai, weier daarna koekies en dan alle berging. | Geldige koekies hou rekords apart. Die terugval word korrek gemeld. Die spel begin steeds. | Blaaier, lêer- of webroete, waardes en sigbare bergingsteks. |
| T04 | Kies elk van vyf skepe teen dieselfde formasie. | Model, beheer, wapens en spesiale vermoë stem met die hangar ooreen. | Vyf scenarioresultate en vergelyking. |
| T05 | Voltooi verskeie siklusse en ’n lang simulasie met dieselfde saad. | ’n Nuwe golf volg elke geldige oorgang en ongebruikte entiteite verdwyn. | Stappe, sektore, piektellings en eerste afwyking. |
| T06 | Wissel resolusie, kanteling, skudding en kwaliteit tydens dieselfde opname. | Die trefkern en werklike botsings bly op die korrekte logiese posisies. | Vergelyking van koördinate en wêreldtoestand. |
| T07 | Herhaal elke aanval met die stadige beskadigde skip uit verskillende beginposisies. | ’n Geverifieerde roete bestaan vir elke aangetekende toetsgeval en die waarskuwing stem met die aanval ooreen. | Saad, baan, tydvenster en roeteherhaling. |
| T08 | Versamel twee wapens, kies uit drie, koop ’n module en begin ’n nuwe spel. | Gelyktydige wapens werk, een keuse word toegepas en net permanente voordele bly oor. | Voorraad en saldo voor en ná. |
| T09 | Vernietig ’n toring, laat ’n wrak bots en veroorsaak ’n dubbele kettingreaksie. | Die toring swyg, die wrak se baan stem ooreen en elke vernietiging tel een keer. | Gebeurtenis-ID’s, skade en punte. |
| T10 | Ontmoet elke ras en verwyder ’n kritieke module van sy moederskip. | Vyf onderskeibare reaksies en ’n haalbare eindtoestand. | Gedragslog en visuele kontrole per ras. |
| T11 | Wissel van titel na golf en na baas. Laai eie klank en ’n foutiewe lêer. | Oorgange is hoorbaar, volume bly beheerbaar en die vorige geldige lied bly beskikbaar. | Klanktoets met werklike afspeel en foutboodskap. |
| T12 | Speel tipe 0 en 1, verander tempo, gebruik sustain en onderbreek tydens ’n noot. | Tik 1 440 in die voorbeeld val by twee sekondes. Geen noot bly hang nie. Geen toesteltoestemming word vir lêerafspeling vereis nie. | Tempokaart, gebeurtenislys en luistertoets. |
| T13 | Herprogrammeer en herlaai elke toestelprofiel. Ontkoppel ’n aktiewe toestel. | Die regte speler behou beheer, geen aksie bly vassit nie en die bindings kan herstel word. | Matriks per werklike toestel en invoertipe. |
| T14 | Begin, onderbreek, hervat en verlaat elke toepaslike modus. | Die nege modusse bereik hul bedoelde eindtoestand. Oefening en demo raak geen permanente speldata nie. | Nege roeteverslae en dataverskil. |
| T15 | Begin met ’n nuwe profiel, wissel al agt vlakke en al vier tydsduurkeuses. | Normaal is verstek en die uitslae verskyn net in hul eie groep. | Profiel, reël-ID en rekordgroep. |
| T16 | Kalibreer, stel handmatig, herlaai en meet dieselfde geveg oor profiele. | Die keuse bly behoue en simulasieresultate is gelyk. | Raamtydverslag, toestelbeskrywing en gelykheidstoets. |
| T17 | Slaan die intro op drie plekke oor. Besoek hangar, beheerkamer en demo. | Geen dubbele klank of ongewenste beginaksie nie. Demo herstel die titel korrek. | Oorgangslog en speeltoets. |
| T18 | Stoor in tien gleuwe, toets outostoor, voer uit, voer ’n beskadigde kopie in en hervat. | Die vorige geldige kopie bly beskikbaar. Die 600-staptoets slaag. Klassieke arcade laat geen hervatting toe nie. | Gleuflys, weergawes, eerste verskil of gelykheid. |
| T19 | Wissel AF, NL, RU. Voer JSON uit en weer in. Verwyder ’n sleutel en toets ’n verkeerde plekhouer. | Beheer en vordering bly werk. Die fout word gelokaliseer en die res bly leesbaar. | Sleutelverslag en drie skermkontroles. |
| T20 | Pak die ZIP in ’n leë gids uit, herbou, skuif net die HTML en begin sonder netwerk. | Die spel laai sonder eksterne hulpbronne en die verspreidingslêer stem met die bou ooreen. | Opdragte, manifeste, greepvergelyking en blaaierwaarneming. |
| T21 | Laat ’n nuwe sessie vanaf die status, meesterprompt en bron hervat. | Die ontwikkelaar kan die volgende taak, bekende foute en toetsgrense identifiseer en die herstelpunt bly ongewysig. | Hervattingsnota, hersieningslys en kontrolesomme. |

## 22. Onafhanklike kritiek en bewysgehalte

Voer ná implementering ’n tweede beoordeling uit vanuit die oogpunt van ’n speler wat die bron nie ken nie. Vergelyk die werklike resultaat met die kontrak. Probeer die suksesbewering weerlê met ’n grensgeval. Benoem slegs ’n eksterne of onafhanklike beoordelaar wanneer so ’n beoordeling werklik plaasgevind het.

### 22.1 Bewysvlakke

| Merk | Betekenis |
|---|---|
| GEBRUIKER BEVESTIG | Michiel het die spesifieke weergawe of gedrag self bevestig. |
| GEMEET | Die toets het plaasgevind en die verslag bevat toestande, eenheid en resultaat. |
| GESIMULEER | Die spelwêreld of toestel is nageboots. Beskryf die vervanging. |
| WAARGENEEM | Die werklike koppelvlak, beeld, klank of gedrag is gesien of gehoor. |
| AFGELEI | Die gevolg volg uit broninspeksie of berekening en moet nog prakties nagegaan word. |
| GEBLOKKEER | ’n Konkrete tegniese hindernis het die stap verhinder. |
| OOP | Die nodige toets of besluit ontbreek. |

Gebruik ook ’n afsonderlike uitslag van geslaag, misluk, gedeeltelik of ongetoets. ’n Geslaagde toets met ’n nagebootste koekie bewys die programlogika. Die werklike blaaier se herlaai bly ’n ander toets. Merk ’n onbeskikbare toestel as ongetoets. Publiseer geen saamgestelde punt uit 100 sonder verklaarde gewigte, goedgekeurde kriteria en meetbare dekking nie.

### 22.2 Grensgevalle wat maklik gemis word

- Die speler laat ’n vinger los presies wanneer die baas ontplof. Die opgraderingskeuse mag nie vanself gebeur nie.
- ’n Sytoring se laaste skoot en sy vernietiging val op dieselfde stap. Beskryf watter een volgens die simulasievolgorde wen.
- ’n Vyand word van die veld verwyder terwyl ’n soekmissiel nog sy ID hou. Geen ou verwysing mag na ’n nuwe vyand met hergebruikte geheue wys nie.
- Die speler druk P op die eindskerm, wissel taal en herlaai. Die eindtelling bly die regte een vir daardie profiel.
- Die gebruiker kies ’n groot klanklêer en verander van profiel voordat dekodering klaar is. Die vertraagde antwoord mag nie die nuwe profiel oorneem nie.
- ’n Onderbreking kom ná die aankoop maar voor die saldo op die skerm verander. Die herstelde rekening moet intern konsekwent wees.
- Die maatstaftoets begin met ’n onvoltooide spel op pouse. Die oorspronklike wêreld en spelerdata moet daarna identies wees.
- ’n Beskadigde skip beweeg teen die rand van die skerm wanneer ’n lasermuur en ’n wrak saam aankom. Toets die oorvleueling en nie net die twee patrone afsonderlik nie.
- Twee spelers hou dieselfde aksie op verskillende toestelle in. Een toestel word verwyder. Die tweede speler se geldige binding moet behoue bly.
- ’n Ou stoorlêer gebruik ’n skip-ID wat nie in die nuwe katalogus bestaan nie. Meld die ontbrekende inhoud en laat die gebruiker se oorspronklike lêer onaangeraak.

### 22.3 Wanneer om ’n kandidaat terug te hou

Hou ’n finale vrystelling terug by ’n onbegaanbare beginskerm, stil dataverlies, duplisering van aankope, onsigbare dodelike projektiele, ’n onontwykbare verpligte aanval, ’n onbereikbare hervattingsroete of ’n kernspel wat sy beloofde aflynwerking verloor. Rapporteer die laaste werkende weergawe. ’n Onvolledige prototipe kan steeds vir ’n afgebakende toets gelewer word met die beperking duidelik sigbaar.

## 23. Projekgeheue en hervatting ná ’n onderbreking

Hou ontwikkelingsgeheue en die speler se .sav-lêer apart. Die een vertel ’n volgende ontwikkelaar hoe om voort te gaan. Die ander herstel ’n vlug binne die spel.

| Lêer | Wat dit moet beantwoord |
|---|---|
| README.md | Hoe begin ek die spel, hoe beheer ek dit en hoe bou ek dit? |
| MASTERPROMPT.md | Wat is die hele opdrag, die basis, die voorgestelde uitwerking en die aanvaardingsmetode? |
| DECISIONS.md | Watter keuses het Michiel uitdruklik gemaak en wanneer? |
| REQUIREMENTS.md | Waar word elke vereiste uitgewerk en hoe word dit getoets? |
| PROJECT_STATUS.json | Watter spelweergawe, fase, werksmodus en volgende taak is aktief? |
| ISSUES.md | Wat is foutief, onvolledig of nog ongeverifieer? |
| VERIFICATION.md | Watter opdrag, toestel of speeltoets het watter uitslag gelewer? |
| CHANGELOG.md | Wat het tussen twee weergawes verander en raak dit bestaande data? |
| AUDIT_LOG.jsonl | Watter betekenisvolle handeling is uitgevoer, met watter resultaat en watter bewys? |
| RESUME.md | Wat is die eerste konkrete handeling wanneer die werk hervat word? |
| SNAPSHOT.txt en SNAPSHOT.json | Dieselfde projektoestand vir mens en masjien, met protokol, weergawe en verwysings. |
| SHA256SUMS | Watter lêerinhoud hoort by die betrokke kontrolepunt? |

Gebruik die bestaande PPSP/1.0-projekformaat waar toepaslik. Hou projek-ID, fase, dokumentuitgawe, spelweergawe, datum, besluite, bekende probleme, toetsgrense, volgende stap en manifestverwysing saam. ’n Dokumentuitbreiding verander op sigself geen spelweergawe nie. ’n Nuwe toetstoestand mag nie ou bewyse agterna herskryf nie.

### 23.1 Voorbeeld van ’n nuttige hervattingsnota

> GF-001. Michiel het 0.0.1 goedgekeur. Die bron van 0.0.2 bevat die eerste herhalende gevegsiklus. Die laaste aangetekende simulasie het 69 sektore voltooi met lewens wat voortdurend aangevul is. ’n Werklike blaaierproef is nog oop. Verifieer die manifest, bou ’n aparte toetskopie en probeer eers die bestaande titel, Begin, beweging, P en herlaai. Gebruik daarna die toneelspesifikasie in § 20.1. Behou die ou herstelargief.

### 23.2 Antwoord ná elke werklike ontwikkelingsronde

Gee Michiel die spelweergawe, ’n direkte skakel na die spel en bron waar beskikbaar, en een kort speelopdrag. Benoem daarna die sigbare veranderinge, getoetste funksies, meetresultate, oorblywende foute en die volgende taak. Rapporteer watter aannames jy self gemaak het. Skryf slegs dat iets op ’n spesifieke toestel werk wanneer jy daardie toestel getoets het of Michiel die resultaat bevestig het.

## 24. Finale vrystellingskontrole

- [ ] Die titel en die lêers noem dieselfde spelweergawe. Die oorspronklike herstelpunt en die afgelope getoetste kandidaat is beskikbaar.
- [ ] Al 21 besluite is aan die matriks gekoppel. Elke oop toets het ’n eienaar of ’n konkrete volgende handeling.
- [ ] Die kerngeveg begin sonder netwerk, die skip reageer en skade, pouse, opgradering en herbegin werk in die uitgepakte weergawe.
- [ ] Die speler kan die kleinste gevaar teen die helderste agtergrond sien. Verminderde flitse en die sigbare trefkern is nagegaan.
- [ ] Die nege modusse en agt moeilikhede het betekenisvolle getoetste verskille. Demo, oefening en maatstaftoets verander geen mededingende data nie.
- [ ] Rekords, koekies, terugval, profiele, aankoopherstel en invoer van ’n foutiewe .sav is op die toepaslike roetes getoets.
- [ ] Alle spelerteks, foutboodskappe en beheername is in die drie tale nagegaan. Taaluitvoer en herinvoer behou die sleutels.
- [ ] Ingeboude musiek en ingevoerde klank en MIDI is hoorbaar getoets. Toesteltoegang is apart van die lees van liedjies nagegaan.
- [ ] ’n Gehaltewisseling laat die simulasie onveranderd. Meetresultate vermeld scenario, toestel, profiel en resolusie.
- [ ] Die finale ZIP is uitgepak, die manifest nagegaan en die enkel-HTML herbou. Die oorsprong van die verspreide bates is verklaar.
- [ ] Die toetsverslag onderskei gemete gedrag, nagebootste toetse en oop toestelkontroles. Alle bekende kritieke tekortkominge is opgelos of die kandidaat bly ’n proef.
- [ ] Michiel het die beoogde finale speelbare kandidaat beoordeel. Sy goedkeuring verwys na die presiese weergawe.

**Beginhandeling vir ’n nuwe ontwikkelingsessie.** Lees die aktiewe status en die jongste gebruikersopdrag. Vergelyk die werklike bron met die basis hierbo. Verifieer die laaste werkende toestand. Kies die eerste oop stap in die toepaslike werkpakket, bou dit, toets dit en laat ’n herhaalbare resultaat agter.
