# Numpad en aangepaste Lily58-print (route 2)

Status: 21 december 2026 (draaiknop op de helften §4b, draaiknop op het numpad §4c, bestelling JLCPCB §6b). Beide printen zijn gerouteerd, door de DRC en als Gerbers geëxporteerd; de Gerbers staan in `pcb/` (zie §6 en §8). Dit document is de repo-versie van het projectdocument `numpad-ontwerp.md` (versie 7).

## 1. Principe
- Het numpad heeft 20 toetsen (4 × 5, alles 1u, 19,05 mm, MX-hotswap) en een I/O-expander **MCP23017** op de print. Het heeft geen eigen controller.
- De expander scant de numpad-matrix en wordt door de controller van de helft uitgelezen over I2C.
- Verbinding: 4 draden — VCC, GND, SDA, SCL; dezelfde bus als de OLED. Pull-ups R1/R2 (4,7 kΩ) zitten al op elke helft.
- Adres: A0–A2 aan GND → 0x20 (OLED: 0x3C).
- Spanning: VCC van de helft (5 V of 3,3 V); MCP23017 werkt van 1,8 tot 5,5 V.
- Op de numpad-print: U1 MCP23017 (SOIC-28W), C1 100 nF, R1 10 kΩ (RESET naar VCC), 20 diodes (SOD-123), 20 MX-hotswap-voetjes (onderkant), J1/J2.
- **Pennen MCP23017 (voor de firmware):** rij 0 = pen 5 (GPB4), rij 1 = pen 4 (GPB3), rij 2 = pen 3 (GPB2), rij 3 = pen 2 (GPB1), rij 4 = pen 1 (GPB0); kolom 0–3 = pen 21–24 (GPA0–GPA3); 9 VCC; 10, 15, 16, 17 GND; 12 SCL; 13 SDA; 18 nRESET.
- Diodes: kathode (pad 1) aan de rij, toets aan de kolom (zelfde als de Lily58).
- De numpad-print is alleen voor MX en niet omkeerbaar. De 1,7 mm-gaten voor 5-pins switches zitten erin.

## 2. Firmware (QMK)
Custom matrix (`CUSTOM_MATRIX = lite`). Voorbeelden in de QMK-repo: `ktec/ergodone` (driver `mcp23018.c`), `ferris/0_2` (MCP23017 met herstel na I2C-fout), `nek_type_a`, `geistmaschine/macropod` (modulair: detecteert of de module is aangesloten en probeert na 2 s opnieuw).
Opzet: per helft 5 (MCU) + 5 (expander) rijen → `MATRIX_ROWS 20`, `MATRIX_COLS 6`. Beide helften dezelfde code; de helft zonder numpad slaat de expander over. Numpad-rijen twee keer in de keymap (links en rechts). Split blijft serieel over TRRS. Nog niet gebouwd of getest.

## 3. Connector
- Magnetische pogo-connector, 4 pennen, 2,54 mm, haaks. AliExpress, Qing-Tao Store, item 1005008736904631, variant **"4P With Ear Curved"**, ca. €1 per set. **3 sets** (2 nodig), uit dezelfde listing. **Nog niet besteld (21 dec 2026).**
- Geen maattekening. Footprint generiek: 4 pads op 2,54 mm, gat 1,0 mm. Na ontvangst opmeten; de behuizing gebruikt de parameter `conn_diepte` (zie [13-behuizing.md](13-behuizing.md)).
- Contactvlak-helft op elke toetsenbordhelft (J_NP), pennen-helft op het numpad (J1 links, J2 rechts). Penvolgorde van boven naar beneden: 1 GND, 2 SDA, 3 SCL, 4 VCC.
- Montagezijde (voor gelijke magneetpolariteit): J_NP aan de F.Cu-zijde van de Lily58-print (rechterhelft = bovenkant, linkerhelft = onderkant). Numpad: J1 bovenkant, J2 onderkant.

## 4. Wijzigingen op de Lily58 Pro-print
1. **Printrand aan de pinkkant 6 mm verbreed** (Edge.Cuts-punten met x ≥ 223 mm +6 mm; GND-vlakken mee). Langs de oude rand was geen plek voor 4 pads. Printmaat nu ca. 148,5 × 106,3 mm.
2. **J_NP** op KiCad (229,4; 81,75), ter hoogte van rij 1–2.
3. **Sporen** (0,25 mm, 45°, automatisch gerouteerd met `pcb/scripts/route_lily58.py`): VCC 120 mm, SDA 136 mm (4 via's), SCL 140 mm (5 via's), BAT+ 15 mm, RAW 58 mm. Via's 0,6/0,3 mm.
4. **Batterij, onbestukt**: J_BAT (JST-PH 2-pins) op (87; 78,5), SW_BAT (2 pads) op (87; 93). BAT+ → schakelaar → RAW (U1 pen 24).
5. **RGB**: J1 (LED) niet bestukken.
6. **Via's**: 115 × 0,6 mm, 34 × 0,5 mm rond de Pro Micro (besloten).
7. 58 gaatjes van 0,1 mm verwijderd; nulspoor en 3 stompjes opgeruimd. Logo's ongewijzigd.

## 4b. Draaiknop (EC11) op SW25 — 13 nov 2026
Besluit Harm: draaiknop op beide helften, **combinatie** met een toets (die plek is óf toets óf knop).
- Een hotswap-voet en een encoder passen niet samen op één plek van deze omkeerbare print: de hotswap-pads liggen aan beide kanten van de toets precies waar de encoderpennen komen. Doorgerekend over alle vier draaistanden en tot 0,85 mm verschuiving: minimaal 1,2 mm overlap.
- Daarom is SW25 (binnenste duimtoets, onder de Pro Micro) een **gesoldeerde MX-plek** geworden, omkeerbaar: 4 doorgemetalliseerde gaten ø1,5 mm (pad ø1,8). Hotswap-pads, Choc-gaten en de twee pootjesgaten voor 5-pins switches vervallen op die plek; middengat ø4 blijft. Een 5-pins switch past met afgeknipte pootjes.
- **ENC1** (EC11 met drukknop, maten Alps EC11E / KiCad-bibliotheek) op hetzelfde middelpunt, dus geen verschuiving voor plaat of behuizing:
  - A → F4 (Pro Micro pen 20), C → GND, B → F5 (pen 19);
  - S1/S2 → zelfde netten als de toets (D25 en col5): de drukknop zit op de matrixplek van SW25;
  - lipjes in sleuven zonder koper (2,6 × 1,5 mm); niet solderen, ze klemmen.
  - Speling tot de soldeergaten van de switch: 0,09 mm boven het KiCad-minimum.
- Omkeerbaar: bij de linkerhelft gaat de encoder aan de andere printzijde, 180° gedraaid. A en B wisselen dan; dat is één instelling in de firmware.
- Gemaakt met `pcb/scripts/encoder_lily58.py` (bouwt SW25 om, plaatst ENC1, ruimt oude sporen en via's op, routeert col5, D25-net, F4 en F5 opnieuw en controleert dat elk net één geheel is).
- **Solderen:** op elke helft óf een MX-switch óf een encoder in SW25, nooit beide.

## 4c. Draaiknop (EC11) op het numpad — 13 nov 2026, numpad v0.4
Besluit Harm: draaiknop in de bovenstrook; alle 20 toetsen blijven.
- **Bovenstrook 19 mm langer.** Print nu 96,2 × 132,75 mm (was 113,75). Toetsen, diodes, MCP23017, R1, C1, J1/J2, H3–H6 en alle bestaande sporen liggen op exact dezelfde plek; alleen de bovenrand, het GND-vlak en H1/H2 (nu op y = 22,975) zijn mee omhoog gegaan.
- **ENC1** (EC11 met drukknop, maten Alps EC11E, dezelfde pads als ENC1 op de Lily58) midden boven de MCP23017 op (88,575; 27,475), 90° gedraaid: A-C-B aan de onderkant, drukknop-pennen aan de bovenkant.
- **Aansluiting op vrije pennen van de MCP23017:**
  - A → GPA4 (pen 25), B → GPA5 (pen 26), drukknop S1 → GPA7 (pen 28); C en S2 → GND. GPA6 blijft vrij.
  - De drukknop zit **niet** in de matrix: een eigen ingang met interne pull-up (GPPU) in de MCP23017.
  - Sporen: A op F.Cu recht omhoog; B en de drukknop via een via 0,375 mm boven de pennenrij en dan op B.Cu.
- **Firmware:** QMK leest de draaiknop niet zelf uit via de expander. Nodig: eigen code die bij elke matrixscan GPIOA leest (zit al in dezelfde I2C-leesactie als de kolommen) en de stand van A/B omzet in stappen. Bij heel snel draaien kunnen stappen wegvallen; dat hangt af van de scansnelheid.
- **Controle zonder KiCad** (`pcb/scripts/afstand_controle.py`, eigen script): kleinste afstand nieuw koper tot ander koper 0,5 mm (de steek van de EC11-pennen zelf); tot de pennen van de MCP23017 0,62 mm (de steek van het IC); tot de rand > 1,4 mm. Alle drie netten zijn één geheel, zonder losse uiteinden.
- **KiCad (16 nov):** vlakken gevuld, DRC gedraaid, Gerbers gemaakt: `pcb/numpad/numpad_gerbers_v0.4.zip`. DRC (`numpad_DRC.rpt`): 0 niet-verbonden pads, 0 fouten in koper, gaten of afstanden. Eén melding "starved thermal": de GND-pen C van de encoder raakt op de onderlaag een los stukje vlak; de pen is via de bovenlaag gewoon met GND verbonden. Rest cosmetisch (silkscreen). De tekst "ENC1" is naast de knop gezet (stond over de printrand). De oude Gerbers heten `numpad_gerbers_v0.3_ZONDER_draaiknop.zip`; die niet bestellen.
- Behuizing (CadQuery, `behuizing.py`): mee verlengd, met een plaatuitsparing 14 × 14 voor de knop; buitenmaat 104,7 × 148,8 mm, 266 g aluminium.

![Bovenstrook numpad v0.4](../pcb/numpad/numpad_v04_bovenstrook.png)

## 5. DRC (KiCad 10, 12 nov 2026)
- **Lily58:** 0 niet-verbonden pads, 0 kortsluitingen, 0 kruisende sporen; geen nieuwe meldingen t.o.v. het originele ontwerp. De 17 afstandsmeldingen komen uit het origineel (13× 0,15–0,16 mm rond de Pro Micro, maakbaar bij PCBWay ≥ 0,127 mm).
- **Lily58 met encoder (13 nov):** 0 niet-verbonden pads, geen nieuwe koper-, gat- of afstandsfouten. Twee nieuwe meldingen "starved thermal": de GND-pen C van de encoder en GND van J_BAT sluiten op de bovenlaag met één spaak op het GND-vlak aan in plaats van twee (elektrisch in orde).
- **Numpad v0.3 (zonder draaiknop):** 0 niet-verbonden pads, 0 fouten in koper, gaten of afstanden. Alleen cosmetische meldingen.
- **Numpad v0.4 (met draaiknop, 16 nov):** 0 niet-verbonden pads, 0 fouten in koper, gaten of afstanden. Eén melding "starved thermal" (GND-pen C van de encoder, zie §4c), verder alleen cosmetische meldingen.

## 6. Gerbers
Per zip: F_Cu, B_Cu, F/B_Mask, F/B_Silkscreen, Edge_Cuts, PTH.drl, NPTH.drl (Protel-extensies, mm).
- Lily58: omtrek tot x = 231,46 mm. **Versie met encoder: 13 nov** (`pcb/lily58-pro/Lily58_Pro_gerbers.zip`). Gecontroleerd: 2 sleuven 2,6 × 1,5 (lipjes), 4 × ø1,5 (switch), 14 × ø1,0 (o.a. 5 encoderpennen); 2 pootjesgaten en 8 hotswap-gaten minder dan de versie van 12 nov.
- **Passingsproef Lily58 (24 nov):** `pcb/lily58-pro/Lily58_Pro_uit_gerbers.step` (gemaakt uit de Gerbers) 3D-geprint; een MX-switch past. Nog niet getest: EC11 op SW25 (pennen en sleuven) en de magnetische connector J_NP (gaten ø1,0 mm; connector nog niet besteld).
- Numpad **v0.4** (96,2 × 132,75 mm, met draaiknop): `pcb/numpad/numpad_gerbers_v0.4.zip` (16 nov). Gecontroleerd: 13 × ø1,0 (J1/J2 + 5 encoderpennen), 15 via's, 2 sleuven (lipjes), 6 × M3. De zip van v0.3 (`..._ZONDER_draaiknop.zip`) niet meer bestellen.

## 6b. Bestelling bij JLCPCB (21 dec 2026)
Besluit Harm: bestellen bij JLCPCB in plaats van PCBWay.
- **In het winkelmandje (21 dec):** `Lily58_Pro_gerbers.zip` (13 nov) en `numpad_gerbers_v0.4.zip` (16 nov), rechtstreeks uit deze repo geüpload. JLCPCB herkent 148,52 × 106,33 mm en 96,2 × 132,75 mm.
- **Instellingen, beide printen:** FR-4, 2 lagen, 1,6 mm, **zwart**, witte opdruk, **HASL loodvrij**, 1 oz koper, via's tented, min. via 0,3/(0,4/0,45) mm, "Remove Mark", volledige elektrische test (flying probe), **5 stuks**. Levertijd 3 dagen (zwart +1 dag). Prijs $13,20 (Lily58) en $11,60 (numpad), verzending ca. $22 (DHL).
- **Controle tegen de JLCPCB-regels** (min. spoor/afstand 0,127 mm, via ≥ 0,3/0,5 mm, koperring PTH ≥ 0,13 mm, doorgemetalliseerde sleuf ≥ 0,5 mm, sleuf zonder koper ≥ 1,0 mm, gat-tot-gat verschillende netten ≥ 0,5 mm):
  - Numpad: alles binnen de regels.
  - Lily58, **bewust geaccepteerd risico:** SDA-via (96,05; 67,81) en GND-via (96,7; 67,8), beide 0,5/0,3 mm, liggen 0,35 mm uit elkaar (gat tot gat; regel 0,5 mm). Koperafstand 0,15 mm (binnen 0,127). Ergste geval: kortsluiting SDA–GND op een print; de elektrische test vindt dat normaal. Gevolg op die helft: OLED en numpad werken niet, toetsen en verbinding met de andere helft wel; geen schade (pull-up 4,7 kΩ, ca. 1 mA). Oplossing: reserveprint (5 printen voor 2 helften). Bij PCBWay was dit binnen de regels (via's ≥ 0,28 mm).
  - Lily58, klein: montagegaten TH3–TH7 (ø4,7 mm) hebben een koperring van 0,1 mm (regel 0,13 mm). Uit het originele ontwerp, alleen mechanisch; niets aan gedaan.
- **TRRS-bus:** de print heeft de footprint MJ-4PP-9. Besluit Harm (21 dec): de PJ-320A proberen (penafstand wijkt ca. 0,2 mm af; zo nodig pootjes iets bijbuigen).
- **Nog open:** magnetische connector (gaten ø1,0 mm) pas na levering te controleren; de connector is nog niet besteld (21 dec).

## 7. Scripts in deze repo (`pcb/scripts/`)
| Script | Doet |
|---|---|
| `gen_numpad.py` | Maakt `numpad.kicad_pcb` compleet (footprints, sporen, GND-vlakken); sinds v0.4 met draaiknop (parameter `ENC`, 0 = zonder). Gebruik: `python3 gen_numpad.py <Lily58_Pro.kicad_pcb> <uitvoer>` (de Lily58-print levert de switch- en diode-footprints). |
| `mod_lily58.py` | Plaatst J_NP, J_BAT, SW_BAT; verwijdert 0,1 mm-gaatjes en stompjes. |
| `route_lily58.py` | Verbreedt de rand, zoekt een plek voor J_NP en routeert VCC/SDA/SCL/BAT+/RAW. |
| `afstand_controle.py` | Snelle afstandscontrole van gekozen netten zonder KiCad (geen vervanging van de DRC). |
| `encoder_lily58.py` | Draaiknop: SW25 als gesoldeerde MX-plek, ENC1 erbij, opnieuw routeren (gebruikt de router uit `route_lily58.py`). |
| `gerber_naar_step.py` | STEP uit de Gerbers: printrand × 1,6 mm met alle gaten en sleuven; koper en opdruk optioneel. Resultaat Lily58: `pcb/lily58-pro/Lily58_Pro_uit_gerbers.step` (23 nov), past exact op de printrand van de behuizing, geen overlap met bak, plaat of kap. |

## 8. Bestanden
KiCad-bestanden, DRC-rapporten en Gerber-zips staan sinds 13 nov in [`pcb/`](../pcb) (zie `pcb/README.md`).

## Volgende stappen
1. Bestelling bij JLCPCB afrekenen (staat klaar in het winkelmandje, zie §6b).
2. EC11-encoders bestellen (3 stuks: 2 helften + numpad; met drukknop, as 20 mm) en knoppen ø ≤ 19 mm.
3. Firmware: QMK-keyboard met custom matrix voor de MCP23017.
