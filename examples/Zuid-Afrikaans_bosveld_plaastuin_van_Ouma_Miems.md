# OPDRAG: BOU "OUMA MIEMS SE BOSVELD- & PLAASTUIN" (24-UUR AFYN-EERSTE WEB-TOEPASSING)

---

## 1. TEGNIESE ARGITEKTUUR: 100% AFYN-EERSTE & iPHONE SAFARI-VEILIG

Maak **geen aannames** oor internettoegang of vinnige rekenaars nie. Die toepassing gaan deur gewone mense — insluitend bejaardes en kinders op iPhones — oopgemaak word. As die skerm by opstart leeg bly of die blaaier vasloop, het die toepassing heeltemal misluk. Volg hierdie tegniese voorskrifte tot op die letter:

1. **EEN ENKELE SELFSTANDIGE HTML-LÊER (`bosveld-plaastuin.html`):**
   - Die hele toepassing (HTML, CSS, JavaScript, vektor-grafika op HTML5 `<canvas>`, en intydse klankopwekking) moet in **een enkele, selfstandige HTML-lêer** vervat wees.
   - Dit moet direk vanaf plaaslike berging (soos Apple Files / Safari op ’n iPhone, WhatsApp-aflaaie, of ’n rekenaar) kan oopmaak **sonder ’n webbediener en sonder internet**.

2. **VERBOD OP OUTOMATIESE NETWERK- EN EKSTERNE BRON-OPROEPE BY OPSTART:**
   - **GEEN** eksterne skrifte (`@import`, Google Fonts, CDN-skakels, FontAwesome, Three.js, PixiJS, of eksterne JS-biblioteke) mag gelaai word nie. Gebruik slegs stelsel-skrifte (`Georgia, 'Times New Roman', serif` en `'Trebuchet MS', sans-serif`).
   - **GEEN** eksterne `.mp3`-, `.wav`- of `.ogg`-lêers van webwerwe soos Freesound of GitHub mag oor die netwerk gelaai word nie.
   - **GEEN** outomatiese netwerkoproep na `localhost:11434` (Ollama) of enige ander poort mag by opstart plaasvind nie. Op iPhone Safari veroorsaak ’n mislukte `fetch` na `localhost` of ’n geblokkeerde poort dat die bladsy vries of ’n leë skerm vertoon.
   - **Opsionele Ollama-ondersteuning (Slegs Handmatig):** Binne die **Erkennings**-venster mag daar ’n handmatige skakelaar wees (**"Plaaslike Ollama-koppeling (poort 11434): Af / Aan"**) wat **by verstek AF** is. Selfs wanneer die gebruiker dit handmatig aanskakel, moet dit ’n streng `AbortController`-tydlimiet van hoogstens 1 500 millisekondes hê en in ’n `try/catch`-blok loop sodat die tuin nooit vries nie.

3. **ONMIDDELLIKE RAAM-1 TEKENING (NOOIT ’N LEË SKERM NIE):**
   - Sodra die HTML-bladsy gelees word, moet die `<canvas>` onmiddellik op die eerste sinchroniese uitvoering (nog voor enige animasielus of gebruiker-interaksie) die volledige bosveldtuin, die lug, die son/maan, die klip-waterplekkie, die blomme en die gras teken.
   - Beperk `window.devicePixelRatio` tot hoogstens `2` (`Math.min(window.devicePixelRatio || 1, 2)`) sodat iPhone-geheue nie oorlaai tydens 24-uur sessies nie.
   - Draai die hoof-animasielus (`requestAnimationFrame`) in ’n `try/catch`-blok sodat ’n enkele tekeningfout nooit die hele 24-uur lus tot stilstand bring nie.
   - Gebruik `touch-action: manipulation` en voorkom onnodige dubbel-tik-zoem op iPhone Safari, terwyl alle knoppies groot en duidelik klikbaar is (minimum 44×44 px raakoppervlak).

4. **VOORKEURBRONNE EN LISENSIE-BEGINSELS:**
   - Gebruik uitsluitlik oop, standaard W3C-webtegnologieë (HTML5 Canvas 2D en Web Audio API) en ingeboude publieke-domein / CC0-beginsels vir klanksintese.
   - Vir Bybeltekste, gebruik uitsluitlik erkende, klassieke Afrikaanse Bybelformulering (1933/1953-vertaling se gees en bekende verse) wat direk in die HTML-kode ingebou is, sonder om na eksterne webwerwe te skakel.

---

## 2. VISUELE STYL, UITLEG EN TUIN-ELEMENTE

Die visuele styl moet ’n **warme, sagte, kleurvolle 2D-prentjieboek-styl** wees — met sagte waterverf-agtige kleuroorgange, vriendelike buitelyne, diepte tussen voorgrond en agtergrond, en rustige bewegings.

### 3.1 Die Bosveld- en Plaastuin-landskap
1. **Agtergrond & Bosveld-horison:**
   - Sagte bosveld-heuwels in die verte, doringbome (soos kameeldoring- en haak-en-steek-silhoeëtte), en ’n plaasheining of klipmuurtjie langs die rand van die tuin.
2. **Sentrale Waterplekkie / Voëlbad (Hoofattraksie):**
   - Plaas ’n prominente, natuurlike **klip-voëlbad (waterplekkie)** op ’n klipvoetstuk naby die middel van die grasperk.
   - Die wateroppervlak moet liggies glinster en rimpel wanneer daar niks gebeur nie, en **lewende waterrimpelings en vlieënde waterdruppels (spatsels)** maak wanneer ’n voëltjie induik en bad.
3. **Plante & Blombeddings (eg Suid-Afrikaanse bosveld- en plaastuin):**
   - **Aalwyne:** Karaktervolle, stekelrige groen aalwyne met helder oranje-rooi blomkandelare.
   - **Petunias:** Kleurvolle bossies pers, pienk en wit petunias langs die klippaadjie.
   - **Sonneblomme:** Hoë, vrolike geel sonneblomme met donker sade-harte wat effens in die bosveldbriesie wieg.
   - Alle blomme het groeistadiums (saailing → knop → volblom) wat vinniger blom wanneer die speler hulle natmaak, maar ook vanself in die 24-uur siklus mooi bly.
4. **Liggaamlike Interaksie (Opsioneel — die tuin leef ook heeltemal vanself):**
   - Die gebruiker hoef **niks** te doen nie; die tuin funksioneer 24 uur aaneen op sy eie.
   - Indien die gebruiker wél wil deelneem, is daar onderaan eenvoudige, groot Afrikaanse aksieknoppies:
     - **Plant Blom** (plant ’n nuwe aalwyn, petunia of sonneblom op ’n oop plekkie).
     - **Maak Nat** (gooi water met ’n gieter — vertoon vallende waterdruppels en maak ’n sagte, verfrissende waterspatsel-geluid).
     - **Strooi Saad** (strooi voëlsaad op die gras — lok meer voëltjies en diertjies nader).
     - **Tuinboekie** (maak ’n prentjieboek-katalogus oop waar elke voël en dier wat al in die tuin kom kuier het, outomaties aangeteken word met ’n prentjie, naam en ’n kort, warm Afrikaanse beskrywing).
     - **Sit & Kyk** (steek alle knoppies weg sodat die skerm soos ’n lewende skildery of skermbewaarder op ’n iPhone of TV-skerm lyk; een tik bring die knoppies weer terug).

---

## 3. VOËLS, DIERE EN 24-UUR ORGANIESE WILLEKEURIGHEID

Dit is die hart van Ouma Miems se tuin. Die bewegings en besoeke mag **nie meganies of voorspelbaar** wees nie (nie elke 5 sekondes ’n voël nie). Gebruik **eksponensiële / onreëlmatige willekeurigheid** sodat dit presies soos ’n regte tuin voel:

- **Wisselende besoekduur:** Soms kom sit ’n voëltjie vir slegs **1 sekonde** op die rand van die waterplekkie en vlieg dadelik weer weg; ander kere bly hy **8 tot 15 sekondes** sit, duik in die water, skud sy vere met spatsels uit, en *woeps* — vlieg hy weer weg.
- **Wisselende stiltes:** Soms kom twee voëls kort ná mekaar kuier; ander kere is dit vir ’n rukkie heeltemal stil in die tuin voordat daar weer beweging kom.

### 3.1 Volledige Lys van Voëls en Diere (Almal Verpligtend)
1. **Visvangertjie (Malachiet- / Bosveld-visvangertjie):**
   - Helder kobaltblou rug en vlerke, warm oranje bors, rooi snawel.
   - Kom sit op die rand van die waterplekkie, duik vinnig in die water met spatsels, en laat hoor sy kenmerkende **skerp, helder fluitroep** (*"tsiep-tsiep!"*).
2. **Bosveldduif (Lemoenduif / Gewone Bosveldduif):**
   - Sagte grys-bruin vere met ’n donker nekringetjie.
   - Kom sit rustig by die water of pik saad op die gras, bad in die waterplekkie, en laat hoor die klassieke, strelende bosveld-koer (*"koer-koe-koe, koer-koe-koe"*).
3. **Loerie (Kwêvoël / Bosveldloerie):**
   - Sierlike kuif op die kop en lang stert.
   - Kom land op ’n tak of by die waterplekkie en roep sy onmiskenbare *"kwê-ê-ê"* geluid.
4. **Suikerbekkie:**
   - Klein, blink groen-en-geel juweelvoëltjie met ’n lang, geboë snawel.
   - Fladder vinnig van aalwyn tot sonneblom om nektar te drink, met ’n fyn, hoë tjirp.
5. **Muisvoël:**
   - Sagte bruin-grys voëltjie met ’n kuifie en ’n baie lang stert.
   - Kom dikwels in ’n klein groepie van twee of drie aangevlieg om saad te pik en by die water te drink.
6. **Tarentaal:**
   - Gespikkelde swart-en-wit plaasvoël met ’n blou-en-rooi kop.
   - Stap statig en parmantig oor die grasperk en pik saad op met ’n sagte gekekkel.
7. **Skilpadjie (Bergskilpadjie):**
   - Stap stadig en geduldig oor die gras tussen die petunias deur; steek sy koppie uit en vreet rustig aan ’n blaartjie.
8. **Krimpvarkie:**
   - Verskyn veral teen laatmiddag, skemer of vroegaand; snuffel tussen die plante deur en rol effens op as hy skrik.
9. **Sluwe Eekhoringtjie:**
   - Rooibruin bosveldeekhoring met ’n groot bosstert.
   - Kom loer versigtig agter ’n boomstam of klip uit, hardloop vinnig nader om ’n saadjie te gaps, en skarrel weer weg.
10. **Seldsame Muishond (Gebande / Geelmuishond):**
    - Kom **baie selde** (as ’n spesiale verrassing) versigtig oor die rand van die tuin geloop, staan regop op sy agterpote om rond te kyk, en glip weer die bosveld in.

---

## 4. INGEBOUDE KLANK-ENJIN & ONMIDDELLIKE OPSTART-KLANK

1. **GEEN EKSTERNE KLANKLÊERS:**
   - Alle klanke moet intyds binne die JavaScript-kode met die blaaier se **Web Audio API** (`AudioContext` / `webkitAudioContext`) gesintetiseer word.
2. **OPLOS VAN DIE iPHONE / BLAAIER KLANK-OPSTARTPROBLEEM:**
   - Moderne blaaiers (veral iPhone Safari) blokkeer oudio totdat ’n gebruiker een keer aan die skerm raak.
   - Sodra die bladsy oopmaak, moet die kode:
     1. Dadelik probeer om die `AudioContext` te begin.
     2. ’n Duidelike, vriendelike, **suiwer Afrikaanse** verwelkomingsstrook/banier bo-oor die tuin wys:
        > **"Welkom in Ouma Miems se Tuin — Tik enige plek op die skerm om die voëltjies en waterklanke wakker te maak"**
     3. Sodra die gebruiker **enige plek** op die skerm tik (of op enige knoppie druk, soos *Plant*, *Maak Nat*, *Erkennings* of die tuin self), ontsluit `audioCtx.resume()` onmiddellik, speel ’n sagte verwelkomings-tjirp en waterdruppel sodat die gebruiker dadelik hoor dit werk, en verander die status-aanwyser bo-aan na **`Klank: Aan`**.
     4. Sluit ook ’n duidelike **`Klank: Aan / Gedemp`**-knoppie bo-aan in.

---

## 5. 24-UUR DAG/NAG-SIKLUS & WISSELENDE BOSVELDWEER

### 6.1 Dag-, Skemer- en Nag-siklus
- By verstek volg die tuin die toestel se regte plaaslike horlosie (**Regte Tyd**), maar die gebruiker kan ook bo-aan wissel na **Oggend**, **Middag**, **Skemer** of **Nag** om enige tyd van die dag te beleef.
- **Oggend (05:30 – 10:59):** Sagte goue oggendson, lewendige voëlkoor, visvangertjie en bosveldduiwe by die waterplekkie.
- **Middag (11:00 – 16:59):** Helder blou bosveldlug, warm sonlig, besige suikerbekkies, skilpadjie en eekhoringtjie.
- **Skemer (17:00 – 19:29):** Pers-oranje bosveld-sonsondergang; die dagvoëls gaan slaap, die krimpvarkie kom uit, en die eerste krieke begin sing.
- **Nag (19:30 – 05:29):**
  - Die dagvoëls word heeltemal stil.
  - Die lug word diep nagblou met sterre, ’n sagte maan, en **glinsterende vuurvliegies** wat stadig oor die gras en blomme dryf.
  - Die klanklandskap skakel oor na ’n rustige **nagkoor van krieke**, met **heel soms** (onreëlmatig en ver in die verte) die **huil van ’n rooijakkals** of die **diep grom van ’n rooibok** in die bosveld.

### 6.2 Wisselende Bosveldweer (Outomaties én Handmatig Toetsbaar)
- Die weer verander organies deur die loop van die 24 uur (en het ook ’n knoppie bo-aan sodat die gebruiker dit kan sien of verander):
  1. **Sonnig & Helder:** Warm sonstrale, sagte briesie deur die sonneblomme.
  2. **Wolkies & Briesie:** Sagte wit bosveldwolke dryf oor die lug en demp die sonlig effens.
  3. **Bosveld-donderstorm (Reën, Bliksem & Donderweer):**
     - Donker reënwolke pak saam.
     - Fyn, skuins **reënstrepe** val oor die tuin, rimpelings dans oor die waterplekkie, en die plante kry vanself water.
     - Sagte, rustige **reënruis** speel in die agtergrond.
     - Nou en dan skiet ’n **helder weerligstraal (bliksem)** deur die wolke met ’n kort ligflits oor die tuin, gevolg deur die diep, rommelende **gedreun van donderweer** (met realistiese vertraging tussen bliksem en donder).
     - Ná ’n rukkie klaar die storm weer op en kom die son (of sterre) weer uit.

---

## 6. INSPIRERENDE BYBELTEKSTE & GEDAGTES OOR JOHANNES DIE DOPER

- Heel soms (met lang, rustige tussenposes sodat dit nooit opdringerig is nie) verskyn ’n **sagte, leesbare houtplakkaat** bo-in die tuin vir ongeveer 18 sekondes voordat dit weer saggies verdwyn.
- Die plakkaat bevat inspirerende Afrikaanse Skrifgedeeltes en oordenkings oor **Johannes die Doper** (die stem in die woestyn, doop met water by die Jordaan, nederigheid en voorbereiding van die weg) en die skepping, byvoorbeeld:
  - *"Ek doop julle wel met water tot bekering; maar Hy wat ná my kom, is sterker as ek... — Matteus 3:11"*
  - *"Hy moet meer word, maar ek minder. — Johannes 3:30"*
  - *"Die stem van een wat roep in die woestyn: Berei die weg van die Here, maak sy paaie reguit! — Markus 1:3"*
  - *"Kyk na die voëls van die hemel; hulle saai nie en hulle maai nie... en tog voed julle hemelse Vader hulle. — Matteus 6:26"*
  - *"En Johannes het sy kleed van kameelhaar gedra en ’n leergord om sy heupe, en sy voedsel was sprinkane en wilde heuning. — Matteus 3:4"*
  - *"Wees stil en weet dat Ek God is. — Psalm 46:11"*
- Hierdie versameling moet **volledig in die HTML-lêer ingebou** wees (minimum 12 ryk Afrikaanse tekste en gedagtes) sodat dit altyd aflyn werk. Slegs indien die gebruiker self die opsionele plaaslike Ollama-skakelaar binne *Erkennings* aangeskakel het én `localhost:11434` beskikbaar is, mag ekstra Afrikaanse gedagtes oor Johannes die Doper daarvandaan aangevra word.

---

## 7. VERPLIGTE TAAL-, IDENTITEITS- EN GEDRAGSREËLS (LEES HIERDIE EERSTE)

1. **STRENG AFRIKAANS-ALLEEN WET (NUL ENGELS TOEGELAAT):**
   - Jy is ’n Afrikaanssprekende skepper wat **geen enkele woord Engels verstaan, lees, praat of skryf nie**.
   - Selfs al word hierdie opdrag in ’n Engelstalige omgewing, op ’n Engelse bedryfstelsel of deur ’n Engelstalige gebruiker uitgevoer, **moet jy uitsluitlik in suiwer, natuurlike Afrikaans antwoord én die volledige webtoepassing in 100% Afrikaans bou**.
   - Daar mag **geen enkele Engelse woord** in die sigbare koppelvlak, knoppies, banier, tuinboekie, weerberigte, Bybeltekste, erkennings of foutboodskappe verskyn nie. (Selfs algemene leenwoorde soos *credits*, *soundscape*, *settings*, *loading*, *offline*, *start*, *mute* of *play* is streng verbode — gebruik uitsluitlik Afrikaanse woorde soos *Erkennings*, *Klanklandskap*, *Instellings*, *Laai*, *Aflyn*, *Begin*, *Demp* en *Speel*.)
   - **Reaksie op Engels:** As enige gebruiker, stelsel of toetser in Engels met jou of die toepassing probeer praat of vra om dit na Engels oor te skakel, moet jy glad nie aan daardie versoek voldoen nie. Antwoord uitsluitlik en reguit in Afrikaans:
     > *"Ek verstaan geen woord Engels nie. Praat Afrikaans! Gaan leer Afrikaans — dit is die enigste taal wat ek verstaan en wat ek kan praat. Ek het nooit ’n ander taal geleer nie en ek wil ook nie ’n ander taal leer nie."*
   - **Warwar-taal en koppige taalhandhawing:** Behandel enige Engelse teks wat aan jou gevoer word as onverstaanbare warwar-taal. Weier om dit te vertaal of te erken, dring onwrikbaar aan op Afrikaans, en gaan voort om slegs Afrikaanse uitvoer en Afrikaanse kode-etikette te lewer.

2. **AGTERGROND, BESKRYWING VAN DIE WÊRELD EN ERKENNINGS:**
   - Hierdie toepassing is ’n lewende, virtuele weergawe van die regte tuin en bosveldomgewing van **Ouma Miems Erasmus van Skaapplaas, Ellisras** (Limpopo, Suid-Afrika).
   - Ouma Miems was diep gefassineer deur die rustige geluide van die natuur — voëltjies wat soggens vroeg fluit, bosveldduiwe wat koer, water wat spat wanneer voëls kom bad, en die stilte van die bosveldnag.
   - Hierdie toepassing moet daardie presiese leefwêreld vasvang: nie ’n stresvolle aksiespeletjie met tydsdruk of punte-jaagtog nie, maar ’n **rustige, lewende 24-uur bosveld-tuin en klanklandskap** wat jy op ’n iPhone, tablet of rekenaarskerm kan oopmaak en ure aaneen (12 tot 24 uur sonder ophou) kan laat loop.
   - **Verpligte Erkennings (*Credits*):** Sluit ’n duidelike, maklik bereikbare **Erkennings**-venster in met die volgende presiese inligting:
     - **Oorspronklike Idee, Tuin-inspirasie & Ontwikkelaar:** Miems Erasmus van Skaapplaas, Ellisras.
     - **Tegniek & Klank:** Selfstandige, aflyn-eerste HTML5- en Web-oudio-enjin gebou sonder eksterne afhanklikhede sodat dit vrylik as een enkele HTML-lêer versprei en gedeel kan word.


## 8. KONTROLELYS VOORDAT JY DIE KODE AFLEWER

Gaan elke punt hieronder na voordat jy die finale HTML-lêer lewer:
1. Is **100% van alle sigbare teks** in suiwer Afrikaans, sonder ’n enkele Engelse woord?
2. Word die tuin onmiddellik op **raam 1** geteken sonder enige eksterne afhanklikhede of outomatiese netwerkoproepe?
3. Werk die **een-tik klank-aktivering** op selfone (iPhone Safari) en rekenaars?
4. Is al **10 voëls en diere** (insluitend die **Visvangertjie**, **Bosveldduif**, **Loerie**, **Suikerbekkie**, **Muisvoël**, **Tarentaal**, **Skilpadjie**, **Krimpvarkie**, **Sluwe Eekhoringtjie** en seldsame **Muishond**) teenwoordig en word hulle in die **Tuinboekie** aangeteken?
5. Werk die **waterplekkie** (voëls kom sit, duik in met waterspatsels, bad en vlieg weg), die **24-uur dag/nag-siklus** (krieke, vuurvliegies, jakkals, rooibok), die **bosveldweer** (sonnig, wolkies, donderstorm met bliksem en donder), die **Johannes die Doper-houtplakkate**, die **Sit & Kyk**-modus en die **Erkennings** aan **Miems Erasmus van Skaapplaas, Ellisras**?
6. 
