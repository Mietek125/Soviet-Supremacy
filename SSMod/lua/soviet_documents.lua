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
