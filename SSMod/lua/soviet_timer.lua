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

-- sciezka grafiki z katalogu strony gracza (uzywa tez soviet_secrets.lua)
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
