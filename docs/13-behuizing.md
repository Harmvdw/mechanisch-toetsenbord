# Behuizing — prototype v0.1

Status: 12 november 2026. Eerste model van de behuizing voor de **rechterhelft** en het **numpad**, gemaakt als parametrisch CadQuery-script omdat Fusion op dat moment niet bereikbaar was. Het is bedoeld voor een 3D-print-prototype (E20b) en als basis voor het Fusion-ontwerp. De linkerhelft is het spiegelbeeld en volgt later.

Bestanden:
- Model: [`behuizing/behuizing.py`](../behuizing/behuizing.py) — alle maten staan bovenaan als parameters.
- Export: `behuizing/export/*.step` (importeren in Fusion) en `*.stl` (3D-printen).
- Controle: [`behuizing/afbeeldingen/`](../behuizing/afbeeldingen) (doorsneden en 3D-aanzichten).

Opnieuw maken: `pip install cadquery trimesh matplotlib`, dan `python3 behuizing/behuizing.py`.

## Keuzes (Harm, 12 nov)
- Vlak (geen typhoek); later eventueel klapvoetjes.
- OLED achter een venster in een gesloten kap.
- Stevig: dikke wand en bodem.
- Eerst één helft en het numpad.

## Opbouw
| Deel | Wat |
|---|---|
| **Bak** | Bodem 4 mm, wand 7 mm (pinkkant 5,94 mm, zie connector), open bovenkant. Steunbussen ø5 mm met M2-tapgat onder TH1/TH2 (printgaten ø2,4). Op TH3–TH7 (printgaten ø4,7) een **pen ø4,4 van de bodem door de print tot onder de plaat**, zonder schroef (21 dec, zie hieronder). 8 × M3-tapgat in de wandbovenkant. 4 verdiepingen ø10 × 1 mm voor rubbervoetjes. |
| **Plaat** | 1,5 mm, volle buitenmaat (ligt op de wand, "sandwich"). 29 uitsparingen 14 × 14 mm, één 30° gedraaid. Opening boven Pro Micro en OLED; doorvoer ø4,5 voor 2 afstandsbussen. |
| **Kap** (helft) | Dak 2 mm, 10 mm boven de plaat, over Pro Micro, OLED en TRRS. Wanden alleen aan de buitenkant (links en boven); de binnenkant is open omdat de keycap van kolom 1 maar 1,4 mm van de Pro Micro zit. OLED-venster 9 × 26 mm. Gat ø2 in het dak boven de resetknop. Gedragen door 2 afstandsbussen M2 × 13 mm op TH1/TH2 (zoals de originele Lily58-OLED-kap) en één M3-schroef in de wand. |

Hoogtes (z = 0 onderkant bak): bodem 0–4, print 7,5–9,1 (3,5 mm vrij eronder voor hotswap-voetjes), wand tot 12,6, plaat 12,6–14,1 (MX-norm: 5,0 mm boven de print), kap tot 24,1.

## Maten en gewicht (aluminium 2,70 g/cm³)
| | Buitenmaat | Gewicht |
|---|---|---|
| Helft rechts (bak + plaat + kap) | 163,5 × 122,3 × 14,1 mm (kap tot 24,1) | 329 g |
| Numpad (bak + plaat), v0.4 met draaiknop | 104,7 × 148,8 × 14,1 mm | 266 g |

Beide onder de 600 g van W11. Schroeven, switches en print niet meegerekend.

## Uitsparingen
- **USB-C** (Pro Micro): 12 mm breed, z 9,6–21,1, in bak, plaat en kap.
- **TRRS**: 8 mm breed, z 8,1–16,1.
- **Reset**: gat ø2 in het dak van de kap, recht boven de knop (master −73,6; −21,49). De knop (TVBP06, 6 × 3,5 mm, 2 pootjes) wordt van boven ingedrukt; het knopje zit 8,7 mm onder het dak. Indrukken met een drukpen van ca. ø1,5 × 9 mm of een paperclip. Het gat ø3,5 in de linkerwand (aanname uit v0.1: van opzij indrukken) is vervallen, zie [`resetknop_waarom_dakgat.png`](../behuizing/afbeeldingen/resetknop_waarom_dakgat.png). Besluit Harm, 21 dec.
- **Connector**: sleuf 25 × 8 mm door de wand ter hoogte van J_NP (helft) en J1/J2 (numpad).

## Connector en wanddikte
Het contactvlak van de magnetische connector moet gelijk liggen met de buitenwand, anders sluiten numpad en helft niet aan. De wanddikte aan de connectorkant volgt daarom uit de parameter **`conn_diepte`** (afstand pennenrij tot contactvlak), nu geschat op **9,0 mm**:
- helft, pinkkant: 9,0 − 2,06 (pennen tot printrand) − 1,0 (spleet) = **5,94 mm** wand;
- numpad, zijkanten: 9,0 − 4,73 − 1,0 = **3,27 mm** wand. Daarom zitten de M3-schroeven van het numpad alleen in de voor- en achterwand.

**Na levering van de connectoren opmeten en `conn_diepte` aanpassen** (nog niet besteld, 21 dec). Is de werkelijke diepte kleiner dan ca. 6,1 mm, dan past het niet bij het numpad en moet de numpad-print anders.

## Aannames en open punten
1. Hoogte van Pro Micro en OLED: geschat (OLED-bovenkant ca. 11,5 mm boven de print). Bepaalt kaphoogte en USB-sleuf. Opmeten bij het prototype.
2. Positie van de OLED-module: staand boven de Pro Micro, header onderaan (zoals Lily58). Venster daarop afgestemd.
3. De plaat ligt bovenop de wand; de naad is aan de zijkant zichtbaar. Alternatief later: plaat verzonken in een sponning.
4. De bovenkant van de kap is niet afgerond (afronding mislukte in CadQuery); in Fusion afronden.
5. Linkerhelft (spiegelen), klapvoetjes/tenting (W3), polssteun (W2) nog niet.
6. Fusion: gedaan op 12 nov voor beide helften, zie [14-behuizing-fusion.md](14-behuizing-fusion.md). Numpad nog niet.
7. Plaat: tussen de USB- en TRRS-uitsparing blijft in dit model een los stukje plaat staan (37 mm³). In Fusion opgelost met één sleuf; `behuizing.py` is niet aangepast.

## TH3–TH7: pennen in plaats van steunbussen (21 dec 2026, akkoord Harm)
De printgaten TH3–TH7 zijn ø4,7 mm met een koperring van 0,1 mm. In de originele Lily58 gaan daar afstandsbussen dóór de print heen; de print wordt niet geklemd. Gemeten in `Lily58_Pro.kicad_pcb` (afstand gatmidden tot rand van het dichtstbijzijnde koperpad):

| Gat | Bovenkant (F) | Onderkant (B) |
|---|---|---|
| TH3 | 2,66 (SW8) | 3,10 (D8) |
| TH4 | 4,70 | 3,30 (SW6) |
| TH5 | 2,71 (SW20) | 3,10 (D20) |
| TH6 | 4,80 | 3,40 (SW18) |
| TH7 | 3,03 (SW26) | 3,33 (SW26) |

- Een aluminium steunbus van ø7 onder de print (r 3,5) raakt aan de onderkant pads → kortsluiting met de behuizing. Een metalen M2-sluitring van ø6 erop raakt bij TH3 en TH5 een pad.
- De oude steunbus ø5 laat bij de linkerhelft (print gespiegeld, F-zijde onder) bij TH3 maar 0,16 mm over.
- Daarom nu een **pen ø4,4** (parameter `pen_d`) van de bodem tot de onderkant van de plaat (z 4,0–12,6), zonder schroef en zonder sluitring. Speling in het printgat 0,15 mm. Afstand tot koperpads minstens 0,46 mm aan beide kanten, tot switchhuis en plaatuitsparing (14 × 14) minstens 0,7 mm. De pennen ondersteunen de plaat in het midden; de print hangt aan de switches, zoals gebruikelijk bij hotswap met een plaat. TH1/TH2 houden de steunbus ø5 met M2.
- Gevolg stuklijst: de 10 × M2×6 met sluitring op TH3–TH7 vervallen.
- Controle na de wijziging: bak +432,9 mm³ (pennen +653,8, bussen −308,4, resetgat dicht +67,3, tapgaten dicht +20,1), kap −6,3 mm³ (gat ø2), plaat en numpad ongewijzigd; 0 overlap tussen print (`pcb/lily58-pro/Lily58_Pro_uit_gerbers.step`) en bak, plaat en kap; 0 overlap bak–plaat.
- Numpad nagekeken: koperpads liggen minstens 6,8 mm van de M3-gaten H1–H6, dus steunbus ø6 en M3-kop zijn daar in orde.

## Controle uitgevoerd
- Doorsneden op printhoogte en plaathoogte naast de printrand, componentposities (uit KiCad) en de footprint van Pro Micro en OLED gelegd: geen botsingen, kap valt 0,5 mm voor de keycap van kolom 1 en 1 mm voor de bovenste duimtoets.
- Eerste versie had een rechterwand aan de kap die de keycap raakte en USB/TRRS-uitsparingen die het dak openzaagden; beide opgelost.
