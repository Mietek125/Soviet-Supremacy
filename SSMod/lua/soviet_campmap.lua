--[[
	Ekran wczytywania i mapa swiata z wyborem misji.

	Czesci pliku (kolejnosc ma znaczenie):
	  1. loading
	  2. campmap
]]--

-- ######################################################################
-- 1. loading
-- ######################################################################

--[[
	Sowiecka Supremacja - ekran wczytywania misji na caly ekran (FullHD i wiecej).

	Wzor: rhm/lua/InGame/game_loading.lua (Gulwe). Bez zmian w .exe i bez zmian w misjach.

	Oryginal pokazuje obraz 1024x768 na srodku czarnego ekranu. Tutaj obraz, ramki i napisy sa
	powiekszane razem. Ramki (linia i polprzezroczyste tlo) rysuje ten plik, nie obraz.
	Pozycje tekstow (piksele obrazu 1024x768) sa w Loading_SidePos (interface.lua gry).

	Grafiki: Interface/LoadImgs/1024, 1920 i 2560 (1024x768, 1920x1440, 2560x1920),
	byle w proporcjach 4:3. Nowe obrazy robi sie BEZ ramek (Tools/LoadingScreenEditor).
	Starym obrazom z ramkami to nie szkodzi: ramki z Lua leza dokladnie na narysowanych.
]]--

-- false = obraz zachowuje proporcje 4:3 (po bokach czarne tlo, takie samo jak na grafikach)
-- true  = obraz rozciagniety na cala szerokosc, jak w RHM (mapa robi sie szersza)
SS_LOADING_STRETCH = false;

-- OBRAZY: Interface/LoadImgs/<folder>/<nazwa>.tga, foldery od najmniejszych (H = wysokosc obrazu).
-- Brany jest najmniejszy obraz nie mniejszy niz wyswietlany. Nazwa moze miec jezyk: RU02_PL.tga
-- przy polskiej grze, RU02_EN.tga przy kazdej innej. Bez jezyka (RU01.tga) = obraz dla wszystkich.
-- W 1024 zawsze zostawiac tez plik bez jezyka: o niego pyta sama gra
SS_LOADING_SIZES = {
	{ Folder = '1024', H = 768 },
	{ Folder = '1920', H = 1440 },
	{ Folder = '2560', H = 1920 },
};

-- RAMKI. false = nie rysuj ramek
SS_LOADING_FRAMES     = true;
SS_LOADING_FRAME_LINE = RGB(38, 127, 0);        -- kolor linii (taki sam jak na starych obrazach)
SS_LOADING_FRAME_BACK = RGBA(6, 20, 8, 170);    -- tlo pod tekstem; ostatnia liczba: 0 = brak, 255 = pelne
SS_LOADING_FRAME_SIZE = 1;                      -- grubosc linii na obrazie 1024x768, rosnie z ekranem

-- polozenie ramek na obrazie 1024x768, razem z linia. Klucz = strona (2 = Rosjanie);
-- strona bez wpisu nie ma ramek z Lua (obrazy z podstawowej gry maja narysowane wlasne)
SS_LOADING_FRAME_POS = {
	[2] = { Top = XYWH(27, 29, 413, 92), Brief = XYWH(47, 572, 223, 177) },
};

-- obrazy z podstawowej gry, ktore maja wlasne ramki narysowane w innym miejscu (nazwa malymi literami):
-- przy nich ramek z Lua nie ma. Ru01 = oryginalny ekran, scenka wejscia do EONa
SS_LOADING_OWN_FRAMES = { ru01 = true };

local BASE_W = 1024;
local BASE_H = 768;

ssLoading = ssLoading or { side = 2, top = false, brief = false };

-- czcionki .DFF maja rozmiar po pierwszym sredniku; inne zostaja bez zmian
function ssLoading.font(name, scale)
	local size = string.match(name, '%.[dD][fF][fF];([%d%.]+)');
	if size == nil then
		return name;
	end;
	return (string.gsub(name, ';[%d%.]+', string.format(';%.3f', tonumber(size) * scale), 1));
end;

-- ramki powstaja raz i sa dziecmi obrazu, wiec znikaja razem z ekranem wczytywania
function ssLoading.createFrames()
	if ssLoading.topFrame ~= nil then
		return;
	end;

	local function create()
		return getElementEX(loading.img, anchorLT, XYWH(0, 0, 10, 10), false, {
			colour1 = SS_LOADING_FRAME_BACK,
			nomouseevent = true,
		});
	end;

	ssLoading.topFrame = create();
	ssLoading.briefFrame = create();
end;

-- ustawia ramke i zwraca jej lewy gorny rog; nil = ramki ma nie byc
function ssLoading.placeFrame(frame, r, kx, ky, show)
	if not show then
		setVisible(frame, false);
		return nil;
	end;

	-- linia jest rysowana na zewnatrz elementu, dlatego element jest mniejszy o jej grubosc
	local line = math.max(1, math.floor(SS_LOADING_FRAME_SIZE * math.min(kx, ky) + 0.5));
	local x1, y1 = math.floor(r.X * kx + 0.5), math.floor(r.Y * ky + 0.5);
	local x2, y2 = math.floor((r.X + r.W) * kx + 0.5), math.floor((r.Y + r.H) * ky + 0.5);

	setXYWH(frame, XYWH(x1 + line, y1 + line, x2 - x1 - 2 * line, y2 - y1 - 2 * line));
	setColour1(frame, SS_LOADING_FRAME_BACK);
	setBorder(frame, BORDER_TYPE_OUTER, line, SS_LOADING_FRAME_LINE);
	setVisible(frame, true);

	return { frame = frame, X = x1 + line, Y = y1 + line };
end;

function ssLoading.layout()
	local sw, sh = ScrWidth, ScrHeight;
	if sw < BASE_W or sh < BASE_H then
		-- maly ekran: zostaje uklad gry, bez ramek z Lua
		if ssLoading.topFrame ~= nil then
			setVisible(ssLoading.topFrame, false);
			setVisible(ssLoading.briefFrame, false);
			setParent(loading_name, loading.img);
			setParent(loading_coord, loading.img);
			setParent(loading_brief, loading.img);
		end;
		return;
	end;

	local kx, ky = sw / BASE_W, sh / BASE_H;
	local k = math.min(kx, ky);
	if not SS_LOADING_STRETCH then
		kx, ky = k, k;
	end;

	local function put(el, r)
		setXYWH(el, XYWH(math.floor(r.X * kx + 0.5), math.floor(r.Y * ky + 0.5),
		                 math.floor(r.W * kx + 0.5), math.floor(r.H * ky + 0.5)));
	end;

	-- tekst w ramce jest jej dzieckiem (zawsze nad tlem), wiec jego pozycja liczy sie od rogu ramki
	local function putIn(el, r, corner)
		if corner == nil then
			setParent(el, loading.img);
			put(el, r);
			return;
		end;

		setParent(el, corner.frame);
		setXYWH(el, XYWH(math.floor(r.X * kx + 0.5) - corner.X, math.floor(r.Y * ky + 0.5) - corner.Y,
		                 math.floor(r.W * kx + 0.5), math.floor(r.H * ky + 0.5)));
	end;

	-- najpierw obraz: napisy sa do niego zakotwiczone i ruszaja sie razem z nim
	local w, h = math.floor(BASE_W * kx + 0.5), math.floor(BASE_H * ky + 0.5);
	setXYWH(loading.img, XYWH(math.floor((sw - w) / 2), math.floor((sh - h) / 2), w, h));

	local pos = Loading_SidePos[ssLoading.side] or Loading_SidePos[2];
	local frames = SS_LOADING_FRAME_POS[ssLoading.side];
	local show = SS_LOADING_FRAMES and not ssLoading.ownFrames and frames ~= nil and not getvalue(OWV_MULTIPLAYER);
	local top, brief;

	ssLoading.createFrames();
	if frames ~= nil then
		-- bez tekstu nie ma ramki
		top = ssLoading.placeFrame(ssLoading.topFrame, frames.Top, kx, ky, show and ssLoading.top);
		brief = ssLoading.placeFrame(ssLoading.briefFrame, frames.Brief, kx, ky, show and ssLoading.brief);
	else
		setVisible(ssLoading.topFrame, false);
		setVisible(ssLoading.briefFrame, false);
	end;

	putIn(loading_name, pos.Name, top);
	putIn(loading_coord, pos.Coord, top);
	putIn(loading_brief, pos.Brief, brief);
	put(loading_text, XYWH(0, 696, BASE_W, 30));
	put(loading_phase, XYWH(0, 726, BASE_W, 20));
	put(loading.textName, XYWH(0, 10, BASE_W, 30));
	put(loading.textGameType, XYWH(0, 40, BASE_W, 30));

	setFontName(loading_name, ssLoading.font(Trebuchet_20, k));
	setFontName(loading_coord, ssLoading.font(Trebuchet_20, k));
	setFontName(loading_brief, ssLoading.font(Tahoma_13, k));
	setFontName(loading_text, ssLoading.font(Tahoma_30B, k));
	setFontName(loading_phase, ssLoading.font(Trebuchet_20, k));
end;

-- pliki .tga z folderu moda, nazwy malymi literami
function ssLoading.fileSet(folder)
	local set = {};
	local list = OW_FILELIST('Interface/LoadImgs/' .. folder, 'tga');
	if type(list) == 'table' then
		for _, file in pairs(list) do
			set[string.lower(tostring(file))] = true;
		end;
	end;
	return set;
end;

-- zamienia LoadImgs/1024/X na obraz w jezyku gry i w rozmiarze pasujacym do ekranu.
-- Kolejnosc: X_PL albo X_EN, potem X bez jezyka, na koncu drugi jezyk; kazdy w najlepszym rozmiarze
function ssLoading.pickImage(filename)
	local path = string.gsub(tostring(filename), '\\', '/');
	local start, name = string.match(path, '^(.-[lL][oO][aA][dD][iI][mM][gG][sS]/)1024/([^/]+)$');
	if name == nil then
		return filename;
	end;
	name = string.gsub(name, '%.%w+$', '');

	local h = BASE_H * math.min(ScrWidth / BASE_W, ScrHeight / BASE_H);
	if SS_LOADING_STRETCH then
		h = ScrHeight;
	end;

	local suffixes = { '_EN', '', '_PL' };
	if string.upper(tostring(getvalue(OWV_LANG))) == 'POL' then
		suffixes = { '_PL', '', '_EN' };
	end;

	local sets = {};
	for i, size in ipairs(SS_LOADING_SIZES) do
		sets[i] = ssLoading.fileSet(size.Folder);
	end;

	for _, suffix in ipairs(suffixes) do
		local result;
		for i, size in ipairs(SS_LOADING_SIZES) do
			if sets[i][string.lower(name .. suffix .. '.tga')] then
				result = start .. size.Folder .. '/' .. name .. suffix .. '.tga';
				if size.H >= h then
					break;
				end;
			end;
		end;
		if result ~= nil then
			return result;
		end;
	end;
	return filename;
end;

if SS_LOADING_OLD_TEXT == nil then
	SS_LOADING_OLD_TEXT  = FROMOW_SETLOADINGTEXT;
	SS_LOADING_OLD_IMAGE = FROMOW_SETLOADIMAGE;
end;

function FROMOW_SETLOADINGTEXT(Side, Name, Coord, Brief)
	SS_LOADING_OLD_TEXT(Side, Name, Coord, Brief);
	ssLoading.side = Side;
	ssLoading.top = (Name or '') ~= '' or (Coord or '') ~= '';
	ssLoading.brief = (Brief or '') ~= '';
	ssLoading.layout();
end;

function FROMOW_SETLOADIMAGE(filename)
	local name = string.match(string.gsub(tostring(filename), '\\', '/'), '([^/]+)$') or '';
	ssLoading.ownFrames = SS_LOADING_OWN_FRAMES[string.lower((string.gsub(name, '%.%w+$', '')))] == true;
	ssLoading.layout();
	SS_LOADING_OLD_IMAGE(ssLoading.pickImage(filename));
end;

-- ######################################################################
-- 2. campmap
-- ######################################################################

--[[
	Sowiecka Supremacja - mapa swiata z wyborem misji (zamiast drzewka kampanii).

	Wzor: rhm/lua/campmap.lua (Gulwe). Dziala w nowoczesnym i klasycznym menu, bez zmian w .exe.

	JAK DODAC MISJE
	1. Dopisz linijke w SS_CAMPMAP_MISSIONS: numer misji (MISSION z missions.dat),
	   X / Y = punkt na mapaswiata.png w pikselach (1920x1440), NAME = numer tekstu.
	   Ekrany wczytywania Interface/LoadImgs/1024 to ta sama mapa: X i Y z ekranu razy 1.875.
	2. Dopisz nazwe w Texts/LangPOL.wri i LangEng.wri (numery od 15611).
	ABOVE = true daje podpis nad znacznikiem (gdy znaczniki sa blisko siebie).
	AFTER = numer misji, po ktorej ta sie odblokowuje; bez wpisu poprzedni numer
	(potrzebne tylko przy rozgalezieniach, np. misja 16 po misji 11).

	MISJE, KTORYCH NIE MA
	Punkt mozna wpisac na zapas: pokaze sie dopiero, gdy w modzie jest skompilowana misja
	(np. Missions/__RU/06/code.bin). Lua nie umie odczytac headers.wri, dlatego sprawdzany
	jest folder misji.

	ODBLOKOWYWANIE I WYNIKI
	Misja 1 jest dostepna zawsze, kazda nastepna po ukonczeniu poprzedniej. Klikniecie misji
	pokazuje wyniki, ktore gracz w niej zdobyl, i przycisk "Zagraj".
	Czerwony X przy wyniku kasuje go tak samo jak "Skasuj" w zwyklym drzewku.

	ROZMIAR
	Cala mapa jest zawsze widoczna, na srodku i bez rozciagania: gdy sie nie miesci,
	jest pomniejszana, a na wiekszym ekranie zostaje w swoim rozmiarze.

	Gra (OW_loadcampaign) tworzy kafelki drzewka w podanym scrollboksie. Kafelek to UKONCZONA
	misja: 'Ru03-5$1$0$X' = misja 3, historia przejsc 5, 1, 0 i litera wyniku (poziom, medale).
	Zeby zagrac misje 4, klika sie kafelek misji 3 (OW_campclick), a misje 1 - sam poczatek 'Ru'.
]]--

SS_CAMPMAP_TEXTURE = 'mapaswiata.png';
SS_CAMPMAP_W = 1920;
SS_CAMPMAP_H = 1440;

SS_CAMPMAP_MISSIONS = {
	Ru = {
		[1] = { X = 1543, Y = 609, NAME = 15611, ABOVE = true },
		[2] = { X = 1467, Y = 618, NAME = 15612 },
		[3] = { X = 859,  Y = 564, NAME = 15613 },
		[4] = { X = 1262, Y = 853, NAME = 15614, ABOVE = true },
		[5] = { X = 1136, Y = 517, NAME = 15615 },
	},
};

local LOC_HINT    = 15600;   -- "Wybierz misje na mapie"
local LOC_TREE    = 15601;   -- "Drzewko misji"
local LOC_MAP     = 15602;   -- "Mapa swiata"
local LOC_VHARD   = 15603;   -- "Bardzo trudny"
local LOC_RESULTS = 15605;   -- "Twoje wyniki:"
local LOC_PLAY    = 15606;   -- "Zagraj"
local LOC_REPLAY  = 15607;   -- "Zagraj ponownie"
local LOC_CHOOSE  = 15608;   -- "Zagraj po wyniku z misji %d:"
local LOC_AFTER   = 15609;   -- "po wyniku %d"

local MARKER   = 40;
local ICON     = 14;
local ROW      = 32;
local POPUP_W  = 316;
local DELETE   = 18;
local SIDE_W   = 230;
local SIDE_H   = 200;
local SIDE_UP  = 370;    -- o tyle w gore ida kontrolki klasycznego paska (nad nimi byl tylko opis drzewka)
local GOLD     = RGB(230, 200, 90);
local TEXT     = RGB(235, 235, 220);
local DIM      = RGB(185, 185, 170);
local FRAME    = RGBA(200, 200, 180, 120);

ssCampMap = { camp = '', results = {}, markers = {}, tree = false, runVisible = false };

-- ---------------------------------------------------------------------
-- OKNA GRY
-- ---------------------------------------------------------------------

-- okno, w ktorym gra wczytala drzewko, i jego rozmiar; nil = nieznane okno
function ssCampMap.findHost(scrollID)
	if campscrollbox ~= nil and scrollID == campscrollbox.ID then
		-- przy otwieraniu okno ma szerokosc 0 i sie rozwija, wiec bierzemy docelowa;
		-- przyciski i poziom trudnosci sa poza oknem, w pasku po lewej
		return { window = campwindow, W = campWidth - 5, H = getHeight(campwindow), MAPW = campWidth - 5 };
	end;

	local tree = menu.window_campaign_tree;

	if tree ~= nil and scrollID == tree.panel.scrollbox.ID then
		-- MAPW = miejsce na mape: panel z przyciskami po prawej nie moze zaslaniac znacznikow
		return { window = tree, W = getWidth(tree), H = getHeight(tree), panel = tree.panel, MAPW = getWidth(tree) - SIDE_W - 10 };
	end;

	return nil;
end;

-- skala i polozenie mapy: nigdy nie powieksza i zachowuje proporcje
function ssCampMap.fit(host)
	local s = math.min(1, host.MAPW / SS_CAMPMAP_W, host.H / SS_CAMPMAP_H);
	local w = math.floor(SS_CAMPMAP_W * s + 0.5);
	local h = math.floor(SS_CAMPMAP_H * s + 0.5);

	return s, math.min(math.floor((host.W - w) / 2), math.floor(host.MAPW - w)), math.floor((host.H - h) / 2), w, h;
end;

-- ---------------------------------------------------------------------
-- WYNIKI Z KAFELKOW DRZEWKA
-- ---------------------------------------------------------------------

-- rozklada nazwe zapisu na misje i wynik; nil = to nie jest ukonczona misja
function ssCampMap.parse(key)
	local number, branch, history, code = string.match(string.sub(key, string.len(ssCampMap.camp) + 1), '^(%d%d)([ab]?)%-([%d%$]*)(.+)$');

	if number == nil then
		return nil;
	end;

	-- litera: gwiazdka * 12 + medale * 3 + poziom trudnosci - 1
	local value = string.byte(code) - string.byte('A');
	local diff = value % 3 + 1;

	-- poziom powyzej 3 ma dodatkowy znak i 'z'. Poziom 255 ('=z') to puste pole, ktore gra
	-- dostawia po zaznaczonej misji: jeszcze nieprzejdziona, wiec nic nie odblokowuje
	if string.len(code) == 3 and string.sub(code, 3) == 'z' then
		diff = (string.byte(code, 2) - 62) % 256;
	end;

	if value < 0 or value > 23 or diff == 255 then
		return nil;
	end;

	-- 12a = misja 16, 12b = misja 20 (tak numeruje je gra)
	local mission = tonumber(number) + (branch == 'a' and 4 or (branch == 'b' and 8 or 0));
	local result = { KEY = key, MISSION = mission, DIFF = diff, MEDALS = math.floor(value % 12 / 3), STAR = value >= 12, HISTORY = {} };

	for n in string.gmatch(history, '%d+') do
		result.HISTORY[#result.HISTORY + 1] = tonumber(n);
	end;

	return result;
end;

-- wyniki wedlug misji, od najstarszego przejscia
function ssCampMap.collect(first, last)
	local results, seen, found = {}, {}, false;

	for id = first + 1, last - 1 do
		if sgui_exists(id) then
			local key = string.match(sgui_getcallback(id, CALLBACK_MOUSECLICK) or '', "OW_campclick%('([^']+)'%)");

			-- kafelek i jego medale to osobne elementy z ta sama nazwa
			if key ~= nil and not seen[key] then
				seen[key] = true;
				found = true;

				local result = ssCampMap.parse(key);

				if result ~= nil then
					results[result.MISSION] = results[result.MISSION] or {};
					table.insert(results[result.MISSION], result);
				end;
			end;
		end;
	end;

	for _, list in pairs(results) do
		table.sort(list, function(a, b)
			for i = 1, math.min(#a.HISTORY, #b.HISTORY) do
				if a.HISTORY[i] ~= b.HISTORY[i] then
					return a.HISTORY[i] < b.HISTORY[i];
				end;
			end;

			return a.KEY < b.KEY;
		end);
	end;

	return results, found;
end;

-- folder misji: 6 -> '06', 16 -> '12a', 20 -> '12b' (odwrotnosc numeracji z parse)
function ssCampMap.folder(mission)
	if mission >= 20 then
		return string.format('%02db', mission - 8);
	elseif mission >= 16 then
		return string.format('%02da', mission - 4);
	end;

	return string.format('%02d', mission);
end;

-- czy w modzie jest skompilowana misja
function ssCampMap.hasFiles(mission)
	local files = OW_FILELIST('Missions/__' .. ssCampMap.camp .. '/' .. ssCampMap.folder(mission), 'bin');

	if type(files) == 'table' then
		for _, file in pairs(files) do
			if string.lower(tostring(file)) == 'code.bin' then
				return true;
			end;
		end;
	end;

	return false;
end;

-- punkty z tabeli, ktorych misje istnieja. OW_FILELIST nie widzi paczek .owp, wiec gdy nie ma
-- zadnego pliku (mod spakowany), zostaja wszystkie punkty zamiast pustej mapy
function ssCampMap.existing()
	local all = SS_CAMPMAP_MISSIONS[ssCampMap.camp];
	local found = {};

	for mission, def in pairs(all) do
		if ssCampMap.hasFiles(mission) then
			found[mission] = def;
		end;
	end;

	if next(found) == nil then
		return all;
	end;

	return found;
end;

-- skad mozna zaczac misje: poczatek kampanii albo kazdy wynik poprzedniej misji
function ssCampMap.startsOf(mission)
	if mission == 1 then
		return { { KEY = ssCampMap.camp } };
	end;

	local def = SS_CAMPMAP_MISSIONS[ssCampMap.camp][mission];

	return ssCampMap.results[def.AFTER or (mission - 1)] or {};
end;

function ssCampMap.diffName(diff)
	if diff == 1 then
		return loc(TID_Main_Menu_Campaign_American_Adventurer);
	elseif diff == 2 then
		return loc(TID_Main_Menu_Campaign_American_Commander);
	elseif diff == 3 then
		return loc(TID_Main_Menu_Campaign_American_Master_Strategist);
	end;

	return loc(LOC_VHARD);
end;

-- najlepszy wynik misji: najpierw medale, potem poziom trudnosci
function ssCampMap.best(mission)
	local best = nil;

	for _, result in ipairs(ssCampMap.results[mission] or {}) do
		if best == nil or result.MEDALS * 1000 + result.DIFF > best.MEDALS * 1000 + best.DIFF then
			best = result;
		end;
	end;

	return best;
end;

-- trzy medale (niezdobyte sa ciemne) i gwiazdka, jesli jest
function ssCampMap.addMedals(parent, x, y, result)
	for i = 1, 3 do
		getElementEX(parent, anchorLT, XYWH(x + (i - 1) * (ICON + 2), y, ICON, ICON), true, {
			texture = i <= result.MEDALS and 'SGUI/campmap/medal.png' or 'SGUI/campmap/medal_off.png',
			nomouseevent = true,
		});
	end;

	if result.STAR then
		getElementEX(parent, anchorLT, XYWH(x + 3 * (ICON + 2), y, ICON, ICON), true, {
			texture = 'SGUI/campmap/star.png',
			nomouseevent = true,
		});
	end;
end;

-- ---------------------------------------------------------------------
-- OKIENKO MISJI: WYNIKI I START
-- ---------------------------------------------------------------------

function ssCampMap.hidePopup()
	if ssCampMap.popup ~= nil then
		sgui_delete(ssCampMap.popup.ID);
		ssCampMap.popup = nil;
	end;
end;

function ssCampMap.showPopup(mission)
	local mk = ssCampMap.markers[mission];
	local results = ssCampMap.results[mission] or {};
	local starts = ssCampMap.startsOf(mission);

	-- wysokosc: tytul, wyniki z naglowkiem, start (jeden przycisk albo naglowek i lista)
	local h = 36 + (#results > 0 and 22 + #results * ROW or 0) + (#starts > 1 and 28 or 6) + #starts * ROW + 4;

	-- okienko obok znacznika, ale zawsze cale na ekranie
	local x = mk.mx + MARKER / 2 + 6;

	if x + POPUP_W > ssCampMap.host.MAPW then
		x = mk.mx - MARKER / 2 - 6 - POPUP_W;
	end;

	local y = math.max(0, math.min(mk.my - MARKER / 2, ssCampMap.host.H - h));

	local popup = getElementEX(ssCampMap.layer, anchorLT, XYWH(math.max(0, x), y, POPUP_W, h), true, { colour1 = BLACKA(240) });
	ssCampMap.popup = popup;
	setBorder(popup, BORDER_TYPE_OUTER, 1, GOLD);

	local function text(ty, value, colour)
		getLabelEX(popup, anchorLT, XYWH(10, ty, POPUP_W - 20, 20), Tahoma_13B, value, {
			font_colour = colour,
			text_valign = ALIGN_MIDDLE,
			nomouseevent = true,
		});
	end;

	-- wiersz z wynikiem: "1. Mistrz strategii" i medale; click = nil: tylko do odczytu
	local function row(ty, i, result, click)
		local w = POPUP_W - 16 - DELETE - 8;

		getLabelEX(popup, anchorLT, XYWH(8, ty, w, ROW - 4), Tahoma_13B, '  ' .. i .. '. ' .. ssCampMap.diffName(result.DIFF), {
			font_colour = click ~= nil and TEXT or DIM,
			colour1 = WHITEA(click ~= nil and 35 or 10),
			text_valign = ALIGN_MIDDLE,
			highlight = click ~= nil,
			nomouseevent = click == nil,
			callback_mouseclick = click,
		});
		ssCampMap.addMedals(popup, w - 4 * (ICON + 2), ty + (ROW - 4 - ICON) / 2, result);

		getElementEX(popup, anchorLT, XYWH(8 + w + 8, ty + (ROW - 4 - DELETE) / 2, DELETE, DELETE), true, {
			texture = 'SGUI/campmap/delete.png',
			hint = loc(TID_Main_Menu_Campaign_American_Delete),
			highlight = true,
			callback_mouseclick = 'ssCampMap.delete(' .. mission .. ',' .. result.MISSION .. ',' .. i .. ');',
		});
	end;

	text(8, mk.title, GOLD);

	local cy = 36;

	if #results > 0 then
		text(cy - 2, loc(LOC_RESULTS), TEXT);
		cy = cy + 22;

		for i, result in ipairs(results) do
			row(cy, i, result, nil);
			cy = cy + ROW;
		end;
	end;

	if #starts > 1 then
		text(cy + 4, string.format(loc(LOC_CHOOSE), starts[1].MISSION), TEXT);
		cy = cy + 28;

		for i, start in ipairs(starts) do
			row(cy, i, start, 'ssCampMap.pick(' .. mission .. ',' .. i .. ');');
			cy = cy + ROW;
		end;
	else
		getLabelEX(popup, anchorLT, XYWH(8, cy + 6, POPUP_W - 16, ROW - 4), Tahoma_13B, loc(#results > 0 and LOC_REPLAY or LOC_PLAY), {
			font_colour = GOLD,
			colour1 = WHITEA(35),
			text_halign = ALIGN_MIDDLE,
			text_valign = ALIGN_MIDDLE,
			highlight = true,
			callback_mouseclick = 'ssCampMap.pick(' .. mission .. ',1);',
		});
	end;

	bringToFront(popup);
end;

-- ---------------------------------------------------------------------
-- WYBOR MISJI
-- ---------------------------------------------------------------------

function ssCampMap.click(mission)
	ssCampMap.hidePopup();
	ssCampMap.select(nil);

	-- nowa misja z jednym mozliwym startem: nie ma czego pokazywac ani wybierac
	if ssCampMap.results[mission] == nil and #ssCampMap.startsOf(mission) == 1 then
		ssCampMap.pick(mission, 1);
	else
		ssCampMap.showPopup(mission);
	end;
end;

-- zaznacza znacznik; nil = nic nie wybrano, wiec przycisk startu jest ukryty
function ssCampMap.select(mission)
	ssCampMap.selected = mission;

	for m, mk in pairs(ssCampMap.markers) do
		local selected = (m == mission);

		setTexture(mk, selected and 'SGUI/campmap/marker_sel.png' or mk.normal);
		setFontColour(mk.label, selected and GOLD or TEXT);
	end;

	if mission == nil then
		setText(ssCampMap.caption, loc(LOC_HINT));
	end;

	ssCampMap.updateButtons();
end;

function ssCampMap.pick(mission, start)
	local starts = ssCampMap.startsOf(mission);
	local title = ssCampMap.markers[mission].title;

	ssCampMap.hidePopup();
	ssCampMap.select(mission);

	if #starts > 1 then
		title = title .. ' - ' .. string.format(loc(LOC_AFTER), start);
	end;

	setText(ssCampMap.caption, title);

	-- to samo, co klikniecie kafelka: gra zaznacza zapis i pokazuje przycisk startu
	OW_campclick(starts[start].KEY);
end;

-- Czerwony X: zaznacza zapis i robi to samo, co przycisk gry "Skasuj" (pytanie o potwierdzenie
-- zadaje gra; false = gracz zrezygnowal). mission = misja, ktorej okienko jest otwarte
function ssCampMap.delete(mission, resultMission, i)
	OW_campclick(ssCampMap.results[resultMission][i].KEY);

	if not OW_CAMPDELETE() then
		return;
	end;

	OW_loadcampaign(unpack(ssCampMap.args));

	-- okienko wraca z nowa lista, jesli jest w nim jeszcze cos do pokazania
	if ssCampMap.markers[mission] ~= nil and (ssCampMap.results[mission] ~= nil or #ssCampMap.startsOf(mission) > 1) then
		ssCampMap.showPopup(mission);
	end;
end;

-- Przyciski gry "Zacznij" i "Skasuj" dotycza zapisu zaznaczonego w drzewku. Na mapie start
-- widac dopiero po wyborze misji, a "Skasuj" wcale: usunalby wynik misji POPRZEDNIEJ
-- (na mapie kasuje sie czerwonym X przy konkretnym wyniku)
function ssCampMap.updateButtons()
	local onMap = ssCampMap.layer ~= nil;

	SS_OLD_CAMP_RUN_BUTTON_VIS(ssCampMap.runVisible and (not onMap or ssCampMap.selected ~= nil));

	if onMap then
		local tree = menu.window_campaign_tree;

		if tree ~= nil then
			setVisible(tree.panel.sidebar.delete, false);
		else
			setVisible(camp_delete_button, false);
		end;
	end;
end;

-- ---------------------------------------------------------------------
-- RYSOWANIE
-- ---------------------------------------------------------------------

-- kontrolki paska klasycznego menu (classic_campaign.lua gry)
local SIDE_ITEMS = {
	'checkboxEasy', 'labelEasy', 'checkboxMedium', 'labelMedium', 'checkboxHard', 'labelHard',
	'checkboxVHard', 'labelVHard', 'run', 'delete', 'back',
};

-- przesuwa kontrolki paska; opis drzewka jest widoczny tylko przy drzewku
function ssCampMap.moveSidebar(sidebar, dy, showText)
	for _, name in ipairs(SIDE_ITEMS) do
		if sidebar[name] ~= nil then
			setY(sidebar[name], getY(sidebar[name]) + dy);
		end;
	end;

	setVisible(sidebar.text, showText);
end;

function ssCampMap.clear()
	ssCampMap.hidePopup();

	if ssCampMap.layer ~= nil then
		local panel = ssCampMap.host.panel;

		-- menu klasyczne: pasek z przyciskami wraca do okna drzewka
		if panel ~= nil then
			setParent(panel.sidebar, panel);
			setXY(panel.sidebar, getWidth(panel) - 225, 0);
			ssCampMap.moveSidebar(panel.sidebar, SIDE_UP, true);
			setVisible(panel, true);
		end;

		sgui_delete(ssCampMap.layer.ID);
		ssCampMap.layer = nil;
	end;

	if ssCampMap.toggle ~= nil then
		sgui_delete(ssCampMap.toggle.ID);
		ssCampMap.toggle = nil;
	end;

	ssCampMap.markers = {};
end;

function ssCampMap.addMarker(mission, def, s, ox, oy)
	local mx = math.floor(ox + def.X * s + 0.5);
	local my = math.floor(oy + def.Y * s + 0.5);

	local mk = getElementEX(ssCampMap.layer, anchorLT, XYWH(mx - MARKER / 2, my - MARKER / 2, MARKER, MARKER), true, {
		texture = 'SGUI/campmap/marker.png',
		callback_mouseclick = 'ssCampMap.click(' .. mission .. ');',
	});

	mk.mx = mx;
	mk.my = my;
	mk.title = mission .. '. ' .. loc(def.NAME);
	mk.normal = 'SGUI/campmap/marker.png';
	mk.label = getLabelEX(ssCampMap.layer, anchorLT,
		XYWH(mx - 110, def.ABOVE and (my - MARKER / 2 - 20) or (my + MARKER / 2), 220, 20), Tahoma_16B, mk.title, {
		font_colour = TEXT,
		text_halign = ALIGN_MIDDLE,
		text_valign = ALIGN_MIDDLE,
		font_style_outline = true,
		nomouseevent = true,
	});

	-- ukonczona misja: inny znacznik i najlepszy wynik przy podpisie
	local best = ssCampMap.best(mission);

	if best ~= nil then
		mk.normal = 'SGUI/campmap/marker_done.png';
		setTexture(mk, mk.normal);
		ssCampMap.addMedals(ssCampMap.layer, mx - math.floor(((best.STAR and 4 or 3) * (ICON + 2) - 2) / 2),
			def.ABOVE and (my - MARKER / 2 - 20 - ICON) or (my + MARKER / 2 + 20), best);
	end;

	ssCampMap.markers[mission] = mk;
end;

function ssCampMap.drawMap()
	local host = ssCampMap.host;
	local s, ox, oy, w, h = ssCampMap.fit(host);

	-- tlo zaslania drzewko i przejmuje klikniecia
	ssCampMap.layer = getElementEX(host.window, anchorLT, XYWH(0, 0, host.W, host.H), true, {
		colour1 = BLACK(),
		callback_mouseclick = 'ssCampMap.hidePopup();',
	});

	getElementEX(ssCampMap.layer, anchorLT, XYWH(ox, oy, w, h), true, {
		texture = SS_CAMPMAP_TEXTURE,
		nomouseevent = true,
	});

	ssCampMap.caption = getLabelEX(ssCampMap.layer, anchorLT,
		XYWH(math.floor(host.W / 2) - 220, 10, 440, 30), Tahoma_16B, loc(LOC_HINT), {
		font_colour = GOLD,
		colour1 = BLACKA(170),
		text_halign = ALIGN_MIDDLE,
		text_valign = ALIGN_MIDDLE,
		nomouseevent = true,
	});
	setBorder(ssCampMap.caption, BORDER_TYPE_OUTER, 1, FRAME);

	for mission, def in pairs(ssCampMap.existing()) do
		if #ssCampMap.startsOf(mission) > 0 or ssCampMap.results[mission] ~= nil then
			ssCampMap.addMarker(mission, def, s, ox, oy);
		end;
	end;

	-- menu klasyczne: poziom trudnosci i przyciski przechodza na panel po prawej
	if host.panel ~= nil then
		local side = getElementEX(ssCampMap.layer, anchorLT,
			XYWH(host.W - SIDE_W - 5, math.floor((host.H - SIDE_H) / 2), SIDE_W, SIDE_H), true, { colour1 = BLACKA(190) });
		setBorder(side, BORDER_TYPE_OUTER, 1, FRAME);

		setParent(host.panel.sidebar, side);
		setXY(host.panel.sidebar, 0, 10);
		ssCampMap.moveSidebar(host.panel.sidebar, -SIDE_UP, false);
		setVisible(host.panel, false);
	end;
end;

function ssCampMap.build()
	ssCampMap.clear();

	if not ssCampMap.tree then
		ssCampMap.drawMap();
		ssCampMap.select(nil);
	else
		ssCampMap.updateButtons();
	end;

	-- przelacznik mapa / drzewko w lewym dolnym rogu
	ssCampMap.toggle = getLabelEX(ssCampMap.host.window, anchorLT, XYWH(20, ssCampMap.host.H - 66, 170, 32), Tahoma_16B,
		loc(ssCampMap.tree and LOC_MAP or LOC_TREE), {
		font_colour = TEXT,
		colour1 = BLACKA(200),
		text_halign = ALIGN_MIDDLE,
		text_valign = ALIGN_MIDDLE,
		highlight = true,
		callback_mouseclick = 'ssCampMap.switch();',
	});
	setBorder(ssCampMap.toggle, BORDER_TYPE_OUTER, 1, FRAME);
end;

function ssCampMap.switch()
	ssCampMap.tree = not ssCampMap.tree;
	ssCampMap.build();
end;

-- ---------------------------------------------------------------------
-- PODPIECIE
-- ---------------------------------------------------------------------

-- gra wola to po kazdym zaznaczeniu zapisu
if SS_OLD_CAMP_RUN_BUTTON_VIS == nil then
	SS_OLD_CAMP_RUN_BUTTON_VIS = FROMOW_SET_CAMP_RUN_BUTTON_VIS;

	function FROMOW_SET_CAMP_RUN_BUTTON_VIS(VALUE)
		ssCampMap.runVisible = VALUE;
		ssCampMap.updateButtons();
	end;
end;

-- wolane przy otwarciu kampanii i po usunieciu zapisu, w obu menu
if SS_OLD_LOADCAMPAIGN == nil then
	SS_OLD_LOADCAMPAIGN = OW_loadcampaign;

	function OW_loadcampaign(SCROLLID, CAMP, ...)
		ssCampMap.clear();

		-- numery elementow rosna, wiec kafelki leza miedzy dwoma pustymi elementami
		local first = getElementEX(nil, anchorLT, XYWH(0, 0, 1, 1), false, {});
		SS_OLD_LOADCAMPAIGN(SCROLLID, CAMP, ...);
		local last = getElementEX(nil, anchorLT, XYWH(0, 0, 1, 1), false, {});

		ssCampMap.camp = CAMP;
		ssCampMap.args = { SCROLLID, CAMP, ... };
		ssCampMap.host = ssCampMap.findHost(SCROLLID);

		local found;
		ssCampMap.results, found = ssCampMap.collect(first.ID, last.ID);

		sgui_delete(first.ID);
		sgui_delete(last.ID);

		-- kampania bez mapy albo brak kafelkow: zostaje zwykle drzewko
		if SS_CAMPMAP_MISSIONS[CAMP] ~= nil and ssCampMap.host ~= nil and found then
			ssCampMap.build();
		end;
	end;
end;
