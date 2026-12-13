# Volledigheids- en vereistenkontrole — GameForge AI V0.6

**Bron:** ChatGPT-gesprek “Vertaal na Afrikaans” (ID `6b1e7f40-2250-83ed-a512-d60abcc29853`), beurten herwin met `read_thread` op 13 Desember 2026. **Status:** beste beskikbare herwinning; nie volledige woordelikse argief nie. V0.3, V0.4 en V0.5 is leesbaar; V0.2 se uitvoer stop by 20.000 tekens binne afdeling 14; die volledige voorafgaande V0.1-meesterinhoud is nie in die bereikbare thread nie. Drie beeldbylaes uit die oorspronklike gesprek is in hierdie herstelronde nagegaan; hulle gee aanvullende visuele/funksionele besonderhede. Daarom is historiese volledigheid nog nie bewys nie.

## Oorsprong en goedkeuring
- Die gebruiker het V0.1–V0.4 as goedgekeurde basis aangedui, met V0.5 as uitbreiding.
- V0.2 gebruiker: 2D én 3D; enkele sin/voorbeeld om te begin; begeleide onderhoud; eenvoudiger offline model as implementeringsbeperking; behou vorige inhoud.
- V0.3 gebruiker keur plaaslike model eerste, frontier-model as onvoldoende/plaaslike fallback, modelkeuse by opstart, permanente projekgeheue/ouditspoor en vorige inhoud goed.
- V0.4 gebruiker keur die produkdoel/roetekaart en uitbreiding na UTT/toeganklikheid goed.
- V0.5 gebruiker keur multi-projek, ASCII-status, draagbare snapshots, onafhanklike audit, critic review en dry-run goed.
- Huidige versoek voeg twee afsonderlike teikengebruikte weergawes by: Frontier tot 30.000 karakters; Light tot die helfte (15.000), met dieselfde kernkonteks. Dit is huidige eksplisiete vereiste.
- Assistant-voorstelle (bv. GameForge AI-naam, PPSP naam, tegnologievoorkeure, toekomstige produkte) is as voorstelle gemerk waar oorspronklike goedkeuring/eksakte gewigte nie herwin kon word nie.

## Verifikasie van promptvariante
- `SKILL.md` is die uitgebreide Frontier-uitgawe.
- `../gameforge-ai-light/SKILL.md` is die kompakte kleinmodel-uitgawe.
- Elke uitgawe is selfstandig: opstart, modus, onderhoud, tegnologie, projekbestuur, verwysingsprojek, geheue, toetsing, dry-run en kritikus is in elkeen.
- Frontier is vir ’n groot model as uitvoeringsteiken; dit beweer nie dat modelkeuse outomaties infrastruktuur opspoor nie.
- Light is vir ’n klein plaaslike/aflyn model en stel taakverdeling, beperkte konteks en konkrete stop-/hervatstappe voor.
- Beide behou lokale-eerste, privacy, modelwisseling, beginneronderhoud, 2D/2.5D/3D en die oorspronklike verwysingspelvereistes.
- Karaktertelling word vir die presiese lêerinhoud aangeteken. Maksima: Frontier ≤30.000; Light ≤15.000. Geen afhanklikheid van README/audit om die prompt te laat werk nie.

## Eisenmatrix

| ID | Oorsprong | Vereiste / status |
|---|---|---|
| P01 | V0.1-uittreksel | Oorspronklike 3D-bo-aansig-onttrekkingskieter; oorspronklike identiteit, risiko/beloning, buit, veilige skuilplek, permanente vordering. In beide prompts: GEDek uit sigbare uittreksel. Volledige V0.1: ONVERIFIEER |
| P02 | V0.1-uittreksel + beeld 1 | Verwysings: Arc Raiders (onttrekking/robot/oorlewing), Stardew Valley (basis/versamelings/permanente items), Blade Runner (donker distopie), The Ascent (3D bo-aansig). Vermy nabootsing. GEDek; beeld nagegaan |
| P03 | V0.1-uittreksel + beelde 2–3 | Gebruiker vra uitdruklik ultra-geweld op Kill Bill/Crazy 88-vlak: groot hoeveelhede bloed/gore, ledemaatverlies, bloed op straat/vloer/mure/in water; ook ragdoll, impak-/pynklanke, kameraskudding, patroondoppies, drone-wrak. Intensiteitsbeheer vir mobiel is assistentvoorstel. GEDek; beelde nagegaan |
| P04 | V0.1-uittreksel | Donker/geroeste/beskadigde industriële kuns; spesifieke ongewenste generiese neon/blokgrafika/strokiesprent/steriele wêreld. GEDek |
| P05 | V0.1-uittreksel + gebruiker | Een HTML, embedded code/music/assets; offline where supported; external libs may be used then embedded; open/public assets and links. GEDek met licensie/tegniese voorbehoud |
| P06 | V0.1-uittreksel | Three.js/Babylon vir 3D; Phaser 2D; Rapier, Howler/Web Audio; biblioteekmatriks uitbrei. GEDek; keuse is per behoefte, nie vas nie |
| P07 | V0.1-uittreksel | V1 enkelspeler teen rekenaar; veelspeler later; mobiele virtuele knuppels, touch/desktop, opsionele controller, grafika pas toestel aan. GEDek |
| P08 | V0.1-uittreksel | Afrikaans/Nederlands/Russies; UI, intro, items, instellings, credits; Engelse spelerterme vermy; terminologietabel. GEDek |
| P09 | V0.1-uittreksel | Assets-lisensieregister: URL, outeur, lisensie, attributie, aanpassings; voorkeur CC0; verifieer werklik. GEDek |
| P10 | V0.1-uittreksel | Rolle: ontwerper, argitek, grafika/klank, programmeerder, toets, critic, fixer, release. GEDek as verantwoordelikhede |
| P11 | V0.1-uittreksel | Geen suksesbewering sonder toetsbewyse; foutopspoor/herstel/regressie. GEDek |
| P12 | V0.2 | Algemeen: 2D, 2.5D, 3D, genre-agnosties; Canvas/Phaser/PixiJS/Three/Babylon/WebGL/WebGPU matriks; eenvoudigste toepaslike stack. GEDek |
| P13 | V0.2 | Aanvangsbedoelings: spelidee, volledige prompt, bestaande HTML, beeld, video, fout, verbetering, geen idee; eksplisiete `/speletjie`. GEDek |
| P14 | V0.2/V0.4 | Begeleide onderhoud: een vraag, eenvoudig, voorbeelde, geen herhaling, “besluit jy”, praktiese gevolge, besluiteregister, pouse/hervat, goedkeuring. GEDek |
| P15 | V0.2/V0.3 | Klein plaaslike LLM beperkings: konteks, foute, opgesplitste take, test, prevent false claims; tool access is separate. GEDek |
| P16 | V0.2 | Drie modi (beginner, ervaren, outonoom), standaard 14-fase siklus en twee approval gates. GEDek |
| P17 | V0.2/V0.3 | Skill modularity, project memory, full offline distinction; locally saved assets/libs, no false web/video claims. GEDek |
| P18 | V0.3 | Local-first; named online fallback; hybrid only with user permission; no external private data transfer. GEDek |
| P19 | V0.3 + gebruiker | Opstart self-check; statusse GEVERIFIEER/BEVESTIG/AFGELEI/ONBEKEND; geen uitgedinkte model/tool feite. Gebruiker noem “Preo 1”, V0.3-assistent stel Phi-4-mini voor: onopgeloste naamafwyking wat navraag verg. GEDek |
| P20 | V0.3 | Five memory types: normative prompt, current status, live audit, decision register, resume doc. GEDek |
| P21 | V0.3 | Audit fields and factual log (no internal thought chain), continuous update, evidence. GEDek |
| P22 | V0.3 | Handoff and resume protocol, inspect actual source, rerun available regressions, report conflicts, avoid unnecessary rewrite. GEDek |
| P23 | V0.3 | Unexpected interruption and safe/atomic checkpoints; hierarchy of authority. GEDek |
| P24 | V0.3 | Quality indices A game /100, B process /100 and planned survival tests OOR-001..010; V0.4 adds C accessibility /100. GEDek; exact approved weights UNKNOWN |
| P25 | V0.4 | UTT-001 absolute beginner, no programming or AI, possible speech-first/literacy barriers/digital limitations. GEDek |
| P26 | V0.4 | Progressive complexity commands and optional voice support depending on host. GEDek |
| P27 | V0.4 | Product purpose: skill/methodology is main product; game proof project; masterprompt first, then practical game, general skill, local agent. GEDek |
| P28 | V0.4 | Portfolio/YouTube/professional applications; no guaranteed income; publish real evidence. GEDek |
| P29 | V0.5 | Multiple isolated projects, IDs, resume/switch examples, not falsely parallel. GEDek |
| P30 | V0.5 | ASCII project manager, human language requests. GEDek |
| P31 | V0.5 | PPSP snapshot in ASCII + JSON, real files, manifest/hashes where available. GEDek |
| P32 | V0.5 | Separate sanitized optional public audit from private source history; critic completeness, traceability, dry-run. GEDek |
| P33 | Hierdie versoek | Twee selfstandige uitgawes: Frontier 25,190 chars ≤30k; Light 14,845 chars ≤15k; dieselfde vereistefamilies. Getel voor publikasie |
| P34 | All versions | Not build a game during prompt design; show exact evidence/limits and never report simulated work as actual. GEDek |

## Kritikusbeoordeling voor publikasie
Kontrolelys:
- [x] Twee aparte, selfstandige promptvariante.
- [x] Aanvangsfrases/commands en startup inspection.
- [x] Duidelike modelteikens (Frontier vs small local), met local-first policy en geen false auto-detection.
- [x] Beginner-interview met konkrete vraagareas en conversational behavior.
- [x] 2D/2.5D/3D keusematrix en engine/library naamverwysings.
- [x] Original reference-game specs and asset/licensing/translation/mobile/offline requirements.
- [x] Workflow, roles, approvals, quality dimensions, tests, memory/audit, snapshots and multi-project.
- [x] Known unknowns remain explicit.
- [x] Public docs exclude private conversation text; only sanitized summary/ID and citations are included.
- [ ] Historical completeness of all V0.1–V0.4 wording: cannot be checked because full V0.1 and tail of V0.2 are unavailable.
- [x] Screenshots 1–3 visueel nagegaan; single-player V1/future multiplayer and ultra-violence details reflected in both prompts.
- [ ] Exact weights inside quality score rubrics: not recovered, thus left proposed.

**Reviewer conclusion:** The two drafts are materially more complete and traceable against the accessible approved source. They must be labeled a best-effort V0.6 reconstruction, not verbatim-complete historical copies. Do not remove these unresolved items in the published files.


## V0.7-aanvulling: gebruiksvoorbeelde en kompakte koppelvlak
- Gebruiker vereis letterlike voorbeeldinteraksies in beide modeluitgawes: herkenbare begin, keuse van spelsoort en dialoog vir iemand sonder rekenaarervaring.
- ASCII-/geformateerde teks is die basiskoppelvlak; klikbare grafika is voorkeur slegs wanneer die host dit werklik bied. Teksalternatief bly beskikbaar.
- Verstekterugvoer is kort: na elke stap toon STATUS en VOLGENDE aksie/vraag; ’n langer plan is op versoek beskikbaar. Die gebruiker kan ’n langer plan/verslag vra. Die ontwikkelingsfases, inhoudelike vrae, goedkeurings en toetsproses word nie daardeur verkort nie.
- Frontier-voorbeeldafdeling is ingevoeg ná die begeleide onderhoud en vóór tegnologiekeuse: “Voorbeeldgesprek: begin, kies en hou dit lig”. Light-voorbeeldafdeling: “Voorbeeldinteraksies (praktiese begin)”.
- Finale telling Frontier: 28525/30.000; Light: 14853/15.000 karakters.

## V0.7-aanvulling: Ouma Miems-geval oudit
- Frontier verwys na AUDIT_TRAIL.md as uitgebreide, leesbare oudit met historiese GameForge-ontwikkeling en beskikbare Ouma Miems-projekverslag.
- Ouma-geval is beperk tot die beskikbare finale ChatGPT-beurt: die oorspronklike aanhangsel is nie teruggegee nie. Oudit skei finale-assistentverslag, gebruiker se latere terugvertelling en onbekende besonderhede; dit beweer nie dat die oorspronklike lêer of toetse hier herhaal is nie.
- Persoonlike besonderhede is uit die publieke oudit weggelaat. Die oorspronklike klets/aanhangsel bly die private bron.


## V0.8-aanvulling: finale WebCanvas-aflewering
- Gebruiker het bevestig dat die GameForge-prompt gebruik is; ontevrede met die finale vorm omdat dit rou HTML-kode en kopieer/plak-/blaaierinstruksies aan die gebruiker gegee het.
- Nuwe verpligte grens vir beide uitgawes: ’n webspeletjie/-toepassing se finale produk is ’n oopmaakbare WebCanvas-toepassing, geskep deur die host se werklike WebCanvas/Canvas-app-API. Broncode kan intern die implementering wees; codeblock of HTML-lêer is nie ’n plaasvervanger vir die toepassing nie.
- Vaardigheid moet API-/tooltoegang inspekteer, artefak skep en voorbeskou, en laai/kerninteraksies nagaan. Finale antwoord lewer die artefak self, plus eenvoudige aflaai-/deelstappe wat ooreenstem met bevestigde koppelvlakfunksies. Geen knoppie, aflaai of deelvermoë word aangeneem nie.
- Indien API nie beskikbaar is, moet model die presiese hindernis noem en wag vir WebCanvas-toegang/host; moenie stilweg terugval na rou HTML of voltooiing beweer nie. Enkel-HTML-vereiste dui op interne implementering, nie die finale afleweringsformaat nie.


## V0.9-aanvulling: spelkeuses, MIDI, WebCanvas en herhaalde eindkeuse
- Gebruiker voeg opsionele lewens (bv. 3 of 5), top-10-tellings, koekie/cache-berging sonder blokkeer van die spel, opsionele creditskerm en vraag na speletjiemaker by.
- Hierdie kenmerke is nie universaal nie: vra per spel en moenie toepas as gebruiker dit nie kies nie. Plaaslike top-10 is beste poging; bergingsfout moet nie spelbegin of speel blokkeer nie. Geen globale/gesinkroniseerde ranglys sonder goedgekeurde backend nie.
- MIDI is ’n aparte, opsionele modulêre spesifikasie. Vallende waterdruppels met gekose MIDI-note is ’n gebruiker-voorbeeld; note, kartering, reëls en styl bly oop totdat gebruiker dit kies en host/blaaier se werklike MIDI-vermoë nagegaan is.
- Speelbare WebCanvas moet op gebruiker se mobiele/desktop browser-teiken ontwerp word: iPhone/iPad/Android, Windows/macOS/Linux waar toepaslik. Toets per beskikbare toestel; noem ander as ONGETOETS.
- Finale keuse ná tegniese werk: (1) open/speel WebCanvas, (2) genereer/wys volledige prompt, (3) albei. Herhaal na elke uitgevoerde keuse totdat gebruiker “stop, dankie” sê.
- Frontier promptlimiet is nou 60 000 karakters; Light 30 000. Voorbeeldprompts, gegenereerde promptvoorbeelde, spelkenmerke, MIDI en WebCanvas-reëls word in aparte Markdown-verwysingslêers gepubliseer.
- Oop punte word as vrae behou; geen MIDI-nootkaart, lewensstraf, naam/credits, punte of globale berging word uitgedink.


### V0.9-keusehek: tydsberekening
- Die volledige speletjie-prompt en tegniese ontwerp word eers afgehandel. Net voor finale speelbare WebCanvas-app geskep/gelewer word, vra: (1) bou/open/speel; (2) wys volledige prompt; (3) albei.
- Keuse 2 lewer die Markdown-prompt maar bou nie finale speletjie nie. Keuse 1/3 skep WebCanvas-artefak via API, verifieer en open dit. Herhaal na elke uitgevoerde keuse totdat gebruiker “stop, dankie” sê.
