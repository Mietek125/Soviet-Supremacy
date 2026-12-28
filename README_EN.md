<p align="center"><img src="SSMod/modbanner.png" alt="Soviet Supremacy"></p>

# Soviet Supremacy

[Polski](README.md) | **English**

A mod for **Original War** with a new Russian campaign, new weapons, buildings and technologies, and an extended interface. The mod is available in English and Polish.

> The mod is a work in progress. Balance and some of the content may still change.

## Contents

- [Installation](#installation)
- [Campaign](#campaign)
- [Character classes](#character-classes)
- [Officer management system](#officer-management-system)
- [New units and weapons](#new-units-and-weapons)
- [Buildings and technologies](#buildings-and-technologies)
- [Interface and Lua features](#interface-and-lua-features)
- [Changes and improvements](#changes-and-improvements)
- [In progress](#in-progress)
- [For mission makers and modders](#for-mission-makers-and-modders)
- [Reporting bugs](#reporting-bugs)
- [Credits](#credits)

## Installation

You need Original War version **3.0.16.373** or newer. The mod does not replace any `.exe` files.

1. Download the repository (**Code → Download ZIP**) or clone it. The latest working version is on the [`dev`](https://github.com/Mietek125/Soviet-Supremacy/tree/dev) branch.
2. Copy the `SSMod` folder and the `SSMod.ini` file into the `Mods` folder of the game:

   ```
   Original War/
   └── Mods/
       ├── SSMod.ini
       └── SSMod/
   ```
3. Start the game and choose the **Sowiecka Supremacja** mod.

## Campaign

The new Russian campaign follows Lieutenant Stojan Jakoticz. He arrives in Siberia alone, without his platoon, and starts from a small northern outpost that is still gathering soldiers scattered across the area.

| No. | Mission | What it is about | Status |
|---|---|---|---|
| 1 | New Beginning | Scouting the area, building an outpost and holding off an American assault | playable |
| 2 | Rematch | Ambushing American convoys, then attacking their bases | playable |
| 3 | Errand Boy | Fighting for an alaskite mine and defending a transfer base | playable |
| 4 | The Last Bastion | Defending the great Lenin base against Arab mercenaries, then striking back | playable, in testing |
| 5 | Whisper of the Shadow | | in progress |

- **World map.** Missions are chosen on an interactive map instead of a tree. Finishing a mission unlocks the next one, and clicking a finished mission shows your results, medals and difficulty level. One button brings back the classic tree.
- **Additional objectives and medals.** Additional objectives are optional, but they affect the medals you get at the end of a mission.
- **Characters carry over.** The people you rescue and train come back in later missions.
- **Secrets.** Something is hidden in every mission. For each secret found, Jakoticz gets extra experience in a skill of your choice.
- **Hints.** At the start of the campaign you can turn on extra hints about new weapons and balance changes.
- **Presentation.** Voiced dialogues, new characters and loading screens.

### Achievements

Missions 1–4 have 25 achievements with their own icons. The background colour shows the difficulty: green, yellow or red, while pink marks a challenge for a separate playthrough. Blue ones are secrets, whose descriptions stay hidden until you earn them. Achievements are saved locally and are not sent to Steam.

<details>
<summary>List of achievements (without secrets)</summary>

| Mission | Achievement | How to get it |
|---|---|---|
| 1 | Reconnaissance man | Discover the cave, the tigers and the road before you reach the outpost. |
| 1 | Small Motor Pool | Build 5 vehicles. |
| 1 | We Will Find You | Rescue Stefan. |
| 1 | Babes in the Woods | During the American assault, kill their commander first. |
| 2 | Seek and You Shall Find | Find Tatiana before she finds you. |
| 2 | Not One Step Back | Finish the mission without losing a building. |
| 2 | Factory on Strike | Finish the mission without building any vehicle except a cargo bay. |
| 2 | Border Guard | Do not let anyone from the American convoys escape. |
| 2 | Scrap Dealer | Dismantle 5 American vehicles in the factory. |
| 3 | Give Back the Mine! | Retake the Ovsyenko mine within 10 minutes of losing it. |
| 3 | Oil Is Passé | Finish the mission building only vehicles with siberite engines. |
| 3 | Lumberjack | Clear 50 trees with a bulldozer. |
| 3 | End of Patrol | Destroy all American patrols before the Terminal falls. |
| 4 | Iron Curtain | Do not let Gaydar's outpost fall before the retreat. |
| 4 | Above the Quota | Deliver the extra resources to Lenin. |
| 4 | Go Back Where You Came From! | Retake the Zinoviev base before the retreat. |
| 4 | Blitzkrieg vs Blitzkrieg | Capture all 3 bases within 15 minutes of the start of the counterattack. |
| 4 | Machine Graveyard | Destroy 50 enemy vehicles. |
| 4 | Training the Elite | Finish the mission without losing a man. |
| 4 | Small Is Beautiful | Finish the mission without building any heavy guns. |

</details>

## Character classes

### Sapper

A new class available to every nation. The sapper is a mine specialist, not a front-line soldier.

- **Weapon:** a submachine gun with a range of 1–6 hexes. It deals less damage than a regular soldier's rifle and has a shorter range (a soldier fires at 1–8 hexes).
- **Movement and sight:** a little slower than others because of the heavy backpack, but sees slightly further than a soldier.
- **Mines:** places the special mines of their nation, described under [Mines](#mines). There is a separate backpack order card for this.
- **How to get one:** research Explosives, then change a person's class in a barracks or armoury.
- **Look:** a separate 3D model with a large backpack for every nation and both sexes.

### Officer

A class for chosen story characters such as Jakoticz. Ordinary soldiers cannot change into it.

- **Weapon:** a pistol with a range of 1–8 hexes, 2 hexes more than the pistol of engineers, mechanics and scientists. It also deals more damage and has its own firing sound.
- **Sight:** an officer sees further than ordinary people. Only a sniper sees better.
- **Movement:** fast and able to crawl.
- **Command:** the officer class is meant to give access to the radio and the [officer management system](#officer-management-system).
- **Look:** separate models of a male and a female officer in a coat, and a uniform on portraits, with parts in the side's colour.

### Sheikh

An Arab class that fights with a sword up close and fires a pistol at 2–9 hexes. In the mod, chosen characters can change into it during the game, just like into a sniper or a mortar operator.

### Bazooka operator

The ammunition choice is now permanent: a regular rocket, a space rocket (throws the target away by teleportation) or a time rocket (slows it down). It does not reset after a shot. The bazooka can also fire at a chosen spot on the ground, and its projectiles look different for each nation.

## Officer management system

> The mechanics and windows are finished and work on a test map. The system will join the campaign from mission 5, in its second part. Numbers and details may still change.

Jakoticz gets command of three officers. He contacts them by radio: the **RADIO** button above the portrait opens a window with a radio and a report on each of them.

| Officer | Speciality | Reinforcements |
|---|---|---|
| Captain Ivan Petrovich Beryozov | offensive, computer technology and weaponry | an armoured column: heavy guns and rocket launchers |
| Lieutenant Natasha Fyodorovna Stepanovna | logistics, site protection, evacuation | a supply convoy: crates, oil and siberite |
| Lieutenant Dimitri Olegovich Charnevich | defence, reinforcing bases and outposts | a squad of people |

**Tasks from command.** During a mission, command gives you a task, such as escorting the wounded. You choose which officer to send, and you cannot change the decision later. In the next mission you find out how good the choice was. A good choice gives the officer 2 skill points, an average one 1, and a bad one none. If you send nobody, command will not be pleased.

**Reinforcements.** You call for support from the same radio. It arrives after about 2 minutes. An officer who sent reinforcements cannot go on a task in the same mission, and one who is on a task cannot send reinforcements, so you have to decide where each of them is needed more.

**Skill trees.** Points are spent on developing an officer. Each has a separate tree with two branches, and developing both unlocks extra upgrades between them.

- **Beryozov:** more vehicles, long-range rockets instead of rocket launchers, 'Devastators' instead of heavy guns, siberite engines.
- **Stepanovna:** larger deliveries of crates, oil and siberite, and one truck can stay under your command.
- **Charnevich:** more people of different professions, higher skills, a crane, and snipers with captured rifles.
- **All of them:** a radar among the reinforcements, and the option to call them twice in one mission.

**Loyalty.** Good decisions raise it, while bad choices and every call for reinforcements lower it. You cannot lose an officer in an ordinary mission, but their loyalty will matter later in the story.

## New units and weapons

Ranges are given in hexes, without upgrades.

### Americans

| Weapon | Range | Description | Factory extensions |
|---|---|---|---|
| Ion laser | 5–12 | A continuous beam that burns everything in its way | laser, advanced |
| Salvo gun | 6–15 | A burst of 3 quick shots, then a reload. Best against vehicles | computer, advanced, gun |
| Siberite gun | 6–15 | Very dangerous to people, leaves radiation behind. Needs a siberite engine | advanced, gun, siberite |
| Artillery | 15–35 | Huge damage and a wide spread. Cannot fire on the move, heavy tracks and turrets only | gun, advanced |
| Calliope rocket launcher | 8–18 | A salvo of 5 rockets, then a long reload. Strong against infantry and buildings | rocket |
| Long rocket launcher | 8–23 | A siege weapon with a wide spread and a model based on early versions of the game | rocket Mk. 2 |

### Arabs

| Weapon or chassis | Range | Description | Factory extensions |
|---|---|---|---|
| Self-propelled mortar | 6–14 | A burst of 3 shells that fall in an arc, also behind obstacles | gun |
| Heavy gun | 4–14 | A strong gun against vehicles and buildings | gun |
| Liquid siberite thrower | 2–9 | A green flame that burns infantry and buildings and leaves radiation on the ground | containers, siberite |
| Biological bomb | – | A single-use, self-propelled charge. Leaves contamination for 10 seconds, or 20 after biological research | siberite |
| Miner | – | Places up to 10 mines, also a whole minefield at once, and detonates them on command | containers, radio |
| Crane | – | The Arab counterpart of the other nations' cranes | containers |
| Heavy hovercraft | – | A chassis for bigger weapons, with a siberite engine only | hovercraft |

### Russians

| Weapon or chassis | Range | Description | Factory extensions |
|---|---|---|---|
| 'Devastator' gun | 7–17 | A salvo from 4 barrels at once. Destroys vehicles and buildings, but cannot hit a target right next to it | gun, advanced |
| Flamethrower | 3–11 | Burns infantry, buildings and trees | gun |
| Minesweeper | – | Very slow and very tough. Clears mines from a 10×10 hex area and removes undergrowth | track, civil |
| Time lapser | – | The slowing field can now be switched on and off | siberite |
| Radar | – | A huge field of view that ignores obstacles and grows with computer upgrades | radar |
| Heavy cargo bay | – | Carries larger loads | civil |
| Repair station | 1–5 | A crane on a turret that repairs nearby vehicles and buildings by itself | – |
| Superheavy chassis | – | Massive tracks for the heaviest weapons, no combustion engine | track, advanced |
| Tesla engine | – | An electric drive charged near a [Tesla Tower](#tesla-tower-and-tesla-engine) | advanced |

### Mines

Special mines are placed by the [sapper](#sapper), and each nation has its own. Every type has an animated marker of a different colour on the map, visible to its owner and to anyone who detects it.

| Mine | Nation | Effect | Marker |
|---|---|---|---|
| Soporific | Americans | A gas cloud puts people and drivers within 4 hexes to sleep, including your own. Research extends the sleep from 2 to 8 seconds | blue |
| Contaminating | Arabs | Leaves radiation that hurts people | green |
| Slowing | Russians | Slows time around the explosion. Range and duration grow with research | yellow |
| Teleporting | Russians | Scatters nearby units in different directions. The distance grows with research | turquoise |

Mines from the Arab vehicle have a purple marker, and regular mines a red one, as in the original game.

## Buildings and technologies

### New buildings

| Nation | Building | What it is for |
|---|---|---|
| Americans | Advanced technology extension | a factory extension needed for the strongest weapons and chassis |
| Americans | Rocket extension Mk. 2 | an upgrade of the regular extension, needed for long rockets and siberite rockets |
| Americans | Siberite power plant Mk. 2 | the second level of the power plant, gives 20 more energy |
| Americans | Cryogenic extension | a new factory extension, available after researching Cryogenics |
| Americans | Biological laboratory | a separate laboratory module |
| Arabs | Hovercraft extension | a factory extension needed for hovercraft |
| Arabs | Remote turret | a turret with its own model and a rotating head |
| Russians | Advanced technology extension | the Russian counterpart of the American one, used for the 'Devastator' and the Tesla engine among others |
| Russians | Siberite mining facility | an upgraded mine, available after Siberite ore processing |
| Russians | Tesla Tower | a power plant that charges vehicles |
| All | Chemical laboratory | a new branch of research |

### Tesla Tower and Tesla engine

- The tower stores energy by itself, from 5 to 20 points. Basic technology upgrades raise the limit to 25, 35 and 50 and speed up charging.
- Several towers gather energy faster.
- A vehicle with a Tesla engine charges while standing near a tower: 1 energy point is 5% of the battery. You can see a beam and flickering light while it charges.
- The tower always keeps 5 points for the base and then stops charging.
- The battery slowly runs down, even when the vehicle stands still. A mechanic can push a discharged vehicle to a tower.

### New research

| Research | Nation | What it gives |
|---|---|---|
| Automation | Americans, Russians | the advanced technology factory extension |
| Long-barreled cannons | Americans, Russians | artillery or the 'Devastator' |
| Superheavy chassis | Russians | the superheavy tracked chassis |
| Reinforced support structure | Arabs | the heavy hovercraft |
| Cryogenics | Americans | the cryogenic factory extension |
| Chemical technology 1–3 | all | development of the new laboratory |
| Computers 4 and 5 | Americans, Russians | better computer control and a longer range of the Russian radar |
| Mine detector | Americans | scanning the area for mines with a radar |
| Minefield planning | Arabs | the miner |
| Power optimizer | Americans | more efficient oil and solar power plants |
| Reinforced pumps | Arabs | faster oil extraction |
| Siberite ore processing | Russians | faster siberite extraction |
| Tesla power and Tesla engine | Russians | the Tesla Tower and vehicles that charge from it |

> The newest content is switched off in the campaign for now and works only outside it. This covers Tesla, chemical laboratories, the American biological laboratory, the Mk. 2 rocket extension, cryogenics, the superheavy chassis, and Automation, Reinforced support structure and Long-barreled cannons, along with the equipment that needs them: artillery, the 'Devastator', the heavy hovercraft, the liquid siberite thrower and American long rockets. It will join the missions later, together with the story.

## Interface and Lua features

Features marked with an asterisk can be switched on or off in the game options, in the **Mod extras** tab. Changes work at once, also during a mission, and are saved for all profiles.

### Production and information

- **Production overview** \*: boxes above the RADIO button show current production, research and construction. The oldest job is at the bottom, and when it is finished the others slide down.
- **Percentages on progress bars** \*: see exactly how much of the construction, production or research is done.
- **Experience bar** \*: under each of a character's skills you can see how much is left to the next level.
- **Mission clock** \*: game time and difficulty level at the top of the screen.
- **Secrets counter** \*: a red star next to the clock that turns gold when you find them all.

### On the map

- **Ranges** \*: depots and warehouses when placed and when selected, the weapon chosen for a turret or bunker, and mine detection. They include researched upgrades.
- **Factory rally point**: new vehicles drive to the chosen spot by themselves.
- **Numbers of groups 1–9** above units.
- **Coloured mine markers**, different for each type.

### Menus and dialogues

- **Two portraits in cutscenes** \*: both speakers are on the bottom bar with the text between them.
- **New question windows** in the colours of the side you play.
- **Campaign map, achievement list and new loading screens.**
- **An "Options" button** in the F10/Esc menu, without leaving the mission.
- **The classic menu** is always on in the mod and does not change the settings of the regular game.
- **Technology groups** are greyed out once everything in them is researched.

### New orders

| Who | Order |
|---|---|
| Sniper | looking through the scope: a distant area is visible for a moment, larger after optics research |
| Bulldozer | cutting down trees in a chosen area |
| Flamethrower | burning down trees in a chosen area |
| Minesweeper | clearing mines from a 10×10 hex area |
| Miner | placing a mine or a whole minefield, and remote detonation |
| American radar | scanning for mines within 10 hexes |
| Time lapser | switching the field on and off |
| Bazooka operator | permanent ammunition choice and firing at the ground |

### Console

- `muzyka next` or `music next` skips the current track
- `sigma`: see for yourself

## Changes and improvements

**Gameplay**
- Advanced weapons and chassis can require several factory extensions at once.
- Hovercraft have their own factory extension.
- Engineers can work in a siberite mine. Each adds 1 siberite to the depot every 10 seconds and gains experience.
- People sitting in barracks and armouries train their combat skill.
- Radiation from the new weapons only hurts people who are outside, and characters react to it.
- The Russian long-range rocket launcher can attack a chosen spot on the ground.

**Graphics and sound**
- Separate rocket projectiles for each nation, with flames coming out of the nozzle, and a dedicated shell for American artillery.
- New models of weapons, buildings, sappers and officers.
- The regular American soldier no longer wears a backpack, so it is easier to tell them from a sapper.
- A new American warehouse model with construction stages and damage.
- Pictures of new parts and weapon symbols in the alternative factory interface.
- The soundtrack from Sand of Siberia.

**Main fixes**
- The self-propelled mortar no longer fires across the whole map.
- Mines slow, teleport and contaminate correctly.
- The Devastator can be mounted on a heavy chassis.
- Upgrades of the new weapons also work on turrets and bunkers.
- Class change buttons only appear when they make sense.

The full list is in the [closed issues](https://github.com/Mietek125/Soviet-Supremacy/issues?q=is%3Aissue+is%3Aclosed) (in Polish).

## In progress

- further campaign missions
- adding the [officer management system](https://github.com/Mietek125/Soviet-Supremacy/issues/5) to the second part of the campaign
- [remote control of turrets](https://github.com/Mietek125/Soviet-Supremacy/issues/9) for the Arabs
- a [Russian hovercraft](https://github.com/Mietek125/Soviet-Supremacy/issues/15) and a [heavy Arab chassis](https://github.com/Mietek125/Soviet-Supremacy/issues/35)
- a [proximity mine](https://github.com/Mietek125/Soviet-Supremacy/issues/17) and the [Terrorist class](https://github.com/Mietek125/Soviet-Supremacy/issues/10)
- [further balancing](https://github.com/Mietek125/Soviet-Supremacy/issues/6)

## For mission makers and modders

| Path | Contents |
|---|---|
| `SSMod/lua/` | interface and Lua features, loaded by `soviet_init.lua` |
| `SSMod/lua/Instances/weapons.lua` | weapons, projectiles and mines in Lua |
| `SSMod/Libraries/Soviet_*.src` | SAIL libraries |
| `SSMod/Data/GameInit/` | stats of weapons, vehicles, buildings and technologies |
| `SSMod/Data/GameInit/tech-knowledge.txt` | what each technology upgrade gives (in Polish) |
| `SSMod/Missions/__RU/` | missions of the Russian campaign |
| `SSMod/Texts/` | texts in Polish (`LangPOL.wri`) and English (`LangEng.wri`) |
| `SSMod/Tools/` | loading screen and exclamation editors that open in a browser |

To use the mod's weapons and orders on your own map, enable the `Soviet_GlobalVars`, `Soviet_Functions` and `Soviet_WeaponsLogic` libraries in `librarysources.txt`. The Tesla engine also needs `Soviet_TeslaPower`.

The `Soviet_Interface` library gives missions ready-made story elements: film-style captions with place and time, document windows, a journal with notes and character relations, choosing a team with points, a garage with vehicles to buy, and lamps and glows on the map. The functions are described, with examples (in Polish), at the top of `SSMod/Libraries/Soviet_Interface.src`.

## Reporting bugs

Post bugs and ideas in [Issues](https://github.com/Mietek125/Soviet-Supremacy/issues). Include the mission, the difficulty level and what happened just before the bug. A screenshot or a saved game helps a lot.

## Credits

The project is led by **Daniel "Mietek" R.** The full list of authors, voice actors and testers is in the in-game credits and in [`credits.txt`](SSMod/credits.txt).

Thanks to:
- **Serpent** and the authors of **Sand of Siberia**, the source of some of the features, technologies and music,
- **Stucuk** for technical support,
- **Sali**, author of the **Throwback** mod, for permission to use the 3D models,
- **Prażanin**, **Zębatka**, **Rahol**, **Kao**, **Gelwe** and everyone who helps with the mod.

Some of the voices were generated with ElevenLabs.
