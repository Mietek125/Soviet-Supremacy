<p align="center"><img src="SSMod/modbanner.png" alt="Soviet Supremacy"></p>

# Soviet Supremacy

[Polski](README.md) | **English**

A mod for **Original War** with a new Russian campaign, new weapons, buildings and technologies, and an extended interface. The mod is available in English and Polish.

> The mod is a work in progress. Balance and some of the content may still change.

## Contents

- [Installation](#installation)
- [Campaign](#campaign)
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

The new Russian campaign follows Stojan Jakoticz.

| No. | Mission | Status |
|---|---|---|
| 1 | New Beginning | playable |
| 2 | Rematch | playable |
| 3 | Errand Boy | playable |
| 4 | The Last Bastion | playable, in testing |
| 5 | Whisper of the Shadow | in progress |

- Missions are chosen on an interactive world map that shows your results, medals and difficulty level. One button brings back the classic mission tree.
- Missions 1–4 have 25 achievements with their own icons, and hidden secrets to find.
- The campaign has its own voiced dialogues, new characters and loading screens.

## New units and weapons

### Vehicles

| Americans | Arabs | Russians |
|---|---|---|
| Ion laser | Self-propelled mortar | 'Devastator' gun |
| Salvo gun | Heavy gun | Flamethrower |
| Siberite gun | Liquid siberite thrower | Minesweeper with its own chassis |
| Artillery | Biological bomb | Time lapser with a switchable field |
| Calliope rocket launcher | Miner | Radar |
| Long rocket launcher | Crane | Heavy cargo bay |
| | Heavy hovercraft | Repair station |
| | | Superheavy tracked chassis |
| | | Tesla engine |

### People

- **Sapper**: a new class with its own model for every nation and both sexes.
- **Officer**: a new class with a longer-range pistol, better sight, its own model and a uniform on the portrait.
- **Sheikh**: a class your people can now change into during the game.

### Mines

Each type has a marker of a different colour on the map.

| Mine | Nation | Effect | Marker |
|---|---|---|---|
| Soporific | Americans | puts nearby people and drivers to sleep, including your own | blue |
| Contaminating | Arabs | leaves radiation behind | green |
| Slowing | Russians | slows time around the explosion | yellow |
| Teleporting | Russians | teleports the units it hits | turquoise |

## Buildings and technologies

**Americans**
- factory extensions: advanced technology and cryogenic,
- rocket extension Mk. 2 and siberite power plant Mk. 2,
- chemical and biological laboratories.

**Arabs**
- hovercraft factory extension,
- remote turret,
- chemical laboratory.

**Russians**
- advanced technology factory extension,
- siberite mining facility,
- chemical laboratory,
- **Tesla Tower**: a power plant that stores energy and uses it to charge vehicles with Tesla engines.

**New research** includes Automation, Reinforced support structure, Long-barreled cannons, Superheavy chassis, Cryogenics, three levels of chemical technology, two extra computer levels, Mine detector, Power optimizer, Reinforced pumps and Siberite ore processing.

> The newest content is switched off in the campaign for now and works only outside it. This covers Tesla, chemical laboratories, the American biological laboratory, the Mk. 2 rocket extension, cryogenics, the superheavy chassis, and Automation, Reinforced support structure and Long-barreled cannons, along with the equipment that needs them: artillery, the 'Devastator', the heavy hovercraft, the liquid siberite thrower and American long rockets. It will join the missions later, together with the story.

## Interface and Lua features

Features marked with an asterisk can be switched on or off in the game options, in the **Mod extras** tab, also during a mission.

**Production and information**
- overview of current production, research and construction above the RADIO button \*
- percentages on progress bars \*
- experience bar under each character's skills \*
- mission clock with the difficulty level \*
- counter of secrets found \*

**On the map**
- ranges of depots, warehouses, turret and bunker weapons, and mine detection \*
- rally point for vehicles leaving the factory
- numbers of groups 1–9 above units
- coloured, animated mine markers

**Menus and dialogues**
- two speaker portraits in cutscenes \*
- interactive campaign map and achievement list
- new question windows and loading screens
- an "Options" button in the F10/Esc menu
- technology groups are greyed out once everything in them is researched

**New orders**
- sniper scope
- clearing trees with a bulldozer and burning them with a flamethrower
- placing and detonating mines, or whole minefields, with a vehicle
- clearing mines from a 10×10 area with the minesweeper
- detecting mines with the American radar
- switching the time lapser field on and off
- choosing the bazooka projectile type

**Console**
- `muzyka next` or `music next` skips the current track
- `sigma`: see for yourself

## Changes and improvements

**Gameplay**
- Advanced weapons and chassis can require several factory extensions at once.
- Hovercraft have their own factory extension.
- Engineers can work in a siberite mine and gain experience for it.
- Radiation from the new weapons only hurts people who are outside, and characters react to it.
- The Russian long-range rocket launcher can attack a chosen spot on the ground.

**Graphics and sound**
- separate rocket projectiles for each nation, with flames coming out of the nozzle
- new models of weapons, buildings, sappers and officers
- a new American warehouse model with construction stages and damage
- the soundtrack from Sand of Siberia

**Main fixes**
- the self-propelled mortar no longer fires across the whole map
- mines slow, teleport and contaminate correctly
- class change buttons only appear when they make sense
- the alternative factory interface shows pictures of the new parts

The full list is in the [closed issues](https://github.com/Mietek125/Soviet-Supremacy/issues?q=is%3Aissue+is%3Aclosed) (in Polish).

## In progress

- further campaign missions
- an [officer management system](https://github.com/Mietek125/Soviet-Supremacy/issues/5) in the second part of the campaign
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
