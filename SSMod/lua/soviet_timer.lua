--[[
	Pasek u gory ekranu: zegar, poziom trudnosci i licznik sekretow.

	Czesci pliku (kolejnosc ma znaczenie):
	  1. timer
	  2. secrets
]]--

-- ######################################################################
-- 1. timer
-- ######################################################################

--[[
	Sowiecka Supremacja - licznik czasu misji (issue #28)
	+ wskaznik poziomu trudnosci (I / II / III / IV) obok zegara.
	Przeniesione z Sand of Siberia (lua/sos_timer.lua, lua/sos_upper_panel.lua, autor: Serpent).

	Czas podaje SAIL co sekunde: Libraries/Soviet_WeaponsLogic.src
	  Every 0$1 do ... ToLua('updateTimer(' & tick & ');');
	Poziom trudnosci podaje ta sama biblioteka (Soviet_MapStart i Every 0$1):
	  ToLua('displayDifficulty(' & Difficulty & ');');
	Grafika: Interface/SGUI/<Amer|Arab|Rus>/timer.png (113x26, dwa okienka)
	Podpowiedz (hint): tekst 6096 w Texts/LangPOL.wri i LangEng.wri
]]--

SS_TIMER_DEFAULT_SIDE = 'Rus';
SS_DIFFICULTY_LEVELS = {'I', 'II', 'III', 'IV'};

-- sciezka grafiki z katalogu strony gracza (uzywa tez soviet_timer.lua)
function ssPanelTexture(name)
	local side = SS_TIMER_DEFAULT_SIDE;

	-- timer.png jest tylko dla Amer/Arab/Rus (Alien/Ally/Spec -> domyslny)
	if (interface ~= nil) and (interface.current ~= nil) then
		local s = interface.current.side;
		if (s == 'Amer') or (s == 'Arab') or (s == 'Rus') then
			side = s;
		end;
	end;

	return 'SGUI/' .. side .. '/' .. name;
end;

function ssTimerTexture()
	return ssPanelTexture('timer.png');
end;

if (game ~= nil) and (game.ui ~= nil) and (game.ui.toolbar ~= nil) then
	game.ui.timer = getElementEX(
		game.ui,
		anchorT,
		XYWH(getWidth(game.ui.toolbar) + 1, 0, 113, 26),
		true,
		{
			texture = ssTimerTexture(),
			hint = loc(6096)
		}
	);

	game.ui.timer.label = getLabelEX(
		game.ui.timer,
		anchorR,
		XYWH(6, 6, 78, 14),
		nil,
		'00:00:00',
		{
			colour1 = WHITEA(),
			font_name = Tahoma_13B,
			border_colour = WHITEA(),
			font_colour = WHITE(),
			nomouseevent = true,
			scissor = true,
			text_halign = ALIGN_RIGHT
		}
	);

	-- poziom trudnosci (puste, dopoki SAIL go nie wysle)
	game.ui.timer.label_diff = getLabelEX(
		game.ui.timer,
		anchorR,
		XYWH(80, 6, 24, 14),
		nil,
		'',
		{
			colour1 = WHITEA(),
			font_name = Tahoma_13B,
			border_colour = WHITEA(),
			font_colour = WHITE(),
			nomouseevent = true,
			scissor = true,
			text_halign = ALIGN_MIDDLE
		}
	);
end;

-- pokazuje lub chowa zegar (z poziomem trudnosci) wg opcji: lua/soviet_settings.lua
function ssTimerRefresh()
	if (game == nil) or (game.ui == nil) or (game.ui.timer == nil) then
		return;
	end;

	setVisible(game.ui.timer, SS_SETTING('timer'));
end;

-- wolane przy zmianie interfejsu (strony), tak jak w SoS
function DoInterfaceChangeTimer()
	if (game == nil) or (game.ui == nil) or (game.ui.timer == nil) then
		return;
	end;

	setTexture(game.ui.timer, ssTimerTexture());
	setX(game.ui.timer, getWidth(game.ui.toolbar));
	ssTimerRefresh();

	if ssSecretsRefresh ~= nil then
		ssSecretsRefresh();
	end;
end;

-- SSMod nie nadpisuje DoInterfaceChange_Game (SoS ma wlasna wersje, ktora wola
-- DoInterfaceChangeTimer), wiec doklejamy sie do wersji z gry podstawowej.
if (DoInterfaceChange_Game ~= nil) and (SS_OLD_DOINTERFACECHANGE_GAME == nil) then
	SS_OLD_DOINTERFACECHANGE_GAME = DoInterfaceChange_Game;

	function DoInterfaceChange_Game()
		SS_OLD_DOINTERFACECHANGE_GAME();
		DoInterfaceChangeTimer();
	end;
end;

function updateTimer(tick)
	if (game == nil) or (game.ui == nil) or (game.ui.timer == nil) then
		return;
	end;

	local time = math.floor((tonumber(tick) or 0) / 35);
	local hours = math.floor(math.mod(time, 86400) / 3600);
	local minutes = math.floor(math.mod(time, 3600) / 60);
	local seconds = math.floor(math.mod(time, 60));

	setText(game.ui.timer.label, string.format('%02d:%02d:%02d', hours, minutes, seconds));
	ssTimerRefresh();
end;

-- wolane z SAIL; diff = zmienna Difficulty (1-4, inne wartosci pokazujemy jako liczbe)
function displayDifficulty(diff)
	if (game == nil) or (game.ui == nil) or (game.ui.timer == nil) or (game.ui.timer.label_diff == nil) then
		return;
	end;

	local level = tonumber(diff) or 0;

	setText(game.ui.timer.label_diff, SS_DIFFICULTY_LEVELS[level] or tostring(level));
	ssTimerRefresh();
end;

-- ######################################################################
-- 2. secrets
-- ######################################################################

--[[
	Sowiecka Supremacja - licznik sekretow misji (gwiazdka i "1/3") w ramce obok zegara.
	Gwiazdka jest czerwona; po znalezieniu wszystkich gwiazdka i liczby robia sie zlote.

	Dane podaje SAIL (Libraries/Soviet_Functions.src):
	  SetSecretsTotal(3);  - na starcie misji, ile sekretow ma mapa (0 = bez licznika)
	  FoundSecret(1);      - gdy gracz znajdzie sekret nr 1 (ten sam numer liczy sie raz)
	Biblioteka wysyla co sekunde: ToLua('displaySecrets(znalezione, wszystkie);')
	(takze po wczytaniu zapisu, bo stan trzyma SAIL).

	Mozna wylaczyc w opcjach: lua/soviet_settings.lua, klucz 'secrets'.
	Teksty: 15531-15533 w Texts/LangPOL.wri i LangEng.wri.

	Grafika (Interface/SGUI), zrobiona z timer.png:
	  <Amer|Arab|Rus>/secrets.png       73x26, trzecie okienko ramki zegara; nachodzi
	                                    na prawy brzeg timer.png od piksela 97
	  <Amer|Arab|Rus>/secrets_alone.png 75x26, samodzielna ramka, gdy zegar jest wylaczony
	  secret_red.png, secret_gold.png   15x15
]]--

-- W = szerokosc, SHIFT = przesuniecie wzgledem zegara, X = poczatek okienka w grafice
SS_SECRETS_JOINT = { TEXTURE = 'secrets.png',       W = 73, SHIFT = 97, X = 5 };
SS_SECRETS_ALONE = { TEXTURE = 'secrets_alone.png', W = 75, SHIFT = 0,  X = 7 };

ssSecrets = { found = 0, total = 0 };

if (game ~= nil) and (game.ui ~= nil) and (game.ui.timer ~= nil) and (game.ui.secrets == nil) then
	game.ui.secrets = getElementEX(
		game.ui,
		anchorT,
		XYWH(getX(game.ui.timer) + SS_SECRETS_JOINT.SHIFT, 0, SS_SECRETS_JOINT.W, 26),
		false,
		{
			texture = ssPanelTexture(SS_SECRETS_JOINT.TEXTURE)
		}
	);

	game.ui.secrets.star = getElementEX(
		game.ui.secrets,
		anchorLT,
		XYWH(SS_SECRETS_JOINT.X + 2, 5, 15, 15),
		true,
		{
			texture = 'SGUI/secret_red.png',
			nomouseevent = true
		}
	);

	game.ui.secrets.label = getLabelEX(
		game.ui.secrets,
		anchorLT,
		XYWH(SS_SECRETS_JOINT.X + 17, 6, 39, 14),
		nil,
		'',
		{
			colour1 = WHITEA(),
			font_name = Tahoma_13B,
			border_colour = WHITEA(),
			font_colour = WHITE(),
			nomouseevent = true,
			scissor = true,
			text_halign = ALIGN_MIDDLE
		}
	);
end;

-- pokazuje / chowa licznik; przy zegarze jako trzecie okienko, bez zegara w osobnej ramce
function ssSecretsRefresh()
	if (game == nil) or (game.ui == nil) or (game.ui.secrets == nil) then
		return;
	end;

	local box = game.ui.secrets;
	local show = (ssSecrets.total > 0) and SS_SETTING('secrets');

	if show then
		local mode = SS_SECRETS_ALONE;

		if SS_SETTING('timer') then
			mode = SS_SECRETS_JOINT;
		end;

		setTexture(box, ssPanelTexture(mode.TEXTURE));
		setWidth(box, mode.W);
		setX(box, getX(game.ui.timer) + mode.SHIFT);
		setX(box.star, mode.X + 2);
		setX(box.label, mode.X + 17);

		local text = ssSecrets.found .. '/' .. ssSecrets.total;

		setText(box.label, text);
		setHint(box, loc(15533) .. ': ' .. text);

		if ssSecrets.found >= ssSecrets.total then
			setTexture(box.star, 'SGUI/secret_gold.png');
			setFontColour(box.label, RGB(255, 215, 0));
		else
			setTexture(box.star, 'SGUI/secret_red.png');
			setFontColour(box.label, WHITE());
		end;
	end;

	setVisible(box, show);
end;

-- wolane z SAIL (co sekunde)
function displaySecrets(found, total)
	ssSecrets.found = tonumber(found) or 0;
	ssSecrets.total = tonumber(total) or 0;
	ssSecretsRefresh();
end;
