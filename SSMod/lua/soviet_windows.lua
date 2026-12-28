--[[
	Sowiecka Supremacja - wspolna czesc okien fabularnych
	(soviet_documents, soviet_journal, soviet_garage, soviet_caption, soviet_lights).

	  ssWin.pause(klucz) / ssWin.resume(klucz) - pauza na czas otwartego okna; gdy otwarte sa
	                     dwa okna naraz, gra rusza dopiero po zamknieciu obu. W multi nie pauzuje.
	  ssWin.onLeave(fn)  - fn() przy wyjsciu z misji albo ekranie wczytywania.
	                     Celowo nie przez FROMOW_MAP_START/END: kazda misja z wlasnym map.lua
	                     (Missions/__RU/*/map.lua) definiuje te funkcje od nowa.

	Stan trzyma SAIL (Libraries/Soviet_Interface.src) i wysyla go co sekunde, wiec po
	wczytaniu zapisu wszystko wraca samo.

	Komendy do SAIL (OW_CUSTOM_COMMAND), 170-176 zajmuja oficerowie:
	  180 dokumenty zamkniete, 181 pojazd z garazu (pozycja, ile), 182 garaz zatwierdzony,
	  183 test z konsoli, 184 maxexp, 185 syberytowka

	Konsola: maxexp, syberytowka [wybuch], okna [napis|dziennik|dokumenty|garaz|swiatla|punkty]  (misja musi miec
	biblioteke Soviet_Interface i Soviet_InterfaceCustomCommand w On CustomCommand).

	Pierwowzor okien: RHM (autor: Gelwe).
]]--

SS_WIN_CMD_DOCS_CLOSED = 180;
SS_WIN_CMD_GARAGE_ITEM = 181;
SS_WIN_CMD_GARAGE_DONE = 182;
SS_WIN_CMD_TEST        = 183;
SS_WIN_CMD_MAXEXP      = 184;
SS_WIN_CMD_ROCKET      = 185;

ssWin = {
	keys = {},        -- okna, ktore trzymaja pauze
	paused = false,   -- czy to my zatrzymalismy gre
	leave = {},
	wasInGame = false
};

function ssWin.inGame()
	if game == nil or not getVisible(game) then
		return false;
	end;

	if loading ~= nil and loading.ID ~= nil and getVisible(loading) then
		return false;
	end;

	return true;
end;

function ssWin.pause(key)
	ssWin.keys[key] = true;

	if ssWin.paused or getvalue(OWV_GAMEPAUSED) or getvalue(OWV_MULTIPLAYER) then
		return;
	end;

	setText(gamewindow.pause, '');   -- bez wielkiego napisu "Pauza" pod oknem
	OW_PAUSE();
	ssWin.paused = true;
end;

function ssWin.resume(key)
	ssWin.keys[key] = nil;

	if not ssWin.paused or next(ssWin.keys) ~= nil then
		return;
	end;

	ssWin.paused = false;

	if getvalue(OWV_GAMEPAUSED) then
		OW_PAUSE();
	end;

	setText(gamewindow.pause, loc(TID_msg_GamePaused));
end;

function ssWin.onLeave(fn)
	ssWin.leave[#ssWin.leave + 1] = fn;
end;

function ssWin.tick()
	local inGame = ssWin.inGame();

	if ssWin.wasInGame and not inGame then
		-- pauzy nie cofamy: misja, ktora zatrzymalismy, wlasnie sie skonczyla
		if ssWin.paused then
			setText(gamewindow.pause, loc(TID_msg_GamePaused));
		end;

		ssWin.keys = {};
		ssWin.paused = false;

		for _, fn in ipairs(ssWin.leave) do
			fn();
		end;
	end;

	ssWin.wasInGame = inGame;
end;

regTickCallback('ssWin.tick()');

-- ---------------------------------------------------------------------
-- KONSOLA (testy)
-- ---------------------------------------------------------------------

SS_WIN_TESTS = { napis = 1, dziennik = 2, dokumenty = 3, garaz = 4, swiatla = 5, punkty = 6 };

ssWinConsole = {};

function ssWinConsole:okna(PARAMETERS)
	local name = PARAMETERS and PARAMETERS[1] and string.lower(PARAMETERS[1]) or '';
	local test = SS_WIN_TESTS[name];

	if test == nil then
		OW_CONSOLE_CALL_CALLBACK(0, 'okna [napis|dziennik|dokumenty|garaz|swiatla|punkty]');
		return;
	end;

	OW_CUSTOM_COMMAND(SS_WIN_CMD_TEST, test, 0, 0, 0);
	OW_CONSOLE_CALL_CALLBACK(0, '[SSMOD] test: ' .. name .. ' (zamknij konsole)');
end;

if OW_CONSOLE_ADD_COMMAND ~= nil then
	OW_CONSOLE_ADD_COMMAND('okna', ssWinConsole.okna, ssWinConsole, 'Test okien: okna [napis|dziennik|dokumenty|garaz|swiatla|punkty]', true);
end;

-- maxexp: ludzie strony gracza dostaja exp do limitu misji (GiveMaxExperience w Soviet_Interface.src)
function ssWinConsole:maxexp()
	if not ssWin.inGame() then
		OW_CONSOLE_CALL_CALLBACK(0, '[SSMOD] maxexp dziala tylko w misji');
		return;
	end;

	OW_CUSTOM_COMMAND(SS_WIN_CMD_MAXEXP, 0, 0, 0, 0);
	OW_CONSOLE_CALL_CALLBACK(0, '[SSMOD] maxexp: wyslano (jesli nic sie nie dzieje, zamknij konsole)');
end;

-- odpowiedz z SAIL
function ssMaxExp_Done(count)
	OW_CONSOLE_CALL_CALLBACK(0, '[SSMOD] maxexp: exp do limitu misji, ludzi: ' .. count);
end;

if OW_CONSOLE_ADD_COMMAND ~= nil then
	OW_CONSOLE_ADD_COMMAND('maxexp', ssWinConsole.maxexp, ssWinConsole, 'Max exp do limitu misji dla ludzi gracza', true);
end;

-- syberytowka: pojazd z rakieta syberytowa na srodku ekranu; syberytowka wybuch: samo uderzenie rakiety
-- (SiberiteRocketCommand w Soviet_Interface.src)
function ssWinConsole:syberytowka(PARAMETERS)
	if not ssWin.inGame() then
		OW_CONSOLE_CALL_CALLBACK(0, '[SSMOD] syberytowka dziala tylko w misji');
		return;
	end;

	local name = PARAMETERS and PARAMETERS[1] and string.lower(PARAMETERS[1]) or '';

	if name ~= '' and name ~= 'wybuch' then
		OW_CONSOLE_CALL_CALLBACK(0, 'syberytowka [wybuch]');
		return;
	end;

	local hex = OW_FINDHEX(math.floor(ScrWidth / 2), math.floor(ScrHeight / 2));

	if hex == nil or not hex.FOUND then
		OW_CONSOLE_CALL_CALLBACK(0, '[SSMOD] syberytowka: srodek ekranu jest poza mapa');
		return;
	end;

	OW_CUSTOM_COMMAND(SS_WIN_CMD_ROCKET, hex.X, hex.Y, name == 'wybuch' and 1 or 0, 0);
	OW_CONSOLE_CALL_CALLBACK(0, '[SSMOD] syberytowka: wyslano (jesli nic sie nie dzieje, zamknij konsole)');
end;

-- odpowiedz z SAIL
function ssRocket_Done(ok)
	OW_CONSOLE_CALL_CALLBACK(0, ok and '[SSMOD] syberytowka: gotowe' or '[SSMOD] syberytowka: nie udalo sie, brak miejsca');
end;

if OW_CONSOLE_ADD_COMMAND ~= nil then
	OW_CONSOLE_ADD_COMMAND('syberytowka', ssWinConsole.syberytowka, ssWinConsole, 'Rakieta syberytowa na srodku ekranu: syberytowka [wybuch]', true);
end;
