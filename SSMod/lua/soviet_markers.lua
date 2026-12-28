--[[
	Znaczniki na mapie: punkt zbiorki fabryki, numery grup, miny i zasiegi.

	Czesci pliku (kolejnosc ma znaczenie):
	  1. waypoint
	  2. groups
	  3. mines
	  4. ranges
]]--

-- ######################################################################
-- 1. waypoint
-- ######################################################################

--[[
	Sowiecka Supremacja - waypoint fabryki (issue #28)
	Przeniesione z Sand of Siberia (lua/sos_waypoint.lua + fragment lua/sos_ingame.lua, autor: Serpent).

	Przycisk "GoToParking" (IT_TARGETABLESAIL 256, CommButtons.dat) -> SAIL
	Soviet_SetFactoryWaypoint (Libraries/Soviet_WeaponsLogic.src), ktory przez ToLua wola
	resetFactoryWaypoint() / setFactoryWaypointXY(SIDE, ID, X, Y).
	Gdy gracz zaznaczy fabryke, nad punktem zbiorki rysuje sie znacznik
	Interface/SGUI/waypoint/FactoryWaypoint<SIDE>.png.
]]--

FACTORY_WAYPOINTS = {};
FACTORY_ACTIVE_WAYPOINT = {
	ID = 0,
	UNIT_ID = 0,
	X = 0,
	Y = 0
};

SS_SELECTED_UNIT = nil;

function displayFactoryWaypointXY(SIDE, UNIT_ID, X, Y)
	if FACTORY_ACTIVE_WAYPOINT.X ~= X or FACTORY_ACTIVE_WAYPOINT.Y ~= Y then
		clearFactoryWaypoint();

		local hex = OW_HEXTOSCREEN(X, Y);

		gamewindow.overlay.waypoint = getElementEX(
			gamewindow.overlay,
			anchorNone,
			XYWH(hex.X - 15, hex.Y - 12, 30, 24),
			true,
			{
				texture = 'SGUI/waypoint/FactoryWaypoint' .. SIDE .. '.png'
			}
		);

		FACTORY_ACTIVE_WAYPOINT = {
			ID = gamewindow.overlay.waypoint.ID,
			UNIT_ID = UNIT_ID,
			X = X,
			Y = Y
		};
	end;
end;

function clearFactoryWaypoint()
	if FACTORY_ACTIVE_WAYPOINT.ID > 0 then
		sgui_delete(FACTORY_ACTIVE_WAYPOINT.ID);

		FACTORY_ACTIVE_WAYPOINT = {
			ID = 0,
			UNIT_ID = 0,
			X = 0,
			Y = 0
		};
	end;
end;

function setFactoryWaypointXY(SIDE, ID, X, Y)
	ID = tonumber(ID);

	FACTORY_WAYPOINTS[ID] = {
		tonumber(SIDE),
		ID,
		tonumber(X),
		tonumber(Y)
	};
end;

function resetFactoryWaypoint()
	FACTORY_WAYPOINTS = {};
end;

-- zapamietanie zaznaczonej jednostki (panel informacyjny)
SS_OLD_FROMOW_INFOPANEL_UPDATE = FROMOW_INFOPANEL_UPDATE;

function FROMOW_INFOPANEL_UPDATE(DATA)
	if SS_OLD_FROMOW_INFOPANEL_UPDATE ~= nil then
		SS_OLD_FROMOW_INFOPANEL_UPDATE(DATA);
	end;

	SS_SELECTED_UNIT = DATA;
end;

-- co klatke: pokaz/ukryj znacznik waypointu zaznaczonej fabryki
function ssWaypointOnTick(FRAMETIME)
	if SS_OLD_GAMEWINDOW_ONTICK ~= nil then
		SS_OLD_GAMEWINDOW_ONTICK(FRAMETIME);
	end;

	if not getVisible(game) then
		return;
	end;

	if SS_SELECTED_UNIT == nil then
		clearFactoryWaypoint();
		return;
	end;

	local selectedUnitID = tonumber(SS_SELECTED_UNIT.ID) or 0;
	local unitKindID = tonumber(SS_SELECTED_UNIT.KIND);
	local unitSide = tonumber(SS_SELECTED_UNIT.SIDE);
	local side = getvalue(OWV_MYSIDE);

	-- KIND 3 = fabryka
	if selectedUnitID > 0 and unitKindID == 3 and FACTORY_WAYPOINTS[selectedUnitID] ~= nil
		and (side == 9 or side == unitSide)
		and (FACTORY_ACTIVE_WAYPOINT.UNIT_ID == 0 or FACTORY_ACTIVE_WAYPOINT.UNIT_ID == selectedUnitID) then
		local point = FACTORY_WAYPOINTS[selectedUnitID];
		displayFactoryWaypointXY(point[1], point[2], point[3], point[4]);
	else
		clearFactoryWaypoint();
	end;
end;

if (gamewindow ~= nil) and (gamewindow.overlay ~= nil) then
	SS_OLD_GAMEWINDOW_ONTICK = gamewindow.overlay.onTick;
	gamewindow.overlay.onTick = ssWaypointOnTick;
end;

-- ######################################################################
-- 2. groups
-- ######################################################################

--[[
	Sowiecka Supremacja - grupy 1-9 z numerkami nad jednostkami (issue #28)
	Przeniesione z Sand of Siberia (fragment lua/sos_ingame.lua, autor: Serpent).

	Silnik wola FROMOW_GROUPFORMED po utworzeniu grupy (Ctrl+1..9),
	a LFC_GET_UNITPANEL_ICONS przy rysowaniu jednostki - zwracamy numer ikony grupy
	(14 + numer grupy; 24 = jednostka w kilku grupach).
	Po wczytaniu mapy SAIL (Soviet_MapStart) czysci te tablice.
]]--

LFC_UNITS_GROUPS = {{}, {}, {}, {}, {}, {}, {}, {}, {}, {}};
LFC_UNITS_CUSTOM_ICON = {};

function FROMOW_GROUPFORMED(GROUPID, COUNT, ARRAY)
	LFC_UNITS_GROUPS[GROUPID + 1] = ARRAY;
end;

function LFC_GET_UNITPANEL_ICONS_CALLBACK(UNIT, LICON, RICON)
	if (#LFC_UNITS_CUSTOM_ICON == 0 and #LFC_UNITS_GROUPS == 0) then
		return LICON, RICON;
	end;

	local ID = tonumber(UNIT.ID);
	local customIcon = -1;
	local groupIcon = -1;

	for i = 1, #LFC_UNITS_GROUPS do
		if LFC_UNITS_GROUPS[i] ~= nil then
			for j = 1, #LFC_UNITS_GROUPS[i] do
				if (ID == LFC_UNITS_GROUPS[i][j]) then
					if groupIcon > -1 then
						groupIcon = 24; -- w kilku grupach
						break;
					end;

					groupIcon = i + 13;
				end;
			end;
		end;
	end;

	for i = 1, #LFC_UNITS_CUSTOM_ICON do
		if (ID == LFC_UNITS_CUSTOM_ICON[i][1]) then
			customIcon = LFC_UNITS_CUSTOM_ICON[i][2];
			break;
		end;
	end;

	return LICON, RICON, customIcon, groupIcon;
end;

OW_LFC_ADD(LFC_GET_UNITPANEL_ICONS, LFC_GET_UNITPANEL_ICONS_CALLBACK, nil);

-- ######################################################################
-- 3. mines
-- ######################################################################

--[[
	Sowiecka Supremacja - kolorowe znaczki min

	Silnik (OwarOGL_SGUI.exe) rysuje kazda mine jednym z dwoch znaczkow
	(Misc/loga/logo_mina, logo_mina_remote), bez wzgledu na rodzaj miny.
	Ten plik dorysowuje nad mina kolorowa animacje jej rodzaju, przykrywajac
	czerwony znaczek silnika (ten sam ksztalt i punkt zaczepienia).

	Liste min prowadzi SAIL (Libraries/Soviet_WeaponsLogic.src, Soviet_SyncMineMarkers)
	i przekazuje ja przez ToLua('setMineMarkers({...})').
	Wpis: {X, Y, RODZAJ, STRONA, {strony, ktore wykryly mine}}

	Klatki: Interface/SGUI/Mines/<rodzaj>_00..15.png (25x29, punkt zaczepienia 12,16),
	przerobione z Misc/loga/logo_mina_<rodzaj>.gma.
]]--

SS_MINE_TYPES = {
	[1] = 'auto',        -- mina postawiona przez pojazd-miner (fioletowa)
	[2] = 'pollution',   -- mina skazajaca 231 (zielona)
	[3] = 'slowness',    -- mina spowalniajaca 232 (zolta)
	[4] = 'sophorific',  -- mina usypiajaca 233 (niebieska)
	[5] = 'teleport'     -- mina teleportujaca 230 (turkusowa)
};

SS_MINE_FRAMES     = 16;
SS_MINE_FRAME_TIME = 0.06;  -- sekundy na klatke
SS_MINE_W          = 25;
SS_MINE_H          = 29;
SS_MINE_ANCHOR_X   = 12;
SS_MINE_ANCHOR_Y   = 16;
SS_MINE_DX         = 0;     -- korekta polozenia, gdyby znaczek nie pokrywal sie ze znaczkiem silnika
SS_MINE_DY         = 0;

SS_MINE_MARKERS = {};       -- klucz 'x_y' -> {X, Y, T, SIDE, REV, EL}
SS_MINE_FRAME   = 0;
SS_MINE_TIME    = 0;

function mineMarkerTexture(T, FRAME)
	return 'SGUI/Mines/' .. SS_MINE_TYPES[T] .. '_' .. string.format('%02d', FRAME) .. '.png';
end;

function mineMarkerVisible(M)
	local side = getvalue(OWV_MYSIDE);

	if side == 9 or M.SIDE == 0 or side == M.SIDE then
		return true;
	end;

	for _, s in ipairs(M.REV) do
		if s == side then
			return true;
		end;
	end;

	return false;
end;

function deleteMineMarker(KEY)
	local m = SS_MINE_MARKERS[KEY];

	if m ~= nil and m.EL ~= nil then
		sgui_delete(m.EL.ID);
	end;

	SS_MINE_MARKERS[KEY] = nil;
end;

function updateMineMarker(M)
	if not mineMarkerVisible(M) then
		if M.EL ~= nil then
			setVisible(M.EL, false);
		end;

		return;
	end;

	if M.EL == nil then
		local hex = OW_HEXTOSCREEN(M.X, M.Y);

		M.EL = getElementEX(
			gamewindow.overlay,
			anchorNone,
			XYWH(hex.X - SS_MINE_ANCHOR_X + SS_MINE_DX, hex.Y - SS_MINE_ANCHOR_Y + SS_MINE_DY, SS_MINE_W, SS_MINE_H),
			true,
			{
				nomouseevent = true,
				texture = mineMarkerTexture(M.T, SS_MINE_FRAME)
			}
		);
	else
		setVisible(M.EL, true);
	end;
end;

-- wolane z SAIL: pelna lista min, ktore maja kolorowy znaczek
function setMineMarkers(LIST)
	if gamewindow == nil or gamewindow.overlay == nil then
		return;
	end;

	local seen = {};

	for _, v in ipairs(LIST) do
		local x, y, t = tonumber(v[1]), tonumber(v[2]), tonumber(v[3]);

		if SS_MINE_TYPES[t] ~= nil then
			local key = x .. '_' .. y;
			local m = SS_MINE_MARKERS[key];

			seen[key] = true;

			if m ~= nil and m.T ~= t then
				deleteMineMarker(key);
				m = nil;
			end;

			if m == nil then
				m = {X = x, Y = y, T = t};
				SS_MINE_MARKERS[key] = m;
			end;

			m.SIDE = tonumber(v[4]) or 0;
			m.REV = v[5] or {};
		end;
	end;

	for key, _ in pairs(SS_MINE_MARKERS) do
		if not seen[key] then
			deleteMineMarker(key);
		end;
	end;

	for _, m in pairs(SS_MINE_MARKERS) do
		updateMineMarker(m);
	end;
end;

function clearMineMarkers()
	for key, _ in pairs(SS_MINE_MARKERS) do
		deleteMineMarker(key);
	end;
end;

-- co klatke: animacja znaczkow
function ssMinesOnTick(FRAMETIME)
	if SS_OLD_MINES_ONTICK ~= nil then
		SS_OLD_MINES_ONTICK(FRAMETIME);
	end;

	if next(SS_MINE_MARKERS) == nil then
		return;
	end;

	local dt = tonumber(FRAMETIME) or 0;

	if dt > 1 then
		dt = dt / 1000; -- na wypadek, gdyby silnik podawal milisekundy
	end;

	SS_MINE_TIME = SS_MINE_TIME + dt;

	if SS_MINE_TIME < SS_MINE_FRAME_TIME then
		return;
	end;

	SS_MINE_TIME = 0;
	SS_MINE_FRAME = (SS_MINE_FRAME + 1) % SS_MINE_FRAMES;

	for _, m in pairs(SS_MINE_MARKERS) do
		if m.EL ~= nil and getVisible(m.EL) then
			setTexture(m.EL, mineMarkerTexture(m.T, SS_MINE_FRAME));
		end;
	end;
end;

if (gamewindow ~= nil) and (gamewindow.overlay ~= nil) then
	SS_OLD_MINES_ONTICK = gamewindow.overlay.onTick;
	gamewindow.overlay.onTick = ssMinesOnTick;
end;

-- ######################################################################
-- 4. ranges
-- ######################################################################

--[[
	Sowiecka Supremacja - rysowanie zasiegow na mapie

	1. Zasieg skladu i magazynu przy stawianiu budynku: pierscien idzie za kursorem,
	   tak jak duch budynku. Przy skladzie rysuja sie dwa: jasny = sklad,
	   rzadszy zewnetrzny = magazyn (po ulepszeniu).
	2. Zasieg broni wybranej na liscie bunkra / wiezyczki: kolo wokol budynku,
	   dla broni z zasiegiem minimalnym takze wewnetrzne czerwone kolo.
	3. Zasieg gotowego skladu / magazynu, gdy budynek jest zaznaczony.

	4. Zasieg wykrywania min przez pojazd z radarem USA, gdy jest zaznaczony, a technologia
	   Wykrywacz min (101) jest zbadana.

	Pozycje skladow, magazynow, bunkrow i wiezyczek oraz zbadane technologie podaje SAIL
	(Libraries/Soviet_WeaponsLogic.src) przez ToLua: ssRangeBuilding, ssRangeTechs, ssRangeRadar, ssRangeSync.
	SAIL wysyla tylko jednostki gracza i sojusznikow, wiec przy obcych nic sie nie rysuje.

	Pomysl z RHM (ghostrange.lua, autor: Gelwe), kod napisany od nowa.
	Przelacznik: 'ranges' w soviet_settings.lua.
]]--

-- wartosci z Data/GameInit/game.txt; po zmianie tam trzeba zmienic i tutaj
SS_RANGE_DEPOT         = 28;  -- MAX_DISTANCE
SS_RANGE_DEPOT_BONUS   = 12;  -- MAX_DISTANCE_BONUS (magazyn)
SS_RANGE_TURRET_SINGLE = 1;   -- TURRET_RANGE_BONUS, pierwsza liczba
SS_RANGE_TURRET_MULTI  = 3;   -- TURRET_RANGE_BONUS, druga liczba (multi i skirmish)

-- ULEPSZENIA ZASIEGU BRONI NA BUNKRACH I WIEZYCZKACH
-- Lua nie czyta plikow GameInit, wiec wartosci sa tu przepisane. Po zmianie w upgrades.txt
-- albo custom_upgrades.txt popraw te tabele (SAIL i misji nie trzeba wtedy ruszac).
--   LEVELS = wartosci LEVEL z upgrades.txt, TECHS = technologie poziomow 1, 2, 3 (TECH / TECHEX)

-- 1. Wbudowane w silnik; BASE = bron bazowa (BASE_WEAPON z vehicles.txt albo numer broni).
--    AFTER = liczone po premii wiezyczki, SCALE = mnoznik w procentach zamiast dodawania.
SS_RANGE_UPGRADES = {
	{ ID = 13, BASE = { 7, 28, 45 }, LEVELS = { [0] = 0, [2] = 2 },              TECHS = { 51, 52, 53 } },                -- rakiety
	{ ID = 48, BASE = { 8, 48 },     LEVELS = { [0] = 100, [3] = 300 },          TECHS = { 54, 55, 56 }, SCALE = true },  -- rakieta syberytowa
	{ ID = 49, BASE = { 9, 10 },     LEVELS = { [0] = 0, [2] = 1, [3] = 2 },     TECHS = { 60, 61, 62 }, AFTER = true }   -- lasery
};

-- 2. Z custom_upgrades.txt: wpisy TYP RANGE z UNIT BUILDING albo bez linii UNIT.
--    Wpisy UNIT VEHICLE silnik liczy tylko pojazdom, wiec tu ich nie dopisywac.
--    WEAPONS = dokladne numery broni (bez pierwszej liczby z pliku, ktora jest ich iloscia);
--    brak WEAPONS = kazda bron. VALUE = procent (VALUE z pliku, domyslnie 100).
SS_RANGE_CUSTOM = {
	{ ID = 53,  WEAPONS = { 10 },           LEVELS = { [0] = 0, [2] = 1, [3] = 2 }, TECHS = { 60, 61, 62 } },
	{ ID = 61,  WEAPONS = { 2, 26, 91 },    LEVELS = { [0] = 0, [2] = 2 },          TECHS = { 51, 52, 53 } },
	{ ID = 67,  WEAPONS = { 3, 4, 25, 43 }, LEVELS = { [0] = 0, [3] = 2 },          TECHS = { 51, 52, 53 } },
	{ ID = 83,  WEAPONS = { 84 },           LEVELS = { [0] = 0, [2] = 1, [3] = 2 }, TECHS = { 51, 52, 53 } },
	{ ID = 94,  WEAPONS = { 104 },          LEVELS = { [0] = 0, [2] = 2, [3] = 3 }, TECHS = { 51, 52, 53 } },
	{ ID = 102, WEAPONS = { 95 },           LEVELS = { [0] = 0, [3] = 1 },          TECHS = { 51, 52, 53 } },
	{ ID = 104, WEAPONS = { 105 },          LEVELS = { [0] = 0, [2] = 2, [3] = 3 }, TECHS = { 60, 61, 62 } },
	{ ID = 107, WEAPONS = { 102 },          LEVELS = { [0] = 0, [2] = 2 },          TECHS = { 51, 52, 53 } }
};

SS_RANGE_KINDS   = { [32] = true, [33] = true, [46] = true };  -- bunkier, wiezyczka, zdalna wiezyczka

SS_RANGE_RADAR      = 11;   -- numer broni: radar USA (us_radar)

SS_RANGE_W     = 28;  -- wymiary heksu na mapie i tekstury Interface/SGUI/Ranges/hex.png
SS_RANGE_H     = 24;
SS_RANGE_ALPHA = 64;  -- 0..255; 64 = 75% przezroczystosci
SS_RANGE_GRACE = 0.5;  -- sekundy od klikniecia, zanim sprawdzamy, czy tryb budowy trwa

-- grupy znacznikow: kolor i lista elementow (uzywane ponownie, nie kasowane)
ssRanges = {
	pools = {
		depot     = { COLOUR = RGBA(110, 255, 110, SS_RANGE_ALPHA), LIST = {}, COUNT = 0 },
		warehouse = { COLOUR = RGBA(255, 215, 90, SS_RANGE_ALPHA),  LIST = {}, COUNT = 0 },
		builtDepot     = { COLOUR = RGBA(110, 255, 110, SS_RANGE_ALPHA), LIST = {}, COUNT = 0 },
		builtWarehouse = { COLOUR = RGBA(255, 215, 90, SS_RANGE_ALPHA),  LIST = {}, COUNT = 0 },
		weapon    = { COLOUR = RGBA(255, 215, 90, SS_RANGE_ALPHA),  LIST = {}, COUNT = 0 },
		weaponMin = { COLOUR = RGBA(255, 90, 70, SS_RANGE_ALPHA),   LIST = {}, COUNT = 0 },
		radar     = { COLOUR = RGBA(110, 200, 255, SS_RANGE_ALPHA), LIST = {}, COUNT = 0 }
	},
	buildings = {},    -- ID -> {X, Y, SIDE, SEEN}
	radars = {},       -- ID pojazdu z radarem -> {X, Y, SIDE, SEEN, R}; SAIL sprawdza technologie 101
	techs = {},        -- numer technologii -> true, gdy zbadana
	techKey = '',      -- to samo jako tekst, do wykrywania zmian
	techParts = {},
	combo = nil,       -- ID broni wybranej na liscie wiezyczki
	buildKind = nil,   -- 0 sklad, 1 magazyn, nil = nic nie stawiamy
	buildTime = 0,
	buildKey = nil,
	weaponKey = nil,
	builtKey = nil,
	radarKey = nil,
	children = nil,    -- ID przyciskow panelu rozkazow
	buttons = nil      -- OW_GET_COMMPANEL_BUTTONS()
};

-- ---------------------------------------------------------------------
-- GEOMETRIA
-- ---------------------------------------------------------------------

-- Pierscien w odleglosci R heksow (tak silnik liczy zasieg bazy), co STEP heksow.
function ssRanges.hexRing(X, Y, R, STEP)
	local dirs = { {-1, 0}, {-1, -1}, {0, -1}, {1, 0}, {1, 1}, {0, 1} };
	local list = {};
	local x, y, n = X + R, Y + R, 0;

	for _, d in ipairs(dirs) do
		for _ = 1, R do
			if n % STEP == 0 then
				list[#list + 1] = { x, y };
			end;

			x, y, n = x + d[1], y + d[2], n + 1;
		end;
	end;

	return list;
end;

-- Brzeg kola: heksy o odleglosci rzeczywistej <= LIMIT (heks = 86 jednostek),
-- ktore maja sasiada poza kolem. Wzor jak w kodzie strzelania silnika.
function ssRanges.circleRing(X, Y, LIMIT)
	local rows, list = {}, {};
	local top = math.floor(LIMIT / 75);

	for dy = -top, top do
		local half = math.sqrt(LIMIT * LIMIT - 5625 * dy * dy);
		local lo = math.ceil((43 * dy - half) / 86);
		local hi = math.floor((43 * dy + half) / 86);

		if lo <= hi then
			rows[dy] = { lo, hi };
		end;
	end;

	for dy = -top, top do
		local r, up, down = rows[dy], rows[dy - 1], rows[dy + 1];

		if r ~= nil then
			for dx = r[1], r[2] do
				if dx == r[1] or dx == r[2] or up == nil or down == nil
					or dx < down[1] or dx + 1 > down[2] or dx - 1 < up[1] or dx > up[2] then
					list[#list + 1] = { X + dx, Y + dy };
				end;
			end;
		end;
	end;

	return list;
end;

-- ---------------------------------------------------------------------
-- ZNACZNIKI
-- ---------------------------------------------------------------------

function ssRanges.hide(NAME)
	local pool = ssRanges.pools[NAME];

	for i = 1, pool.COUNT do
		setVisible(pool.LIST[i], false);
	end;

	pool.COUNT = 0;
end;

function ssRanges.draw(NAME, HEXES)
	local pool = ssRanges.pools[NAME];
	local n = 0;

	for _, h in ipairs(HEXES) do
		-- poza mapa OW_HEXTOSCREEN zwraca -1, -1
		local p = nil;

		if h[1] >= 1 and h[2] >= 1 then
			p = OW_HEXTOSCREEN(h[1], h[2]);
		end;

		if p ~= nil and not (p.X == -1 and p.Y == -1) then
			n = n + 1;

			local x, y = p.X - SS_RANGE_W / 2, p.Y - SS_RANGE_H / 2;

			if pool.LIST[n] == nil then
				pool.LIST[n] = getElementEX(
					gamewindow.overlay,
					anchorNone,
					XYWH(x, y, SS_RANGE_W, SS_RANGE_H),
					true,
					{
						nomouseevent = true,
						colour1 = pool.COLOUR,
						texture = 'SGUI/Ranges/hex.png'
					}
				);
			else
				setXY(pool.LIST[n], x, y);

				if n > pool.COUNT then
					setVisible(pool.LIST[n], true);
				end;
			end;
		end;
	end;

	for i = n + 1, pool.COUNT do
		setVisible(pool.LIST[i], false);
	end;

	pool.COUNT = n;
end;

-- ---------------------------------------------------------------------
-- SKLAD I MAGAZYN
-- ---------------------------------------------------------------------

function ssRanges.button(ID)
	if ssRanges.buttons == nil then
		ssRanges.buttons = OW_GET_COMMPANEL_BUTTONS();
	end;

	-- PROP_TAG = numer przycisku z CommButtons.dat; tablica tez jest liczona od 0
	local tag = tonumber(sgui_get(ID, PROP_TAG)) or 0;

	return ssRanges.buttons[math.abs(tag)];
end;

-- rodzaj budynku stawianego przyciskiem albo nil
function ssRanges.buttonKind(BUTTON)
	local command = tonumber(BUTTON.COMMAND);
	local value = tonumber(BUTTON.COMMANDSTR);
	local kind = nil;

	if command == 57 then                          -- B_Depot
		kind = 0;
	elseif command == 239 and value ~= nil then    -- budynek wg numeru z buildings.txt
		kind = OW_GET_BUILDING_KIND(value);

		-- dla zlego numeru silnik tez zwraca 0, wiec sklad tylko dla numeru > 0
		if value <= 0 then
			kind = nil;
		end;
	elseif command == 246 then                     -- budynek wg rodzaju
		kind = value;
	end;

	if kind == 0 or kind == 1 then
		return kind;
	end;

	return nil;
end;

-- Klikniecie przycisku panelu rozkazow (takze skrotem klawiszowym).
function ssRangeButtonClick(ID)
	local button = ssRanges.button(tonumber(ID));

	ssRanges.stopBuild();

	if button == nil then
		return;
	end;

	local kind = ssRanges.buttonKind(button);

	if kind ~= nil and SS_SETTING('ranges') then
		ssRanges.buildKind = kind;
		ssRanges.buildTime = 0;
	end;
end;

function ssRanges.stopBuild()
	ssRanges.buildKind = nil;
	ssRanges.buildKey = nil;
	ssRanges.hide('depot');
	ssRanges.hide('warehouse');
end;

-- Podpina klikniecia do 18 przyciskow panelu (9 miejsc po 2 polowki).
function ssRanges.hookButtons()
	ssRanges.children = {};

	for c = 1, 9 do
		local ids = sgui_get(game.ui.commpanel.buttons[c].ID, PROP_CHILDIDS);

		if type(ids) == 'table' then
			for _, id in pairs(ids) do
				local old = sgui_getcallback(id, CALLBACK_MOUSECLICK);

				if type(old) ~= 'string' then
					old = '';
				end;

				ssRanges.children[#ssRanges.children + 1] = { ID = id, PARENT = game.ui.commpanel.buttons[c] };
				set_Callback(id, CALLBACK_MOUSECLICK, 'ssRangeButtonClick(%id);' .. old);
			end;
		end;
	end;
end;

-- Gdy silnik czeka na wskazanie miejsca, w panelu zostaja tylko przyciski Stop (3)
-- i FortStop (4). Kazdy inny widoczny przycisk oznacza koniec stawiania.
function ssRanges.buildActive()
	local any = false;

	for _, c in ipairs(ssRanges.children) do
		if getVisible(c.PARENT) and sgui_get(c.ID, PROP_VISIBLE) then
			local button = ssRanges.button(c.ID);
			local command = button ~= nil and tonumber(button.COMMAND) or 0;

			if command ~= 3 and command ~= 4 then
				return false;
			end;

			any = true;
		end;
	end;

	return any or ssRanges.selectedUnit() ~= nil;
end;

function ssRanges.updateBuild(DT)
	if ssRanges.buildKind == nil then
		return;
	end;

	ssRanges.buildTime = ssRanges.buildTime + DT;

	if ssRanges.buildTime > SS_RANGE_GRACE and not ssRanges.buildActive() then
		ssRanges.stopBuild();
		return;
	end;

	local mouse = SGUI_getmousexy();
	local hex = OW_FINDHEX(mouse.X, mouse.Y);

	if hex == nil or not hex.FOUND then
		ssRanges.buildKey = nil;
		ssRanges.hide('depot');
		ssRanges.hide('warehouse');
		return;
	end;

	local key = hex.X .. '_' .. hex.Y;

	if key == ssRanges.buildKey then
		return;
	end;

	ssRanges.buildKey = key;

	if ssRanges.buildKind == 0 then
		ssRanges.draw('depot', ssRanges.hexRing(hex.X, hex.Y, SS_RANGE_DEPOT, 1));
	end;

	ssRanges.draw('warehouse', ssRanges.hexRing(hex.X, hex.Y, SS_RANGE_DEPOT + SS_RANGE_DEPOT_BONUS, 2));
end;

-- wolane z SAIL co sekunde
function ssRangeBuilding(ID, X, Y, SIDE)
	ssRanges.buildings[tonumber(ID)] = { tonumber(X), tonumber(Y), SIDE = tonumber(SIDE), SEEN = true };
end;

-- koniec listy z SAIL (LIST = 'buildings' albo 'radars'): usuwa wpisy, ktorych w niej nie bylo
function ssRangeSync(LIST)
	for id, u in pairs(ssRanges[LIST]) do
		if u.SEEN then
			u.SEEN = false;
		else
			ssRanges[LIST][id] = nil;
		end;
	end;
end;

-- wpis zaznaczonej jednostki; nil, gdy od ostatniej listy zmienila strone
function ssRanges.position(LIST, UNIT)
	local pos = ssRanges[LIST][tonumber(UNIT.ID) or 0];

	if pos ~= nil and pos.SIDE ~= tonumber(UNIT.SIDE) then
		return nil;
	end;

	return pos;
end;

function ssRanges.stopBuilt()
	ssRanges.builtKey = nil;
	ssRanges.hide('builtDepot');
	ssRanges.hide('builtWarehouse');
end;

-- gotowy sklad (KIND 0) albo magazyn (KIND 1) jest zaznaczony
function ssRanges.updateBuilt()
	local u = SS_SELECTED_UNIT;
	local kind, pos = nil, nil;

	if type(u) == 'table' then
		kind = tonumber(u.KIND);

		if kind == 0 or kind == 1 then
			pos = ssRanges.position('buildings', u);
		end;
	end;

	if pos == nil then
		if ssRanges.builtKey ~= nil then
			ssRanges.stopBuilt();
		end;

		return;
	end;

	local key = table.concat({ u.ID, kind, pos[1], pos[2] }, '_');

	if key == ssRanges.builtKey then
		return;
	end;

	ssRanges.stopBuilt();
	ssRanges.builtKey = key;

	if not SS_SETTING('ranges') then
		return;
	end;

	if kind == 0 then
		ssRanges.draw('builtDepot', ssRanges.hexRing(pos[1], pos[2], SS_RANGE_DEPOT, 1));
	else
		ssRanges.draw('builtWarehouse', ssRanges.hexRing(pos[1], pos[2], SS_RANGE_DEPOT + SS_RANGE_DEPOT_BONUS, 1));
	end;
end;

-- ---------------------------------------------------------------------
-- WYKRYWANIE MIN RADAREM
-- ---------------------------------------------------------------------

-- wolane z SAIL kilka razy na sekunde
function ssRangeRadar(ID, X, Y, R, SIDE)
	ssRanges.radars[tonumber(ID)] = { tonumber(X), tonumber(Y), SIDE = tonumber(SIDE), SEEN = true, R = tonumber(R) };
end;

function ssRanges.stopRadar()
	ssRanges.radarKey = nil;
	ssRanges.hide('radar');
end;

function ssRanges.updateRadar()
	local unit = ssRanges.selectedUnit();
	local pos = nil;

	if unit ~= nil and tonumber(unit.TYP) == 2 and tonumber(unit.WEAPON) == SS_RANGE_RADAR
		and SS_SETTING('ranges') then
		pos = ssRanges.position('radars', unit);
	end;

	if pos == nil then
		if ssRanges.radarKey ~= nil then
			ssRanges.stopRadar();
		end;

		return;
	end;

	local key = table.concat({ unit.ID, pos[1], pos[2], pos.R }, '_');

	if key == ssRanges.radarKey then
		return;
	end;

	ssRanges.radarKey = key;
	ssRanges.draw('radar', ssRanges.hexRing(pos[1], pos[2], pos.R, 1));
end;

-- ---------------------------------------------------------------------
-- BRON WIEZYCZKI
-- ---------------------------------------------------------------------

-- wolane z SAIL co sekunde: stan technologii od numeru FIRST, po jednym znaku (1 = zbadana)
function ssRangeTechs(FIRST, STATES)
	FIRST = tonumber(FIRST);

	if ssRanges.techParts[FIRST] == STATES then
		return;
	end;

	ssRanges.techParts[FIRST] = STATES;

	for i = 1, string.len(STATES) do
		ssRanges.techs[FIRST + i - 1] = (string.sub(STATES, i, i) == '1') or nil;
	end;

	local list = {};

	for id, _ in pairs(ssRanges.techs) do
		list[#list + 1] = id;
	end;

	table.sort(list);
	ssRanges.techKey = table.concat(list, ',');
end;

-- wartosc ulepszenia: najwyzszy poziom ze zbadana technologia (jak get_upgrade_value w silniku)
function ssRanges.upgradeValue(UPGRADE)
	local level = 0;

	for l, tech in pairs(UPGRADE.TECHS) do
		if l > level and ssRanges.techs[tech] then
			level = l;
		end;
	end;

	-- LEVEL n w pliku obowiazuje tez dla wyzszych poziomow
	while UPGRADE.LEVELS[level] == nil and level > 0 do
		level = level - 1;
	end;

	return UPGRADE.LEVELS[level] or 0;
end;

function ssRanges.inList(LIST, VALUE)
	for _, v in ipairs(LIST) do
		if v == VALUE then
			return true;
		end;
	end;

	return false;
end;

function ssRanges.builtInUpgrades(MAX, BASE, AFTER)
	for _, u in ipairs(SS_RANGE_UPGRADES) do
		if (u.AFTER == true) == AFTER and ssRanges.inList(u.BASE, BASE) then
			if u.SCALE then
				MAX = math.floor(MAX * ssRanges.upgradeValue(u) / 100);
			else
				MAX = MAX + ssRanges.upgradeValue(u);
			end;
		end;
	end;

	return MAX;
end;

function ssRanges.customUpgrades(MAX, WEAPON)
	for _, u in ipairs(SS_RANGE_CUSTOM) do
		if u.WEAPONS == nil or ssRanges.inList(u.WEAPONS, WEAPON) then
			local v = ssRanges.upgradeValue(u) * (u.VALUE or 100) / 100;

			-- silnik obcina ulamek w strone zera
			MAX = MAX + (v < 0 and math.ceil(v) or math.floor(v));
		end;
	end;

	return MAX;
end;

-- zaznaczona jednostka; gdy to czlowiek w budynku, to ten budynek
function ssRanges.selectedUnit()
	local u = SS_SELECTED_UNIT;

	if type(u) ~= 'table' or (tonumber(u.ID) or 0) <= 0 then
		return nil;
	end;

	if not SS_RANGE_KINDS[tonumber(u.KIND) or -1] and type(u.INSIDEUNIT) == 'table'
		and (tonumber(u.INSIDEUNIT.ID) or 0) > 0 then
		return u.INSIDEUNIT;
	end;

	return u;
end;

-- zasieg minimalny i maksymalny broni na bunkrze / wiezyczce (w heksach)
function ssRanges.weaponRange(WEAPON)
	local part = OW_GET_VEHICLE_PART_INFO(0, WEAPON);

	if type(part) ~= 'table' or type(part.ATTACK) ~= 'table' or not part.CANATTACK or part.CANATTACK == 0 then
		return 0, 0;
	end;

	local min = tonumber(part.ATTACK.MINRANGE) or 0;
	local max = tonumber(part.ATTACK.MAXRANGE) or 0;
	local base = tonumber(part.BASE_WEAPON) or 0;

	if max <= 0 then
		return 0, 0;
	end;

	if base <= 0 then
		base = WEAPON;
	end;

	-- kolejnosc jak w update_building_parameters w silniku
	max = ssRanges.builtInUpgrades(max, base, false);

	if getvalue(OWV_MULTIPLAYER) or getvalue(OWV_SKIRMISH) then
		max = max + SS_RANGE_TURRET_MULTI;
	else
		max = max + SS_RANGE_TURRET_SINGLE;
	end;

	max = ssRanges.builtInUpgrades(max, base, true);
	max = ssRanges.customUpgrades(max, WEAPON);

	return min, max;
end;

function ssRanges.stopWeapon()
	ssRanges.weaponKey = nil;
	ssRanges.hide('weapon');
	ssRanges.hide('weaponMin');
end;

function ssRanges.updateWeapon()
	local unit = ssRanges.selectedUnit();
	local pos = nil;

	if unit ~= nil and ssRanges.combo ~= nil and SS_RANGE_KINDS[tonumber(unit.KIND) or -1]
		and getVisible(game.ui.commpanel3) then
		pos = ssRanges.position('buildings', unit);
	end;

	if pos == nil then
		if ssRanges.weaponKey ~= nil then
			ssRanges.stopWeapon();
		end;

		return;
	end;

	local key = table.concat({ unit.ID, ssRanges.combo, pos[1], pos[2], ssRanges.techKey }, '_');

	if key == ssRanges.weaponKey then
		return;
	end;

	ssRanges.stopWeapon();
	ssRanges.weaponKey = key;

	if not SS_SETTING('ranges') then
		return;
	end;

	local min, max = ssRanges.weaponRange(ssRanges.combo);

	if max > 0 then
		-- silnik dolicza jeszcze 30 jednostek (ok. 1/3 heksu)
		ssRanges.draw('weapon', ssRanges.circleRing(pos[1], pos[2], max * 86 + 30));

		if min > 1 then
			ssRanges.draw('weaponMin', ssRanges.circleRing(pos[1], pos[2], min * 86 - 1));
		end;
	end;
end;

-- lista broni wiezyczki jest piata; SEL liczone od 0
SS_OLD_RANGES_COMBOS = FROMOW_COMMCOMBOS_UPDATE;

function FROMOW_COMMCOMBOS_UPDATE(DATA)
	if SS_OLD_RANGES_COMBOS ~= nil then
		SS_OLD_RANGES_COMBOS(DATA);
	end;

	local list = DATA[5];
	local item = nil;

	if type(list) == 'table' and type(list.ITEMS) == 'table' then
		item = list.ITEMS[(tonumber(list.SEL) or -1) + 1];
	end;

	ssRanges.combo = item ~= nil and tonumber(item.ID) or nil;
end;

-- ---------------------------------------------------------------------
-- WSPOLNE
-- ---------------------------------------------------------------------

-- po zmianie przelacznika w opcjach
function ssRanges.refresh()
	ssRanges.stopBuild();
	ssRanges.stopWeapon();
	ssRanges.stopBuilt();
	ssRanges.stopRadar();
end;

function ssRangesOnTick(FRAMETIME)
	if SS_OLD_RANGES_ONTICK ~= nil then
		SS_OLD_RANGES_ONTICK(FRAMETIME);
	end;

	if not getVisible(game) then
		if ssRanges.buildKind ~= nil or ssRanges.weaponKey ~= nil or ssRanges.builtKey ~= nil
			or ssRanges.radarKey ~= nil then
			ssRanges.refresh();
		end;

		ssRanges.buildings = {};
		ssRanges.radars = {};
		ssRanges.techs = {};
		ssRanges.techParts = {};
		ssRanges.techKey = '';
		return;
	end;

	if ssRanges.children == nil then
		ssRanges.hookButtons();
	end;

	local dt = tonumber(FRAMETIME) or 0;

	if dt > 1 then
		dt = dt / 1000; -- na wypadek, gdyby silnik podawal milisekundy
	end;

	ssRanges.updateBuild(dt);
	ssRanges.updateWeapon();
	ssRanges.updateBuilt();
	ssRanges.updateRadar();
end;

if (gamewindow ~= nil) and (gamewindow.overlay ~= nil) then
	SS_OLD_RANGES_ONTICK = gamewindow.overlay.onTick;
	gamewindow.overlay.onTick = ssRangesOnTick;
end;
