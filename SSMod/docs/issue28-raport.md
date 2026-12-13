# Issue #28 – przeniesienie funkcji z Sand of Siberia do SSMod

Data: 2026-12-13. Nic nie zostało zacommitowane; pliki leżą bezpośrednio w `Mods\SSMod`.

## Pliki utworzone / zmienione

| Plik | Co |
|---|---|
| `Libraries\Soviet_WeaponsLogic.src` | **NOWY** (zastępuje `Soviet_WeaponsEvents.src`). Cała logika SAIL z issue #28 + dotychczasowe zdarzenie 7101 (odzywka o radiacji, bez zmian). |
| `Libraries\Soviet_WeaponsEvents.src` | **Przeniesiony** do `Mods\SSMod_backup_2026-12-13\Libraries\` (poza mod; jego treść jest w nowym pliku). Aby przywrócić: przenieś go z powrotem do `SSMod\Libraries`. |
| `Missions\__RU\testy\librarysources.txt` | `Soviet_WeaponsEvents` → `Soviet_GlobalVars` + `Soviet_WeaponsLogic`. To było jedyne odwołanie do starej nazwy (poza starym `output.txt` z kompilacji). |
| `lua\ss_timer.lua` | **NOWY** – licznik czasu misji w górnym pasku (z `sos_timer.lua`). |
| `lua\ss_waypoint.lua` | **NOWY** – znacznik waypointu fabryki (z `sos_waypoint.lua` + fragment `sos_ingame.lua`). |
| `lua\ss_groups.lua` | **NOWY** – numerki grup 1-9 nad jednostkami (fragment `sos_ingame.lua`). |
| `lua\soviet_init.lua` | Dopisane `include('ss_timer')`, `include('ss_waypoint')`, `include('ss_groups')`. |
| `Data\GameInit\customanimation.txt` | **NOWY** (kopia z SoS) – animacja ID 1 dla lunety snajpera (`ComAnimCustom`). |
| `Sound\PlantMine.wav`, `Sound\mineDetector.wav` | **NOWE** (kopie z SoS) – dźwięki minera i wykrywacza min. |

`lua\Instances\weapons.lua` – **nie ruszany**. Odzywki o radiacji – **nie zmieniane** (punkt pominięty na prośbę Mietka).

Przyciski (CommButtons.dat) **już są** w SSMod (odziedziczone z SoS): CutTree (255), PlantMineMiner (250), DetonateMineMiner (251), PlantMinefieldMiner (252), Binocular (253), GoToParking (256), BurnTrees (258), MineDetector (CommPanelCommand p1 = 103). Grafiki (`SGUI/<Amer|Arab|Rus>/timer.png`, `SGUI/waypoint/*`) też już są.

## Jak podpiąć w misji (WAŻNE) – wersja uproszczona (2. podejście)

**Już zrobione dla map SSMod** (kopie oryginałów w `Mods\SSMod_backup_2026-12-13\Missions\__RU\...`):
- `librarysources.txt` w 01, 02, 02_cont, 03, 04, 05, testy: są `Soviet_GlobalVars`, `Soviet_Functions` (dla Join/Count) i `Soviet_WeaponsLogic` (w 05 i testy dopisane `Soviet_Functions`). `old_04` pominięta.
- 02_cont, 03, 04 (`Events.src`): na początku istniejącego `On VehicleConstructed` dopisana jedna linijka `Soviet_VehicleConstructed(...)`.
- 01 (`Events.src`), 02 (`Functions.src`), testy (`testy.src`): dopisany cały mały handler `On VehicleConstructed`, bo tych map go nie było.

**Bomba biologiczna i miner nie wymagają już nic w mapie** – biblioteka sama je śledzi (co 3 ticki zapamiętuje pozycję bomby; gdy bomba zginie, robi skażenie w tym miejscu). `On UnitDestroyed` / `On UnitKamikazed` mapy nie trzeba ruszać.

**Na nowej mapie** trzeba zrobić tylko dwie rzeczy:
1. W `librarysources.txt`: `ENABLED Soviet_GlobalVars`, `ENABLED Soviet_Functions` (Join, Count) i `ENABLED Soviet_WeaponsLogic`.
2. W `On VehicleConstructed` (tylko po to, żeby działał waypoint fabryki) jedna linijka na początku:
   ```
   On VehicleConstructed(veh, fac) do
   begin
   Soviet_VehicleConstructed(veh, fac);
   // ... reszta Twojego kodu ...
   End;
   ```
   Ta funkcja tylko wrzuca pojazd do kolejki i od razu wraca – nie opóźnia Twojego kodu.

**Dlaczego tego jednego nie da się schować w bibliotece:** w SAIL dane zdarzenie (np. `On VehicleConstructed`) może mieć tylko jeden handler na mapę razem z bibliotekami. Ani SoS, ani standardowe biblioteki gry, ani żaden mod w folderze `Mods` nie ma handlera tego samego zdarzenia jednocześnie w bibliotece i w mapie – SoS w komentarzach wprost każe kopiować handler do mapy, a biblioteka gry `US_Respawning.src` ma swoje handlery zakomentowane z dopiskiem, że trzeba je umieścić w skrypcie mapy. Twoje mapy 02_cont/03/04 mają już własne `On VehicleConstructed`, więc biblioteka nie może mieć drugiego.

Biblioteka ma natomiast własne `On MapStart`, `On TargetableSAIL`, `On CommPanelCommand`, `On SailEventCustom` (żadna mapa SSMod ich nie ma). Jeśli kiedyś mapa będzie potrzebować któregoś z nich, trzeba go przenieść z biblioteki do mapy i z niego wywołać `Soviet_MapStart()` / `Soviet_TargetableSAIL(...)` / `Soviet_CommPanelCommand(...)` / `Soviet_SailEventCustom(...)`.

## Funkcje – czy potrzeba zmian w .exe

| Funkcja | Gdzie | Zmiana w .exe? |
|---|---|---|
| Licznik czasu misji | `ss_timer.lua` + `Every 0$1 … ToLua('updateTimer')` | **Nie.** |
| Waypoint do fabryki | `ss_waypoint.lua` + `Soviet_SetFactoryWaypoint` / `Soviet_VehicleConstructed` | **Nie.** |
| Miner (stawianie, detonacja, pole minowe, licznik min) | SAIL | **Nie.** |
| Karczowanie drzew buldożerem / wypalanie miotaczem | SAIL (`IsEnvironmentDestroyable`, `AddComAttackPlace`) | **Nie.** |
| Bomby biologiczne (`MakeContamination` po zniszczeniu/kamikaze, mocniej po Bio3) | SAIL | **Nie.** |
| Luneta snajpera | SAIL (`PlaceSeeing`, `ComAnimCustom`) + `customanimation.txt` | **Nie.** |
| Wykrywanie min radarem USA | SAIL (`ViewMineAtPos`, `SetUnitDisplayNumber`) | **Nie.** |
| Grupy 1-9 z numerkami | `ss_groups.lua` (`FROMOW_GROUPFORMED`, `OW_LFC_ADD`) | **Nie.** |

Wszystkie użyte funkcje silnika (ToLua, TargetableSAIL, CommPanelCommand, SailEventCustom, LFC, MakeContamination, PlaceSeeing, ComAnimCustom, ViewMineAtPos, SetUnitDisplayNumber…) są w silniku 3.0.16.368+, którego SoS wymaga; SSMod wymaga 3.0.16.369. Nie trzeba więc zmieniać OwarOGL.exe ani edytora (ow_editorOGL.exe) – wystarczy skompilować mapy w obecnym edytorze. Nie wymaga to też zmian w CommButtons.dat (OWCommPanelButtons.exe), bo przyciski już tam są.

## Czego nie przeniosłem i dlaczego

- `lua/sos_tree.lua` – to nie jest karczowanie drzew, tylko okienko „bonus umiejętności” z map multiplayer (drzewko rozwoju). Logika drzew jest w SAIL i jest przeniesiona.
- `lua/sos_bio.lua` – to biografie postaci SoS, nie bomby biologiczne. Bomby są w SAIL (przeniesione).
- `lua/sos_upper_panel.lua` – wskaźnik poziomu trudności obok licznika (potrzebuje tekstu `loc(6096)`, którego SSMod nie ma). Wziąłem prostszy licznik z `sos_timer.lua`.
- Punkt zbiórki magazynu (257) i podgląd surowców składu dla obserwatora z `sos_waypoint.lua`/`sos_ingame.lua` – poza issue (patrz propozycje).
- Pojazd Hack (`us_hack`) z `SOS_WeaponsLogic.src` – poza issue.
- GUI: sprawdzone – SSMod nie nadpisuje `InGame/game_main.lua`, więc ma `game.ui.toolbar` i `gamewindow.overlay` z gry podstawowej (to samo co SoS). Dodatkowo `ss_timer.lua` dokleja się do `DoInterfaceChange_Game`, żeby licznik zmieniał grafikę i pozycję przy zmianie interfejsu.

## Propozycje innych rzeczy z SoS (poza issue #28)

1. **Pojazd Hack** – amerykański pojazd przejmujący do 3 wrogich pojazdów sterowanych komputerem w promieniu 12 i mogący je zniszczyć (przycisk 254). SSMod ma już broń 101 i stronę VP_Hack w CommButtons.dat. Źródło: `SoS/Libraries/SOS_WeaponsLogic.src` (sekcja „us_hack script”).
2. **Punkt zbiórki magazynu** – inżynierowie/transportery same zbierają skrzynki spadające w wybranym miejscu. Źródło: `SOS_LuaScript.src` (`SetWarehouseGatheringPoint`, `Every 0$20 trigger warehouseGatheringPoints`) + `sos_waypoint.lua` (znacznik WarehouseGatheringPoint).
3. **Pingi na mapie** (oznaczanie miejsc dla sojuszników). Źródło: `SoS/lua/InGame/game_pings.lua`, grafiki `Interface/SGUI/Pings`.
4. **Okno dyplomacji w grze** – zmiana sojuszy z poziomu GUI. Źródło: `SoS/lua/sos_diplomacy.lua`, `InGame/game_diplomacy.lua`, `SGUI/dip_icons.png`.
5. **Wskaźnik poziomu trudności przy liczniku czasu** – I/II/III/IV obok zegara. Źródło: `SoS/lua/sos_upper_panel.lua` + `ToLua('displayDifficulty(...)')` w `SOS_LuaScript.src`.
6. **Podgląd surowców składu** (skrzynki/ropa/syberyt nad zaznaczonym składem). Źródło: `sos_waypoint.lua` (`displayAmountOfResourcesDepot`) + `sos_ingame.lua`; w SoS tylko dla obserwatora, łatwo włączyć dla gracza.

---

# Raport końcowy (stan plików na 2026-12-13, ok. 16:45)

## 1. SAIL – `Libraries\Soviet_WeaponsLogic.src`
Wymaga: `Soviet_GlobalVars` (ID broni) i `Soviet_Functions` (`Join`, `Count`).

**Pomocnicze (lokalne, nieeksportowane)**
- `SW_IndexOf(array, value)` – indeks elementu w tablicy (0, gdy go nie ma).
- `SW_UnitGoingToXY(unit, x, y)` – czy pierwsze zadanie jednostki to ruch na x,y.
- `SW_SortHexesByDistance(unit, list)` – sortuje hexy rosnąco wg odległości od jednostki.
- `SW_GetDirFromHex(x1, y1, x2, y2)` – kierunek (0-5) z jednego hexa na drugi.
- `SW_DestroyableEnvInRange(x, y, r)` – lista niszczalnych drzew/krzaków w promieniu r.
- `SW_MineHexesInRange(x, y, r)` – lista hexów z minami w promieniu r.

**Start mapy / licznik czasu**
- `Soviet_MapStart()` – po starcie/wczytaniu czyści grupy w Lua i odsyła waypointy fabryk.
- `Every 0$1` – co sekundę `ToLua('updateTimer(tick)')` (licznik czasu misji).
- `On MapStart(p)` – woła `Soviet_MapStart()`.

**Waypoint fabryki**
- Zmienne: `soviet_factoryWaypoints` ([strona, fabryka, x, y]), `soviet_wpQueue` (kolejka pojazdów).
- `Soviet_SetFactoryWaypoint(factory, x, y)` – ustawia/zmienia/usuwa waypoint (przycisk 256 GoToParking).
- `Soviet_UpdateFactoryWaypoints()` – wysyła waypointy do Lua (`resetFactoryWaypoint` / `setFactoryWaypointXY`).
- `Soviet_VehicleConstructed(vehicle, factory)` – wołane z `On VehicleConstructed` mapy; rejestruje minera i dopisuje pojazd do kolejki (bez czekania).
- `Soviet_WaypointProcess(entry)` – wysyła pojazd na waypoint (ręczny: kierowca jedzie, wysiada i wraca; zdalny: łączy i jedzie; komputer: po 3 s).
- `Every 10 trigger soviet_wpQueue` – obsługuje kolejkę.

**Przyciski celowane**
- `Soviet_TargetableSAIL(cmd, unit, selectedUnit, x, y)` – rozdziela 250-253, 255, 256, 258 na funkcje niżej.
- `On TargetableSAIL(...)` – woła ją dla cmd 200-299.

**Bomba biologiczna (ar_bio_bomb = 83)**
- Zmienna `soviet_bioBombs` ([bomba, x, y, strona]).
- `Soviet_BioBombContaminationXY(x, y, side)` – skażenie `MakeContamination` (10 s / 2700, po Bio3 20 s / 3000).
- `Every 3 trigger ...` – śledzi bomby; gdy bomba zginie, skaża jej ostatnią pozycję (nic nie trzeba w `On UnitDestroyed`).

**Drzewa**
- `Soviet_CutTreeXYR(bulldozer, x, y, r)` – buldożer jedzie po wszystkich drzewach w promieniu 12 (przycisk 255).
- `Soviet_BurnTreeXYR(flame, x, y, r)` – miotacz ostrzeliwuje drzewa w promieniu 8 od najbliższego, pomija już spalone (przycisk 258).

**Miner (ar_miner = 81)**
- Zmienne: `soviet_initMiner`, `soviet_minersList`, `soviet_minerMinesList`, `soviet_minesLimitPerVehicle` (10).
- `Every 0$1 trigger not soviet_initMiner` – inicjalizacja i rejestracja minerów na mapie.
- `Soviet_RegisterMiner(unit)` – dopisuje minera do listy.
- `Every 0$1 trigger soviet_initMiner and ...` – licznik min nad minerem, usuwanie min zniszczonego minera, wybuch miny pod wrogiem.
- `Soviet_MinerPlaceMine(unit, x, y)` – jedzie i stawia minę (przycisk 250).
- `Soviet_MinerDetonateMine(unit, x, y)` – detonuje swoje miny w promieniu 6 (przycisk 251).
- `Soviet_MinerCreateMinefield(unit, x, y)` – losowe pole minowe wokół celu do limitu (przycisk 252).

**Luneta snajpera**
- `Soviet_ComBinocular(unit, x, y)` – snajper podchodzi, obraca się, animacja (customanimation ID 1) i na 3 s odkrywa teren 8 hexów dalej (zasięg 12, po Opto2 16) (przycisk 253).

**Wykrywanie min radarem USA**
- `Soviet_DetectMine(units)` – radar staje, odlicza 6 s (numer nad pojazdem), potem odkrywa miny w promieniu 8.
- `Soviet_RevealMinesAround(unit)` – odkrywa miny wokół pojazdu.
- `Soviet_CommPanelCommand(units, p1, p2, p3, p4, p5)` – p1 = 103 (przycisk MineDetector) → `Soviet_DetectMine`.
- `On CommPanelCommand(...)` – woła ją.

**Odzywka o radiacji (bez zmian)**
- `Soviet_SailEventCustom(event, p1..p6)` – zdarzenie 7101 z weapons.lua → `ForceExclamation`.
- `On SailEventCustom(...)` – woła ją.

## 2. Lua (pliki przemianowane przez Mietka na `soviet_*.lua`)
**`lua\soviet_timer.lua`** (dawniej ss_timer.lua)
- `ssTimerTexture()` – ścieżka timer.png wg interfejsu (Amer/Arab/Rus, inaczej Rus).
- tworzy `game.ui.timer` + `game.ui.timer.label` obok paska narzędzi.
- `DoInterfaceChangeTimer()` – zmienia grafikę i pozycję licznika.
- nakładka na `DoInterfaceChange_Game()` – po zmianie interfejsu woła `DoInterfaceChangeTimer`.
- `updateTimer(tick)` – ustawia tekst GG:MM:SS (wołane z SAIL).

**`lua\soviet_waypoint.lua`** (dawniej ss_waypoint.lua)
- `displayFactoryWaypointXY(SIDE, UNIT_ID, X, Y)` – rysuje znacznik FactoryWaypoint<strona>.png.
- `clearFactoryWaypoint()` – usuwa znacznik.
- `setFactoryWaypointXY(SIDE, ID, X, Y)` / `resetFactoryWaypoint()` – dane waypointów z SAIL.
- nakładka na `FROMOW_INFOPANEL_UPDATE(DATA)` – zapamiętuje zaznaczoną jednostkę.
- `ssWaypointOnTick(FRAMETIME)` (podpięte pod `gamewindow.overlay.onTick`) – pokazuje znacznik, gdy zaznaczona jest fabryka z waypointem.

**`lua\soviet_groups.lua`** (dawniej ss_groups.lua)
- `FROMOW_GROUPFORMED(GROUPID, COUNT, ARRAY)` – zapamiętuje skład grup 1-9.
- `LFC_GET_UNITPANEL_ICONS_CALLBACK(UNIT, LICON, RICON)` – zwraca ikonę numeru grupy (14+n, 24 = kilka grup).
- `OW_LFC_ADD(LFC_GET_UNITPANEL_ICONS, ...)` – rejestracja callbacku.

**`lua\soviet_init.lua`** – include `soviet_timer`, `soviet_waypoint` i grup. **UWAGA: literówka `include('sovie_groups');` – plik nazywa się `soviet_groups.lua`, trzeba poprawić na `include('soviet_groups');`.**

## 3. Inne zmienione pliki
- `Missions\__RU\01,02,02_cont,03,04\librarysources.txt` – dopisane `Soviet_WeaponsLogic` (i `Soviet_GlobalVars`, gdzie brakowało).
- `Missions\__RU\05\librarysources.txt`, `testy\librarysources.txt` – `Soviet_GlobalVars`, `Soviet_Functions`, `Soviet_WeaponsLogic`.
- `02_cont\Events.src`, `03\Events.src`, `04\Events.src` – jedna linijka `Soviet_VehicleConstructed(...)` na początku `On VehicleConstructed`.
- `01\Events.src`, `02\Functions.src`, `testy\Main.src` – dopisany cały `On VehicleConstructed` z `Soviet_VehicleConstructed`.
- `testy\sources.txt` – `ENABLED Main` zamiast `ENABLED testy`.
- `Data\GameInit\customanimation.txt` – nowy (animacja lunety).
- `Sound\PlantMine.wav`, `Sound\mineDetector.wav` – nowe (miner, wykrywacz min).

## 4. Usunięte / przeniesione (backup: `Mods\SSMod_backup_2026-12-13\`)
- `Libraries\Soviet_WeaponsEvents.src` → `SSMod_backup_2026-12-13\Libraries\` (zastąpiony przez Soviet_WeaponsLogic.src).
- `Missions\__RU\testy\testy.src` → `SSMod_backup_2026-12-13\Missions\__RU\testy\testy.src`.
- Kopie oryginałów zmienionych map (`Events.src`, `Functions.src`, `Main.src`, `sources.txt`, `librarysources.txt`) → `SSMod_backup_2026-12-13\Missions\__RU\<mapa>\`.
- `SSMod_backup_2026-12-13\Libraries\Soviet_WeaponsLogic.before_join.src` – stara wersja biblioteki (przed cofnięciem SW_Join/SW_Count).

Zmiany w .exe: żadne nie są potrzebne.
