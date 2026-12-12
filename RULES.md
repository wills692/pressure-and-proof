# Pressure and Proof — core rules, version 0.1

Read the [scenario](GILTWATER_SCENARIO.md) alongside these rules. It supplies the map, force roster, starting stocks, and any scenario exceptions. **May** is optional; **must** is mandatory. Fractions round down unless a rule says otherwise. A die is a six-sided die (d6).

## 1. Components and scale

1.1. One hex is 10 km, one turn is one day, and one ground counter is normally a brigade. A counter has two steps unless marked otherwise. Use a hex map, unit counters or numbered slips, two dice, paper for secret orders, and markers for disruption, entrenchment, damage, plans, Steam, and Maintenance Debt (MD). One die suffices if rolled in sequence.

1.2. The sea map is a network of named zones. A sea zone is an operational area, not a 10 km hex. Sea and land share the turn and Steam economy.

1.3. A unit's printed values are **attack–defense–movement**, followed by type and any special rating. At one step, subtract 1 from attack and defense, minimum 1. A disrupted unit halves both current combat values, rounding down, and cannot attack, support, or exploit. Disruption is a state, not a step loss. Headquarters, depots, field engines, hangars, and industry sites have no combat value; if an enemy ground unit enters their hex, capture or destroy them as stated below.

1.4. Each unit may have only one of these markers: Ready or Disrupted. Each hex may also have one or two Entrenchment levels, independent of its units. Airships, submarines, and fleets have two steps; their ratings do not decrease at one step, but their special limitations do.

## 2. Map, terrain, and control

2.1. Hex coordinates use columns A onward and rows 01 onward. A hex is adjacent to `(q+1,r)`, `(q-1,r)`, `(q,r+1)`, `(q,r-1)`, `(q+1,r-1)`, and `(q-1,r+1)` when those hexes exist. Distance is the minimum adjacent-hex moves between two hexes. Terrain lists in the scenario replace the otherwise clear terrain. Features on a hexside apply when crossing that side.

2.2. Ground movement cost and combat effects are below. A road connecting both hex centers sets the cost to 1 MP for foot, cavalry, engineer, and armor, but never cancels a river surcharge unless a bridge is printed. A rail edge also carries a road. Terrain defense modifiers apply once for the defender's hex, not for every attacking unit.

| Terrain | Foot / cavalry MP | Armor MP | Attack die modifier |
|---|---:|---:|---:|
| Clear | 1 | 1 | 0 |
| Woods or hills | 2 | 3 | −1 |
| Marsh | 3 | Prohibited | −2 |
| Town | 2 | 2 | −1 |
| City or fort | 2 | 2 | −2 |
| River hexside | +2 | Bridge only | −1 if attacker crosses without bridge |

2.3. A printed bridge cancels the river MP and attack modifier. A ford cancels the armor prohibition and sets river cost to +1 MP, but retains the −1 attack modifier. A destroyed bridge is treated as an ordinary river until repaired. Heavy landships may cross only intact bridges.

2.4. Ready infantry, cavalry, engineers, and armor project a zone of control (ZOC) into adjacent land hexes. Disrupted units, artillery, raiders, and headquarters do not. A ZOC does not extend across an unbridged river, into prohibited terrain for that unit, or across open sea. Friendly units cancel enemy ZOC only for tracing supply through their occupied hex, never for movement or retreat.

2.5. Entering an enemy ZOC ends movement. Leaving one costs +1 MP. A unit may not move directly from one enemy ZOC into another during normal movement. Entering an enemy-occupied hex requires combat or a permitted retreat/advance; normal movement cannot do so.

2.6. A hex holds at most **six ground-unit steps**, plus one headquarters, one depot, and one field engine. Airships remain at hangars off-map between sorties. Opposing ground units cannot share a hex. Stacking is checked after each move, retreat, and advance; excess retreating steps are eliminated by their owner.

2.7. A noncombat counter never stops an enemy ground unit entering its hex. The entrant captures a depot or site and removes an enemy field engine. A HQ must retreat with a friendly combat unit after a lost combat; if no friendly combat unit remains in its hex, it must immediately retreat one legal hex toward a friendly depot or is captured and removed. An airship at a captured hangar is destroyed unless it has already flown a mission that turn; a returning airship without a friendly hangar within its radius is destroyed. An empty hex retains its last controller until an enemy ground unit enters it. Captured depots require a friendly engineer to spend one Recovery phase converting them before use; captured Engine Houses follow rules 7.1 and 16.1.

## 3. Sequence of play

3.1. Repeat these phases each turn. The scenario names the first initiative player; initiative alternates by turn. Initiative moves and resolves combat first. Both players can inspect public tracks at any time.

1. **Production:** add Steam from functioning sources, up to stockpile limit 20. Apply convoy deliveries from the previous turn. Restore rail batch allowance.
2. **Forecast purchase:** each side secretly commits 0 or 1 eligible Compute to forecast. Shuffle/draw the top weather card; buyers privately inspect it. Return it face down. Unspent Compute is allocated in step 3.
3. **Orders and allocation:** simultaneously record HQ orders, depot assignments, air and naval missions, all remaining Compute uses, and any formal plan for next turn. Assign actual engine tokens to uses. Reveal orders only when their effect occurs. Unspent Compute expires at turn end.
4. **Weather:** reveal the card. A forecast buyer may cancel or retarget one airship mission; a canceled mission costs no Steam. All other orders remain locked. Apply weather.
5. **Supply and signals:** resolve Relay and Supply Drop airship missions, then trace supply and check depot throughput. Execute paid signal order changes and ground-observer Compute reconnaissance. Compute reconnaissance assigned to an airship resolves with that airship's later mission. Mark units In Supply or Out of Supply for this turn.
6. **Sea operations:** resolve sea-targeted airship missions, move naval units and convoys, then resolve mines, patrols, submarine attacks, and surface combat. Delivered cargo is credited at the next Production phase.
7. **Ground and air operations:** initiative player performs rail movement, ground movement, and remaining air missions; second player does the same. An air reconnaissance marker persists through both combat phases. An airship that flew in step 5 or 6 does not fly again.
8. **Combat:** initiative player declares and resolves each attack in an order of choice; second player does likewise. Defensive reserves move when their combat is declared. Resolve retreats and advances immediately.
9. **Recovery:** engineers work, units rally, replacements and repairs occur, Out of Supply attrition applies, MD is tested, and victory is checked. Remove temporary markers and return surviving airships to their hangars.

3.2. A resource cost is paid when its action occurs, except committed Compute and forecast, which are spent when allocated. An unaffordable action is canceled; its other committed resources are not refunded. Players may record conditional priorities for scarce Steam, but cannot spend beyond the current stock.

## 4. Movement and rail

4.1. Printed MP are daily movement allowances. An In Supply unit under an **Advance** HQ may spend full MP; under **Hold** it may spend half, rounding up; under **Reserve** it does not move in its own movement phase. An Out of Command unit may move one hex, cannot rail move, and cannot attack. Disrupted units have half MP, rounding up. Out of Supply units have half MP, rounding up; apply both halves if both conditions hold, minimum 1 MP.

4.2. Infantry and engineers may always move on foot. Cavalry cannot enter marsh except by road. Artillery cannot cross an unbridged river. Armor and landships require an In Supply state and 1 Steam per counter each turn they move, attack, or defend with full values; pay once for the turn. If not powered they cannot move or attack and defend at half value, rounding down. Armor cannot enter marsh. A landship cannot enter woods or hills except on a road and requires an engineer in its own or an adjacent hex to leave a road.

4.3. Each side has **two rail batches per turn** unless changed by Compute or damage. A batch costs 1 Steam and moves up to two ground counters, or one landship, up to six connected friendly rail edges. HQ, depot, or field-engine counters may ride as one counter. Embark and disembark at rail hexes outside enemy ZOC; units cannot move otherwise in that turn. Artillery and armor may rail without paying their normal operating Steam. A rail line is friendly if it links to the side's home-edge entry through hexes free of enemy units and unconverted captured track. Enemy ZOC blocks rail movement but not a link through a friendly-occupied hex. Captured rail becomes friendly after an engineer spends a Recovery phase in that hex. A damaged rail edge cannot be used until repaired.

4.4. An armored train is a rail-only combat counter. It pays 1 Steam to move or fight; it moves one batch by itself, up to eight rail edges, and may give artillery support from its own or an adjacent rail hex. It cannot leave rail, enter enemy ZOC by rail, or exploit.

## 5. Headquarters, orders, and plans

5.1. A HQ commands friendly units that begin the turn within three hexes of it, tracing through land hexes not enemy occupied and not across an unbridged river. Assign each unit to at most one HQ in the order record. A HQ reduced by capture is removed; a replacement arrives at a home-edge rail entry two turns later at cost 2 Steam.

5.2. Every HQ has one order: **Advance**, **Hold**, or **Reserve**. Advance permits full movement and attacks. Hold permits half movement, defensive artillery, and entrenchment. Reserve holds units in place until a friendly defense within two hexes of the HQ is declared; then the HQ may move one assigned Ready ground unit one hex into the defending hex, respecting terrain and stacking, once per enemy combat phase. The reserve must not cross a river without a bridge. It contributes defense normally. A Reserve HQ may react even after its own side's movement phase.

5.3. An unassigned or out-of-range unit is Out of Command. It may defend normally, but cannot receive offensive artillery support, use rail, or exploit. A HQ itself has 4 MP, moves under its own order, and cannot enter enemy ZOC voluntarily.

5.4. A **Signal** Compute use changes one HQ order after weather and before movement. Without it, a player may attempt one emergency change per turn: roll d6; 5+ succeeds, with +1 for a staff-quality-2 HQ. Failure leaves the original order and disrupts the HQ's field engine if stacked with it. This is the only routine order-change die.

5.5. A **Formal Plan** costs 2 Compute during Orders. Name one HQ and a target hex plus one adjacent target hex, write them secretly, and place a sealed plan marker. Next turn that HQ must begin under Advance. One attack against either named hex gets +1 combat die modifier and may use one extra artillery support unit beyond the normal two. The plan expires after that attack or at turn end. If the HQ changes order, loses its link to the engine that prepared the plan, or either target is friendly before the turn begins, the plan fails. A field-engine plan does not require a telegraph link, but its engine must remain within three hexes of that HQ at the start of the planned turn. A central plan reveals its two target hexes to the enemy if cryptanalyzed.

## 6. Steam, pressure surge, and maintenance

6.1. Steam Points (SP) represent the usable coal-water-pressure-maintenance complex. Each scenario lists production sources. Add their output at Production if friendly, undamaged, and connected to a home-edge rail entry or functioning port. A captured source produces for its new owner beginning the **second** Production phase after capture. Stockpile maximum is 20; excess is lost.

6.2. Spend Steam as follows: 1 per rail batch; 1 per armor, landship, or armored train activated; 1 per artillery counter giving support; 1 per airship sortie; 1 per surface fleet or submarine group operating away from port; 1 per normal ground attack to run its ammunition trains; and stated repair or replacement costs. A ground attack made without its 1 Steam is **starved**: −2 combat die modifier, no attacking artillery, no Compute fire solution, and no exploitation. A unit can defend without additional Steam unless rule 4.2 requires power for full armor value. Naval units unable to pay remain in port or their current zone and cannot attack.

6.3. A powered armor, landship, armored train, artillery, airship, rail batch, or surface fleet may **surge** once per turn by paying 1 additional Steam when activated. Declare it before the action. Armor gains +2 MP or +1 combat die modifier (choose); landship gains +1 attack value; artillery adds +1 support value; airship gains +2 range; rail batch gains +2 rail edges; fleet gains +1 to its battle roll. Each surge adds 1 MD to the owner's national track and marks that asset Strained. A submarine may not surge silently; if it surges, it gains +1 zone move and must reveal its destination zone.

6.4. During Recovery, each player may pay 1 Steam to erase 1 MD, up to two MD per turn. Then roll one d6 if MD is at least 1. If `die + MD` is 7–9, one breakdown occurs; if 10+, one breakdown and one catastrophic failure occur. The opponent chooses affected assets among those Strained this turn first, then any operating mechanical asset if none remain. An asset may be chosen only once per Recovery phase. A breakdown disrupts ground armor or an armored train; grounds an airship next turn; removes one rail batch next turn; or removes one Engine House Compute next turn. A catastrophe adds one step loss to a chosen armor, train, airship, or fleet; otherwise it adds one damage to the chosen rail edge or Engine House. MD persists until paid away. Remove Strained markers after the test.

## 7. Compute and data links

7.1. Compute is **capacity renewed each turn**, not banked research. Each intact national Bureau produces one **B** token, each Engine House three **C** tokens, and each field engine two **F** tokens. An Engine House at damage 1 produces two C; at damage 2 produces none. A captured Engine House is unusable until repaired and re-keyed (rule 16). Field engines do not produce while disrupted or carried on rail this turn.

7.2. B tokens may pay only Forecast, Rail, Naval Plot, Cryptanalysis, or Industry. C tokens may pay any use if its **friendly receiving node** has an unbroken friendly telegraph/rail path to their Engine House: the named HQ for Plan or Signal, gun for Fire Solution, depot for Logistics, observer or launch hangar for Recon, rail entry for Rail, port for Naval Plot, and site for Industry. Forecast and Cryptanalysis need only the Engine House itself. An enemy target hex never needs friendly wire. A path follows friendly rail or printed wire edges, cannot pass through an enemy unit or damaged edge, and cannot cross an enemy ZOC unless a friendly unit occupies that hex. F tokens may pay Plan, Fire Solution, Signal, or Recon if that same friendly receiving node is within three hexes of their field engine; they do not need wire. Tokens from eligible sources can combine for a two-token use.

7.3. A token is assigned to exactly one use. Effects do not stack with a second use of the same name on the same target in one turn.

| Compute use | Cost | Exact effect |
|---|---:|---|
| Forecast | 1 B or C | Privately see this turn's weather before final orders; may later cancel/retarget one air mission. |
| Formal Plan | 2 C/F | Prepare next turn's attack as rule 5.5. |
| Logistics | 1 C | Select one linked depot: +2 unit-capacity **or** +2 supply range this turn. |
| Rail | 1 B/C | +1 rail batch this turn on one linked rail network. |
| Fire Solution | 1 C/F | Name one artillery counter and one target hex; if that gun supports an attack there, +1 combat die modifier. |
| Signal | 1 C/F | Change one linked/in-range HQ order under rule 5.4. |
| Recon | 1 C/F | Inspect one enemy stack within two hexes of a friendly Ready ground unit or within an assigned airship recon area; mark it Spotted. |
| Naval Plot | 1 B/C | +1 to one declared sea search, ASW, or surface-contact roll this turn. |
| Cryptanalysis | 2 B/C | After orders, inspect one enemy HQ order **or** one enemy submarine's recorded destination zone **or** a central Formal Plan. |
| Industry | 1 B/C | One connected, undamaged industry site produces +1 Steam at next Production phase; mark the site, then clear the mark. |

7.4. Sabotage or capture immediately cuts the corresponding Compute and wire paths for later phases. Already-spent Compute effects persist unless their own rule says otherwise. A captured deck supplies no free enemy Compute. A player may deliberately destroy its own Engine House in Recovery if a friendly engineer is present; set damage 2.

## 8. Supply and depots

8.1. Each depot must itself have an unbroken friendly rail path to a home-edge entry or a functioning friendly port. At Supply, assign units to depots and record them. A unit is In Supply if it can trace from its hex to its assigned depot in at most **four supply-cost points** through land hexes: clear/road costs 1, woods/hills/town costs 2, marsh costs 3, river crossing costs +2 unless bridged, and enemy ZOC blocks except in a friendly-occupied hex. A Logistics Compute range bonus extends one depot's limit to six. The trace may not pass through enemy units, and a depot in enemy ZOC can supply only its own hex.

8.2. A depot normally supports **eight unit-capacity points** per turn. Infantry, cavalry, engineer, HQ, field engine, and raider each cost 1; armor, landship, artillery, and armored train each cost 2. A Logistics Compute capacity bonus makes one depot capacity 10. A port acting as a depot has capacity 4. A unit may be assigned to only one depot. Players choose which eligible units receive throughput; unassigned and excess units are Out of Supply. The HQ/field-engine capacity cost matters only if they move or use Compute; otherwise they may be left unassigned without combat penalty.

8.3. Out of Supply ground units receive the movement penalty in rule 4.1, halve attack and defense values (round down), cannot entrench, rally, receive replacements, or make a pressure surge. They may make a starved attack. Armor cannot activate. During Recovery, a ground unit that was Out of Supply for **two consecutive turns** becomes Disrupted; if already Disrupted, it loses one step. Place an Out of Supply marker with a small `1` after the first turn and `2` after the second; remove it on restoration.

8.4. A one-use airship supply drop (rule 13) makes one chosen isolated unit In Supply for the current turn, ignoring depot capacity. A ground unit on a friendly home-edge entry is always In Supply.

## 9. Ground reconnaissance and fog

9.1. Each player keeps a private roster matching unit IDs to type, values, steps, and exact location. Put generic-backed numbered contact counters on the map for ground units; a player may combine a stack under one contact marker with a private stack list. Each side may place two dummy contacts at setup and move them like 3-MP infantry. Dummies have no ZOC, supply need, or combat value; remove a dummy when inspected, attacked, or entered by an enemy.

9.2. Adjacent enemy contacts reveal **type and step count** at the start of each combat phase; exact attack/defense values are shown only when combat is declared. A Recon Compute use or completed airship recon reveals the full stack and dummies at its target until the end of the turn and marks it Spotted. A Spotted target gives one attacking combat +1 die modifier. Multiple spotting sources do not stack. The defender shows any reserve added when it moves.

9.3. Players may inspect terrain, public rail and industry status, and visible contact locations. They may not inspect hidden orders, Compute assignments, unspotted stacks, or submarine records except by stated effects. If slips cannot be made, play with face-down unit counters and numbered dummies; keep losses honest on the private roster.

## 10. Artillery, engineering, and entrenchment

10.1. A Ready artillery or armored-train counter may support one combat per turn if In Supply, in command, within two hexes of the defending/attacked hex, and it did not rail or move this turn. The supporting gun must be assigned to an Advance HQ for an attack; any HQ order permits defensive support. Pay 1 Steam. Up to two guns may support each side of a combat; a Formal Plan permits a third attacking gun. Each gun adds **2** to its side's combat strength, or **3** if surged. A Fire Solution adds +1 to the attack die, not gun strength. A gun can be a direct ground combat participant only if it is in the attacked hex; it then uses its printed defense and cannot also add support.

10.2. A Ready, In Supply engineer under Hold that did not move may perform one task in Recovery: raise its hex's Entrenchment by one (maximum two); repair one adjacent bridge or rail edge; remove one damage from its own hex's depot, industry, or Engine House; or convert captured rail in its own hex. A task requires 1 Steam except rail conversion and entrenching. Forts begin with Entrenchment 2; town/city hexes can also entrench. Entrenchment subtracts 1 from the attack die per level. One level is removed after a combat that inflicts at least one defender step loss; the other remains. Entrenchment does not move with units and is controlled by the current occupier.

10.3. To sabotage, a Ready engineer under Advance must occupy a site or rail hex and forgo attack; in Recovery it adds one damage to that site or one adjacent rail edge. A raider may sabotage only a rail edge or unguarded depot. If an enemy occupies the hex in Recovery, sabotage fails. A rail edge has one damage level; other sites have two. A damage-2 depot/port/hangar/industry is inoperable. A damage-1 depot has half capacity (round down), a hangar launches one fewer airship, and an industry produces half output (round down). Repair damage costs 1 Steam per level with an engineer; captured Engine Houses additionally require one full turn of re-keying after damage reaches zero.

## 11. Combat procedure

11.1. The active player may declare attacks only with Ready units assigned to Advance HQs, adjacent to the defender, and not already used in combat this turn. All attacks against one hex are one combat. Each attacking ground unit participates in at most one combat, and each defending unit fights once per active player's combat phase; a second attack on the same hex in that phase is prohibited. A unit may attack across a river if its type can cross that side by rule 2.3. At least one attacking non-artillery ground unit must be present.

11.2. The attacker names participating units, pays 1 Steam for the attack or declares it starved, then reveals the defender. The defender may commit one Reserve unit under rule 5.2. Both sides announce eligible artillery and pay Steam. Determine total current attack and defense strengths, adding gun support and applying armor power and supply penalties. A defending unit in a fort uses its current defense; the fort modifies the die separately.

11.3. Compare attack `A` with defense `D` and use the highest band reached. If `D=0`, treat it as 1. Bands: below 1:2 = −3; at least 1:2 but below 1:1 = −2; at least 1:1 but below 3:2 = 0; at least 3:2 but below 2:1 = +1; at least 2:1 but below 3:1 = +2; at least 3:1 = +3. Do not round the ratio before finding a band.

11.4. Roll one d6 and add the band plus modifiers below. The **net of all non-ratio modifiers** is capped at −4 to +4. A river penalty applies if **every** attacking ground unit crosses an unbridged river; a mixed-direction attack avoids it.

| Modifier | Value |
|---|---:|
| Defender terrain | As rule 2.2 |
| Entrenchment | −1 per level |
| All attacks cross an unbridged river | −1 |
| Attacker has Ready powered armor with Ready infantry/engineers, in terrain armor may enter | +1 |
| Target Spotted | +1 |
| Valid Formal Plan | +1 |
| Fire Solution | +1 |
| Armor surge chosen for combat | +1 |
| Attacking HQ staff quality 2 | +1 |
| Starved attack | −2 |

11.5. Apply the combat result. The defender chooses its step losses among participants, but the first loss must come from a non-HQ unit with the highest defense value if any. The attacker chooses its own losses. A two-step unit flips/reduces after one step; it is removed after two. **D** means Disrupt all surviving participating ground units on the indicated side. A unit already Disrupted remains so. **R1/R2** means retreat the defending stack one/two hexes. The defender chooses each retreat hex, avoiding enemy units and prohibited terrain; it may enter enemy ZOC only if no legal non-ZOC hex exists, then takes one extra step loss for that hex. If a required retreat hex does not exist, take one step loss per unfulfilled hex. A defender that loses all steps does not retreat.

| Modified roll | Result |
|---:|---|
| 1 or less | Attacker loses 1 step and is D; no advance. |
| 2–3 | Attacker is D; no advance. |
| 4 | Both sides are D; no retreat or advance. |
| 5 | Defender is D and R1. |
| 6 | Defender loses 1 step and R1. |
| 7 | Defender loses 1 step, is D, and R2. |
| 8 or more | Defender loses 2 steps, is D, and R2. |

11.6. After a defender retreats or is eliminated, attacking non-artillery units may advance into the vacated hex, respecting stacking and terrain; no MP is spent. If the result was 7 or more, one Ready cavalry or powered armor unit that advanced may **exploit** one additional hex, outside enemy ZOC and not across an unbridged river. Armor pays 1 additional Steam to exploit. A starved or Out of Command unit cannot exploit. Exploitation may capture an empty site but cannot initiate another combat.

11.7. Retreating through a friendly stack is permitted if final stacking is legal. A retreat into a hex adjacent to an enemy Ready cavalry or armor unit imposes one extra step loss if no friendly unit is already there; this pursuit loss applies once per retreat, after other losses. Eliminated units return no automatic Steam or Compute.

## 12. Armor and recovery

12.1. Armor columns are loud, slow to raise pressure, thirsty, and dependent on recovery vehicles. Their printed MP assumes a morning startup and an engineer-maintained water train. They must begin the turn In Supply to activate. An armor unit that ends movement in woods or hills off-road becomes Disrupted after its combat, even if it won. An armor unit that retreats through two non-road hexes becomes Disrupted. A landship is also disrupted after any combat in which it takes a step loss.

12.2. A Disrupted unit may rally in Recovery if In Supply, in command, and it did not move or attack this turn: roll d6; 4+ removes Disrupted, with +1 if its HQ has staff quality 2 and −1 if adjacent to an enemy. Instead of rolling, spend 1 Steam at a linked depot to rally one armor or artillery unit automatically. A landship requires 2 Steam for automatic rally. Each unit gets one rally attempt per turn.

## 13. Airships, gas, and weather

13.1. Airships have type **Scout** (radius 8 hexes) or **Heavy** (radius 6), measured one way from an intact friendly hangar to the target. That radius already allows for the return flight. A one-step airship has damaged gas cells and cannot sortie until repaired to two steps in a friendly hangar; it may be transferred by rail as a one-counter load. Each hangar launches at most two sorties per turn, one if damaged. Each sortie costs 1 Steam, plus any surge.

13.2. Assign one mission per airship: **Recon** (inspect one target stack and mark Spotted), **Bomb** (disrupt one ground unit in a target stack or damage one rail edge/site by one), **Relay** (extend one HQ's command radius by two hexes for this turn), **Artillery Observation** (one linked attacking artillery adds +1 combat die modifier at one target), **Naval Spotting** (+1 to one friendly surface-contact or submarine search roll), **ASW Patrol** (+1 to one friendly ASW roll), **Supply Drop** (rule 8.4), **Raider Lift**, **Intercept** (defend one hex/zone within radius), or **Escort** (protect one friendly airship sortie to the same target). Heavy airships can Bomb, Supply Drop, or lift one raider; Scouts cannot. A raider lift places one raider counter in a clear or town hex within four hexes of the hangar, outside enemy occupation; it cannot attack until next turn. A mission may target a sea zone only if the scenario assigns that zone a range distance from the hangar.

13.3. Resolve one interception die per sortie **only if** its target is enemy controlled or an opposing airship is on patrol there. On raw 6, the airship loses one step and the mission aborts; if already at one step it is destroyed. Otherwise a modified result of 5+ aborts the mission and grounds the airship next turn. Modifiers: +1 if a defending airship is assigned Intercept in that target hex/zone, +1 if the target is a fort/city or has an AA marker, +1 in Wind, −1 if a friendly airship has first flown Escort to the same target. An Intercept or Escort sortie costs Steam and uses the airship's mission. One defending airship may intercept one mission. A successful mission otherwise applies automatically. A grounded airship cannot sortie next turn but recovers after that turn's Recovery if at a functioning hangar.

13.4. Weather effects are global in the introductory game. **Clear:** no effect. **Rain:** ground clear hexes cost +1 MP off-road; air Bomb missions cannot target ground; artillery support range falls to one hex. **Wind:** airship radius −2 and interception +1; naval search −1. **Storm:** no airship sorties or rail batch surge; naval search −2; armor off-road MP +1; unbridged river crossing prohibited. A grounded or canceled sortie costs no Steam.

13.5. A one-step airship at a functioning friendly hangar may restore its lost step in Recovery for 2 Steam if it did not fly. Captured hangars do not automatically provide compatible gas or crews: an engineer must spend one Recovery phase converting the site.

## 14. Sea zones, convoys, submarines, and fleets

14.1. Each naval group has two steps and a printed surface strength `F` or submarine rating `U`; escort groups also have ASW rating. In Orders, assign each surface group Transit, Escort, ASW Patrol, Raid, or Sea Control. Escort stays with its convoy and may make one ASW Patrol roll in the same zone; Sea Control and Raid permit surface contact and combat. Assign each U-boat Attack, Mine, or Transit. A convoy carries two cargo boxes and moves one adjacent sea zone per turn toward its destination, or may wait in its current zone. The scenario states routes. A naval group moves one zone per turn, or two if a submarine surges and reveals its destination. Entering a port ends its operation. Operating groups pay 1 Steam each turn; convoys themselves do not pay, but each assigned escort or patrol does.

14.2. Submarine owners write the zone of each U-boat secretly every turn, including its move. The opponent sees a U-boat only when it attacks, lays a detected mine, is found by ASW, or Cryptanalysis reveals it. After its turn's encounter, it becomes hidden again. Two friendly U-boat groups in one zone constitute a **pack**: they make one search and one attack against each convoy there, with +1 to both rolls; only one boat is exposed, chosen by owner. A U-boat can instead lay one secret mine marker in its zone, making no attack that turn; a boat can lay at most one mine per game before reloading in port.

14.3. In each zone, resolve a declared ASW patrol before submarine attack. One patrol roll covers all U-boats there: on modified 5, one chosen U-boat aborts its attack; on 6+, it aborts and loses one step. Base die modifiers are +1 if a Scout airship performed ASW Patrol, +1 for Naval Plot, +1 if an escort with ASW 2 or more is present, and weather modifiers from rule 13.4. A mine can instead be swept on modified 4+, removing it; the patrol must choose hunting or sweeping before rolling. An unremoved mine affects the first hostile convoy or fleet entering or beginning in the zone: on d6 5+ it loses one cargo box or fleet step, then remove the mine. Mines have no owner-visible counter on the map until triggered or swept; keep a sealed record.

14.4. A non-aborted U-boat in a convoy's zone rolls one **search** die. It finds the convoy on modified 4+. Modifiers: +1 pack, +1 Naval Plot assigned to this search, +1 friendly Naval Spotting, +(`U` rating − 1) for the searching boat, −1 if convoy has an escort, and weather per rule 13.4. If found, roll one **attack** die: 4–5 removes one cargo box; 6+ removes two; lower results miss. Add +1 for a pack and −1 for an escort. A convoy reduced to zero cargo boxes is destroyed. Surviving cargo delivers one Steam per box at the next Production phase upon reaching the destination port. A convoy may carry replacement steps instead if its scenario says so.

14.5. Opposing surface fleets in one zone make one contact roll if either has Raid or Sea Control orders: d6 4+ makes contact, +1 for friendly Naval Spotting or Naval Plot, and weather modifiers. The side whose fleet is raiding is attacker; otherwise initiative player attacks. On contact roll one battle die `d6 + attacker's F − defender's F`, plus any surge. A result 3 or less costs attacker one step; 4–5 has no effect; 6 costs defender one step; 7+ costs defender two steps. A one-step fleet has F reduced by 1. If only a hostile convoy and perhaps its escort are present, a Raid or Sea Control fleet may contact it; treat the escort as F1 defender and an unescorted convoy as F0. A result 6+ removes one cargo box, or two on 7+. A fleet may fight once per turn. A convoy attacked by a surface fleet cannot also be attacked by a submarine in that zone that turn; the submarine owner chooses which attack to attempt before dice are rolled.

14.6. A naval group at zero steps is sunk. A one-step naval group must move toward a friendly port on each following turn and cannot attack until repaired. A port repairs one step per turn for 2 Steam if undamaged; a damage-1 port needs 3 Steam. A fleet at sea cannot conduct an artillery shore bombardment in this draft; sea power acts through cargo, spotting, and blockades. A surface fleet with Sea Control orders in the destination port's zone prevents enemy cargo delivery there until it leaves or is driven off.

## 15. Strategic industry and replacements

15.1. Each mine, works, pumping station, and port has output shown in the scenario. Output enters the national Steam stock only if its rail/port connection is intact at Production. A pumping station's loss also grounds local heavy armor: armor within two hexes of a friendly damage-2 pumping station cannot activate unless a depot is within one hex. At Production, a works may be assigned to replacement work instead of generating its printed Steam; it increases this turn's replacement limit by one. A replacement step still costs Steam under rule 15.2. A works on replacement work cannot receive an Industry Compute bonus for next turn.

15.2. A reduced ground unit at a linked friendly depot within three hexes of a home-edge entry may regain one step in Recovery for 2 Steam if no enemy unit is within two hexes. One replacement step per side per turn is the default limit, increasing by one for each functioning works assigned to replacement work under rule 15.1. Eliminated unit IDs do not return in the eight-turn scenario unless specified. Cavalry, infantry, engineers, and artillery use this rule; armor or landships additionally require a functioning works assigned to replacement work and pay 3 Steam per step.

15.3. A site with two damage produces nothing. Capturing a site does not erase damage. Industry and port capture counts for victory only after the capturing unit remains there through Recovery. Players can choose to burn a site with a friendly engineer in Recovery, adding two damage; this can deny both sides output.

## 16. Optional rules for longer campaigns

16.1. If playing beyond eight turns, each side may replace one destroyed HQ for 2 Steam at its home edge after a two-turn delay. A captured Engine House is re-keyed by a friendly engineer that spends one full Recovery there while the site is at damage zero; it produces Compute next turn. Naval mines reload after a full turn in port and 1 Steam.

16.2. For a campaign, track civilian pressure: each side must spend 2 Steam per turn on domestic heat and pumps or gain one Unrest. At three Unrest, production falls by 2 per turn; at five, the side loses unless its political objectives have already been met. This makes unrestricted military surge a political choice. The introductory scenario omits civilian pressure.

## 17. Victory and rules precedence

17.1. Use the scenario's victory schedule. If both sides meet automatic victory conditions in the same Recovery phase, score objectives and use the scenario tie break. A player may concede at any time.

17.2. Scenario exceptions override these core rules. A specific rule overrides a general rule. When no rule permits an action, it is not permitted. Record unresolved edge cases for revision rather than silently changing the game mid-turn.
