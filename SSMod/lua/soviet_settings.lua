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
	  - menu glowne -> Opcje -> zakladka "Dodatki moda" (nowoczesny interfejs;
	    zapis po kliknieciu OK, jak w innych zakladkach),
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

	OW_CONSOLE_ADD_COMMAND('ustawienia', ssSettingsConsole.ustawienia, ssSettingsConsole, help);
	OW_CONSOLE_ADD_COMMAND('settings', ssSettingsConsole.ustawienia, ssSettingsConsole, help);
end;
