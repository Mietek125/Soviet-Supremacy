--[[
	Sowiecka Supremacja - osiagniecia (acziwy).

	JAK DODAC NOWY ACZIW
	1. Dopisz jedna linijke w tabeli SS_ACHIEVS ponizej.
	2. Dopisz nazwe i opis w Texts/LangPOL.wri i LangEng.wri (numery od 15640).
	3. (opcjonalnie) wrzuc obrazek Interface/SGUI/achiev/<ID>.png; bez niego
	   pokazuje sie obrazek zastepczy z gry (fallback.png).
	4. W skrypcie misji (Libraries/Soviet_Functions.src):
	     GiveAchiev('SS_...');              przyznaje
	     AddAchievProgress('SS_...', 1);    postep, gdy acziw ma GOAL
	     SetMissionAchievs(1);              wlacza w misji przycisk z lista jej acziwow

	POLA W TABELI
	  ID       nazwa; zawsze z przedrostkiem SS_, zeby nie trafic w osiagniecia
	           podstawowej gry i Steam (ACH_...)
	  CAT      kategoria: numer pozycji w SS_ACHIEV_CATEGORIES
	  MISSION  numer misji (filtr w oknie i lista w misji) albo nil
	  NAME, DESC  numery tekstow (opis najwyzej na dwa wiersze)
	  HIDDEN   true = opis widac dopiero po zdobyciu
	  GOAL     ile trzeba uzbierac (brak = bez paska postepu)
	  TYPE     0 = najlepszy wynik, 1 = dodawanie, 2 = zadania o numerach 1..GOAL

	SKAD CO SIE BIERZE
	Okno listy (menu glowne -> Osiagniecia, klasyczny interfejs), liczenie postepu i okno
	w misji ma sama gra: lua/ClassicMenu/classic_achivs.lua i lua/Menu/window_achievements.lua
	w Patch3.owp. SoS podmienia w nich tylko tabele acziwow i wyglad powiadomienia, i tak samo
	robimy tutaj, wiec plikow gry nie kopiujemy.

	Zapis: gs.ini w katalogu gry, sekcja [SSMOD_ACHIEVS], wspolna dla wszystkich profili.
	Gra zapisuje je w customsettings.ini profilu, ale profil bez tego pliku nic by nie zapisal
	(patrz soviet_settings.lua), wiec sekcje 'ACHIEVS' przekierowujemy. Nic nie idzie na Steam.

	Konsola: acziwy [daj ID | postep ID n | kasuj ID | kasuj wszystko]
]]--

SS_ACHIEVS_SECTION = 'SSMOD_ACHIEVS';

SS_ACHIEV_CATEGORIES = { 15640, 15641 };   -- 1 = kampania rosyjska, 2 = sekrety

SS_ACHIEVS = {
	-- misja 01
	{ ID = 'SS_01_RECON', CAT = 1, MISSION = 1, NAME = 15644, DESC = 15645 },
	{ ID = 'SS_01_VEHICLES', CAT = 1, MISSION = 1, NAME = 15646, DESC = 15647 },
	{ ID = 'SS_01_STEFAN', CAT = 1, MISSION = 1, NAME = 15648, DESC = 15649 },
	{ ID = 'SS_01_COMMANDER', CAT = 1, MISSION = 1, NAME = 15650, DESC = 15651 },
	-- misja 02
	{ ID = 'SS_02_TATIANA', CAT = 1, MISSION = 2, NAME = 15652, DESC = 15653 },
	{ ID = 'SS_02_BUILDINGS', CAT = 1, MISSION = 2, NAME = 15654, DESC = 15655 },
	{ ID = 'SS_02_NOVEHICLES', CAT = 1, MISSION = 2, NAME = 15656, DESC = 15657 },
	{ ID = 'SS_02_CONVOY', CAT = 1, MISSION = 2, NAME = 15658, DESC = 15659 },
	{ ID = 'SS_02_SCRAP', CAT = 1, MISSION = 2, NAME = 15660, DESC = 15661 },
	-- misja 03
	{ ID = 'SS_03_OVSYENKO', CAT = 1, MISSION = 3, NAME = 15662, DESC = 15663 },
	{ ID = 'SS_03_SIBERITE', CAT = 1, MISSION = 3, NAME = 15664, DESC = 15665 },
	{ ID = 'SS_03_TREES', CAT = 1, MISSION = 3, NAME = 15666, DESC = 15667 },
	{ ID = 'SS_03_PATROLS', CAT = 1, MISSION = 3, NAME = 15668, DESC = 15669 },
	-- misja 04
	{ ID = 'SS_04_GAYDAR', CAT = 1, MISSION = 4, NAME = 15670, DESC = 15671 },
	{ ID = 'SS_04_RESOURCES', CAT = 1, MISSION = 4, NAME = 15672, DESC = 15673 },
	{ ID = 'SS_04_ZINOVIEV', CAT = 1, MISSION = 4, NAME = 15674, DESC = 15675 },
	{ ID = 'SS_04_BLITZKRIEG', CAT = 1, MISSION = 4, NAME = 15676, DESC = 15677 },
	{ ID = 'SS_04_VEHICLES', CAT = 1, MISSION = 4, NAME = 15678, DESC = 15679 },
	{ ID = 'SS_04_NOLOSSES', CAT = 1, MISSION = 4, NAME = 15680, DESC = 15681 },
	{ ID = 'SS_04_NOHEAVYGUNS', CAT = 1, MISSION = 4, NAME = 15692, DESC = 15693 },
	{ ID = 'SS_04_ALLIES', CAT = 1, MISSION = 4, NAME = 15694, DESC = 15695 },

	-- sekrety: bez MISSION, wiec nie ma ich na liscie acziwow w misji
	{ ID = 'SS_01_PEZET', CAT = 2, NAME = 15682, DESC = 15683, HIDDEN = true },
	{ ID = 'SS_02_JARCIN', CAT = 2, NAME = 15684, DESC = 15685, HIDDEN = true },
	{ ID = 'SS_03_KVANTOVY', CAT = 2, NAME = 15686, DESC = 15687, HIDDEN = true },
	{ ID = 'SS_04_JANUSZ', CAT = 2, NAME = 15688, DESC = 15689, HIDDEN = true },
	{ ID = 'SS_04_JAKES', CAT = 2, NAME = 15690, DESC = 15691, HIDDEN = true },
};

SS_ACHIEV_NOTE = { W = 300, H = 85, Y = 250, SLOTS = 3, SLIDE = 1, HOLD = 5 };

ssAchiev = { memory = {}, slots = {}, queue = {} };

function ssAchiev.log(text)
	if OW_CONSOLE_CALL_CALLBACK ~= nil then
		OW_CONSOLE_CALL_CALLBACK(0, '[SSMOD] ' .. text);
	end;
end;

-- ---------------------------------------------------------------------
-- ZAPIS: sekcja 'ACHIEVS' idzie do gs.ini zamiast do ustawien profilu
-- ---------------------------------------------------------------------

function ssAchiev.write(key, value)
	OW_GSETTING_WRITE(SS_ACHIEVS_SECTION, key, value);

	-- sprawdzenie zapisu: domyslna wartosc jest inna niz zapisana
	local saved;

	if type(value) == 'boolean' then
		saved = OW_GSETTING_READ_BOOLEAN(SS_ACHIEVS_SECTION, key, not value);
	elseif type(value) == 'number' then
		saved = OW_GSETTING_READ_NUMBER(SS_ACHIEVS_SECTION, key, value + 1);
	else
		saved = OW_GSETTING_READ_STRING(SS_ACHIEVS_SECTION, key, value .. '?');
	end;

	if saved == value then
		ssAchiev.memory[key] = nil;
	else
		ssAchiev.memory[key] = value;
		ssAchiev.log('nie udalo sie zapisac ' .. key .. ' w gs.ini; dziala do wyjscia z gry');
	end;
end;

-- fn = odczyt z gs.ini, old = pierwotna funkcja gry dla pozostalych sekcji
function ssAchiev.reader(fn, old)
	return function(section, key, default)
		if section ~= 'ACHIEVS' then
			return old(section, key, default);
		end;

		if ssAchiev.memory[key] ~= nil then
			return ssAchiev.memory[key];
		end;

		return fn(SS_ACHIEVS_SECTION, key, default);
	end;
end;

if SS_OLD_SETTING_WRITE == nil then
	SS_OLD_SETTING_WRITE = OW_SETTING_WRITE;

	OW_SETTING_READ_BOOLEAN = ssAchiev.reader(OW_GSETTING_READ_BOOLEAN, OW_SETTING_READ_BOOLEAN);
	OW_SETTING_READ_NUMBER  = ssAchiev.reader(OW_GSETTING_READ_NUMBER, OW_SETTING_READ_NUMBER);
	OW_SETTING_READ_STRING  = ssAchiev.reader(OW_GSETTING_READ_STRING, OW_SETTING_READ_STRING);

	function OW_SETTING_WRITE(section, key, value)
		if section == 'ACHIEVS' then
			ssAchiev.write(key, value);
		else
			SS_OLD_SETTING_WRITE(section, key, value);
		end;
	end;
end;

-- ---------------------------------------------------------------------
-- TABELE GRY: nasze acziwy zamiast acziwow kampanii podstawowych
-- ---------------------------------------------------------------------

function ssAchiev.install()
	achievements = {};
	achievsCategory = {};
	achievsCategoryName = {};
	ACHIV_FILTER_MISSION_LIST = {};

	for i, name in ipairs(SS_ACHIEV_CATEGORIES) do
		achievsCategory[i] = {};
		achievsCategoryName[i] = loc(name);
		ACHIV_FILTER_MISSION_LIST[i] = {};
	end;

	for _, a in ipairs(SS_ACHIEVS) do
		-- uklad gry: nazwa, opis, czy opis widoczny, cel, rodzaj postepu
		achievements[a.ID] = { loc(a.NAME), loc(a.DESC), not a.HIDDEN, a.GOAL or 0, a.TYPE or 0 };
		table.insert(achievsCategory[a.CAT], a.ID);

		if a.MISSION ~= nil then
			local list = ACHIV_FILTER_MISSION_LIST[a.CAT];

			list[a.MISSION] = list[a.MISSION] or {};
			table.insert(list[a.MISSION], a.ID);
		end;
	end;
end;

-- ---------------------------------------------------------------------
-- PRZYZNAWANIE (wolane z SAIL)
-- ---------------------------------------------------------------------

function ssAchiev.has(id)
	return OW_SETTING_READ_BOOLEAN('ACHIEVS', id, false);
end;

function ssAchiev.known(id)
	if achievements[id] == nil then
		ssAchiev.log('nieznany acziw: ' .. tostring(id));
		return false;
	end;

	return true;
end;

-- zdobyty acziw drugi raz nic nie robi
function ssAchiev.give(id)
	if not ssAchiev.known(id) or ssAchiev.has(id) then
		return;
	end;

	OW_SETTING_WRITE('ACHIEVS', id, true);
	showAchievment(id, achievements[id][3]);
end;

-- n = ile dodac (TYPE 1), wynik (TYPE 0) albo numer zadania (TYPE 2)
function ssAchiev.progress(id, n)
	n = tonumber(n);

	if n == nil or not ssAchiev.known(id) then
		return;
	end;

	local goal = achievements[id][4];

	if goal == 0 then
		ssAchiev.log(id .. ' nie ma postepu (GOAL)');
		return;
	end;

	if achievements[id][5] == 2 and (n < 1 or n > goal) then
		ssAchiev.log(id .. ': zadanie ' .. n .. ' spoza zakresu 1-' .. goal);
		return;
	end;

	AchievProgress(id, n);
end;

-- lista acziwow misji pod przyciskiem na pasku; SAIL wola to co sekunde,
-- bo gra czysci liste przy kazdym ekranie wczytywania
function ssAchiev.mission(nr)
	if #IGAchievs > 0 then
		return;
	end;

	local ids = {};

	for _, a in ipairs(SS_ACHIEVS) do
		if a.MISSION == nr then
			ids[#ids + 1] = a.ID;
		end;
	end;

	if #ids > 0 then
		registryAchievs(ids);
	end;
end;

-- ---------------------------------------------------------------------
-- POWIADOMIENIE (wyglad z SoS: czarne okienko wjezdza z lewej)
-- ---------------------------------------------------------------------

function ssAchiev.note(id, text)
	local N = SS_ACHIEV_NOTE;

	for i = 1, N.SLOTS do
		if ssAchiev.slots[i] == nil then
			ssAchiev.openNote(i, id, text);
			return;
		end;
	end;

	table.insert(ssAchiev.queue, { id, text });
end;

function ssAchiev.openNote(slot, id, text)
	local N = SS_ACHIEV_NOTE;
	local box = getElementEX(nil, anchorLT, XYWH(-N.W, N.Y + (slot - 1) * (N.H + 1), N.W, N.H), true, {
		colour1 = RGB(0, 0, 0),
		border_size = 1,
		border_type = BORDER_TYPE_INNER,
		border_colour = WHITEA(200),
		nomouseevent = true,
	});

	getElementEX(box, anchorLT, XYWH(0, 0, N.H, N.H), true, {
		texture = 'SGUI/achiev/' .. id .. '.png',
		texture_fallback = 'SGUI/achiev/fallback.png',
		nomouseevent = true,
	});

	getLabelEX(box, anchorLT, XYWH(N.H, 6, N.W - N.H, 16), Tahoma_14, text, {
		font_colour = WHITEA(210),
		text_halign = ALIGN_MIDDLE,
		nomouseevent = true,
	});

	getLabelEX(box, anchorLT, XYWH(N.H + 5, 28, N.W - N.H - 10, 50), Tahoma_16B, achievements[id][1], {
		font_colour = WHITEA(210),
		text_halign = ALIGN_MIDDLE,
		text_valign = ALIGN_MIDDLE,
		wordwrap = true,
		scissor = true,
		nomouseevent = true,
	});

	ssAchiev.slots[slot] = box;
	sgui_bringtofront(box.ID);
	AddEventSlideX(box.ID, 0, N.SLIDE, nil);
	AddSingleUseTimer(N.SLIDE + N.HOLD, 'ssAchiev.closeNote(' .. slot .. ');');
end;

function ssAchiev.closeNote(slot)
	local N = SS_ACHIEV_NOTE;

	AddEventSlideX(ssAchiev.slots[slot].ID, -N.W, N.SLIDE, 'ssAchiev.freeNote(' .. slot .. ');');
end;

function ssAchiev.freeNote(slot)
	sgui_delete(ssAchiev.slots[slot].ID);
	ssAchiev.slots[slot] = nil;

	local waiting = table.remove(ssAchiev.queue, 1);

	if waiting ~= nil then
		ssAchiev.openNote(slot, waiting[1], waiting[2]);
	end;
end;

if SS_OLD_SHOWACHIEVMENT == nil then
	SS_OLD_SHOWACHIEVMENT = showAchievment;

	-- visible = pole 3 z tabeli; current/goal podane = tylko postep (okienko gry z paskiem)
	function showAchievment(id, visible, current, goal)
		if current ~= nil and goal ~= nil then
			SS_OLD_SHOWACHIEVMENT(id, visible, current, goal);
		elseif visible then
			ssAchiev.note(id, loc(TID_Achiev_Achieved));
		else
			ssAchiev.note(id, loc(TID_Achiev_HiddenAchieved));
		end;
	end;
end;

ssAchiev.install();
-- drugi raz po wczytaniu calego interfejsu: classic_achivs.lua zeruje filtr misji
AddSingleUseTimer(0.1, 'ssAchiev.install();');

-- ---------------------------------------------------------------------
-- KONSOLA: acziwy [daj ID | postep ID n | kasuj ID | kasuj wszystko]
-- ---------------------------------------------------------------------

function ssAchiev.erase(id)
	local a = achievements[id];

	OW_SETTING_WRITE('ACHIEVS', id, false);

	if a[4] > 0 then
		if a[5] == 2 then
			OW_SETTING_WRITE('ACHIEVS', id .. '_progress', string.rep('O', a[4]));
		else
			OW_SETTING_WRITE('ACHIEVS', id .. '_progress', 0);
		end;
	end;
end;

ssAchievConsole = {};

function ssAchievConsole:acziwy(PARAMETERS)
	local cmd = PARAMETERS[1] and string.lower(PARAMETERS[1]) or '';
	local id = PARAMETERS[2] and string.upper(PARAMETERS[2]) or '';

	if cmd == 'daj' and ssAchiev.known(id) then
		if ssAchiev.has(id) then
			print(id .. ' jest juz zdobyty (najpierw: acziwy kasuj ' .. id .. ')');
		end;

		ssAchiev.give(id);
	elseif cmd == 'postep' then
		ssAchiev.progress(id, PARAMETERS[3]);
	elseif cmd == 'kasuj' and id == 'WSZYSTKO' then
		for _, a in ipairs(SS_ACHIEVS) do
			ssAchiev.erase(a.ID);
		end;
	elseif cmd == 'kasuj' and ssAchiev.known(id) then
		ssAchiev.erase(id);
	end;

	for _, a in ipairs(SS_ACHIEVS) do
		local state = 'brak';

		if ssAchiev.has(a.ID) then
			state = 'zdobyty';
		end;

		print(a.ID .. ': ' .. state);
	end;
end;

if OW_CONSOLE_ADD_COMMAND ~= nil and not SS_ACHIEV_CONSOLE_REGISTERED then
	SS_ACHIEV_CONSOLE_REGISTERED = true;
	OW_CONSOLE_ADD_COMMAND('acziwy', ssAchievConsole.acziwy, ssAchievConsole,
		'Osiagniecia: acziwy [daj ID | postep ID n | kasuj ID | kasuj wszystko]', true);
end;
