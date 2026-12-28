--[[
	Stale tekstow, opcje "Dodatki moda" i menu gry w misji.

	Czesci pliku (kolejnosc ma znaczenie):
	  1. variables
	  2. settings
	  3. ingame_menu
]]--

-- ######################################################################
-- 1. variables
-- ######################################################################

TID_Difficulty = 6000;
TID_Easy = 6001;
TID_Medium = 6002;
TID_Hard = 6003;
TID_NotAllowed = 6004;
TID_AllowedOnlyForEnemy = 6005;
TID_Allowed = 6006;
TID_SiberiteBomb = 6007;
TID_Rare = 6008;
TID_Normal = 6009;
TID_Common = 6010;
TID_CratesSpawn = 6011;
TID_AdditionalReinforcements = 6012;
TID_Commander = 6013;
TID_Mechanics = 6014;
TID_TeamsAmount = 6015;
TID_TimeMinutes = 6016;
TID_Road = 6017;
TID_Short = 6018;
TID_Long = 6019;
TID_VeryHard = 6020;
TID_Nation = 6021;
TID_Random = 6022;
TID_HunterClass = 6023;
TID_Soldier = 6024;
TID_Sniper = 6025;
TID_AnimalsAmount = 6026;
TID_Side = 6027;
TID_AchivUnlocked = 6028;
TID_Sheik = 6029;

TID_Burlak = 6030;
TID_Gladkov = 6031;
TID_Stolypin = 6032;
TID_Davidov = 6033;

TID_Americans = 6040;
TID_Arabs = 6041;
TID_Russians = 6042;
TID_Alliance = 6043;
TID_Legion = 6044;
TID_Neptun = 6045;
TID_Achievements_Ares = 6046;

TID_GameType = 6050;
TID_Color1 = 6051;
TID_Color2 = 6052;
TID_Color3 = 6053;
TID_Color4 = 6054;
TID_Color5 = 6055;
TID_Color6 = 6056;
TID_Color7 = 6057;
TID_Color8 = 6058;
TID_Color9 = 6059;

TID_PeopleAmount = 6060;
TID_ResourcesAmount = 6061;
TID_Small = 6062;
TID_Medium = 6063;
TID_Huge = 6064;
TID_CratesDrop = 6065;

TID_Website = 6090;
TID_Contact = 6091;
TID_InGame_Save_Game_Limit = 6092;
TID_InGame_Save_Game_Limit_Desc = 6093;

TID_Credits_Mod = 6100;
TID_Credits_Maps = 6101;
TID_Credits_Scenarios = 6102;
TID_Credits_Dialogs = 6103;
TID_Credits_SupportM = 6104;
TID_Credits_SupportT = 6105;
TID_Credits_SupportMed = 6106;
TID_Credits_Website = 6107;
TID_Credits_Thanks_1 = 6108;
TID_Credits_Thanks_2 = 6109;
TID_Credits_Thanks_3 = 6110;
TID_Credits_Thanks_4 = 6111;
TID_Credits_Thanks_5 = 6112;
TID_Credits_Ares_Voice_Actors = 6113;
TID_Credits_American_Soldier = 6114;
TID_Credits_Arabian_Soldier = 6115;
TID_Credits_Russian_Soldier = 6116;
TID_Credits_Models = 6117;

TID_Biographies = 8000;

TID_Chechen = 9000;
TID_Croatia = 9001;
TID_Georgia = 9002;
TID_Germany = 9003;
TID_France = 9004;
TID_Bulgaria = 9005;
TID_Romania = 9006;
TID_Greece = 9007;
TID_Britain = 9008;
TID_Norway = 9009;
TID_Switzerland = 9010;
TID_Afghanistan = 9011;
TID_Azerbaijan = 9012;
TID_Austria = 9013;
TID_Ireland = 9014;
TID_Rhodesia = 9015;
TID_Belgium = 9016;
TID_Turkey = 9017;
TID_Algeria = 9018;
TID_Arabia = 9019;
TID_Bosna = 9020;
TID_RPA = 9021;
TID_Holand = 9022;
TID_Estonia = 9023;
TID_Latvia = 9024;
TID_Lithuania = 9025;
TID_Iraq = 9026;
TID_Sweden = 9027;
TID_Finland = 9028;
TID_Iran = 9029;
TID_USA = 9030;
TID_Canada = 9031;
TID_Ethiopia = 9032;
TID_Poland = 9033;
TID_England = 9034;
TID_Scotland = 9035;
TID_Wales = 9036;
TID_Japan = 9037;
TID_USSR = 9038;
TID_Ukraine = 9039;
TID_Belarus = 9040;
TID_TannuTuva = 9041;
TID_Kyrgyzstan = 9042;
TID_Moldova = 9043;
TID_Uzbekistan = 9044;

TID_UnsupportedLangHeader = 9988;
TID_UnsupportedLang = 9989;
TID_Main_Menu_Support = 9996;
TID_Main_Menu_Contact = 9997;
TID_Main_Menu_Changelog = 9998;
TID_Changelog = 9999;

-- config variables
CONFIG_LOGOS = false;

-- variables for lua
SOS_GAME_DIFFICULTY = 1;

function setGameDifficulty(DIFFICULTY)
	SOS_GAME_DIFFICULTY = parseInt(DIFFICULTY);
end;

-- ######################################################################
-- 2. settings
-- ######################################################################

--[[
	Sowiecka Supremacja - ustawienia dodatkow moda (wlaczanie / wylaczanie funkcji Lua).

	JAK DODAC NOWY PRZELACZNIK
	1. Dopisz jedna linijke w odpowiedniej kategorii w tabeli SS_SETTING_GROUPS ponizej.
	2. Dopisz nazwe i opis w Texts/LangPOL.wri i LangEng.wri (numery od 15520).
	3. W kodzie dodatku sprawdzaj: if SS_SETTING('klucz') then ... end;
	Wiersz w opcjach i zapis robia sie same.

	JAK DODAC NOWA KATEGORIE
	Dopisz w SS_SETTING_GROUPS nowa pozycje { NAME = <numer tekstu>, SETTINGS = { ... } }.
	Naglowek kategorii pojawi sie sam w zakladce i w okienku w misji.

	GDZIE WIDAC PRZELACZNIKI
	  - menu glowne -> Opcje -> przycisk "Dodatki moda" (klasyczny interfejs, wymuszony przez
	    interface_switch.lua; dziala od razu, jak inne klasyczne opcje),
	  - to samo jako zakladka w nowoczesnym interfejsie (zapis po OK; teraz nieuzywane),
	  - w trakcie misji: okienko obok okna opcji (dziala od razu, w obu interfejsach).

	Menu gry (lua/Menu/window_options.lua i lua/InGame/game_options.lua z Patch3.owp)
	nie jest kopiowane do moda: doklejamy sie do jego funkcji, wiec aktualizacje gry
	nie zostana cofniete przez stara kopie.

	Zapis: OW_GSETTING_WRITE -> gs.ini w katalogu gry, sekcja [SSMOD]; wspolny dla gry,
	edytora i wszystkich profili. Nie uzywac OW_SETTING_* (customsettings.ini profilu):
	edytor nie ma profili, a w grze profil bez pliku customsettings.ini tez nic nie zapisze.
	Gdy zapis sie nie uda, ustawienie dziala do konca uruchomienia gry (pamiec), a w konsoli
	pojawia sie komunikat. Komenda konsoli: ustawienia (lub settings) [test].
]]--

SS_SETTINGS_SECTION = 'SSMOD';
SS_SETTINGS_TAB     = 15520;   -- "Dodatki moda"

-- Kategorie i przelaczniki.
-- KEY = klucz w zapisie, NAME / DESC = numery tekstow, DEFAULT = stan bez zapisu,
-- APPLY = (opcjonalnie) nazwa funkcji z ssSettings, wolanej po zmianie w trakcie misji
SS_SETTING_GROUPS = {
	{ NAME = 15529, SETTINGS = {   -- Produkcja
		{ KEY = 'production', NAME = 15523, DESC = 15524, DEFAULT = true, APPLY = 'applyProduction' },
	} },
	{ NAME = 15530, SETTINGS = {   -- Wskazniki
		{ KEY = 'expbar',     NAME = 15521, DESC = 15522, DEFAULT = true, APPLY = 'applyInfoPanel' },
		{ KEY = 'percent',    NAME = 15525, DESC = 15526, DEFAULT = true, APPLY = 'applyPercent' },
		{ KEY = 'timer',      NAME = 15527, DESC = 15528, DEFAULT = true, APPLY = 'applyTimer' },
		{ KEY = 'secrets',    NAME = 15531, DESC = 15532, DEFAULT = true, APPLY = 'applySecrets' },
		{ KEY = 'ranges',     NAME = 15534, DESC = 15535, DEFAULT = true, APPLY = 'applyRanges' },
	} },
	{ NAME = 15536, SETTINGS = {   -- Dialogi
		{ KEY = 'portraits',  NAME = 15537, DESC = 15538, DEFAULT = true, APPLY = 'applyPortraits' },
	} },
	{ NAME = 15539, SETTINGS = {   -- Podpowiedzi
		{ KEY = 'hints',      NAME = 15554, DESC = 15556, DEFAULT = true, APPLY = 'applyHints' },
	} },
};

-- plaska lista wszystkich przelacznikow (w kolejnosci kategorii)
SS_SETTINGS = {};

for _, g in ipairs(SS_SETTING_GROUPS) do
	for _, s in ipairs(g.SETTINGS) do
		SS_SETTINGS[#SS_SETTINGS + 1] = s;
	end;
end;

ssSettings = { memory = {} };

function ssSettings.find(key)
	for _, s in ipairs(SS_SETTINGS) do
		if s.KEY == key then
			return s;
		end;
	end;

	return nil;
end;

function ssSettings.log(text)
	if OW_CONSOLE_CALL_CALLBACK ~= nil then
		OW_CONSOLE_CALL_CALLBACK(0, '[SSMOD] ' .. text);
	end;
end;

-- czy dodatek jest wlaczony (nieznany klucz = wlaczony)
function SS_SETTING(key)
	local s = ssSettings.find(key);

	if s == nil then
		return true;
	end;

	-- zapis sie nie udal: pamietamy ustawienie do konca uruchomienia gry
	if ssSettings.memory[key] ~= nil then
		return ssSettings.memory[key];
	end;

	return OW_GSETTING_READ_BOOLEAN(SS_SETTINGS_SECTION, s.KEY, s.DEFAULT);
end;

-- zapisuje ustawienie i, gdy trwa misja, od razu je stosuje
function SS_SETTING_SET(key, value)
	local s = ssSettings.find(key);

	if s == nil or SS_SETTING(key) == value then
		return;
	end;

	OW_GSETTING_WRITE(SS_SETTINGS_SECTION, s.KEY, value);

	-- sprawdzenie zapisu: odczyt z domyslna wartoscia przeciwna do zapisanej
	if OW_GSETTING_READ_BOOLEAN(SS_SETTINGS_SECTION, s.KEY, not value) == value then
		ssSettings.memory[key] = nil;
	else
		ssSettings.memory[key] = value;
		ssSettings.log('nie udalo sie zapisac ' .. key .. ' w gs.ini; ustawienie dziala do wyjscia z gry');
	end;

	if s.APPLY ~= nil and game ~= nil and getVisible(game) then
		ssSettings[s.APPLY]();
	end;
end;

-- ---------------------------------------------------------------------
-- STOSOWANIE W TRAKCIE MISJI
-- ---------------------------------------------------------------------

-- rysuje panel informacji jeszcze raz dla zaznaczonej jednostki
function ssSettings.applyInfoPanel()
	if InfoPanelLastData ~= nil then
		game_info.Update(InfoPanelLastData);
	end;
end;

function ssSettings.applyProduction()
	ssProd.refresh();
end;

-- procenty sa w panelu informacji i na okienkach podgladu produkcji
function ssSettings.applyPercent()
	ssSettings.applyInfoPanel();
	ssSettings.applyProduction();
end;

-- zegar i licznik sekretow stoja obok siebie, wiec odswiezamy oba
function ssSettings.applyTimer()
	ssTimerRefresh();

	if ssSecretsRefresh ~= nil then
		ssSecretsRefresh();
	end;
end;

function ssSettings.applySecrets()
	ssSecretsRefresh();
end;

function ssSettings.applyRanges()
	ssRanges.refresh();
end;

-- takze w srodku scenki: uklad zmienia sie przy nastepnej klatce
function ssSettings.applyPortraits()
	ssSay.enabled = nil;
end;

-- Podpowiedzi pokazuje SAIL (okna w misjach i Soviet_HintSystem.src), wiec wysylamy mu stan przelacznika.
-- Komenda 189 zapisuje go w zmiennej HintyON (Libraries/Soviet_Interface.src).
SS_HINTS_CMD = 189;

function ssSettings.applyHints()
	OW_CUSTOM_COMMAND(SS_HINTS_CMD, SS_SETTING('hints') and 1 or 0, 0, 0, 0);
end;

-- SAIL co sekunde podaje swoja kopie; poprawiamy ja, np. po wczytaniu starego zapisu
function ssHints_Sync(value)
	if (value ~= 0) ~= SS_SETTING('hints') then
		ssSettings.applyHints();
	end;
end;

-- ---------------------------------------------------------------------
-- ZAKLADKA W OPCJACH (menu glowne, nowoczesny interfejs)
-- ---------------------------------------------------------------------

-- doklada zakladke za zakladkami gry i rozklada wszystkie od nowa
function ssSettings.addTab()
	local bar = options.tabsBG;
	local n = #OptionsTabs + 1;
	local size = 300;
	local font = Tahoma_30B;

	-- progi szerokosci jak w createOptionTabs
	if ScrWidth < 1300 then
		size = 150;
		font = Tahoma_16B;
	elseif ScrWidth < 1900 then
		size = 200;
		font = Tahoma_20B;
	end;

	-- gra liczy miejsce na 6 zakladek; gdy wiecej sie nie miesci, zwezamy
	local fit = math.floor((getWidth(bar) - 10) / n);

	if size > fit then
		size = fit;

		if font == Tahoma_30B then
			font = Tahoma_20B;
		end;
	end;

	OptionsTabs[n] = getLabelEX(bar, anchorLT, XYWH(0, 0, size, 60), font, loc(SS_SETTINGS_TAB), {
		font_colour = MenuColour_Back,
		text_halign = ALIGN_MIDDLE,
		text_valign = ALIGN_MIDDLE,
		shadowtext = true,
		highlight = true,
		callback_mousedown = 'optionsClick(%b,' .. n .. ');UISound(menuSounds.funkce);',
	});

	for i = 1, n do
		setX(OptionsTabs[i], math.floor(getWidth(bar) / 2 - (n / 2 - (i - 1)) * size));
		setWidth(OptionsTabs[i], size);
		setFontName(OptionsTabs[i], font);
	end;

	setWidth(options.tabsLineSelect, size);
	ssSettings.tab = n;
end;

-- zawartosc zakladki: naglowek kategorii, pod nim wiersze Wyl. / Wl.
function ssSettings.showTab()
	local y = 10;

	for gi, g in ipairs(SS_SETTING_GROUPS) do
		if gi > 1 then
			y = y + 15;
		end;

		getLabelEX(options.left, anchorLT, XYWH(10, y, getWidth(options.left) - 20, 40), optFramesFont, loc(g.NAME), {
			font_colour = MenuColour_Lighter,
			text_valign = ALIGN_MIDDLE,
			shadowtext = true,
			nomouseevent = true,
		});

		y = y + 45;

		for _, s in ipairs(g.SETTINGS) do
			opt.rows['ss_' .. s.KEY] = createOptBool(
				y,
				loc(s.NAME),
				loc(TID_Options_Off),
				loc(TID_Options_On),
				opt.selected.ssmod[s.KEY],
				'setOptionDescID(' .. s.NAME .. ',' .. s.DESC .. ');',
				'opt.selected.ssmod.' .. s.KEY
			);

			y = y + 65;
		end;
	end;

	set_Callback(options.left.ID, CALLBACK_MOUSEOVER, 'setVisible(options.right,false);');
end;

if createOptionTabs ~= nil and SS_OLD_CREATEOPTIONTABS == nil then
	SS_OLD_CREATEOPTIONTABS = createOptionTabs;
	SS_OLD_OPTIONSCLICK     = optionsClick;
	SS_OLD_LOADOWSETTING    = loadOWSetting;
	SS_OLD_SAVEMODSETTINGS  = saveModSettings;

	function createOptionTabs()
		-- gra na koncu sama klika zakladke 1; robimy to dopiero po rozlozeniu zakladek
		ssSettings.building = true;
		SS_OLD_CREATEOPTIONTABS();
		ssSettings.building = false;

		ssSettings.addTab();
		optionsClick(0, 1);
	end;

	function optionsClick(b, id)
		if ssSettings.building then
			return;
		end;

		if id ~= ssSettings.tab then
			SS_OLD_OPTIONSCLICK(b, id);
			return;
		end;

		-- to samo, co robi optionsClick z gry dla swoich zakladek
		showOptionList(1);

		for k, v in pairs(OptionsTabs) do
			if k == id then
				setFontColour(v, MenuColour_Lighter);
				AddEventSlideX(options.tabsLineSelect.ID, getX(v), 0.1, nil);
			else
				setFontColour(v, MenuColour_Back);
			end;
		end;

		sgui_deletechildren(options.left.ID);
		hideHintElements();
		ssSettings.showTab();
	end;

	-- wolane przy otwarciu opcji; gra kopiuje potem opt.current do opt.selected
	function loadOWSetting()
		SS_OLD_LOADOWSETTING();
		opt.current.ssmod = {};

		for _, s in ipairs(SS_SETTINGS) do
			opt.current.ssmod[s.KEY] = SS_SETTING(s.KEY);
		end;
	end;

	-- wolane przez gre po kliknieciu OK (miejsce przewidziane dla modow)
	function saveModSettings()
		for _, s in ipairs(SS_SETTINGS) do
			SS_SETTING_SET(s.KEY, opt.selected.ssmod[s.KEY]);
		end;

		return SS_OLD_SAVEMODSETTINGS();
	end;
end;

-- ---------------------------------------------------------------------
-- OKNO W OPCJACH (menu glowne, klasyczny interfejs)
-- ---------------------------------------------------------------------

-- przelacza dodatek; samo pole zmienia wyglad po kliknieciu, tak jak inne klasyczne opcje
function ssSettings.toggle(key)
	SS_SETTING_SET(key, not SS_SETTING(key));
end;

-- pokazuje okno dodatkow zamiast okna opcji (true) albo wraca do opcji (false)
function ssSettings.showClassic(show)
	local win = menu.window_options;

	if show then
		for i, s in ipairs(SS_SETTINGS) do
			setChecked(win.ssmod.boxes[i], SS_SETTING(s.KEY));
		end;
	end;

	setVisible(win.panel, not show);
	setVisible(win.ssmod, show);
end;

function ssSettings.createClassic()
	local W, ROW = 420, 26;
	local BACK  = RGB(140, 133, 99);       -- kolory z tla klasycznych opcji
	local FIELD = RGB(214, 206, 181);
	local LIGHT = RGB(231, 227, 214);
	local win = menu.window_options;

	-- przycisk stoi w miejscu przelacznika interfejsu
	setVisible(win.panel.shortcuts, false);
	win.panel.ssmod = clButton(win.panel, 505, 560, 236, 30, loc(SS_SETTINGS_TAB), 'ssSettings.showClassic(true);', {});

	local h = 40 + #SS_SETTING_GROUPS * 28 + #SS_SETTINGS * ROW + 46;

	win.ssmod = getElementEX(win, anchorNone,
		XYWH(math.floor((LayoutWidth - W) / 2), math.floor((LayoutHeight - h) / 2), W, h), false, {
		colour1 = BACK,
		bevel = true,
		bevel_colour1 = LIGHT,
		bevel_colour2 = BLACK(),
	});
	win.ssmod.boxes = {};

	local function label(parent, x, y, w, height, font, text, colour)
		getLabelEX(parent, anchorLT, XYWH(x, y, w, height), font, text, {
			font_colour = colour,
			text_valign = ALIGN_MIDDLE,
			nomouseevent = true,
		});
	end;

	label(win.ssmod, 14, 10, W - 28, 22, Tahoma_16B, loc(SS_SETTINGS_TAB), BLACK());

	local y = 40;

	for _, g in ipairs(SS_SETTING_GROUPS) do
		label(win.ssmod, 14, y + 4, W - 28, 20, Tahoma_13B, loc(g.NAME), WHITE());
		y = y + 28;

		for _, s in ipairs(g.SETTINGS) do
			local row = getElementEX(win.ssmod, anchorLT, XYWH(12, y, W - 24, ROW - 3), true, {
				colour1 = FIELD,
				hint = loc(s.DESC),
			});

			win.ssmod.boxes[#win.ssmod.boxes + 1] = clCheckbox(row, 5, 4, "ssSettings.toggle('" .. s.KEY .. "');", {
				checked = SS_SETTING(s.KEY),
				hint = loc(s.DESC),
			});
			label(row, 30, 0, W - 60, ROW - 3, Tahoma_13B, loc(s.NAME), BLACK());

			y = y + ROW;
		end;
	end;

	clButton(win.ssmod, math.floor((W - 236) / 2), h - 38, 236, 30, loc(TID_msg_Ok), 'ssSettings.showClassic(false);', {});
end;

-- klasyczne menu wczytuje interface_switch.lua, przed plikami moda
if menu.window_options ~= nil and clButton ~= nil and showOptions ~= nil and SS_OLD_SHOWOPTIONS == nil then
	ssSettings.createClassic();

	SS_OLD_SHOWOPTIONS = showOptions;

	-- po ponownym otwarciu opcje maja zaczynac sie od glownego okna, nie od okna dodatkow
	function showOptions(mode)
		ssSettings.showClassic(false);
		SS_OLD_SHOWOPTIONS(mode);
	end;
end;

-- ---------------------------------------------------------------------
-- OKIENKO OBOK OPCJI W TRAKCIE MISJI
-- ---------------------------------------------------------------------

function ssSettings.onCheck(key, value)
	if not ssSettings.loading then
		SS_SETTING_SET(key, value);
	end;
end;

if dialog ~= nil and dialog.options ~= nil and dialog.ssSettings == nil then
	dialog.ssSettings = getDialogEX(dialog.back, anchorNone,
		XYWH(0, 0, 270, 100), SKINTYPE_DIALOG1, { tile = true });

	getLabelEX(dialog.ssSettings, anchorLTR, XYWH(15, 15, 240, 16), Tahoma_13B, loc(SS_SETTINGS_TAB), {
		font_colour = WHITE(),
		colour1 = BLACKA(0),
		text_halign = ALIGN_LEFT,
		text_case = CASE_TITLE,
		shadowtext = true,
	});

	dialog.ssSettings.boxes = {};

	local y = 40;

	for _, g in ipairs(SS_SETTING_GROUPS) do
		getLabelEX(dialog.ssSettings, anchorLTR, XYWH(20, y, 230, 16), Tahoma_13B, loc(g.NAME), {
			font_colour = MenuColour_Lighter,
			colour1 = BLACKA(0),
			text_halign = ALIGN_LEFT,
			shadowtext = true,
			nomouseevent = true,
		});

		y = y + 20;

		for _, s in ipairs(g.SETTINGS) do
			dialog.ssSettings.boxes[#dialog.ssSettings.boxes + 1] = getCheckBoxEX_UI(dialog.ssSettings, anchorLT,
				XYWH(28, y, 17, 17), loc(s.NAME), {},
				"ssSettings.onCheck('" .. s.KEY .. "',%value);",
				{ checked = true, hint = loc(s.DESC) });

			y = y + 22;
		end;

		y = y + 6;
	end;

	setHeight(dialog.ssSettings, y + 14);

	SS_OLD_INGAME_OPTIONS_SHOW = dialog.options.Show;
	SS_OLD_INGAME_OPTIONS_HIDE = dialog.options.Hide;

	function dialog.options.Show()
		SS_OLD_INGAME_OPTIONS_SHOW();

		ssSettings.loading = true;

		for i, s in ipairs(SS_SETTINGS) do
			setChecked(dialog.ssSettings.boxes[i], SS_SETTING(s.KEY));
		end;

		ssSettings.loading = false;

		setXY(dialog.ssSettings, getX(dialog.options) + getWidth(dialog.options) + 20, getY(dialog.options));
		setVisible(dialog.ssSettings, true);
		bringToFront(dialog.ssSettings);
	end;

	function dialog.options.Hide()
		setVisible(dialog.ssSettings, false);
		SS_OLD_INGAME_OPTIONS_HIDE();
	end;
end;

-- ---------------------------------------------------------------------
-- KONSOLA: ustawienia [test]
-- ---------------------------------------------------------------------

ssSettingsConsole = {};

function ssSettingsConsole:ustawienia(PARAMETERS)
	local cmd = PARAMETERS[1] and string.lower(PARAMETERS[1]) or '';

	for _, s in ipairs(SS_SETTINGS) do
		local a = OW_GSETTING_READ_BOOLEAN(SS_SETTINGS_SECTION, s.KEY, true);
		local b = OW_GSETTING_READ_BOOLEAN(SS_SETTINGS_SECTION, s.KEY, false);
		local saved = 'brak w gs.ini';

		if a == b then
			saved = 'gs.ini=' .. tostring(a);
		end;

		local mem = '';

		if ssSettings.memory[s.KEY] ~= nil then
			mem = ', pamiec=' .. tostring(ssSettings.memory[s.KEY]);
		end;

		print(s.KEY .. ': ' .. tostring(SS_SETTING(s.KEY)) .. ' (' .. saved .. mem .. ')');
	end;

	if cmd == 'test' then
		OW_GSETTING_WRITE(SS_SETTINGS_SECTION, 'test', true);
		local t1 = OW_GSETTING_READ_BOOLEAN(SS_SETTINGS_SECTION, 'test', false);
		OW_GSETTING_WRITE(SS_SETTINGS_SECTION, 'test', false);
		local t2 = OW_GSETTING_READ_BOOLEAN(SS_SETTINGS_SECTION, 'test', true);

		if t1 == true and t2 == false then
			print('test zapisu do gs.ini: DZIALA');
		else
			print('test zapisu do gs.ini: NIE DZIALA (' .. tostring(t1) .. ', ' .. tostring(t2) .. ')');
		end;
	end;
end;

if OW_CONSOLE_ADD_COMMAND ~= nil and not SS_SETTINGS_CONSOLE_REGISTERED then
	SS_SETTINGS_CONSOLE_REGISTERED = true;

	local help = 'Dodatki moda: ustawienia [test]';

	OW_CONSOLE_ADD_COMMAND('ustawienia', ssSettingsConsole.ustawienia, ssSettingsConsole, help, true);
	OW_CONSOLE_ADD_COMMAND('settings', ssSettingsConsole.ustawienia, ssSettingsConsole, help, true);
end;

-- ######################################################################
-- 3. ingame_menu
-- ######################################################################

--[[
	Sowiecka Supremacja - pozycja "Opcje" w menu gry (F10 / Escape).

	Gra (exe) wysyla liste przyciskow menu (Wczytaj, Zapisz, Restart...) do Lua przez
	FROMOW_SHOW_INGAME_MENU(DATA) i sama nic nie rysuje. Nadpisujemy te funkcje
	(tak samo jak SoS w lua/sos_ingame.lua) i dokladamy na gorze przycisk "Opcje".
	Tekst to systemowy loc gry TID_Main_Menu_Options (PL/EN z plikow jezykowych gry).

	Klikniecie zamyka menu (kod 597, jak w SoS - powrot do gry) i otwiera okno opcji
	w misji (dialog.options.Show), razem z okienkiem "Dodatki moda" z soviet_settings.lua.
	Bez zmian w .exe.
]]--

function ssShowIngameOptions()
	if dialog ~= nil and dialog.options ~= nil and dialog.options.Show ~= nil then
		dialog.options.Show();
	end;
end;

function FROMOW_SHOW_INGAME_MENU(DATA)
	dialog.menu.FORMID = DATA.FORMID;

	sgui_deletechildren(dialog.menu.panel.ID);

	local h  = 0;
	local b  = nil;
	local mh = getHeight(dialog.menu) - getHeight(dialog.menu.panel);
	local w  = getWidth(dialog.menu.panel);

	-- Opcje
	b = getImageButtonEX(dialog.menu.panel, anchorLTR, XYWH(0, h, w, 24),
		loc(TID_Main_Menu_Options), '',
		'HideDialog(dialog.menu);OW_FORM_CLOSE(dialog.menu.FORMID,597);AddSingleUseTimer(0.1,"ssShowIngameOptions();");',
		SKINTYPE_BUTTON, {});

	UpdateDialogButton(b, interface.current.dialog.button);
	h = h + getHeight(b) + 4;

	-- przyciski od gry
	for i = 1, DATA.COUNT do
		b = getImageButtonEX(dialog.menu.panel, anchorLTR, XYWH(0, h, w, 24),
			loc(DATA.BUTTONS[i]), '',
			'HideDialog(dialog.menu);OW_FORM_CLOSE(dialog.menu.FORMID,' .. (DATA.BUTTONS[i]) .. ');',
			SKINTYPE_BUTTON, {});

		UpdateDialogButton(b, interface.current.dialog.button);
		h = h + getHeight(b) + 4;
	end;

	setHeight(dialog.menu, mh + h);
	ShowDialog(dialog.menu);
	OF_HideDialog(dialog.menu.FORMID, 'dialog.menu');
end;
