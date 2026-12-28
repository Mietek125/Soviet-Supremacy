--[[
	Okna fabularne: czesc wspolna, napis filmowy, dokumenty, dziennik i garaz.

	Czesci pliku (kolejnosc ma znaczenie):
	  1. windows
	  2. caption
	  3. documents
	  4. journal
	  5. garage
]]--

-- ######################################################################
-- 1. windows
-- ######################################################################

--[[
	Sowiecka Supremacja - wspolna czesc okien fabularnych
	(napis, dokumenty, dziennik, garaz) i swiatel z soviet_lights.lua.

	  ssWin.pause(klucz) / ssWin.resume(klucz) - pauza na czas otwartego okna; gdy otwarte sa
	                     dwa okna naraz, gra rusza dopiero po zamknieciu obu. W multi nie pauzuje.
	  ssWin.onLeave(fn)  - fn() przy wyjsciu z misji albo ekranie wczytywania.
	                     Celowo nie przez FROMOW_MAP_START/END: kazda misja z wlasnym map.lua
	                     (Missions/__RU/*/map.lua) definiuje te funkcje od nowa.

	Stan trzyma SAIL (Libraries/Soviet_Interface.src) i wysyla go co sekunde, wiec po
	wczytaniu zapisu wszystko wraca samo.

	Komendy do SAIL (OW_CUSTOM_COMMAND), 170-176 zajmuja oficerowie:
	  180 dokumenty zamkniete, 181 pojazd z garazu (pozycja, ile), 182 garaz zatwierdzony,
	  183 test z konsoli, 184 maxexp, 185 syberytowka, 187 invis, 188 reveal,
	  189 dodatkowe podpowiedzi (soviet_settings.lua)

	Konsola: invis, reveal [fog], maxexp, syberytowka [wybuch], okna [napis|dziennik|dokumenty|garaz|swiatla|punkty]  (misja musi miec
	biblioteke Soviet_Interface i Soviet_InterfaceCustomCommand w On CustomCommand).

	Pierwowzor okien: RHM (autor: Gelwe).
]]--

SS_WIN_CMD_DOCS_CLOSED = 180;
SS_WIN_CMD_GARAGE_ITEM = 181;
SS_WIN_CMD_GARAGE_DONE = 182;
SS_WIN_CMD_TEST        = 183;
SS_WIN_CMD_MAXEXP      = 184;
SS_WIN_CMD_ROCKET      = 185;
SS_WIN_CMD_INVIS       = 187;
SS_WIN_CMD_REVEAL      = 188;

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

-- invis: ludzie i pojazdy gracza sa niesmiertelni, ponowne wpisanie wylacza; reveal: odkrywa graczowi cala mape;
-- reveal fog: wylacza mgle wojny, ponowne wpisanie ja przywraca
-- (InvisCommand, RevealCommand i RevealFogCommand w Soviet_Interface.src). Teksty: loci 15710-15718.
function ssWinConsole:invis()
	if not ssWin.inGame() then
		OW_CONSOLE_CALL_CALLBACK(0, loc(15712));
		return;
	end;

	OW_CUSTOM_COMMAND(SS_WIN_CMD_INVIS, 0, 0, 0, 0);
	OW_CONSOLE_CALL_CALLBACK(0, loc(15713));
end;

function ssWinConsole:reveal(PARAMETERS)
	if not ssWin.inGame() then
		OW_CONSOLE_CALL_CALLBACK(0, loc(15712));
		return;
	end;

	local name = PARAMETERS and PARAMETERS[1] and string.lower(PARAMETERS[1]) or '';

	if name ~= '' and name ~= 'fog' then
		OW_CONSOLE_CALL_CALLBACK(0, 'reveal [fog]');
		return;
	end;

	OW_CUSTOM_COMMAND(SS_WIN_CMD_REVEAL, name == 'fog' and 1 or 0, 0, 0, 0);
	OW_CONSOLE_CALL_CALLBACK(0, loc(15713));
end;

-- odpowiedzi z SAIL
function ssInvis_Done(on, count)
	OW_CONSOLE_CALL_CALLBACK(0, on and loc_format(15714, { count }) or loc(15715));
end;

function ssReveal_Done()
	OW_CONSOLE_CALL_CALLBACK(0, loc(15716));
end;

function ssRevealFog_Done(on)
	OW_CONSOLE_CALL_CALLBACK(0, loc(on and 15717 or 15718));
end;

if OW_CONSOLE_ADD_COMMAND ~= nil then
	OW_CONSOLE_ADD_COMMAND('invis', ssWinConsole.invis, ssWinConsole, loc(15710), true);
	OW_CONSOLE_ADD_COMMAND('reveal', ssWinConsole.reveal, ssWinConsole, loc(15711), true);
end;

-- ######################################################################
-- 2. caption
-- ######################################################################

--[[
	Sowiecka Supremacja - napis filmowy: miejsce i godzina, litera po literze,
	w lewym dolnym rogu nad dolnym pasem filmu (bez filmu: nad interfejsem).

	SAIL (Libraries/Soviet_Interface.src):
	  ShowCaption(15580, 6, 30);          miejsce (numer tekstu) i "Godzina 06:30"
	  ShowCaptionText(15580, 15581);      dwa dowolne teksty (drugi moze byc 0)

	Pierwowzor: RHM (caption.lua, autor: Gelwe).
]]--

SS_CAPTION_LAYOUT = {
	X = 60, GAP = 40, W = 1000,        -- GAP = odstep od dolnego pasa
	H1 = 30, H2 = 24,
	NO_FILM = 220,                      -- wysokosc interfejsu, gdy nie ma pasow filmu
	CHAR = 0.045, PAUSE = 0.4,          -- sekundy na litere, przerwa miedzy wierszami
	HOLD = 4.5, FADE = 1.5
};
SS_CAPTION_TIME = 15555;                -- "Godzina"

ssCaption = { active = false, clock = 0, c1 = {}, c2 = {} };

-- dzieli tekst UTF-8 na litery (polskie znaki maja po dwa bajty)
function ssCaption.split(text)
	local chars = {};

	for c in string.gmatch(text, '[%z\1-\127\192-\255][\128-\191]*') do
		chars[#chars + 1] = c;
	end;

	return chars;
end;

function ssCaption.typed(chars, n)
	return table.concat(chars, '', 1, math.max(0, math.min(#chars, n)));
end;

function ssCaption.create()
	local L = SS_CAPTION_LAYOUT;

	ssCaption.line1 = getLabelEX(game, anchorLT, XYWH(L.X, 0, L.W, L.H1), Trebuchet_20, '', {
		nomouseevent = true,
		shadowtext = true,
		font_colour = RGB(235, 232, 220)
	});
	ssCaption.line2 = getLabelEX(game, anchorLT, XYWH(L.X, 0, L.W, L.H2), Tahoma_16B, '', {
		nomouseevent = true,
		shadowtext = true,
		font_colour = RGB(190, 196, 205)
	});
end;

function ssCaption.hide()
	ssCaption.active = false;

	if ssCaption.line1 ~= nil then
		setVisible(ssCaption.line1, false);
		setVisible(ssCaption.line2, false);
	end;
end;

-- wolane z SAIL; hour < 0 = drugi wiersz z numeru tekstu second
function ssCaption_Show(first, second, hour, minute)
	if game == nil then
		return;
	end;

	if ssCaption.line1 == nil then
		ssCaption.create();
	end;

	local L = SS_CAPTION_LAYOUT;
	local text1, text2 = '', '';

	if first > 0 then
		text1 = loc(first);
	end;

	if hour >= 0 then
		text2 = string.format('%s %02d:%02d', loc(SS_CAPTION_TIME), hour % 24, minute % 60);
	elseif second > 0 then
		text2 = loc(second);
	end;

	ssCaption.c1 = ssCaption.split(text1);
	ssCaption.c2 = ssCaption.split(text2);

	local bottom = ScrHeight - L.NO_FILM;

	if game.filmbottom ~= nil and getVisible(game.filmbottom) then
		bottom = getY(game.filmbottom);
	end;

	bottom = bottom - L.GAP;

	setXY(ssCaption.line2, L.X, bottom - L.H2);
	setXY(ssCaption.line1, L.X, bottom - L.H2 - L.H1);

	for _, line in ipairs({ ssCaption.line1, ssCaption.line2 }) do
		setText(line, '');
		setAlpha(line, 255);
		setVisible(line, true);
		sgui_bringtofront(line.ID);
	end;

	ssCaption.clock = 0;
	ssCaption.active = true;
end;

function ssCaption.tick(frametime)
	if not ssCaption.active then
		return;
	end;

	local L = SS_CAPTION_LAYOUT;
	local start2 = 0;

	ssCaption.clock = ssCaption.clock + (tonumber(frametime) or 0);

	if #ssCaption.c1 > 0 then
		start2 = #ssCaption.c1 * L.CHAR + L.PAUSE;
	end;

	setText(ssCaption.line1, ssCaption.typed(ssCaption.c1, math.floor(ssCaption.clock / L.CHAR)));
	setText(ssCaption.line2, ssCaption.typed(ssCaption.c2, math.floor((ssCaption.clock - start2) / L.CHAR)));

	local over = ssCaption.clock - (start2 + #ssCaption.c2 * L.CHAR + L.HOLD);

	if over >= L.FADE then
		ssCaption.hide();
	elseif over > 0 then
		local alpha = math.floor(255 * (1 - over / L.FADE));

		setAlpha(ssCaption.line1, alpha);
		setAlpha(ssCaption.line2, alpha);
	end;
end;

ssWin.onLeave(ssCaption.hide);
regTickCallback('ssCaption.tick(%frametime)');

-- ######################################################################
-- 3. documents
-- ######################################################################

--[[
	Sowiecka Supremacja - okno dokumentow (znaleziona kartka, legitymacja ze zdjeciem).
	Gra stoi, dopoki okno jest otwarte. Enter / spacja / strzalki przewracaja, Esc zamyka.

	SAIL (Libraries/Soviet_Interface.src):
	  ShowDocuments([1, 2], Mietek);      pokazuje i dopisuje do dziennika; druga wartosc to
	                                      jednostka, ktorej twarz trafia na legitymacje (albo 0)
	  AddJournalDocument(3, 0);           tylko dopisuje do dziennika

	Nowy dokument = wpis w SS_DOCUMENTS (teksty w Texts/LangPOL.wri i LangEng.wri):
	  KIND  'paper' (kartka) albo 'card' (legitymacja ze zdjeciem)
	  TITLE, BODY, STAMP  numery tekstow (STAMP = czerwona pieczatka, mozna pominac)
	  PHOTO plik zdjecia 112x140 z Interface/ (bez niego twarz jednostki z SAIL)
	Tresc miesci sie w 250 pikselach wysokosci, czyli ok. 15 wierszy.

	Pierwowzor: RHM (documents.lua, autor: Gelwe).
]]--

SS_DOCUMENTS = {
	[1] = { KIND = 'card',  TITLE = 15585, BODY = 15586, STAMP = 15587 },   -- testowe
	[2] = { KIND = 'paper', TITLE = 15588, BODY = 15589 }                   -- testowe
};

SS_DOC_LAYOUT = {
	W = 540, H = 430, FRAME = 5, PAD = 26, PHOTO_W = 112, PHOTO_H = 140,
	OFFSET_Y = -60
};

SS_DOC_COLOURS = {
	FRAME  = RGB(84, 88, 64),
	PAPER  = RGB(232, 223, 206),
	LINE   = RGB(160, 146, 116),
	INK    = RGB(52, 40, 28),
	FADED  = RGB(118, 104, 84),
	STAMP  = RGB(168, 34, 26),
	LINK   = RGB(92, 74, 50),
	HOVER  = RGB(168, 34, 26)
};

SS_NO_FACE = 'SGUI/Journal/noface.png';

ssDocs = {
	active = false,
	serial = 0,         -- numer otwartego pokazu
	closed = 0,         -- numer ostatnio zamknietego pokazu (SAIL powtarza, dopoki nie wie)
	list = {},
	unit = 0,
	page = 1,
	links = {}
};

-- wstawia na element zdjecie: plik, a bez niego twarz jednostki, a bez niej sylwetke
function ssSetPhoto(element, file, unit)
	if file ~= nil then
		setTexture(element, file);
		return;
	end;

	if unit ~= nil and unit > 0 and OW_GET_UNIT_TEXTURE ~= nil then
		local ok, data = pcall(OW_GET_UNIT_TEXTURE, unit);

		if ok and type(data) == 'table' and type(data.TEXTURE) == 'number' and data.TEXTURE > 0 then
			setTextureFromID(element, data.TEXTURE, 64, 80, 64, 80);
			return;
		end;
	end;

	setTexture(element, SS_NO_FACE);
end;

function ssDocs.link(parent, x, name, text, align)
	local L, C = SS_DOC_LAYOUT, SS_DOC_COLOURS;

	ssDocs.links[name] = getLabelEX(parent, anchorLT, XYWH(x, L.H - L.FRAME * 2 - 34, 150, 22), Tahoma_14B, loc(text), {
		font_colour = C.LINK,
		text_halign = align,
		callback_mouseclick = 'ssDocs.' .. name .. '();',
		callback_mouseover = 'ssDocs.hover("' .. name .. '", true);',
		callback_mouseleave = 'ssDocs.hover("' .. name .. '", false);'
	});
end;

function ssDocs.create()
	local L, C = SS_DOC_LAYOUT, SS_DOC_COLOURS;
	local w, h = L.W - L.FRAME * 2, L.H - L.FRAME * 2;

	ssDocs.panel = getElementEX(game, anchorLT, XYWH(0, 0, L.W, L.H), false, {
		colour1 = C.FRAME,
		bevel = true,
		bevel_colour1 = RGB(150, 156, 118),
		bevel_colour2 = RGB(34, 36, 24)
	});

	local paper = getElementEX(ssDocs.panel, anchorLT, XYWH(L.FRAME, L.FRAME, w, h), true, {
		colour1 = C.PAPER,
		bevel = true,
		bevel_colour1 = RGB(246, 240, 228),
		bevel_colour2 = RGB(150, 138, 110)
	});

	ssDocs.title = getLabelEX(paper, anchorLT, XYWH(L.PAD, 18, w - L.PAD * 2, 24), Tahoma_16B, '', {
		nomouseevent = true,
		font_colour = C.INK,
		text_halign = ALIGN_MIDDLE
	});

	getElementEX(paper, anchorLT, XYWH(L.PAD, 48, w - L.PAD * 2, 2), true, { colour1 = C.LINE, nomouseevent = true });
	getElementEX(paper, anchorLT, XYWH(L.PAD, h - 46, w - L.PAD * 2, 1), true, { colour1 = C.LINE, nomouseevent = true });

	ssDocs.frame = getElementEX(paper, anchorLT, XYWH(L.PAD, 66, L.PHOTO_W + 6, L.PHOTO_H + 6), true, {
		colour1 = RGB(60, 52, 40),
		nomouseevent = true
	});
	ssDocs.photo = getElementEX(ssDocs.frame, anchorLT, XYWH(3, 3, L.PHOTO_W, L.PHOTO_H), true, {
		colour1 = WHITE(),
		texture = SS_NO_FACE,
		nomouseevent = true
	});

	ssDocs.body = getLabelEX(paper, anchorLT, XYWH(L.PAD, 64, w - L.PAD * 2, 250), Tahoma_13, '', {
		nomouseevent = true,
		wordwrap = true,
		text_valign = ALIGN_TOP,
		font_colour = C.INK
	});

	ssDocs.stamp = getElementEX(paper, anchorLT, XYWH(w - L.PAD - 190, h - 96, 190, 34), true, {
		colour1 = RGBA(0, 0, 0, 0),
		bevel = true,
		bevel_colour1 = C.STAMP,
		bevel_colour2 = C.STAMP,
		nomouseevent = true
	});
	ssDocs.stampText = getLabelEX(ssDocs.stamp, anchorLT, XYWH(0, 8, 190, 20), Tahoma_14B, '', {
		nomouseevent = true,
		font_colour = C.STAMP,
		text_halign = ALIGN_MIDDLE
	});

	ssDocs.counter = getLabelEX(paper, anchorLT, XYWH((w - 80) / 2, h - 33, 80, 20), Tahoma_13, '', {
		nomouseevent = true,
		font_colour = C.FADED,
		text_halign = ALIGN_MIDDLE
	});

	ssDocs.link(paper, L.PAD, 'prev', 15545, ALIGN_LEFT);
	ssDocs.link(paper, w - L.PAD - 150, 'next', 15544, ALIGN_RIGHT);
end;

function ssDocs.hover(name, on)
	if ssDocs.links[name] ~= nil then
		setFontColour(ssDocs.links[name], on and SS_DOC_COLOURS.HOVER or SS_DOC_COLOURS.LINK);
	end;
end;

function ssDocs.render()
	local L = SS_DOC_LAYOUT;
	local w = L.W - L.FRAME * 2;
	local doc = SS_DOCUMENTS[ssDocs.list[ssDocs.page]];
	local count = #ssDocs.list;
	local card = (doc.KIND == 'card');

	setText(ssDocs.title, loc(doc.TITLE));
	setText(ssDocs.body, loc(doc.BODY));
	setVisible(ssDocs.frame, card);

	if card then
		ssSetPhoto(ssDocs.photo, doc.PHOTO, ssDocs.unit);
		setXYWH(ssDocs.body, XYWH(L.PAD + L.PHOTO_W + 26, 70, w - L.PAD * 2 - L.PHOTO_W - 26, 240));
		setFontName(ssDocs.body, Tahoma_14);
	else
		setXYWH(ssDocs.body, XYWH(L.PAD, 64, w - L.PAD * 2, 250));
		setFontName(ssDocs.body, Tahoma_13);
	end;

	setVisible(ssDocs.stamp, doc.STAMP ~= nil);

	if doc.STAMP ~= nil then
		setText(ssDocs.stampText, loc(doc.STAMP));
	end;

	setText(ssDocs.counter, ssDocs.page .. ' / ' .. count);
	setVisible(ssDocs.counter, count > 1);
	setVisible(ssDocs.links.prev, ssDocs.page > 1);
	setText(ssDocs.links.next, loc(ssDocs.page < count and 15544 or 15546));
	ssDocs.hover('prev', false);
	ssDocs.hover('next', false);
end;

-- otwiera okno; serial = 0, gdy otwiera je dziennik (SAIL nie czeka na zamkniecie)
function ssDocs.open(serial, unit, ids)
	local list = {};

	for _, id in ipairs(ids) do
		if SS_DOCUMENTS[id] ~= nil then
			list[#list + 1] = id;
		end;
	end;

	if #list == 0 then
		return false;
	end;

	if ssDocs.panel == nil then
		ssDocs.create();
	end;

	local L = SS_DOC_LAYOUT;

	ssDocs.serial = serial;
	ssDocs.list = list;
	ssDocs.unit = tonumber(unit) or 0;
	ssDocs.page = 1;
	ssDocs.render();

	setXY(ssDocs.panel, math.floor((ScrWidth - L.W) / 2), math.max(0, math.floor((ScrHeight - L.H) / 2) + L.OFFSET_Y));
	setVisible(ssDocs.panel, true);
	sgui_bringtofront(ssDocs.panel.ID);
	ssDocs.active = true;
	ssWin.pause('docs');

	return true;
end;

-- wolane z SAIL co sekunde, dopoki SAIL nie dostanie wiadomosci o zamknieciu
function ssDocs_Show(serial, unit, ids)
	if game == nil or serial == ssDocs.closed or (ssDocs.active and serial == ssDocs.serial) then
		return;
	end;

	if not ssDocs.open(serial, unit, ids) then
		-- nieznane numery dokumentow: nie zostawiamy misji w oczekiwaniu
		ssDocs.closed = serial;
		OW_CUSTOM_COMMAND(SS_WIN_CMD_DOCS_CLOSED, serial, 0, 0, 0);
	end;
end;

function ssDocs.close()
	if not ssDocs.active then
		return;
	end;

	ssDocs.active = false;
	setVisible(ssDocs.panel, false);
	ssWin.resume('docs');

	if ssDocs.serial > 0 then
		ssDocs.closed = ssDocs.serial;
		OW_CUSTOM_COMMAND(SS_WIN_CMD_DOCS_CLOSED, ssDocs.serial, 0, 0, 0);
	end;
end;

function ssDocs.prev()
	if ssDocs.active and ssDocs.page > 1 then
		ssDocs.page = ssDocs.page - 1;
		ssDocs.render();
	end;
end;

function ssDocs.next()
	if not ssDocs.active then
		return;
	end;

	if ssDocs.page < #ssDocs.list then
		ssDocs.page = ssDocs.page + 1;
		ssDocs.render();
	else
		ssDocs.close();
	end;
end;

function ssDocs.reset()
	ssDocs.active = false;
	ssDocs.serial = 0;
	ssDocs.closed = 0;

	if ssDocs.panel ~= nil then
		setVisible(ssDocs.panel, false);
	end;
end;

ssWin.onLeave(ssDocs.reset);

if (FROMSGUI_KEYDOWN ~= nil) and (SS_DOC_OLD_KEYDOWN == nil) then
	SS_DOC_OLD_KEYDOWN = FROMSGUI_KEYDOWN;

	function FROMSGUI_KEYDOWN(KEY)
		if ssDocs.active then
			if KEY == 13 or KEY == 32 or KEY == 39 then   -- Enter, spacja, strzalka w prawo
				ssDocs.next();
				return;
			elseif KEY == 37 then                         -- strzalka w lewo
				ssDocs.prev();
				return;
			elseif KEY == 27 then                         -- Esc
				ssDocs.close();
				return;
			end;
		end;

		return SS_DOC_OLD_KEYDOWN(KEY);
	end;
end;

-- ######################################################################
-- 4. journal
-- ######################################################################

--[[
	Sowiecka Supremacja - dziennik gracza: notatki, ludzie (zdjecie, opis, relacje), dokumenty.
	Otwiera go przycisk z notesem obok przycisku radia; widac go, gdy w dzienniku cos jest.
	Gra stoi, dopoki dziennik jest otwarty. Strzalki przewracaja kartki, Esc zamyka.

	SAIL (Libraries/Soviet_Interface.src):
	  AddJournalNote(15581);                      nowa notatka (numer tekstu), najnowsze na gorze
	  SetJournalPerson(15583, 15584, Mietek);     imie, opis, jednostka (twarz) albo 0;
	                                              drugi raz to samo imie = zmiana opisu
	  ChangeRelation(15583, 1);                   relacja z postacia; od +2 dobra, od -2 zla
	  AddJournalDocument(1, 0);                   dokument (tabela SS_DOCUMENTS)
	  SaveJournal; LoadJournal;                   przeniesienie do nastepnej misji

	Zdjecie z pliku zamiast twarzy jednostki: SS_JOURNAL_PHOTOS[numer imienia] = 'SGUI/...png' (64x80).

	Grafika: Interface/SGUI/Journal (paper.png 440x660, noface.png 64x80, button.png 34x34).
	Pierwowzor: RHM (journal.lua, autor: Gelwe).
]]--

SS_JOURNAL_PHOTOS = {
	-- [15583] = 'SGUI/Journal/ktos.png',
};

SS_JOURNAL_LAYOUT = {
	W = 440, H = 660, PAD = 36, OFFSET_Y = -40,
	BUTTON = { X = 130, BOTTOM = 275, W = 34, H = 34 },   -- BOTTOM liczone od dolu ekranu
	NOTES = 5, DOCS = 15, PEOPLE = 4,                     -- wpisow na kartke
	PERSON_H = 128, DOC_H = 32,
	NOTICE_TIME = 4, NOTICE_Y = 90,
	RELATION = 2                                          -- od ilu relacja jest dobra / zla
};

SS_JOURNAL_COLOURS = {
	INK   = RGB(26, 38, 104),
	FADED = RGB(70, 84, 140),
	LINK  = RGB(40, 54, 120),
	HOVER = RGB(170, 30, 30),
	GOOD  = RGB(30, 110, 60),
	BAD   = RGB(170, 30, 30)
};

ssJournal = {
	open = false,
	key = '',           -- stan z SAIL jako tekst, do wykrywania zmian
	notes = {},         -- numery tekstow
	people = {},        -- { {imie, opis, jednostka, relacja lub nil}, ... }
	docs = {},          -- { {numer, jednostka}, ... }
	tab = 'notes',
	page = 1,
	links = {},
	noticeTime = 0
};

function ssJournal.link(parent, x, y, w, name, text, align, font)
	local label = getLabelEX(parent, anchorLT, XYWH(x, y, w, 22), font, text, {
		font_colour = SS_JOURNAL_COLOURS.LINK,
		text_halign = align,
		callback_mouseclick = 'ssJournal.click("' .. name .. '");',
		callback_mouseover = 'ssJournal.hover("' .. name .. '", true);',
		callback_mouseleave = 'ssJournal.hover("' .. name .. '", false);'
	});

	ssJournal.links[name] = label;
	return label;
end;

function ssJournal.create()
	local L, C = SS_JOURNAL_LAYOUT, SS_JOURNAL_COLOURS;
	local inner = L.W - L.PAD * 2;

	ssJournal.panel = getElementEX(game, anchorLT, XYWH(0, 0, L.W, L.H), false, {
		colour1 = WHITE(),
		texture = 'SGUI/Journal/paper.png'
	});

	local paper = ssJournal.panel;

	getLabelEX(paper, anchorLT, XYWH(L.PAD, 24, 110, 24), Tahoma_18, loc(15540), { nomouseevent = true, font_colour = C.INK });

	ssJournal.link(paper, L.W - L.PAD - 258, 28, 76, 'tab_notes', loc(15541), ALIGN_RIGHT, Tahoma_14B);
	ssJournal.link(paper, L.W - L.PAD - 174, 28, 66, 'tab_people', loc(15542), ALIGN_RIGHT, Tahoma_14B);
	ssJournal.link(paper, L.W - L.PAD - 100, 28, 100, 'tab_docs', loc(15543), ALIGN_RIGHT, Tahoma_14B);
	getElementEX(paper, anchorLT, XYWH(L.PAD, 54, inner, 2), true, { colour1 = RGBA(26, 38, 104, 170), nomouseevent = true });

	ssJournal.body = getLabelEX(paper, anchorLT, XYWH(L.PAD, 72, inner, L.H - 150), Tahoma_14, '', {
		nomouseevent = true,
		wordwrap = true,
		text_valign = ALIGN_TOP,
		font_colour = C.INK
	});

	ssJournal.docRows = {};

	for i = 1, L.DOCS do
		ssJournal.docRows[i] = ssJournal.link(paper, L.PAD, 72 + (i - 1) * L.DOC_H, inner, 'doc' .. i, '', ALIGN_LEFT, Tahoma_14);
	end;

	ssJournal.personRows = {};

	for i = 1, L.PEOPLE do
		local y = 72 + (i - 1) * L.PERSON_H;
		local x = L.PAD + 80;
		local w = L.W - L.PAD - x;
		local row = {};

		row.frame = getElementEX(paper, anchorLT, XYWH(L.PAD, y, 68, 84), true, { colour1 = RGBA(26, 38, 104, 150), nomouseevent = true });
		row.photo = getElementEX(row.frame, anchorLT, XYWH(2, 2, 64, 80), true, { colour1 = WHITE(), texture = SS_NO_FACE, nomouseevent = true });
		row.name = getLabelEX(paper, anchorLT, XYWH(x, y, w, 20), Tahoma_14B, '', { nomouseevent = true, font_colour = C.INK });
		row.rel = getLabelEX(paper, anchorLT, XYWH(x, y, w, 20), Tahoma_12, '', { nomouseevent = true, font_colour = C.FADED, text_halign = ALIGN_RIGHT });
		row.note = getLabelEX(paper, anchorLT, XYWH(x, y + 22, w, L.PERSON_H - 30), Tahoma_13, '', {
			nomouseevent = true,
			wordwrap = true,
			text_valign = ALIGN_TOP,
			font_colour = C.INK
		});

		ssJournal.personRows[i] = row;
	end;

	ssJournal.counter = getLabelEX(paper, anchorLT, XYWH((L.W - 80) / 2, L.H - 48, 80, 20), Tahoma_13, '', {
		nomouseevent = true,
		font_colour = C.FADED,
		text_halign = ALIGN_MIDDLE
	});

	ssJournal.link(paper, L.PAD, L.H - 50, 90, 'prev', loc(15545), ALIGN_LEFT, Tahoma_14B);
	ssJournal.link(paper, L.W - L.PAD - 160, L.H - 50, 60, 'next', loc(15544), ALIGN_RIGHT, Tahoma_14B);
	ssJournal.link(paper, L.W - L.PAD - 90, L.H - 50, 80, 'close', loc(15546), ALIGN_RIGHT, Tahoma_14B);
end;

-- lista wpisow biezacej zakladki i ile miesci sie na kartce
function ssJournal.current()
	if ssJournal.tab == 'people' then
		return ssJournal.people, SS_JOURNAL_LAYOUT.PEOPLE;
	elseif ssJournal.tab == 'docs' then
		return ssJournal.docs, SS_JOURNAL_LAYOUT.DOCS;
	end;

	return ssJournal.notes, SS_JOURNAL_LAYOUT.NOTES;
end;

function ssJournal.renderPerson(row, person)
	local L, C = SS_JOURNAL_LAYOUT, SS_JOURNAL_COLOURS;
	local rel = person[4];

	setText(row.name, loc(person[1]));
	setText(row.note, loc(person[2]));
	ssSetPhoto(row.photo, SS_JOURNAL_PHOTOS[person[1]], person[3]);

	if rel == nil then
		setText(row.rel, '');
	elseif rel >= L.RELATION then
		setText(row.rel, loc(15548));
		setFontColour(row.rel, C.GOOD);
	elseif rel <= -L.RELATION then
		setText(row.rel, loc(15550));
		setFontColour(row.rel, C.BAD);
	else
		setText(row.rel, loc(15549));
		setFontColour(row.rel, C.FADED);
	end;
end;

function ssJournal.render()
	local L = SS_JOURNAL_LAYOUT;
	local list, per = ssJournal.current();
	local pages = math.max(1, math.ceil(#list / per));

	ssJournal.page = math.max(1, math.min(ssJournal.page, pages));

	local first = (ssJournal.page - 1) * per;

	for i = 1, L.PEOPLE do
		local row = ssJournal.personRows[i];
		local person = nil;

		if ssJournal.tab == 'people' then
			person = list[first + i];
		end;

		for _, e in pairs(row) do
			setVisible(e, person ~= nil);
		end;

		if person ~= nil then
			ssJournal.renderPerson(row, person);
		end;
	end;

	for i = 1, L.DOCS do
		local doc = nil;

		if ssJournal.tab == 'docs' and list[first + i] ~= nil then
			doc = SS_DOCUMENTS[list[first + i][1]];
		end;

		setVisible(ssJournal.docRows[i], doc ~= nil);

		if doc ~= nil then
			setText(ssJournal.docRows[i], (first + i) .. '. ' .. loc(doc.TITLE));
		end;
	end;

	setVisible(ssJournal.body, #list == 0 or ssJournal.tab == 'notes');

	if #list == 0 then
		setText(ssJournal.body, loc(15547));
	elseif ssJournal.tab == 'notes' then
		local parts = {};

		-- najnowsze na gorze
		for i = #list - first, math.max(1, #list - first - per + 1), -1 do
			parts[#parts + 1] = loc(list[i]);
		end;

		setText(ssJournal.body, table.concat(parts, CHAR13 .. CHAR13));
	end;

	setText(ssJournal.counter, ssJournal.page .. ' / ' .. pages);
	setVisible(ssJournal.counter, pages > 1);
	setVisible(ssJournal.links.prev, ssJournal.page > 1);
	setVisible(ssJournal.links.next, ssJournal.page < pages);

	for name, _ in pairs(ssJournal.links) do
		ssJournal.hover(name, false);
	end;
end;

function ssJournal.hover(name, on)
	local label = ssJournal.links[name];

	if label ~= nil then
		local lit = on or name == 'tab_' .. ssJournal.tab;
		setFontColour(label, lit and SS_JOURNAL_COLOURS.HOVER or SS_JOURNAL_COLOURS.LINK);
	end;
end;

function ssJournal.click(name)
	if name == 'close' then
		ssJournal.close();
		return;
	end;

	if string.sub(name, 1, 4) == 'tab_' then
		ssJournal.tab = string.sub(name, 5);
		ssJournal.page = 1;
	elseif name == 'prev' then
		ssJournal.page = ssJournal.page - 1;
	elseif name == 'next' then
		ssJournal.page = ssJournal.page + 1;
	else
		local i = tonumber(string.sub(name, 4)) or 0;   -- doc1, doc2...
		local entry = ssJournal.docs[(ssJournal.page - 1) * SS_JOURNAL_LAYOUT.DOCS + i];

		if entry ~= nil then
			ssDocs.open(0, entry[2], { entry[1] });
		end;

		return;
	end;

	ssJournal.render();
end;

function ssJournal.show()
	if ssJournal.panel == nil then
		ssJournal.create();
	end;

	local L = SS_JOURNAL_LAYOUT;

	ssJournal.render();
	setXY(ssJournal.panel, math.floor((ScrWidth - L.W) / 2), math.max(0, math.floor((ScrHeight - L.H) / 2) + L.OFFSET_Y));
	setVisible(ssJournal.panel, true);
	sgui_bringtofront(ssJournal.panel.ID);
	ssJournal.open = true;
	ssWin.pause('journal');
end;

function ssJournal.close()
	if not ssJournal.open then
		return;
	end;

	ssJournal.open = false;
	setVisible(ssJournal.panel, false);
	ssWin.resume('journal');
end;

function ssJournal.toggle()
	if ssJournal.open then
		ssJournal.close();
	else
		ssJournal.show();
	end;
end;

-- przycisk lezy w game.ui, wiec znika razem z interfejsem w czasie filmow
function ssJournal.updateButton()
	local B = SS_JOURNAL_LAYOUT.BUTTON;
	local any = #ssJournal.notes > 0 or #ssJournal.people > 0 or #ssJournal.docs > 0;

	if ssJournal.button == nil then
		if not any then
			return;
		end;

		ssJournal.button = getElementEX(game.ui, anchorLT, XYWH(B.X, ScrHeight - B.BOTTOM, B.W, B.H), false, {
			texture = 'SGUI/Journal/button.png',
			callback_mouseclick = 'ssJournal.toggle();',
			callback_mouseover = 'setTexture(ssJournal.button, "SGUI/Journal/button_on.png");',
			callback_mouseleave = 'setTexture(ssJournal.button, "SGUI/Journal/button.png");',
			hint = loc(15540)
		});
	end;

	setXY(ssJournal.button, B.X, ScrHeight - B.BOTTOM);
	setVisible(ssJournal.button, any);
end;

-- wolane z SAIL co sekunde: caly stan dziennika
function ssJournal_Sync(notes, people, docs)
	if game == nil or game.ui == nil then
		return;
	end;

	local parts = { table.concat(notes, ',') };

	for _, p in ipairs(people) do
		parts[#parts + 1] = p[1] .. ',' .. p[2] .. ',' .. p[3] .. ',' .. (p[4] or 'x');
	end;

	parts[#parts + 1] = 'd';

	for _, d in ipairs(docs) do
		parts[#parts + 1] = d[1] .. ',' .. d[2];
	end;

	local key = table.concat(parts, ';') .. '@' .. ScrWidth .. 'x' .. ScrHeight;

	if key == ssJournal.key then
		return;
	end;

	ssJournal.key = key;
	ssJournal.notes = notes;
	ssJournal.people = people;
	ssJournal.docs = docs;
	ssJournal.updateButton();

	if ssJournal.open then
		ssJournal.render();
	end;
end;

-- wolane z SAIL raz: krotki napis u gory ekranu
-- text = numer tekstu, person = numer imienia wstawianego w %s (0 = bez), kind: 0 zwykly, 1 dobry, -1 zly
function ssJournal_Notice(text, person, kind)
	if game == nil then
		return;
	end;

	if ssJournal.notice == nil then
		ssJournal.notice = getLabelEX(game, anchorLT, XYWH(0, 0, 600, 24), Tahoma_16B, '', {
			nomouseevent = true,
			shadowtext = true,
			text_halign = ALIGN_MIDDLE
		});
	end;

	local colour = RGB(235, 226, 196);

	if kind > 0 then
		colour = RGB(150, 220, 150);
	elseif kind < 0 then
		colour = RGB(235, 140, 120);
	end;

	setText(ssJournal.notice, person > 0 and loc1(text, loc(person)) or loc(text));
	setFontColour(ssJournal.notice, colour);
	setXY(ssJournal.notice, math.floor((ScrWidth - 600) / 2), SS_JOURNAL_LAYOUT.NOTICE_Y);
	setVisible(ssJournal.notice, true);
	sgui_bringtofront(ssJournal.notice.ID);
	ssJournal.noticeTime = SS_JOURNAL_LAYOUT.NOTICE_TIME;
end;

function ssJournal.tick(frametime)
	if ssJournal.noticeTime <= 0 then
		return;
	end;

	ssJournal.noticeTime = ssJournal.noticeTime - (tonumber(frametime) or 0);

	if ssJournal.noticeTime <= 0 then
		setVisible(ssJournal.notice, false);
	end;
end;

function ssJournal.reset()
	ssJournal.open = false;
	ssJournal.key = '';
	ssJournal.notes, ssJournal.people, ssJournal.docs = {}, {}, {};
	ssJournal.tab = 'notes';
	ssJournal.page = 1;
	ssJournal.noticeTime = 0;

	for _, e in ipairs({ 'panel', 'button', 'notice' }) do
		if ssJournal[e] ~= nil then
			setVisible(ssJournal[e], false);
		end;
	end;
end;

ssWin.onLeave(ssJournal.reset);
regTickCallback('ssJournal.tick(%frametime)');

if (FROMSGUI_KEYDOWN ~= nil) and (SS_JOURNAL_OLD_KEYDOWN == nil) then
	SS_JOURNAL_OLD_KEYDOWN = FROMSGUI_KEYDOWN;

	function FROMSGUI_KEYDOWN(KEY)
		-- otwarty z dziennika dokument ma pierwszenstwo
		if ssJournal.open and not ssDocs.active then
			if KEY == 27 then
				ssJournal.close();
				return;
			elseif KEY == 37 or KEY == 39 then
				ssJournal.page = ssJournal.page + (KEY == 37 and -1 or 1);
				ssJournal.render();
				return;
			end;
		end;

		return SS_JOURNAL_OLD_KEYDOWN(KEY);
	end;
end;

-- ######################################################################
-- 5. garage
-- ######################################################################

--[[
	Sowiecka Supremacja - punkty przy wyborze druzyny i garaz.

	1. Punkty: kazda postac ma koszt, a misja budzet. Licznik "Punkty: 12 / 20" na ekranie
	   wyboru druzyny; po przekroczeniu nie da sie zatwierdzic ani dobrac drozszej postaci.
	2. Garaz: ekran w stylu wyboru druzyny, na ktorym kupuje sie pojazdy za punkty.

	SAIL (Libraries/Soviet_Interface.src), przyklady uzycia sa w naglowku biblioteki:
	  SelectTeamWithPoints(...), SelectGarage(...), PlaceGarage(...)

	Miniatury: Interface/Faces/vehimg-r-<podwozie>-<silnik>-<sterowanie>-<bron>.png.
	Pierwowzor: RHM (botshop.lua, autor: Gelwe).
]]--

SS_GARAGE_TILE = { W = 116, H = 117, IMG_W = 80, IMG_H = 64 };
SS_GARAGE_COLOURS = {
	GREEN = RGB(120, 195, 126),
	TEXT  = RGB(221, 224, 211),
	BAD   = RGB(230, 60, 60)
};

-- =====================================================================
-- PUNKTY PRZY WYBORZE DRUZYNY
-- =====================================================================

ssPoints = { active = false, budget = 0, used = 0, cost = {} };

function ssPoints.create()
	local function line(y, h, font)
		return getLabelEX(dialog.team_select, anchorLT, XYWH(15, y, 230, h), font, '', {
			font_colour = SS_GARAGE_COLOURS.TEXT,
			text_halign = ALIGN_MIDDLE,
			shadowtext = true,
			nomouseevent = true,
			visible = false
		});
	end;

	ssPoints.label = line(140, 24, Tahoma_16B);
	ssPoints.price = line(166, 20, Tahoma_14B);
end;

function ssPoints.show(on)
	if ssPoints.label == nil then
		return;
	end;

	setVisible(ssPoints.label, on);
	setVisible(ssPoints.price, on);

	if on then
		bringToFront(ssPoints.label);
		bringToFront(ssPoints.price);
	end;
end;

-- wolane z SAIL tuz przed CharacterSelection; costs = { {jednostka, koszt}, ... }
function ssPoints_Start(budget, costs)
	if ssPoints.label == nil then
		ssPoints.create();
	end;

	ssPoints.active = true;
	ssPoints.budget = budget;
	ssPoints.used = 0;
	ssPoints.cost = {};

	for _, c in ipairs(costs) do
		ssPoints.cost[c[1]] = c[2];
	end;

	setText(ssPoints.label, loc2(15560, 0, budget));
	setText(ssPoints.price, '');
end;

function ssPoints_Stop()
	ssPoints.active = false;
	ssPoints.show(false);
end;

-- po kazdej zmianie skladu (i przy otwarciu ekranu)
function ssPoints.update(DATA)
	local used = 0;

	for i = 1, DATA.UNIT_COUNT do
		used = used + (ssPoints.cost[DATA.UNITS[i].UNITID] or 0);
	end;

	ssPoints.used = used;
	setText(ssPoints.label, loc2(15560, used, ssPoints.budget));

	if used > ssPoints.budget then
		setFontColour(ssPoints.label, SS_GARAGE_COLOURS.BAD);
		setEnabled(dialog.team_select.ok, false);
	else
		setFontColour(ssPoints.label, SS_GARAGE_COLOURS.TEXT);
	end;
end;

function ssPoints.select(DATA)
	local cost = ssPoints.cost[DATA.ID] or 0;

	setText(ssPoints.price, loc1(15561, cost));

	if DATA.CANHIRE and ssPoints.used + cost > ssPoints.budget then
		local ui = interface.current.game.ui.charselect;

		setImageButtonEnable(dialog.team_select.hire, false, ui.enablecol, ui.disablecol);
		setFontColour(ssPoints.price, SS_GARAGE_COLOURS.BAD);
	else
		setFontColour(ssPoints.price, SS_GARAGE_COLOURS.TEXT);
	end;
end;

if (dialog ~= nil) and (dialog.team_select ~= nil) and (SS_POINTS_OLD_UPDATE == nil) then
	SS_POINTS_OLD_UPDATE = dialog.team_select.updateText;
	SS_POINTS_OLD_SHOW   = FROMOW_CHARACTERSELECT_SHOW;
	SS_POINTS_OLD_SELECT = FROMOW_CHARACTERSELECT_SELECT;
	SS_POINTS_OLD_HIDE   = FROMOW_TEAMSELECT_HIDE;

	dialog.team_select.updateText = function(DATA)
		SS_POINTS_OLD_UPDATE(DATA);

		if ssPoints.active then
			ssPoints.update(DATA);
		end;
	end;

	function FROMOW_CHARACTERSELECT_SHOW(DATA)
		SS_POINTS_OLD_SHOW(DATA);
		ssPoints.show(ssPoints.active);
	end;

	function FROMOW_CHARACTERSELECT_SELECT(DATA)
		SS_POINTS_OLD_SELECT(DATA);

		if ssPoints.active then
			ssPoints.select(DATA);
		end;
	end;

	function FROMOW_TEAMSELECT_HIDE()
		SS_POINTS_OLD_HIDE();
		ssPoints_Stop();
	end;
end;

ssWin.onLeave(ssPoints_Stop);

-- =====================================================================
-- GARAZ
-- =====================================================================

ssGarage = {
	serial = 0,         -- numer otwartego garazu
	closed = 0,         -- numer ostatnio zatwierdzonego
	budget = 0,
	items = {},         -- { {nazwa, koszt, litera nacji, podwozie, silnik, sterowanie, bron}, ... }
	bought = {},        -- pozycje z items, po jednej na sztuke
	kind = 0,           -- zaznaczenie: 0 nic, 1 do kupienia, 2 w garazu
	index = 0
};

function ssGarage.image(item)
	return string.format('Faces/vehimg-%s-%02d-%02d-%02d-%02d.png', item[3], item[4], item[5], item[6], item[7]);
end;

function ssGarage.rect(e)
	return XYWH(getX(e), getY(e), getWidth(e), getHeight(e));
end;

function ssGarage.spent()
	local sum = 0;

	for _, id in ipairs(ssGarage.bought) do
		sum = sum + ssGarage.items[id][2];
	end;

	return sum;
end;

-- zaznaczona pozycja z items (albo nil)
function ssGarage.selected()
	if ssGarage.kind == 1 then
		return ssGarage.index;
	elseif ssGarage.kind == 2 then
		return ssGarage.bought[ssGarage.index];
	end;

	return nil;
end;

function ssGarage.tile(parent, x, y, item, action, lit)
	local T, C = SS_GARAGE_TILE, SS_GARAGE_COLOURS;
	local left = math.floor((T.W - T.IMG_W) / 2);

	local img = getElementEX(parent, anchorLT, XYWH(x + left, y, T.IMG_W, T.IMG_H), true, {
		texture = ssGarage.image(item),
		callback_mouseclick = action,
		callback_mousedblclick = action .. 'ssGarage.move();'
	});

	if lit then
		setBorder(img, BORDER_TYPE_OUTER, 2, C.GREEN);
	end;

	getLabelEX(parent, anchorLT, XYWH(x, y + T.IMG_H + 2, T.W - 4, 32), Tahoma_13, loc(item[1]), {
		font_colour = C.GREEN,
		text_halign = ALIGN_MIDDLE,
		text_valign = ALIGN_TOP,
		wordwrap = true,
		nomouseevent = true
	});
	getLabelEX(parent, anchorLT, XYWH(x + left, y + 2, T.IMG_W - 4, 14), Tahoma_13, loc1(15568, item[2]), {
		font_colour = C.TEXT,
		text_halign = ALIGN_RIGHT,
		shadowtext = true,
		nomouseevent = true
	});
end;

function ssGarage.grid(panel, list, kind)
	local T = SS_GARAGE_TILE;
	local cols = math.max(1, math.floor(getWidth(panel) / T.W));

	sgui_deletechildren(panel.ID);

	for i, id in ipairs(list) do
		ssGarage.tile(
			panel,
			((i - 1) % cols) * T.W,
			math.floor((i - 1) / cols) * T.H,
			ssGarage.items[id],
			'ssGarage.select(' .. kind .. ',' .. i .. ');',
			ssGarage.kind == kind and ssGarage.index == i
		);
	end;
end;

function ssGarage.render()
	local C = SS_GARAGE_COLOURS;
	local ui = interface.current.game.ui.charselect;
	local all = {};

	for i = 1, #ssGarage.items do
		all[i] = i;
	end;

	ssGarage.grid(ssGarage.shop, all, 1);
	ssGarage.grid(ssGarage.own, ssGarage.bought, 2);

	local spent = ssGarage.spent();
	local id = ssGarage.selected();
	local item = nil;
	local afford = false;

	if id ~= nil then
		item = ssGarage.items[id];
		afford = spent + item[2] <= ssGarage.budget;
	end;

	setText(ssGarage.points, loc2(15560, spent, ssGarage.budget));
	setVisible(ssGarage.detail, item ~= nil);

	if item ~= nil then
		local count = 0;

		for _, b in ipairs(ssGarage.bought) do
			if b == id then
				count = count + 1;
			end;
		end;

		setTexture(ssGarage.detail.img, ssGarage.image(item));
		setText(ssGarage.detail.name, loc(item[1]));
		setText(ssGarage.detail.cost, loc1(15566, item[2]));
		setText(ssGarage.detail.count, loc1(15567, count));
		setFontColour(ssGarage.detail.cost, (ssGarage.kind == 1 and not afford) and C.BAD or C.TEXT);
	end;

	setImageButtonEnable(ssGarage.hire, ssGarage.kind == 1 and afford, ui.enablecol, ui.disablecol);
	setImageButtonEnable(ssGarage.fire, ssGarage.kind == 2 and item ~= nil, ui.enablecol, ui.disablecol);
end;

function ssGarage.select(kind, index)
	ssGarage.kind = kind;
	ssGarage.index = index;
	ssGarage.render();
end;

function ssGarage.buy()
	local id = ssGarage.selected();

	if ssGarage.kind ~= 1 or ssGarage.spent() + ssGarage.items[id][2] > ssGarage.budget then
		return;
	end;

	ssGarage.bought[#ssGarage.bought + 1] = id;
	ssGarage.render();
end;

function ssGarage.sell()
	if ssGarage.kind ~= 2 or ssGarage.selected() == nil then
		return;
	end;

	table.remove(ssGarage.bought, ssGarage.index);
	ssGarage.index = math.min(ssGarage.index, #ssGarage.bought);

	if ssGarage.index < 1 then
		ssGarage.kind = 0;
	end;

	ssGarage.render();
end;

-- dwuklik: kupuje albo oddaje
function ssGarage.move()
	if ssGarage.kind == 1 then
		ssGarage.buy();
	else
		ssGarage.sell();
	end;
end;

-- ta sama ramka, co na ekranie wyboru druzyny (InGame/game_team_win.lua)
function ssGarage.buildFrame(BG, FG)
	local side = interface.current.side;

	if side == interface.arab.side then
		BuildArabTeamSelect(BuildArabTeamBase(BG, FG), BG, FG);
	elseif side == interface.rus.side then
		BuildRusFrameTeamSelection(BuildRusTeamBase(BG, FG), BG, FG);
	else
		BuildAmericanFrameTeamSelection(BuildAmericanTeamBase(BG, FG), BG, FG);
	end;
end;

function ssGarage.create()
	local C = SS_GARAGE_COLOURS;
	local ts = dialog.team_select;
	local rect = ssGarage.rect;

	local layer = getElementEX(game, anchorLTRB, XYWH(0, 0, ScrWidth, ScrHeight), true, { colour1 = BLACKA(255) });
	local BG = getElementEX(layer, anchorLTRB, XYWH(0, 0, ScrWidth, ScrHeight), true, { colour1 = WHITEA(0), nomouseevent = true, tile = true });
	local FG = getElementEX(layer, anchorLTRB, XYWH(0, 0, ScrWidth, ScrHeight), true, { colour1 = WHITEA(0), nomouseevent = true });

	ssGarage.layer = layer;
	ssGarage.buildFrame(BG, FG);

	getLabelEX(layer, anchorLT, rect(ts.caption), Trebuchet_20, loc(15562), {
		shadowtext = true,
		font_colour = RGB(200, 50, 50),
		text_halign = ALIGN_MIDDLE,
		nomouseevent = true
	});

	local ex = rect(ts.explanation);

	ssGarage.points = getLabelEX(layer, anchorLT, XYWH(ex.X, ex.Y + 20, ex.W, 24), Tahoma_16B, '', {
		font_colour = C.TEXT,
		text_halign = ALIGN_MIDDLE,
		shadowtext = true,
		nomouseevent = true
	});
	getLabelEX(layer, anchorLT, XYWH(ex.X, ex.Y + 50, ex.W, 70), Tahoma_13, loc(15563), {
		font_colour = C.TEXT,
		text_halign = ALIGN_MIDDLE,
		text_valign = ALIGN_TOP,
		wordwrap = true,
		nomouseevent = true
	});

	local function heading(source, text)
		local r = rect(source);

		getLabelEX(layer, anchorLT, XYWH(r.X, r.Y, 300, 24), Tahoma_16B, loc(text), {
			font_colour = C.GREEN,
			shadowtext = true,
			nomouseevent = true
		});
	end;

	heading(ts.leftSort, 15564);
	heading(ts.rightSort, 15565);

	ssGarage.own  = getElementEX(layer, anchorLT, rect(ts.people[2]), true, { colour1 = WHITEA(0) });
	ssGarage.shop = getElementEX(layer, anchorLT, rect(ts.people[3]), true, { colour1 = WHITEA(0) });

	local inn = rect(ts.inner);
	local det = getElementEX(layer, anchorLT, XYWH(inn.X, inn.Y, 230, 220), false, { colour1 = WHITEA(0), nomouseevent = true });

	local function line(y, h, font)
		return getLabelEX(det, anchorLT, XYWH(0, y, 230, h), font, '', { font_colour = C.TEXT, wordwrap = true, nomouseevent = true });
	end;

	ssGarage.detail = det;
	det.img   = getElementEX(det, anchorLT, XYWH(0, 0, 160, 128), true, { colour1 = WHITE(), nomouseevent = true });
	det.name  = line(134, 36, Tahoma_16);
	det.cost  = line(174, 20, Tahoma_14B);
	det.count = line(196, 20, Tahoma_14B);

	local function button(source, texture, action, hint)
		local b = getImageButtonEX(layer, anchorLT, rect(source), '', '', action, SKINTYPE_TEXTURE, { SKINTEXTURE = texture, hint = hint });

		setInterfaceTexture(b, texture);
		return b;
	end;

	ssGarage.hire = button(ts.hire, 'button-hire.png', 'ssGarage.buy();', loc(15569));
	ssGarage.fire = button(ts.fire, 'button-fire.png', 'ssGarage.sell();', loc(15570));
	ssGarage.ok   = button(ts.ok, 'button-ok.png', 'ssGarage.done();', loc(TID_msg_Ok));
end;

function ssGarage.destroy()
	if ssGarage.layer ~= nil then
		sgui_delete(ssGarage.layer.ID);
		ssGarage.layer = nil;
	end;
end;

-- wolane z SAIL co sekunde, dopoki SAIL nie dostanie zakupow
function ssGarage_Show(serial, budget, items)
	if game == nil or serial == ssGarage.closed or (ssGarage.layer ~= nil and serial == ssGarage.serial) then
		return;
	end;

	ssGarage.destroy();
	ssGarage.serial = serial;
	ssGarage.budget = budget;
	ssGarage.items = items;
	ssGarage.bought = {};
	ssGarage.kind = 0;
	ssGarage.index = 0;
	ssGarage.create();
	ssGarage.render();
	sgui_bringtofront(ssGarage.layer.ID);
	ssWin.pause('garage');
end;

function ssGarage.done()
	local counts = {};

	for _, id in ipairs(ssGarage.bought) do
		counts[id] = (counts[id] or 0) + 1;
	end;

	ssGarage.destroy();
	ssGarage.closed = ssGarage.serial;
	ssWin.resume('garage');

	for id, n in pairs(counts) do
		OW_CUSTOM_COMMAND(SS_WIN_CMD_GARAGE_ITEM, id, n, 0, 0);
	end;

	OW_CUSTOM_COMMAND(SS_WIN_CMD_GARAGE_DONE, ssGarage.serial, 0, 0, 0);
end;

function ssGarage.reset()
	ssGarage.destroy();
	ssGarage.serial = 0;
	ssGarage.closed = 0;
end;

ssWin.onLeave(ssGarage.reset);
