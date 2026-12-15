--[[
	Sowiecka Supremacja - ustawienia dodatkow moda (wlaczanie / wylaczanie funkcji Lua).

	JAK DODAC NOWY PRZELACZNIK
	1. Dopisz jedna linijke w tabeli SS_SETTINGS ponizej.
	2. Dopisz nazwe i opis w Texts/LangPOL.wri i LangEng.wri (numery od 15520).
	3. W kodzie dodatku sprawdzaj: if SS_SETTING('klucz') then ... end;
	Wiersz w opcjach i zapis robia sie same.

	GDZIE WIDAC PRZELACZNIKI
	  - menu glowne -> Opcje -> zakladka "Dodatki moda" (nowoczesny interfejs;
	    zapis po kliknieciu OK, jak w innych zakladkach),
	  - w trakcie misji: okienko obok okna opcji (dziala od razu, w obu interfejsach).

	Menu gry (lua/Menu/window_options.lua i lua/InGame/game_options.lua z Patch3.owp)
	nie jest kopiowane do moda: doklejamy sie do jego funkcji, wiec aktualizacje gry
	nie zostana cofniete przez stara kopie.

	Zapis: OW_SETTING_WRITE -> UserProfiles/SSMod/<profil>/customsettings.ini, sekcja [SSMOD].
]]--

SS_SETTINGS_SECTION = 'SSMOD';
SS_SETTINGS_TAB     = 15520;   -- "Dodatki moda"

-- KEY = klucz w zapisie, NAME / DESC = numery tekstow, DEFAULT = stan bez zapisu,
-- APPLY = (opcjonalnie) nazwa funkcji z ssSettings, wolanej po zmianie w trakcie misji
SS_SETTINGS = {
	{ KEY = 'expbar',     NAME = 15521, DESC = 15522, DEFAULT = true, APPLY = 'applyInfoPanel' },
	{ KEY = 'production', NAME = 15523, DESC = 15524, DEFAULT = true, APPLY = 'applyProduction' },
	{ KEY = 'percent',    NAME = 15525, DESC = 15526, DEFAULT = true, APPLY = 'applyPercent' },
	{ KEY = 'timer',      NAME = 15527, DESC = 15528, DEFAULT = true, APPLY = 'applyTimer' },
};

ssSettings = {};

function ssSettings.find(key)
	for _, s in ipairs(SS_SETTINGS) do
		if s.KEY == key then
			return s;
		end;
	end;

	return nil;
end;

-- czy dodatek jest wlaczony (nieznany klucz = wlaczony)
function SS_SETTING(key)
	local s = ssSettings.find(key);

	if s == nil then
		return true;
	end;

	return OW_SETTING_READ_BOOLEAN(SS_SETTINGS_SECTION, s.KEY, s.DEFAULT);
end;

-- zapisuje ustawienie i, gdy trwa misja, od razu je stosuje
function SS_SETTING_SET(key, value)
	local s = ssSettings.find(key);

	if s == nil or SS_SETTING(key) == value then
		return;
	end;

	OW_SETTING_WRITE(SS_SETTINGS_SECTION, s.KEY, value);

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

function ssSettings.applyTimer()
	ssTimerRefresh();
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

-- zawartosc zakladki: po jednym wierszu Wyl. / Wl. na ustawienie
function ssSettings.showTab()
	for i, s in ipairs(SS_SETTINGS) do
		opt.rows['ss_' .. s.KEY] = createOptBool(
			65 * i,
			loc(s.NAME),
			loc(TID_Options_Off),
			loc(TID_Options_On),
			opt.selected.ssmod[s.KEY],
			'setOptionDescID(' .. s.NAME .. ',' .. s.DESC .. ');',
			'opt.selected.ssmod.' .. s.KEY
		);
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
		XYWH(0, 0, 270, 60 + 22 * #SS_SETTINGS), SKINTYPE_DIALOG1, { tile = true });

	getLabelEX(dialog.ssSettings, anchorLTR, XYWH(15, 15, 240, 16), Tahoma_13B, loc(SS_SETTINGS_TAB), {
		font_colour = WHITE(),
		colour1 = BLACKA(0),
		text_halign = ALIGN_LEFT,
		text_case = CASE_TITLE,
		shadowtext = true,
	});

	dialog.ssSettings.boxes = {};

	for i, s in ipairs(SS_SETTINGS) do
		dialog.ssSettings.boxes[i] = getCheckBoxEX_UI(dialog.ssSettings, anchorLT,
			XYWH(28, 18 + 22 * i, 17, 17), loc(s.NAME), {},
			"ssSettings.onCheck('" .. s.KEY .. "',%value);",
			{ checked = true, hint = loc(s.DESC) });
	end;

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
