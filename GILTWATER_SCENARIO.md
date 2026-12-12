# Giltwater Crossing — eight-turn introductory campaign

This is a complete two-player scenario for [Pressure and Proof](RULES.md). The Coalition player controls Aurelia and the Pelagic League; the Accord player controls Veyr and Ordan. The Coalition has initiative on turns 1, 3, 5, and 7. The Accord has initiative on turns 2, 4, 6, and 8.

## S1. Map and counters

Draw or print a 12-column by 8-row hex grid, A–L west to east and 01–08 north to south. Use the axial adjacency in rule 2.1. All unlisted hexes are Clear. Put the following features on the map; a hex with a site uses the terrain listed in the terrain table unless otherwise stated.

| Terrain | Hexes |
|---|---|
| Woods | E02, E05, H01, H05, I07, J02 |
| Hills | H04, I04, J04, H08, I08 |
| Marsh | E08, F08, G08 |
| Town | C03, D03, D06, H03, I03, I06, J06, K03 |
| City | K05 |
| Fort | G03, G06 |

**Giltwater River:** every adjacent side between column F and column G is a river: `Frr–Grr` for rows 01–08, and `Frr–G(r−1)` for rows 02–08. Bridges are `F03–G03` and `F06–G06`; fords are `F02–G02` and `F07–G07`. There is no river elsewhere. Mark the bridges intact at setup.

**Rail and road:** consecutive hexes on each line below share both an intact rail edge and a road edge. The two long east-west lines are separate except for the listed connectors. All rail is controlled by its setup side until converted after capture.

- North line: A03–B03–C03–D03–E03–F03–G03–H03–I03–J03–K03–L03.
- South line: A06–B06–C06–D06–E06–F06–G06–H06–I06–J06–K06–L06.
- West connector: D03–D04–D05–D06.
- East connector: I03–I04–I05–I06.
- Western port spur: A03–A04.
- Eastern port spur: L06–L05–K05–J05–J06. (Read this as four consecutive edges; L05 and K05 are adjacent under rule 2.1.)

**Control at setup:** Coalition controls columns A–F. Accord controls G–L. The river is the frontier. Home-edge rail entries are A03 and A06 for the Coalition, L03 and L06 for the Accord. A rail line's ownership changes only by rule 4.3, not merely because a friendly unit passes through.

**Sea zones:** `Outer Sea ↔ Narrows ↔ Gilt Bay`; only adjacent arrows permit movement. Coalition port A04 connects to Gilt Bay. Accord port L05 connects to Narrows. An enemy surface fleet on Sea Control in the port's zone blocks its delivery. For airship range, distance from Coalition hangar C03 to Outer/Narrows/Bay is 8/6/3; from Accord hangar K05 it is 8/3/6. No ground movement connects sea zones.

**Weather:** make eight face-down chits: 3 Clear, 2 Rain, 2 Wind, 1 Storm. Shuffle once; draw one in turn order. Both sides may buy Forecast before it is revealed. Discard revealed chits; do not reshuffle during the scenario.

## S2. Sites, resources, and initial condition

| Side | Site | Hex | Output and notes |
|---|---|---|---|
| Coalition | Home industry | off-map | 6 Steam each Production; cannot be captured in this scenario |
| Coalition | Coal seam | B06 | 2 Steam |
| Coalition | Pump station | D05 | 1 Steam; rule 15.1 applies |
| Coalition | Works | B03 | 1 Steam or replacement work under rule 15.1 |
| Coalition | Engine House | C03 | 3 C Compute; also a hangar, capacity 2 |
| Coalition | Port | A04 | Receives Coalition convoys; port depot capacity 4 |
| Coalition | Depots | D03, D06 | Capacity 8 each |
| Accord | Home industry | off-map | 6 Steam each Production; cannot be captured |
| Accord | Coal seam | J06 | 2 Steam |
| Accord | Pump station | K06 | 1 Steam |
| Accord | Works | K03 | 1 Steam or replacement work |
| Accord | Engine House | K05 | 3 C Compute; also a hangar, capacity 2 |
| Accord | Port | L05 | Naval repair and a port depot, capacity 4 |
| Accord | Depots | I03, I06 | Capacity 8 each |

Both sides begin with **10 Steam in stock**, **0 MD**, intact sites, intact rails, no damaged airships, and one off-map national Bureau producing **1 B Compute per turn**. Each side has one field engine producing **2 F Compute per turn** at the listed setup hex. The Scenario produces at most 10 Steam per side at the first Production phase, so each begins turn 1 with 20 Steam, the stockpile cap; to avoid a soft first turn, **skip Production on turn 1**. The first normal Production is turn 2. Convoy cargo arrives in the Production phase after the convoy reaches port.

The two forts, G03 and G06, begin at Entrenchment level 2. Other hexes begin unentrenched. Each side has two dummy ground contacts, placed in its controlled territory at least two hexes from the river; record their starting positions privately.

## S3. Ground setup

Every listed combat unit begins at two steps and Ready. Use its ID as its contact number. `A–D–M` are attack, defense, and movement. Staff is the HQ staff rating; field engines have no combat strength. A HQ can stack with a depot or field engine without consuming step capacity.

### Coalition

| ID | Type | A–D–M | Hex | Notes |
|---|---|---|---|---|
| C-HN | HQ | — | D03 | Staff 2 |
| C-HS | HQ | — | D06 | Staff 1 |
| C-1 | Infantry | 3–3–3 | E03 | North column |
| C-2 | Infantry | 3–3–3 | E04 | North column |
| C-3 | Infantry | 3–3–3 | E06 | South column |
| C-4 | Infantry | 3–3–3 | E07 | South column |
| C-E1 | Engineer | 2–3–3 | F03 | Bridge force |
| C-E2 | Engineer | 2–3–3 | F06 | Bridge force |
| C-A1 | Artillery | 1–2–2 | D03 | Support +2 |
| C-A2 | Artillery | 1–2–2 | D06 | Support +2 |
| C-T1 | Armor | 3–2–4 | E03 | Powered |
| C-T2 | Armor | 3–2–4 | E06 | Powered |
| C-C1 | Cavalry | 2–2–5 | E01 | Recon screen |
| C-FE | Field engine | — | D03 | 2 F Compute |

### Accord

| ID | Type | A–D–M | Hex | Notes |
|---|---|---|---|---|
| V-HN | HQ | — | I03 | Staff 2 |
| V-HS | HQ | — | I06 | Staff 1 |
| V-1 | Infantry | 3–4–3 | G03 | North fort |
| V-2 | Infantry | 3–4–3 | G06 | South fort |
| V-3 | Infantry | 3–3–3 | H02 | North reserve |
| V-4 | Infantry | 3–3–3 | H07 | South reserve |
| V-E1 | Engineer | 2–3–3 | G04 | River works |
| V-A1 | Artillery | 1–2–2 | H03 | Support +2 |
| V-A2 | Artillery | 1–2–2 | H06 | Support +2 |
| V-T1 | Armor | 3–2–4 | H06 | Powered |
| V-L1 | Landship | 4–4–2 | I06 | Heavy armor |
| V-C1 | Cavalry | 2–2–5 | J01 | Mobile reserve |
| V-R1 | Armored train | 2–3–8 | J03 | Rail only; support +2 |
| V-FE | Field engine | — | H03 | 2 F Compute |

The setup positions may be kept hidden behind generic contact backs. Place HQ, depot, and site markers openly. At setup each player secretly assigns its units to HQs and depots within rule limits. Turn 1 orders are chosen normally.

## S4. Air and naval setup

**Coalition airships at C03:** one two-step Scout `C-Z1` and one two-step Heavy `C-Z2`. **Accord airships at K05:** one two-step Scout `V-Z1` and one two-step Heavy `V-Z2`.

**Coalition navy:** Pelagic surface squadron `P-F1` (F3, two steps) begins in Gilt Bay on Sea Control, and escort `P-E1` (F1, ASW 2, two steps) begins in Outer Sea attached to Convoy C1. **Accord navy:** Veyr squadron `V-F1` (F2, two steps) begins in Narrows on Sea Control. Ordan U-boats `O-U1` and `O-U2` (U1 each, two steps) begin secretly in Narrows and Outer Sea respectively. Write those positions privately; show only the number of available U-boats to the Coalition.

**Convoys:** C1 begins in Outer Sea at the start of turn 1 with two cargo boxes. C2 enters Outer Sea at the start of turn 4 with two cargo boxes and a second escort `P-E2` (F1, ASW 1, two steps). Each convoy advances one zone toward A04 in its Sea phase unless the Coalition orders it to wait; reaching Gilt Bay delivers surviving cargo at the next Production phase if not blockaded. An escort moves with its assigned convoy and pays 1 Steam per turn. A squadron or U-boat must pay 1 Steam if it operates away from port. There are no mines at setup.

## S5. Scenario-specific clarifications

1. The Coalition may use the A04 port as a supply depot with capacity 4. The Accord may use L05 similarly. A convoy carrying zero boxes is destroyed and its escort becomes an independent group in the same sea zone.
2. A heavy airship's sea mission can reach a listed zone only if its listed distance is at or under its current radius. Wind and surge adjust that radius before launch. A Scout in Wind can reach at most 6.
3. The Accord has one unplaced **AA marker**. Place it secretly at setup in G03, G06, K05, or L05; reveal it when an enemy airship targets that hex. It remains there all game unless the site is captured.
4. A Coalition engineer capturing the eastern rail must convert its own hex in Recovery before a rail batch or central Compute path can use that captured section. Conversion of one hex converts only its rail edges to already converted adjacent hexes. The bridge itself becomes usable by Coalition rail after both end hexes are friendly and converted; F03 and F06 start friendly, so converting G03 or G06 suffices.
5. Neither side can create new units except replacements. There are no scenario raiders, but an airship may deliver a Supply Drop. Use rule 13.2 Raider Lift only if an agreed campaign adds raider counters.

## S6. Victory

Check at the end of turn 8. Score **Coalition Campaign Points (CCP)**:

| Condition at end of turn 8 or accumulated during play | CCP |
|---|---:|
| Coalition controls G03 | +4 |
| Coalition controls G06 | +4 |
| Coalition controls J06 coal seam | +3 |
| Coalition controls K05 Engine House | +5 |
| Each Coalition convoy cargo box delivered to A04 | +1 |
| Each Coalition convoy cargo box sunk or captured | −1 |
| Each full two Coalition ground steps eliminated | −1 |
| Each full two Accord ground steps eliminated | +1 |

**9 or more CCP:** Coalition victory. **6–8 CCP:** contested armistice. **5 or fewer CCP:** Accord victory. Control means a friendly ground unit occupied the hex through the last Recovery phase; an empty hex retains its last controller. If K05 and either bridge fort are Coalition-controlled at the end of any Recovery phase from turn 6 onward, the Coalition wins immediately. If both Coalition HQs are eliminated, the Accord wins immediately. No other automatic victory applies.

This scoring makes the bridges, coal, convoy route, and losses relevant without requiring a full political campaign. Record cargo delivered and sunk and total ground steps eliminated on the play aid. Ignore initial casualties restored by replacements when counting eliminated steps: each loss is counted when it occurs.

## S7. First-turn example

Assuming Clear weather, the Coalition begins with 10 Steam because turn 1 Production is skipped. It assigns C-HN to Advance and C-HS to Hold. C-FE spends its two F Compute on a Formal Plan against G03/G02 for turn 2; C03 Engine House spends one C on Recon at G03 and one C on Fire Solution for C-A1 against G03. C-Z1 reconnoiters G03 for 1 Steam, and C-T1 moves for 1 Steam. The Coalition can attack immediately if it pays 1 Steam for the attack, but the written Formal Plan gives no benefit until turn 2. The Accord can hold V-HN on Reserve and commit V-3 into G03 when attacked if its one-hex move and stacking permit it. The example shows intended timing; it is not a suggested optimal opening.
