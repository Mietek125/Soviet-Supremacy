--[[
	Sowiecka Supremacja - system zarzadzania oficerami (issue #5)

	Gracz (od 5. misji, 2. subkampania) ma trzech podkomendnych oficerow.
	  - Dowodztwo zleca zadanie (dialog z opisem, SAIL OfferOfficerTask). Gracz w konsoli
	    radiowej wysyla na nie jednego z oficerow. W nastepnej misji dialog mowi,
	    czy wybor byl dobry.
	  - W trakcie misji z tej samej konsoli gracz wzywa wsparcie oficerow.
	    Oficer, ktory w tej misji dal juz wsparcie, nie moze zostac wyslany na zadanie,
	    a wyslany nie moze dac wsparcia.
	  - Ocena: dobry 2 punkty, okej 1, zly 0 (punkty dostaje wybrany oficer)
	    + zmiana lojalnosci.
	  - Punkty wydaje sie w drzewku umiejetnosci oficera. Drzewko okresla,
	    jakie wsparcie oficer przysle, gdy gracz je wezwie w misji.
	  - Oficera nie da sie stracic. Przy rozlamie lojalnosc decyduje, czy zostanie.

	To NIE jest klasa "oficer" (klasa 31, tag 502) - to panel dowodzenia gracza.

	Podzial pracy:
	  Lua (ten plik) - CALA LOGIKA i konfiguracja (SS_OFF_CONFIG).
	  SAIL (Libraries/Soviet_OfficerSystem.src) - pamiec zapisywana z gra
	       i miedzy misjami, dialogi misji, wyprowadzenie wsparcia na mape.

	Lua -> SAIL: OW_CUSTOM_COMMAND(170..176)   SAIL -> Lua: ssOff_* i ssOfficers_*

	Warstwa graficzna: jeszcze jej nie ma. UI ma tylko:
	  - czytac:  ssOfficers.getOfficer(i), ssOfficers.getTree(i), ssOfficers.getSupport(i),
	             ssOfficers.canUnlock(i, wezel), ssOfficers.isEnabled(),
	             ssOfficers.getPendingTask(), ssOfficers.canSend(i), ssOfficers.canSupport(i)
	  - robic:   ssOfficers.unlock(i, wezel), ssOfficers.requestSupport(i),
	             ssOfficers.send(i) - wyslij na zadanie od dowodztwa
	  - sluchac: ssOfficers.addListener(function(EVENT, DATA) ... end)
	  - okno:    ssOfficers.setWindow(funkcja_przelaczajaca) - wola ja klawisz SS_OFF_HOTKEY
	Do testow bez UI: polecenie konsoli "oficer" (na dole pliku).
]]--

-- =====================================================================
-- KONFIGURACJA
-- =====================================================================

-- kody jednostek wsparcia (SAIL zamienia je na bronie/podwozia)
SS_OFF_U_HEAVY_GUN   = 1;   -- HG
SS_OFF_U_ROCKET_LAUNCHER = 2; -- WR
SS_OFF_U_LONG_ROCKET = 3;   -- dlugie rakiety (ru_rocket)
SS_OFF_U_DEVASTATOR  = 4;
SS_OFF_U_RADAR       = 5;
SS_OFF_U_CARGO       = 6;
SS_OFF_U_CRANE       = 7;   -- dzwig

-- klasy ludzi we wsparciu (SAIL zamienia na class_*)
SS_OFF_M_SOLDIER   = 1;
SS_OFF_M_ENGINEER  = 2;
SS_OFF_M_MECHANIC  = 3;
SS_OFF_M_SCIENTIST = 4;
SS_OFF_M_SNIPER    = 5;
SS_OFF_M_BAZOOKER  = 6;

-- surowce
SS_OFF_R_CRATES = 1;
SS_OFF_R_OIL    = 2;
SS_OFF_R_SIB    = 3;

-- flagi wsparcia
SS_OFF_FLAG_SIB_ENGINES = 1;  -- pojazdy z silnikiem syberytowym
SS_OFF_FLAG_KEEP_CARGO  = 2;  -- jedna z ciezarowek zostaje pod nasza komenda

SS_OFF_CONFIG = {
	-- punkty za ocene wyboru: [0] zly, [1] okej, [2] dobry
	GRADE_POINTS  = { [0] = 0, [1] = 1, [2] = 2 },
	GRADE_LOYALTY = { [0] = -5, [1] = 10, [2] = 20 },   -- Mietek 14.12: dobry +20, okej +10, zly -5
	SUPPORT_LOYALTY = -5,    -- kazde wezwanie posilkow kosztuje oficera tyle lojalnosci

	START_LOYALTY = 50,      -- DO USTALENIA
	-- rozlam: lojalnosc >= STAY -> zostaje; >= ALLIANCE -> Przymierze; nizej -> rewolucja
	STAY_LOYALTY      = 50,  -- DO USTALENIA
	ALLIANCE_LOYALTY  = 25,  -- DO USTALENIA

	-- opis w raporcie: lojalnosc >= LOYAL_LABEL -> lojalny, < DISLOYAL_LABEL -> nielojalny
	LOYAL_LABEL    = 60,     -- DO USTALENIA
	DISLOYAL_LABEL = 40,     -- DO USTALENIA

	BASE_SUPPORT_USES = 1,   -- ile razy na misje mozna wezwac wsparcie
	-- przerwa miedzy wezwaniami (gdy wolno wiecej niz raz), w tickach gry: 35 tickow = 1 s (0$1)
	SUPPORT_COOLDOWN  = 15 * 60 * 35,   -- 15 minut
	BASE_SKILL        = 4,   -- poziom ludzi ze wsparcia (SKILL w drzewku dodaje)
	MAX_SKILL         = 7,

	-- Zadania od dowodztwa. ID podaje skrypt misji (OfferOfficerTask).
	-- GRADES = ocena dla oficera 1, 2, 3 (2 dobry, 1 okej, 0 zly).
	TASKS = {
		-- [501] = { NAME = 15302, DESC = 15303, GRADES = { 2, 0, 1 } },   -- NAME/DESC: numer tekstu z LangPOL/LangEng (albo napis)
		[900] = { NAME = 15300, DESC = 15301, GRADES = { 2, 1, 0 } },
	},

	OFFICERS = {
		[1] = {
			NAME = 15120,
			RANK = 15121,   -- DO POTWIERDZENIA (kapitan czy porucznik)
			ROLE = 15122,
			SUPPORT_TYPE = 'vehicles',
		},
		[2] = {
			NAME = 15130,
			RANK = 15131,
			ROLE = 15132,
			SUPPORT_TYPE = 'resources',
		},
		[3] = {
			NAME = 15140,
			RANK = 15141,
			ROLE = 15142,
			SUPPORT_TYPE = 'people',
		},
	},
};

--[[
	DRZEWKA. Wezel:
	  ID      numer 1..30 (bit w zapisie - nie zmieniac po wydaniu!)
	  COST    koszt w punktach (0 = wezel startowy, dany od razu)
	  REQ     wymagane wezly - wszystkie (lista ID)
	  REQ_ANY wymagany co najmniej jeden
	  AUTO    true = odblokowuje sie sam, gdy spelnione wymagania
	  Pola z napisem "razem" na 2. poziomie schematu podaja sume - tu zapisane jako przyrost.
	  Obie galezie mozna rozwijac. Romby (srodek, COL 2) wymagaja oplaconych
	  obu stron na tym poziomie i tez kosztuja punkty.
	  EFFECT  co zmienia we wsparciu:
	          { ADD = { [kod] = ile } }       jednostki / ludzie
	          { REPLACE = { kod_z, kod_na, ile } }
	          { RES = { [surowiec] = ile } }
	          { MEN = { [klasa] = ile } }   { REPLACE_MEN = { klasa_z, klasa_na, ile } }
	          { SKILL = +n }  poziom ludzi ze wsparcia (od BASE_SKILL do MAX_SKILL)
	          { FLAG = flaga }   { USES = +n }
	  COL/ROW pozycja w oknie (dla UI)
]]--

SS_OFF_TREES = {
	-- Bieriezow: pojazdy komputerowe
	[1] = {
		{ ID = 1,  COST = 0, NAME = 15201, COL = 2, ROW = 1,
		  EFFECT = { ADD = { [SS_OFF_U_HEAVY_GUN] = 2, [SS_OFF_U_ROCKET_LAUNCHER] = 1 } } },
		{ ID = 2,  COST = 1, NAME = 15202, COL = 2, ROW = 2, REQ = { 1 },
		  EFFECT = { ADD = { [SS_OFF_U_ROCKET_LAUNCHER] = 1 } } },

		{ ID = 3,  COST = 1, NAME = 15203, COL = 1, ROW = 3, REQ = { 2 },
		  EFFECT = { ADD = { [SS_OFF_U_ROCKET_LAUNCHER] = 1 } } },
		{ ID = 4,  COST = 1, NAME = 15204, COL = 1, ROW = 4, REQ = { 3 },
		  EFFECT = { ADD = { [SS_OFF_U_ROCKET_LAUNCHER] = 1 } } },
		{ ID = 5,  COST = 1, NAME = 15205, COL = 1, ROW = 5, REQ = { 4 },
		  EFFECT = { REPLACE = { SS_OFF_U_ROCKET_LAUNCHER, SS_OFF_U_LONG_ROCKET, 99 } } },

		{ ID = 6,  COST = 1, NAME = 15206, COL = 3, ROW = 3, REQ = { 2 },
		  EFFECT = { ADD = { [SS_OFF_U_HEAVY_GUN] = 1 } } },
		{ ID = 7,  COST = 1, NAME = 15207, COL = 3, ROW = 4, REQ = { 6 },
		  EFFECT = { ADD = { [SS_OFF_U_HEAVY_GUN] = 1 } } },
		{ ID = 8,  COST = 1, NAME = 15208, COL = 3, ROW = 5, REQ = { 7 },
		  EFFECT = { REPLACE = { SS_OFF_U_HEAVY_GUN, SS_OFF_U_DEVASTATOR, 99 } } },

		{ ID = 9,  COST = 2, NAME = 15209, COL = 2, ROW = 3, REQ = { 3, 6 },
		  EFFECT = { FLAG = SS_OFF_FLAG_SIB_ENGINES } },
		{ ID = 10, COST = 2, NAME = 15210, COL = 2, ROW = 4, REQ = { 4, 7 },
		  EFFECT = { ADD = { [SS_OFF_U_RADAR] = 1 } } },
		{ ID = 11, COST = 2, NAME = 15211, COL = 2, ROW = 5, REQ = { 5, 8 },
		  EFFECT = { USES = 1 } },
	},

	-- Stepanowna: surowce
	[2] = {
		{ ID = 1,  COST = 0, NAME = 15221, COL = 2, ROW = 1,
		  EFFECT = { RES = { [SS_OFF_R_CRATES] = 200, [SS_OFF_R_OIL] = 100 } } },
		{ ID = 2,  COST = 1, NAME = 15222, COL = 2, ROW = 2, REQ = { 1 },
		  EFFECT = { RES = { [SS_OFF_R_OIL] = 100 } } },

		{ ID = 3,  COST = 1, NAME = 15223, COL = 1, ROW = 3, REQ = { 2 },
		  EFFECT = { RES = { [SS_OFF_R_CRATES] = 100, [SS_OFF_R_OIL] = 100 } } },
		{ ID = 4,  COST = 1, NAME = 15224, COL = 1, ROW = 4, REQ = { 3 },
		  EFFECT = { RES = { [SS_OFF_R_CRATES] = 200 } } },
		{ ID = 5,  COST = 1, NAME = 15225, COL = 1, ROW = 5, REQ = { 4 },
		  EFFECT = { RES = { [SS_OFF_R_CRATES] = 200 } } },

		{ ID = 6,  COST = 1, NAME = 15226, COL = 3, ROW = 3, REQ = { 2 },
		  EFFECT = { RES = { [SS_OFF_R_SIB] = 50, [SS_OFF_R_OIL] = 50 } } },
		{ ID = 7,  COST = 1, NAME = 15227, COL = 3, ROW = 4, REQ = { 6 },
		  EFFECT = { RES = { [SS_OFF_R_SIB] = 50, [SS_OFF_R_OIL] = 50 } } },
		{ ID = 8,  COST = 1, NAME = 15228, COL = 3, ROW = 5, REQ = { 7 },
		  EFFECT = { RES = { [SS_OFF_R_SIB] = 100, [SS_OFF_R_CRATES] = 100 } } },

		{ ID = 9,  COST = 2, NAME = 15229, COL = 2, ROW = 3, REQ = { 3, 6 },
		  EFFECT = { FLAG = SS_OFF_FLAG_KEEP_CARGO } },
		{ ID = 10, COST = 2, NAME = 15230, COL = 2, ROW = 4, REQ = { 4, 7 },
		  EFFECT = { ADD = { [SS_OFF_U_RADAR] = 1 } } },
		{ ID = 11, COST = 2, NAME = 15231, COL = 2, ROW = 5, REQ = { 5, 8 },
		  EFFECT = { USES = 1 } },
	},

	-- Czarnewicz: ludzie (start na poziomie 4, maks. 7 przez SKILL)
	[3] = {
		{ ID = 1,  COST = 0, NAME = 15241, COL = 2, ROW = 1,
		  EFFECT = { MEN = { [SS_OFF_M_SOLDIER] = 1, [SS_OFF_M_MECHANIC] = 1 } } },
		{ ID = 2,  COST = 1, NAME = 15242, COL = 2, ROW = 2, REQ = { 1 },
		  EFFECT = { SKILL = 1 } },

		{ ID = 3,  COST = 1, NAME = 15243, COL = 1, ROW = 3, REQ = { 2 },
		  EFFECT = { MEN = { [SS_OFF_M_SOLDIER] = 2, [SS_OFF_M_SCIENTIST] = 1 } } },
		{ ID = 4,  COST = 1, NAME = 15244, COL = 1, ROW = 4, REQ = { 3 },
		  EFFECT = { MEN = { [SS_OFF_M_SOLDIER] = 2, [SS_OFF_M_BAZOOKER] = 2 } } },
		{ ID = 5,  COST = 1, NAME = 15245, COL = 1, ROW = 5, REQ = { 4 },
		  EFFECT = { SKILL = 1 } },

		{ ID = 6,  COST = 1, NAME = 15246, COL = 3, ROW = 3, REQ = { 2 },
		  EFFECT = { MEN = { [SS_OFF_M_ENGINEER] = 1, [SS_OFF_M_MECHANIC] = 1 } } },
		{ ID = 7,  COST = 1, NAME = 15247, COL = 3, ROW = 4, REQ = { 6 },
		  EFFECT = { MEN = { [SS_OFF_M_MECHANIC] = 2 } } },
		{ ID = 8,  COST = 1, NAME = 15248, COL = 3, ROW = 5, REQ = { 7 },
		  EFFECT = { SKILL = 1 } },

		{ ID = 9,  COST = 2, NAME = 15249, COL = 2, ROW = 3, REQ = { 3, 6 },
		  EFFECT = { ADD = { [SS_OFF_U_CRANE] = 1 } } },
		{ ID = 10, COST = 2, NAME = 15250, COL = 2, ROW = 4, REQ = { 4, 7 },
		  EFFECT = { ADD = { [SS_OFF_U_RADAR] = 1 } } },
		{ ID = 11, COST = 2, NAME = 15251, COL = 2, ROW = 5, REQ = { 5, 8 },
		  EFFECT = { REPLACE_MEN = { SS_OFF_M_SOLDIER, SS_OFF_M_SNIPER, 2 } } },
	},
};

SS_OFF_HOTKEY = 79;   -- 'O' (kod klawisza Windows) - DO USTALENIA

-- =====================================================================
-- STALE I UKLAD PAMIECI (musi sie zgadzac z Soviet_OfficerSystem.src)
-- =====================================================================

SS_OFF_CMD_SET      = 170;  -- idx, wartosc, idx2, wartosc2
SS_OFF_CMD_SYNC     = 171;
SS_OFF_CMD_ADD      = 172;  -- idx, delta, min, max
SS_OFF_CMD_SUP_BEGIN = 173; -- oficer
SS_OFF_CMD_SUP_ITEM = 174;  -- rodzaj (1 jednostka, 2 surowiec, 3 ludzie, 4 flaga), a, b
SS_OFF_CMD_SUP_END  = 175;
SS_OFF_CMD_EVENT    = 176;  -- zdarzenie, oficer, parametr

SS_OFF_LAYOUT_VERSION = 2;
SS_OFF_STORE_SIZE     = 100;
SS_OFF_OFFICERS       = 3;

SS_OFF_IDX_VERSION    = 1;
SS_OFF_IDX_ENABLED    = 2;
SS_OFF_IDX_PEND_TASK  = 3;   -- zadanie od dowodztwa (zlecone albo czekajace na ocene)
SS_OFF_IDX_PEND_OFF   = 4;   -- wyslany oficer (0 = jeszcze nikt)
SS_OFF_IDX_GRADE      = 5;   -- wynik ostatniej oceny + 1 (0 = brak)
SS_OFF_IDX_LAST_TASK  = 6;
SS_OFF_IDX_LAST_OFF   = 7;
SS_OFF_IDX_SPLIT      = 8;   -- 1 = rozlam rozstrzygniety

-- oficer i: 10 + (i-1)*20 + pole
SS_OFF_F_LOYALTY      = 1;
SS_OFF_F_POINTS       = 2;   -- do wydania
SS_OFF_F_EARNED       = 3;   -- zdobyte lacznie
SS_OFF_F_SUP_USED     = 4;   -- wezwania w tej misji (SAIL zeruje na starcie misji)
SS_OFF_F_ALLEGIANCE   = 5;
SS_OFF_F_TASKS        = 6;
SS_OFF_F_GOOD         = 7;
SS_OFF_F_OK           = 8;
SS_OFF_F_BAD          = 9;
SS_OFF_F_NODES        = 10;  -- bity odblokowanych wezlow
SS_OFF_F_SUP_TICK     = 11;  -- tick ostatniego wezwania wsparcia (odliczanie do nastepnego)

SS_OFF_SIDE_UNKNOWN    = 0;
SS_OFF_SIDE_LOYAL      = 1;
SS_OFF_SIDE_ALLIANCE   = 2;
SS_OFF_SIDE_REVOLUTION = 3;

SS_OFF_EV_GRADED      = 1;   -- oficer, ocena
SS_OFF_EV_UNLOCKED    = 2;   -- oficer, wezel
SS_OFF_EV_ALLEGIANCE  = 3;   -- oficer, strona

SS_OFF_OK              = 0;
SS_OFF_ERR_NOT_READY   = 1;
SS_OFF_ERR_DISABLED    = 2;
SS_OFF_ERR_BAD_OFFICER = 3;
SS_OFF_ERR_BAD_NODE    = 4;
SS_OFF_ERR_OWNED       = 5;
SS_OFF_ERR_REQ         = 6;
SS_OFF_ERR_POINTS      = 7;
SS_OFF_ERR_NO_USES     = 8;
SS_OFF_ERR_SPLIT       = 9;
SS_OFF_ERR_NO_TASK     = 10;
SS_OFF_ERR_SUPPORTED   = 11;  -- dal juz wsparcie w tej misji
SS_OFF_ERR_SENT        = 12;  -- jest na zadaniu
SS_OFF_ERR_ALREADY_SENT = 13; -- na to zadanie ktos juz zostal wyslany (bez zmiany decyzji)
SS_OFF_ERR_COOLDOWN    = 14;  -- kolejne wsparcie jeszcze niegotowe (odliczanie)

function ssOffIdxOfficer(i, field)
	return 10 + (i - 1) * 20 + field;
end;

-- =====================================================================
-- STAN I KOMUNIKACJA
-- =====================================================================

ssOfficers = {
	store = {},
	rev = 0,
	tick = 0,
	ready = false,
	syncing = false,
	lastSyncRequest = -1000,
	pending = {},
	listeners = {},
	window = nil,
};

local function ssOffClamp(v, a, b)
	if v < a then return a; end;
	if v > b then return b; end;
	return v;
end;

local function ssOffBit(id)
	return 2 ^ (id - 1);
end;

local function ssOffHasBit(mask, id)
	return math.floor(mask / ssOffBit(id)) % 2 == 1;
end;

function ssOfficers.get(idx)
	return ssOfficers.store[idx] or 0;
end;

function ssOfficers.set(idx, value)
	value = math.floor(tonumber(value) or 0);
	ssOfficers.store[idx] = value;
	table.insert(ssOfficers.pending, idx);
	table.insert(ssOfficers.pending, value);
end;

function ssOfficers.flush()
	local p = ssOfficers.pending;
	local i = 1;

	while i <= #p do
		if p[i + 2] ~= nil then
			OW_CUSTOM_COMMAND(SS_OFF_CMD_SET, p[i], p[i + 1], p[i + 2], p[i + 3]);
			ssOfficers.rev = ssOfficers.rev + 2;
		else
			OW_CUSTOM_COMMAND(SS_OFF_CMD_SET, p[i], p[i + 1], 0, 0);
			ssOfficers.rev = ssOfficers.rev + 1;
		end;

		i = i + 4;
	end;

	ssOfficers.pending = {};
end;

-- zmiana wzgledna liczona po stronie SAIL (dziala nawet bez synchronizacji)
function ssOfficers.add(idx, delta, minv, maxv)
	OW_CUSTOM_COMMAND(SS_OFF_CMD_ADD, idx, delta, minv or -1000000, maxv or 1000000);

	if ssOfficers.ready then
		ssOfficers.store[idx] = ssOffClamp(ssOfficers.get(idx) + delta, minv or -1000000, maxv or 1000000);
		ssOfficers.rev = ssOfficers.rev + 1;
	end;
end;

function ssOfficers.sendEvent(ev, officer, param)
	OW_CUSTOM_COMMAND(SS_OFF_CMD_EVENT, ev, officer or 0, param or 0, 0);
end;

-- Zdarzenia dla UI: 'sync', 'graded', 'unlocked', 'sent', 'support', 'allegiance', 'window'
function ssOfficers.addListener(fn)
	table.insert(ssOfficers.listeners, fn);
end;

function ssOfficers.notify(event, data)
	for i = 1, #ssOfficers.listeners do
		ssOfficers.listeners[i](event, data);
	end;
end;

-- =====================================================================
-- ODCZYT (dla UI)
-- =====================================================================

function ssOfficers.isEnabled()
	return ssOfficers.ready and ssOfficers.get(SS_OFF_IDX_ENABLED) == 1;
end;

function ssOfficers.hasNode(i, id)
	return ssOffHasBit(ssOfficers.get(ssOffIdxOfficer(i, SS_OFF_F_NODES)), id);
end;

local function ssOffFindNode(i, id)
	local tree = SS_OFF_TREES[i];

	if tree == nil then
		return nil;
	end;

	for k = 1, #tree do
		if tree[k].ID == id then
			return tree[k];
		end;
	end;

	return nil;
end;

local function ssOffReqMet(i, node)
	if node.REQ ~= nil then
		for k = 1, #node.REQ do
			if not ssOfficers.hasNode(i, node.REQ[k]) then
				return false;
			end;
		end;
	end;

	if node.REQ_ANY ~= nil then
		local any = false;

		for k = 1, #node.REQ_ANY do
			if ssOfficers.hasNode(i, node.REQ_ANY[k]) then
				any = true;
			end;
		end;

		if not any then
			return false;
		end;
	end;

	return true;
end;

function ssOfficers.canUnlock(i, id)
	if not ssOfficers.ready then return SS_OFF_ERR_NOT_READY; end;

	local node = ssOffFindNode(i, id);

	if node == nil or node.AUTO then return SS_OFF_ERR_BAD_NODE; end;
	if ssOfficers.hasNode(i, id) then return SS_OFF_ERR_OWNED; end;
	if not ssOffReqMet(i, node) then return SS_OFF_ERR_REQ; end;
	if ssOfficers.get(ssOffIdxOfficer(i, SS_OFF_F_POINTS)) < node.COST then return SS_OFF_ERR_POINTS; end;

	return SS_OFF_OK;
end;

-- teksty: liczba = numer z Texts/LangPOL.wri i LangEng.wri (zakres 15000-16000 dla Lua), napis = bez zmian
function ssOffText(v)
	if type(v) == 'number' then
		if loc ~= nil then
			local t = loc(v);

			if t ~= nil and t ~= '' then
				return t;
			end;
		end;

		return '#' .. v;
	end;

	return v or '';
end;

function ssOfficers.getOfficer(i)
	local cfg = SS_OFF_CONFIG.OFFICERS[i];

	if cfg == nil then
		return nil;
	end;

	return {
		ID = i,
		NAME = ssOffText(cfg.NAME),
		ROLE = ssOffText(cfg.ROLE),
		RANK = ssOffText(cfg.RANK),
		SUPPORT_TYPE = cfg.SUPPORT_TYPE,
		LOYALTY = ssOfficers.get(ssOffIdxOfficer(i, SS_OFF_F_LOYALTY)),
		POINTS = ssOfficers.get(ssOffIdxOfficer(i, SS_OFF_F_POINTS)),
		EARNED = ssOfficers.get(ssOffIdxOfficer(i, SS_OFF_F_EARNED)),
		TASKS = ssOfficers.get(ssOffIdxOfficer(i, SS_OFF_F_TASKS)),
		GOOD = ssOfficers.get(ssOffIdxOfficer(i, SS_OFF_F_GOOD)),
		OK = ssOfficers.get(ssOffIdxOfficer(i, SS_OFF_F_OK)),
		BAD = ssOfficers.get(ssOffIdxOfficer(i, SS_OFF_F_BAD)),
		SUPPORT_LEFT = ssOfficers.supportUsesLeft(i),
		ALLEGIANCE = ssOfficers.get(ssOffIdxOfficer(i, SS_OFF_F_ALLEGIANCE)),
	};
end;

-- drzewko z informacja o stanie kazdego wezla (dla UI)
function ssOfficers.getTree(i)
	local tree = SS_OFF_TREES[i] or {};
	local list = {};

	for k = 1, #tree do
		local n = tree[k];
		table.insert(list, {
			ID = n.ID, NAME = ssOffText(n.NAME), ICON = n.ICON, COST = n.COST, AUTO = n.AUTO or false,
			COL = n.COL, ROW = n.ROW, REQ = n.REQ, REQ_ANY = n.REQ_ANY,
			OWNED = ssOfficers.hasNode(i, n.ID),
			CAN_UNLOCK = (ssOfficers.canUnlock(i, n.ID) == SS_OFF_OK),
		});
	end;

	return list;
end;

-- sklad wsparcia z odblokowanych wezlow
function ssOfficers.getSupport(i)
	local sup = { UNITS = {}, RES = {}, MEN = {}, FLAGS = {}, USES = SS_OFF_CONFIG.BASE_SUPPORT_USES, SKILL = SS_OFF_CONFIG.BASE_SKILL };
	local tree = SS_OFF_TREES[i] or {};

	-- kolejnosc z drzewka: najpierw dodawanie, potem zamiany
	for pass = 1, 2 do
		for k = 1, #tree do
			local n = tree[k];
			local e = n.EFFECT or {};

			if ssOfficers.hasNode(i, n.ID) then
				if pass == 1 then
					if e.ADD ~= nil then
						for code, cnt in pairs(e.ADD) do
							sup.UNITS[code] = (sup.UNITS[code] or 0) + cnt;
						end;
					end;

					if e.RES ~= nil then
						for r, amount in pairs(e.RES) do
							sup.RES[r] = (sup.RES[r] or 0) + amount;
						end;
					end;

					if e.MEN ~= nil then
						for cls, cnt in pairs(e.MEN) do
							sup.MEN[cls] = (sup.MEN[cls] or 0) + cnt;
						end;
					end;

					if e.FLAG ~= nil then sup.FLAGS[e.FLAG] = true; end;
					if e.USES ~= nil then sup.USES = sup.USES + e.USES; end;
					if e.SKILL ~= nil then sup.SKILL = math.min(SS_OFF_CONFIG.MAX_SKILL, sup.SKILL + e.SKILL); end;
				else
					if e.REPLACE ~= nil then
						local from, to, cnt = e.REPLACE[1], e.REPLACE[2], e.REPLACE[3];
						local n2 = math.min(sup.UNITS[from] or 0, cnt);

						sup.UNITS[from] = (sup.UNITS[from] or 0) - n2;
						sup.UNITS[to] = (sup.UNITS[to] or 0) + n2;
					end;

					if e.REPLACE_MEN ~= nil then
						local from, to, cnt = e.REPLACE_MEN[1], e.REPLACE_MEN[2], e.REPLACE_MEN[3];
						local n2 = math.min(sup.MEN[from] or 0, cnt);

						sup.MEN[from] = (sup.MEN[from] or 0) - n2;
						sup.MEN[to] = (sup.MEN[to] or 0) + n2;
					end;
				end;
			end;
		end;
	end;

	return sup;
end;

function ssOfficers.supportUsesLeft(i)
	return math.max(0, ssOfficers.getSupport(i).USES - ssOfficers.get(ssOffIdxOfficer(i, SS_OFF_F_SUP_USED)));
end;

-- =====================================================================
-- LOGIKA
-- =====================================================================

-- romby (AUTO) odblokowuja sie same
function ssOfficers.refreshAuto(i)
	local tree = SS_OFF_TREES[i] or {};
	local mask = ssOfficers.get(ssOffIdxOfficer(i, SS_OFF_F_NODES));
	local changed = true;

	while changed do
		changed = false;

		for k = 1, #tree do
			local n = tree[k];

			if (n.AUTO or n.COST == 0) and not ssOffHasBit(mask, n.ID) and ssOffReqMet(i, n) then
				mask = mask + ssOffBit(n.ID);
				ssOfficers.store[ssOffIdxOfficer(i, SS_OFF_F_NODES)] = mask;
				changed = true;

				if n.AUTO then
					ssOfficers.notify('unlocked', { OFFICER = i, NODE = n.ID, AUTO = true });
				end;
			end;
		end;
	end;

	ssOfficers.set(ssOffIdxOfficer(i, SS_OFF_F_NODES), mask);
end;

function ssOfficers.unlock(i, id)
	local err = ssOfficers.canUnlock(i, id);

	if err ~= SS_OFF_OK then
		return err;
	end;

	local node = ssOffFindNode(i, id);
	local idx = ssOffIdxOfficer(i, SS_OFF_F_NODES);

	ssOfficers.set(ssOffIdxOfficer(i, SS_OFF_F_POINTS), ssOfficers.get(ssOffIdxOfficer(i, SS_OFF_F_POINTS)) - node.COST);
	ssOfficers.set(idx, ssOfficers.get(idx) + ssOffBit(id));
	ssOfficers.refreshAuto(i);
	ssOfficers.flush();

	ssOfficers.sendEvent(SS_OFF_EV_UNLOCKED, i, id);
	ssOfficers.notify('unlocked', { OFFICER = i, NODE = id, AUTO = false });
	return SS_OFF_OK;
end;

-- Ocena wyboru (wola SAIL na starcie misji: EvaluateOfficerTask).
-- Dziala bez pelnej synchronizacji - zmiany ida jako ADD.
function ssOfficers.evaluate(taskId, i)
	local task = SS_OFF_CONFIG.TASKS[taskId];
	local grade = 1;

	if task ~= nil and task.GRADES ~= nil and task.GRADES[i] ~= nil then
		grade = task.GRADES[i];
	end;

	if SS_OFF_CONFIG.OFFICERS[i] ~= nil then
		local pts = SS_OFF_CONFIG.GRADE_POINTS[grade] or 0;
		local gradeField = ({ [0] = SS_OFF_F_BAD, [1] = SS_OFF_F_OK, [2] = SS_OFF_F_GOOD })[grade];

		ssOfficers.add(ssOffIdxOfficer(i, SS_OFF_F_POINTS), pts);
		ssOfficers.add(ssOffIdxOfficer(i, SS_OFF_F_EARNED), pts);
		ssOfficers.add(ssOffIdxOfficer(i, SS_OFF_F_LOYALTY), SS_OFF_CONFIG.GRADE_LOYALTY[grade] or 0, 0, 100);
		ssOfficers.add(ssOffIdxOfficer(i, SS_OFF_F_TASKS), 1);
		ssOfficers.add(ssOffIdxOfficer(i, gradeField), 1);
	end;

	-- wynik na koncu: SAIL czeka na to pole
	OW_CUSTOM_COMMAND(SS_OFF_CMD_SET, SS_OFF_IDX_GRADE, grade + 1, SS_OFF_IDX_PEND_TASK, 0);
	OW_CUSTOM_COMMAND(SS_OFF_CMD_SET, SS_OFF_IDX_PEND_OFF, 0, SS_OFF_IDX_LAST_TASK, taskId);
	OW_CUSTOM_COMMAND(SS_OFF_CMD_SET, SS_OFF_IDX_LAST_OFF, i, 0, 0);
	ssOfficers.ready = false;   -- po ocenie wymus pelna synchronizacje

	ssOfficers.sendEvent(SS_OFF_EV_GRADED, i, grade);
	ssOfficers.notify('graded', { TASK = taskId, OFFICER = i, GRADE = grade });
	return grade;
end;

-- zadanie od dowodztwa zlecone w tej misji (nil = brak)
function ssOfficers.getPendingTask()
	local id = ssOfficers.get(SS_OFF_IDX_PEND_TASK);

	if id == 0 then
		return nil;
	end;

	local cfg = SS_OFF_CONFIG.TASKS[id] or {};

	return { ID = id, NAME = cfg.NAME and ssOffText(cfg.NAME) or ('#' .. id), DESC = ssOffText(cfg.DESC), OFFICER = ssOfficers.get(SS_OFF_IDX_PEND_OFF) };
end;

function ssOfficers.canSend(i)
	if not ssOfficers.ready then return SS_OFF_ERR_NOT_READY; end;
	if not ssOfficers.isEnabled() then return SS_OFF_ERR_DISABLED; end;
	if SS_OFF_CONFIG.OFFICERS[i] == nil then return SS_OFF_ERR_BAD_OFFICER; end;
	if ssOfficers.get(SS_OFF_IDX_PEND_TASK) == 0 then return SS_OFF_ERR_NO_TASK; end;
	if ssOfficers.get(SS_OFF_IDX_PEND_OFF) ~= 0 then return SS_OFF_ERR_ALREADY_SENT; end;
	if ssOfficers.get(ssOffIdxOfficer(i, SS_OFF_F_SUP_USED)) > 0 then return SS_OFF_ERR_SUPPORTED; end;

	return SS_OFF_OK;
end;

-- wyslanie oficera na zadanie (z konsoli radiowej). Decyzji nie da sie zmienic.
function ssOfficers.send(i)
	local err = ssOfficers.canSend(i);

	if err ~= SS_OFF_OK then
		return err;
	end;

	ssOfficers.set(SS_OFF_IDX_PEND_OFF, i);
	ssOfficers.flush();
	ssOfficers.notify('sent', { OFFICER = i, TASK = ssOfficers.get(SS_OFF_IDX_PEND_TASK) });
	return SS_OFF_OK;
end;

function ssOfficers.canSupport(i)
	if not ssOfficers.ready then return SS_OFF_ERR_NOT_READY; end;
	if not ssOfficers.isEnabled() then return SS_OFF_ERR_DISABLED; end;
	if SS_OFF_CONFIG.OFFICERS[i] == nil then return SS_OFF_ERR_BAD_OFFICER; end;
	if ssOfficers.get(SS_OFF_IDX_SPLIT) == 1
		and ssOfficers.get(ssOffIdxOfficer(i, SS_OFF_F_ALLEGIANCE)) ~= SS_OFF_SIDE_LOYAL then
		return SS_OFF_ERR_SPLIT;
	end;

	if ssOfficers.get(SS_OFF_IDX_PEND_TASK) ~= 0 and ssOfficers.get(SS_OFF_IDX_PEND_OFF) == i then
		return SS_OFF_ERR_SENT;
	end;

	if ssOfficers.supportUsesLeft(i) <= 0 then return SS_OFF_ERR_NO_USES; end;
	if ssOfficers.supportCooldown(i) > 0 then return SS_OFF_ERR_COOLDOWN; end;

	return SS_OFF_OK;
end;

-- ile tickow zostalo do nastepnego mozliwego wezwania wsparcia (0 = mozna)
function ssOfficers.supportCooldown(i)
	if ssOfficers.get(ssOffIdxOfficer(i, SS_OFF_F_SUP_USED)) <= 0 then return 0; end;

	local last = ssOfficers.get(ssOffIdxOfficer(i, SS_OFF_F_SUP_TICK));

	-- tick mniejszy niz zapisany = nowa misja
	if ssOfficers.tick < last then return 0; end;

	return math.max(0, last + SS_OFF_CONFIG.SUPPORT_COOLDOWN - ssOfficers.tick);
end;

-- wezwanie wsparcia w misji; skutek na mapie robi SAIL
function ssOfficers.requestSupport(i)
	local err = ssOfficers.canSupport(i);

	if err ~= SS_OFF_OK then
		return err;
	end;

	local sup = ssOfficers.getSupport(i);

	ssOfficers.set(ssOffIdxOfficer(i, SS_OFF_F_SUP_USED), ssOfficers.get(ssOffIdxOfficer(i, SS_OFF_F_SUP_USED)) + 1);
	ssOfficers.set(ssOffIdxOfficer(i, SS_OFF_F_SUP_TICK), ssOfficers.tick);
	ssOfficers.flush();
	ssOfficers.add(ssOffIdxOfficer(i, SS_OFF_F_LOYALTY), SS_OFF_CONFIG.SUPPORT_LOYALTY or 0, 0, 100);

	OW_CUSTOM_COMMAND(SS_OFF_CMD_SUP_BEGIN, i, 0, 0, 0);

	for code, cnt in pairs(sup.UNITS) do
		if cnt > 0 then OW_CUSTOM_COMMAND(SS_OFF_CMD_SUP_ITEM, 1, code, cnt, 0); end;
	end;

	for r, amount in pairs(sup.RES) do
		if amount > 0 then OW_CUSTOM_COMMAND(SS_OFF_CMD_SUP_ITEM, 2, r, amount, 0); end;
	end;

	for cls, cnt in pairs(sup.MEN) do
		if cnt > 0 then OW_CUSTOM_COMMAND(SS_OFF_CMD_SUP_ITEM, 3, cls, cnt, 0); end;
	end;

	OW_CUSTOM_COMMAND(SS_OFF_CMD_SUP_ITEM, 5, sup.SKILL, 0, 0);

	for f, on in pairs(sup.FLAGS) do
		if on then OW_CUSTOM_COMMAND(SS_OFF_CMD_SUP_ITEM, 4, f, 0, 0); end;
	end;

	OW_CUSTOM_COMMAND(SS_OFF_CMD_SUP_END, i, 0, 0, 0);

	ssOfficers.notify('support', { OFFICER = i, SUPPORT = sup });
	return SS_OFF_OK;
end;

-- rozlam sil sowieckich: lojalnosc decyduje
function ssOfficers.resolveAllegiance()
	if not ssOfficers.ready then
		return;
	end;

	for i = 1, SS_OFF_OFFICERS do
		local loyalty = ssOfficers.get(ssOffIdxOfficer(i, SS_OFF_F_LOYALTY));
		local side;

		if loyalty >= SS_OFF_CONFIG.STAY_LOYALTY then
			side = SS_OFF_SIDE_LOYAL;
		elseif loyalty >= SS_OFF_CONFIG.ALLIANCE_LOYALTY then
			side = SS_OFF_SIDE_ALLIANCE;
		else
			side = SS_OFF_SIDE_REVOLUTION;
		end;

		ssOfficers.set(ssOffIdxOfficer(i, SS_OFF_F_ALLEGIANCE), side);
		ssOfficers.sendEvent(SS_OFF_EV_ALLEGIANCE, i, side);
		ssOfficers.notify('allegiance', { OFFICER = i, SIDE = side });
	end;

	ssOfficers.set(SS_OFF_IDX_SPLIT, 1);
	ssOfficers.flush();
end;

function ssOfficers.initDefaults()
	ssOfficers.set(SS_OFF_IDX_VERSION, SS_OFF_LAYOUT_VERSION);

	for i = 1, SS_OFF_OFFICERS do
		ssOfficers.set(ssOffIdxOfficer(i, SS_OFF_F_LOYALTY), SS_OFF_CONFIG.START_LOYALTY);
	end;

	ssOfficers.flush();
end;

-- =====================================================================
-- MOST SAIL -> Lua
-- =====================================================================

function ssOfficers.requestSync()
	if ssOfficers.syncing then
		return;
	end;

	if (ssOfficers.tick - ssOfficers.lastSyncRequest < 70) and (ssOfficers.tick >= ssOfficers.lastSyncRequest) then
		return;
	end;

	ssOfficers.lastSyncRequest = ssOfficers.tick;
	OW_CUSTOM_COMMAND(SS_OFF_CMD_SYNC, 0, 0, 0, 0);
end;

function ssOff_Heartbeat(tick, rev)
	tick = tonumber(tick) or 0;
	rev = tonumber(rev) or 0;

	-- tick cofnal sie = wczytany zapis albo nowa misja
	if tick < ssOfficers.tick then
		ssOfficers.ready = false;
		ssOfficers.syncing = false;
		ssOfficers.lastSyncRequest = -1000;
	end;

	ssOfficers.tick = tick;
	ssOfficers.notify('heartbeat', { TICK = tick });

	if (not ssOfficers.ready) or (rev ~= ssOfficers.rev) then
		ssOfficers.requestSync();
	end;
end;

function ssOff_SyncBegin(rev, size)
	ssOfficers.syncing = true;
	ssOfficers.syncRev = tonumber(rev) or 0;
	ssOfficers.syncStore = {};
end;

function ssOff_SyncData(start, data)
	if not ssOfficers.syncing then
		return;
	end;

	local idx = tonumber(start) or 1;

	for v in string.gmatch(data, '[^,]+') do
		ssOfficers.syncStore[idx] = tonumber(v) or 0;
		idx = idx + 1;
	end;
end;

function ssOff_SyncEnd()
	if not ssOfficers.syncing then
		return;
	end;

	ssOfficers.store = ssOfficers.syncStore;
	ssOfficers.syncStore = nil;
	ssOfficers.rev = ssOfficers.syncRev;
	ssOfficers.pending = {};
	ssOfficers.syncing = false;
	ssOfficers.ready = true;

	if ssOfficers.get(SS_OFF_IDX_VERSION) == 0 then
		ssOfficers.initDefaults();
	end;

	-- wezly startowe i romby (np. po zmianie drzewka w nowej wersji moda)
	for i = 1, SS_OFF_OFFICERS do
		local before = ssOfficers.get(ssOffIdxOfficer(i, SS_OFF_F_NODES));
		ssOfficers.refreshAuto(i);

		if ssOfficers.get(ssOffIdxOfficer(i, SS_OFF_F_NODES)) == before then
			-- nic nie doszlo: nie wysylaj zbednego SET
			table.remove(ssOfficers.pending);
			table.remove(ssOfficers.pending);
		end;
	end;

	ssOfficers.flush();
	ssOfficers.notify('sync', nil);
end;

function ssOfficers_Evaluate(taskId, officer)
	ssOfficers.evaluate(tonumber(taskId) or 0, tonumber(officer) or 0);
end;

function ssOfficers_ResolveAllegiance()
	ssOfficers.resolveAllegiance();
end;

-- =====================================================================
-- KLAWISZ OTWIERANIA OKNA (samo okno - po decyzji o wygladzie)
-- =====================================================================

function ssOfficers.setWindow(fn)
	ssOfficers.window = fn;
end;

function ssOfficers.toggleWindow()
	if not ssOfficers.isEnabled() then
		return;
	end;

	if ssOfficers.window ~= nil then
		ssOfficers.window();
	end;

	ssOfficers.notify('window', nil);
end;

if (FROMSGUI_KEYDOWN ~= nil) and (SS_OFF_OLD_FROMSGUI_KEYDOWN == nil) then
	SS_OFF_OLD_FROMSGUI_KEYDOWN = FROMSGUI_KEYDOWN;

	function FROMSGUI_KEYDOWN(KEY)
		if KEY == SS_OFF_HOTKEY and game ~= nil and getVisible ~= nil and getVisible(game) then
			ssOfficers.toggleWindow();
		end;

		return SS_OFF_OLD_FROMSGUI_KEYDOWN(KEY);
	end;
end;

-- =====================================================================
-- KONSOLA (testy bez UI)
--   oficer               - stan
--   oficer unlock O W    - odblokuj wezel W oficerowi O
--   oficer send O        - wyslij oficera O na zlecone zadanie
--   oficer support O     - wezwij wsparcie
--   oficer points O N    - dodaj punkty (test)
--   oficer loyalty O D   - zmien lojalnosc o D (test)
--   oficer grade Z O     - ocen wybor oficera O do zadania Z (test)
--   oficer task Z        - zlec zadanie Z (test)
--   oficer return        - powrot wyslanego oficera, ocena i punkty (test)
--   oficer refill [O]    - odnow wezwania wsparcia w tej misji (test)
--   oficer split         - rozlam
-- =====================================================================

local function ssOffPrint(text)
	if OW_CONSOLE_CALL_CALLBACK ~= nil then
		OW_CONSOLE_CALL_CALLBACK(0, text);
	end;
end;

local function ssOffSupportText(sup)
	local t = {};

	for code, cnt in pairs(sup.UNITS) do
		if cnt > 0 then table.insert(t, cnt .. 'x jedn.' .. code); end;
	end;

	for r, amount in pairs(sup.RES) do
		table.insert(t, amount .. ' sur.' .. r);
	end;

	for cls, cnt in pairs(sup.MEN) do
		if cnt > 0 then table.insert(t, cnt .. 'x klasa' .. cls); end;
	end;

	for f, on in pairs(sup.FLAGS) do
		if on then table.insert(t, 'flaga ' .. f); end;
	end;

	return table.concat(t, ', ') .. ' (razy: ' .. sup.USES .. ')';
end;

ssOfficersConsole = {};

function ssOfficersConsole:oficer(PARAMETERS)
	local cmd = PARAMETERS[1] and string.lower(PARAMETERS[1]) or 'list';
	local a = tonumber(PARAMETERS[2] or '');
	local b = tonumber(PARAMETERS[3] or '');

	if cmd == 'unlock' and a and b then
		ssOffPrint('Odblokowanie: wynik ' .. ssOfficers.unlock(a, b));
		return;
	elseif cmd == 'send' and a then
		ssOffPrint('Wyslanie: wynik ' .. ssOfficers.send(a));
		return;
	elseif cmd == 'support' and a then
		ssOffPrint('Wsparcie: wynik ' .. ssOfficers.requestSupport(a));
		return;
	elseif cmd == 'points' and a and b then
		ssOfficers.add(ssOffIdxOfficer(a, SS_OFF_F_POINTS), b, 0, 1000);
		return;
	elseif cmd == 'loyalty' and a and b then
		ssOfficers.add(ssOffIdxOfficer(a, SS_OFF_F_LOYALTY), b, 0, 100);
		return;
	elseif cmd == 'grade' and a and b then
		ssOffPrint('Ocena: ' .. ssOfficers.evaluate(a, b));
		return;
	elseif cmd == 'return' then
		-- test: powrot wyslanego oficera z misji = ocena jak na starcie nastepnej misji
		local task, off = ssOfficers.get(SS_OFF_IDX_PEND_TASK), ssOfficers.get(SS_OFF_IDX_PEND_OFF);

		if task == 0 then
			ssOffPrint('Brak zleconego zadania (oficer task Z).');
		elseif off == 0 then
			ssOffPrint('Nikogo nie wyslano (oficer send O).');
		else
			ssOffPrint('Powrot oficera ' .. off .. ' z zadania ' .. task .. ', ocena: ' .. ssOfficers.evaluate(task, off));
		end;

		return;
	elseif cmd == 'refill' then
		-- test: zeruje wezwania wsparcia w tej misji (wszystkim albo oficerowi O)
		for i = 1, SS_OFF_OFFICERS do
			if a == nil or a == i then
				ssOfficers.set(ssOffIdxOfficer(i, SS_OFF_F_SUP_USED), 0);
				ssOfficers.set(ssOffIdxOfficer(i, SS_OFF_F_SUP_TICK), 0);
			end;
		end;

		ssOfficers.flush();
		ssOffPrint('Wsparcie odnowione' .. (a and (' oficerowi ' .. a) or '') .. '.');
		return;
	elseif cmd == 'task' and a then
		-- test: zlec zadanie od dowodztwa (jak OfferOfficerTask w SAIL)
		ssOfficers.set(SS_OFF_IDX_PEND_TASK, a);
		ssOfficers.set(SS_OFF_IDX_PEND_OFF, 0);
		ssOfficers.flush();
		ssOffPrint('Zlecone zadanie ' .. a .. '.');
		return;
	elseif cmd == 'reload' then
		-- po zmianach w SS_OFF_LAYOUT (soviet_officers_ui.lua)
		if ssOffUI ~= nil and ssOffUI.reload ~= nil then
			ssOffUI.reload();
			ssOffPrint('GUI oficerow wczytane od nowa.');
		end;
		return;
	elseif cmd == 'split' then
		ssOfficers.resolveAllegiance();
	end;

	ssOffPrint('Oficerowie: gotowy=' .. tostring(ssOfficers.ready) .. ' wlaczony=' .. tostring(ssOfficers.isEnabled())
		.. ' rev=' .. ssOfficers.rev .. ' zadanie=' .. ssOfficers.get(SS_OFF_IDX_PEND_TASK)
		.. ' wyslany=' .. ssOfficers.get(SS_OFF_IDX_PEND_OFF));

	for i = 1, SS_OFF_OFFICERS do
		local o = ssOfficers.getOfficer(i);
		local owned = {};

		for _, n in ipairs(ssOfficers.getTree(i)) do
			if n.OWNED then table.insert(owned, n.ID); end;
		end;

		ssOffPrint(string.format('%d %s: lojalnosc %d, punkty %d (zdobyte %d), oceny %d/%d/%d, strona %d, wezly [%s]',
			i, o.NAME, o.LOYALTY, o.POINTS, o.EARNED, o.GOOD, o.OK, o.BAD, o.ALLEGIANCE, table.concat(owned, ',')));
		ssOffPrint('   wsparcie: ' .. ssOffSupportText(ssOfficers.getSupport(i)) .. ', zostalo ' .. o.SUPPORT_LEFT);
	end;
end;

if OW_CONSOLE_ADD_COMMAND ~= nil then
	OW_CONSOLE_ADD_COMMAND('oficer', ssOfficersConsole.oficer, ssOfficersConsole, 'System oficerow: oficer [task|send|return|support|refill|unlock|points|loyalty|grade|split|reload]', true);
end;
