--[[
	Sowiecka Supremacja - GUI systemu oficerow (issue #5)
	Logika: lua/soviet_officers.lua. Tu tylko wyglad.

	- Przycisk "RADIO" nad portretem postaci (lewy dolny rog). Widac go tylko,
	  gdy SAIL zglosi, ze ktos z ssOfficerRadioUnits (Jakoticz) ma klase
	  oficera (ssOff_RadioAvailable). To samo otwiera klawisz SS_OFF_HOTKEY.
	- Okno na srodku ekranu: radio z trzema oficerami + raport w ramce
	  rosyjskiego GUI (SGUI/Rus/ramecek_02_*, InfoPanel.png).

	JAK DOPASOWAC WYGLAD SAMEMU
	Wszystkie polozenia i rozmiary sa w tabeli SS_OFF_LAYOUT ponizej.
	X, Y = lewy gorny rog, W, H = szerokosc i wysokosc (piksele).
	Pozycje w raporcie liczone sa od lewego gornego rogu obszaru tresci
	(wnetrze ramki). Po zmianie: zapisz plik i w konsoli gry wpisz
	"oficer reload" (albo uruchom gre ponownie).

	Grafiki: Interface/SGUI/Officers/*.png (zastepcze - do podmiany).
	Napisy: numery z Texts/LangPOL.wri i LangEng.wri (SS_OFF_TXT, zakres 15000-16000).
]]--

SS_OFF_UI_DIR = 'SGUI/Officers/';
SS_OFF_UI_RUS = 'SGUI/Rus/';

SS_OFF_LAYOUT = {
	-- przycisk RADIO: X od lewej krawedzi ekranu, BOTTOM = odleglosc
	-- gornej krawedzi przycisku od dolu ekranu (nad pudelkiem z twarza)
	BUTTON      = { X = 3, BOTTOM = 275, W = 124, H = 34 },

	-- cale okno (radio + raport) jest srodkowane na ekranie;
	-- OFFSET_X / OFFSET_Y przesuwaja je wzgledem srodka
	WINDOW      = { W = 1150, H = 660, OFFSET_X = 0, OFFSET_Y = -40 },

	-- radio: X, Y liczone od lewego gornego rogu okna (WINDOW)
	RADIO       = { X = -500, Y = 250, W = 240, H = 470 },
	-- UWAGA: RADIO_LCD i RADIO_CLOSE liczone od lewego gornego rogu RADIA (nie okna),
	-- wiec przy przesuwaniu radia ich nie ruszaj - jada razem z nim
	RADIO_LCD   = { X = 35, Y = 214, W = 170, H = 36, STEP = 40 },  -- przyciski oficerow na radiu
	RADIO_CLOSE = { X = 190, Y = 180, W = 24, H = 24 },             -- czerwona dioda = zamknij

	-- raport (wzgledem okna) i ramka
	REPORT      = { X = 250, Y = 0, W = 900, H = 660 },
	FRAME       = { PIECE = 70, BACK = 22, PAD = 42 },  -- PAD = odstep tresci od krawedzi raportu

	-- tresc raportu (wzgledem wnetrza ramki)
	FACE        = { X = 0, Y = 0, W = 150, H = 193, FX = 12, FY = 26, FW = 126, FH = 158 },  -- FX.. = twarz w ramce
	NAME        = { X = 168, Y = 6, W = 230, H = 50 },
	RANK        = { X = 168, Y = 62, W = 230, H = 22, VALUE_X = 72 },              -- VALUE_X = gdzie zaczyna sie sam stopien
	ROLE        = { X = 168, Y = 90, W = 230, H = 22, VALUE_Y = 20, VALUE_H = 36 }, -- "Specjalizacja:", pod nia tresc
	LOYALTY     = { X = 0, Y = 214, W = 400, H = 22, VALUE_X = 120 },
	STATUS      = { X = 0, Y = 242, W = 400, H = 22, VALUE_X = 120 },
	TASK        = { X = 0, Y = 300, W = 400, H = 22, VALUE_X = 150 },            -- "Rozkaz dowodztwa:" + nazwa zadania
	TASK_DESC   = { X = 0, Y = 326, W = 400, H = 22, VALUE_Y = 20, VALUE_H = 60 }, -- "Opis misji:", pod nim tresc
	BTN_SEND    = { X = 70, Y = 492, W = 260, H = 34 },  -- X = (400 - 260) / 2, wysrodkowane w lewej kolumnie
	BTN_SUPPORT = { X = 70, Y = 534, W = 260, H = 34 },
	MESSAGE     = { X = 0, Y = 440, W = 400, H = 44 },  -- komunikat (blad/ok) nad przyciskami
	DIVIDER     = { X = 412, Y = 0, W = 2, H = 576 },

	-- drzewko umiejetnosci (wzgledem wnetrza ramki)
	POINTS      = { X = 430, Y = 2 },
	TREE        = { X = 430, Y = 46, COL = { 0, 130, 260 }, ROW = { 0, 82, 180, 278, 376 },
	                NODE_W = 120, NODE_H = 58, DIAMOND = 78,
	                -- obrazki zamiast tekstu: Interface/SGUI/Officers/Tree/o<oficer>_n<ID wezla>.png
	                -- (prostokat 110x48, romb 50x50); tekst zostaje w podpowiedzi po najechaniu
	                ICONS = true, ICON_W = 110, ICON_H = 48, ICON_D = 50 },
};

-- kolory (jak w rosyjskim interfejsie: zielen na czerni)
local C_LABEL = RGB(120, 175, 105);
local C_TEXT  = RGB(225, 225, 200);
local C_TITLE = RGB(235, 235, 210);
local C_RED   = RGB(225, 70, 50);
local C_GOOD  = RGB(130, 235, 120);
local C_ORDER = RGB(235, 190, 80);
local C_DIM   = RGB(120, 120, 108);
local LCD_GREEN = RGB(150, 255, 160);

local previous = ssOffUI;

ssOffUI = {
	radioAvailable = false,
	open = false,
	officer = 0,
	message = '',
};

if previous ~= nil then
	ssOffUI.radioAvailable = previous.radioAvailable;
	ssOffUI.officer = previous.officer or 0;
end;

-- komunikaty bledow (kody z soviet_officers.lua)
-- teksty GUI: Texts/LangPOL.wri i LangEng.wri, zakres 15000-16000 zarezerwowany dla Lua
-- 15000-15099 GUI, 15100-15119 bledy (15100 + kod), 15120-15149 oficerowie,
-- 15200-15259 drzewka (15200 + (oficer-1)*20 + ID wezla), 15300+ zadania od dowodztwa
SS_OFF_TXT = {
	RADIO_HINT = 15000, CLOSE = 15001, LOYALTY = 15002, STATUS = 15003, ORDER = 15004,
	SEND = 15005, SUPPORT = 15006, POINTS = 15007, COST = 15008,
	LOYAL = 15009, NEUTRAL = 15010, DISLOYAL = 15011,
	AVAILABLE = 15012, AVAILABLE_SUP = 15013, ON_MISSION = 15014,
	SENT_OK = 15015, SUPPORT_OK = 15016, ERROR = 15017, RELOADED = 15018, SPEC = 15019,
	AVAILABLE_CD = 15022,
	RANK = 15020, DESC = 15021,
	ERROR_BASE = 15100,
};

local function T(key)
	return ssOffText(SS_OFF_TXT[key]);
end;

local function errorText(err)
	local t = ssOffText(SS_OFF_TXT.ERROR_BASE + err);

	if string.sub(t, 1, 1) == '#' then
		return T('ERROR') .. ' ' .. err;
	end;

	return t;
end;

local function tex(name)
	return SS_OFF_UI_DIR .. name;
end;

local function label(parent, x, y, w, h, font, text, colour, props)
	props = props or {};
	props.font_colour = colour or C_TEXT;
	props.colour1 = props.colour1 or BLACKA(0);
	props.nomouseevent = (props.nomouseevent ~= false);
	props.scissor = true;

	return getLabelEX(parent, anchorLT, XYWH(x, y, w, h), font, text, props);
end;

local function image(parent, x, y, w, h, texture, click, visible)
	local props = { texture = texture };

	if click ~= nil then
		props.callback_mouseclick = click;
	end;

	return getElementEX(parent, anchorLT, XYWH(x, y, w, h), (visible ~= false), props);
end;

local function box(parent, x, y, w, h, colour, click)
	local props = { colour1 = colour };

	if click ~= nil then
		props.callback_mouseclick = click;
	else
		props.nomouseevent = true;
	end;

	return getElementEX(parent, anchorLT, XYWH(x, y, w, h), true, props);
end;

local function deleteElement(el)
	if el ~= nil and el.ID ~= nil and sgui_delete ~= nil then
		sgui_delete(el.ID);
	end;
end;

-- rozmiar ekranu
function ssOffUI.screen()
	local w, h = 0, 0;

	if game ~= nil and getWidth ~= nil and getHeight ~= nil then
		w, h = getWidth(game), getHeight(game);
	end;

	if (w or 0) <= 0 or (h or 0) <= 0 then
		w, h = LayoutWidth or 1024, LayoutHeight or 768;
	end;

	return w, h;
end;

-- przycisk w stylu rosyjskim: 3 kawalki (lewy, srodek rozciagany, prawy) + napis
local function rusButton(parent, r, text, click, enabled)
	local suffix = enabled and '' or '_off';
	local b = getElementEX(parent, anchorLT, XYWH(r.X, r.Y, r.W, r.H), true, {
		colour1 = BLACKA(0),
		callback_mouseclick = click,
	});

	-- kawalki tla nie moga lapac myszy, inaczej klikniecie nie dojdzie do przycisku
	getElementEX(b, anchorLT, XYWH(0, 0, 12, r.H), true, { texture = tex('rbtn_l' .. suffix .. '.png'), nomouseevent = true });
	getElementEX(b, anchorLT, XYWH(12, 0, r.W - 24, r.H), true, { texture = tex('rbtn_m' .. suffix .. '.png'), nomouseevent = true });
	getElementEX(b, anchorLT, XYWH(r.W - 12, 0, 12, r.H), true, { texture = tex('rbtn_r' .. suffix .. '.png'), nomouseevent = true });
	label(b, 12, 0, r.W - 24, r.H, Tahoma_13B, text, enabled and C_GOOD or C_DIM, { text_halign = ALIGN_MIDDLE, text_valign = ALIGN_MIDDLE });

	return b;
end;

-- ramka rosyjskiego GUI z kawalkow 70x70 (ramecek_02_*), boki powtarzane
local function rusFrame(parent, w, h)
	local F = SS_OFF_LAYOUT.FRAME;
	local p = F.PIECE;
	local function piece(name, x, y)
		local el = image(parent, x, y, p, p, SS_OFF_UI_RUS .. 'ramecek_02_' .. name .. '.png');
		return el;
	end;

	box(parent, F.BACK, F.BACK, w - 2 * F.BACK, h - 2 * F.BACK, RGBA(6, 8, 5, 238));

	local x = p;

	while x < w - p do
		local px = math.min(x, w - 2 * p);
		piece('t', px, 0);
		piece('b', px, h - p);
		x = x + p;
	end;

	local y = p;

	while y < h - p do
		local py = math.min(y, h - 2 * p);
		piece('l', 0, py);
		piece('r', w - p, py);
		y = y + p;
	end;

	piece('lt', 0, 0);
	piece('rt', w - p, 0);
	piece('lb', 0, h - p);
	piece('rb', w - p, h - p);
end;

-- =====================================================================
-- PRZYCISK RADIA (nad pudelkiem z twarza)
-- =====================================================================

function ssOffUI.layoutButton()
	local btn = ssOffUI.button;

	if btn == nil then
		return;
	end;

	local B = SS_OFF_LAYOUT.BUTTON;
	local _, sh = ssOffUI.screen();

	if setXYWH ~= nil then
		setXYWH(btn, { X = B.X, Y = sh - B.BOTTOM, W = B.W, H = B.H });
	end;
end;

function ssOffUI.createButton()
	if game == nil or ssOffUI.button ~= nil then
		return;
	end;

	local B = SS_OFF_LAYOUT.BUTTON;
	local _, sh = ssOffUI.screen();

	ssOffUI.button = getElementEX(game, anchorLT, XYWH(B.X, sh - B.BOTTOM, B.W, B.H), false, {
		texture = tex('radio_button.png'),
		callback_mouseclick = 'ssOffUI.toggleRadio();',
		hint = T('RADIO_HINT'),
	});
end;

function ssOff_RadioAvailable(state)
	ssOffUI.radioAvailable = (tonumber(state) == 1);
	ssOffUI.createButton();

	if ssOffUI.button ~= nil then
		ssOffUI.layoutButton();
		setVisible(ssOffUI.button, ssOffUI.radioAvailable);

		if ssOffUI.radioAvailable then
			sgui_bringtofront(ssOffUI.button.ID);
		end;
	end;

	if not ssOffUI.radioAvailable then
		ssOffUI.close();
	end;
end;

-- =====================================================================
-- OKNO: RADIO + RAPORT
-- =====================================================================

-- okno tworzone od nowa przy kazdym otwarciu (zmiany w SS_OFF_LAYOUT dzialaja od razu)
function ssOffUI.createWindow()
	if game == nil then
		return;
	end;

	deleteElement(ssOffUI.radio);
	deleteElement(ssOffUI.win);
	ssOffUI.radio = nil;
	ssOffUI.win = nil;

	local L = SS_OFF_LAYOUT;
	local sw, sh = ssOffUI.screen();
	local wx = math.floor((sw - L.WINDOW.W) / 2 + L.WINDOW.OFFSET_X);
	local wy = math.floor((sh - L.WINDOW.H) / 2 + L.WINDOW.OFFSET_Y);

	local win = getElementEX(game, anchorLT, XYWH(wx, wy, L.WINDOW.W, L.WINDOW.H), false, { colour1 = BLACKA(0) });
	ssOffUI.win = win;

	-- radio
	local R = L.RADIO;
	-- radio jest osobnym elementem na ekranie (nie dzieckiem okna): kawalek wystajacy
	-- poza prostokat okna nie dostawalby klikniec
	win.radio = getElementEX(game, anchorLT, XYWH(wx + R.X, wy + R.Y, R.W, R.H), false, { texture = tex('radio.png') });
	ssOffUI.radio = win.radio;
	win.radio.lcd = {};

	for i = 1, SS_OFF_OFFICERS do
		local c = L.RADIO_LCD;
		local b = image(win.radio, c.X, c.Y + (i - 1) * c.STEP, c.W, c.H, tex('radio_lcd.png'), 'ssOffUI.selectOfficer(' .. i .. ');');
		b.text = label(b, 6, 2, c.W - 12, c.H - 4, Tahoma_13B, '', LCD_GREEN, { text_halign = ALIGN_MIDDLE, text_valign = ALIGN_MIDDLE });
		win.radio.lcd[i] = b;
	end;

	local C = L.RADIO_CLOSE;
	win.radio.close = getElementEX(win.radio, anchorLT, XYWH(C.X, C.Y, C.W, C.H), true, {
		colour1 = BLACKA(0),
		callback_mouseclick = 'ssOffUI.close();',
		hint = T('CLOSE'),
	});

	-- raport w ramce
	local P = L.REPORT;
	local pad = L.FRAME.PAD;
	win.report = getElementEX(win, anchorLT, XYWH(P.X, P.Y, P.W, P.H), false, { colour1 = BLACKA(0) });
	rusFrame(win.report, P.W, P.H);
	win.report.content = getElementEX(win.report, anchorLT, XYWH(pad, pad, P.W - 2 * pad, P.H - 2 * pad), true, { colour1 = BLACKA(0) });
end;

function ssOffUI.toggleRadio()
	if ssOffUI.open then
		ssOffUI.close();
	else
		ssOffUI.openRadio();
	end;
end;

function ssOffUI.openRadio()
	if not ssOffUI.radioAvailable or not ssOfficers.isEnabled() then
		return;
	end;

	ssOffUI.createWindow();

	if ssOffUI.win == nil then
		return;
	end;

	ssOffUI.open = true;
	setVisible(ssOffUI.win, true);
	setVisible(ssOffUI.radio, true);
	sgui_bringtofront(ssOffUI.radio.ID);
	sgui_bringtofront(ssOffUI.win.ID);

	if ssOffUI.button ~= nil then
		setTexture(ssOffUI.button, tex('radio_button_on.png'));
	end;

	ssOffUI.refresh();
end;

function ssOffUI.close()
	ssOffUI.open = false;

	if ssOffUI.win ~= nil then
		setVisible(ssOffUI.win, false);
	end;

	if ssOffUI.radio ~= nil then
		setVisible(ssOffUI.radio, false);
	end;

	if ssOffUI.button ~= nil then
		setTexture(ssOffUI.button, tex('radio_button.png'));
	end;
end;

function ssOffUI.selectOfficer(i)
	if ssOffUI.officer == i then
		ssOffUI.officer = 0;   -- drugie klikniecie chowa raport
	else
		ssOffUI.officer = i;
	end;

	ssOffUI.message = '';
	ssOffUI.refresh();
end;

-- "oficer reload" w konsoli: wczytuje ten plik od nowa (po zmianach w SS_OFF_LAYOUT)
function ssOffUI.reload()
	local wasOpen = ssOffUI.open;

	ssOffUI.close();
	deleteElement(ssOffUI.radio);
	deleteElement(ssOffUI.win);
	deleteElement(ssOffUI.button);
	ssOffUI.radio = nil;
	ssOffUI.win = nil;
	ssOffUI.button = nil;

	include('soviet_officers_ui');

	ssOff_RadioAvailable(ssOffUI.radioAvailable and 1 or 0);

	if wasOpen then
		ssOffUI.openRadio();
	end;
end;

-- =====================================================================
-- RAPORT
-- =====================================================================

local function loyaltyText(v)
	if v >= SS_OFF_CONFIG.LOYAL_LABEL then
		return T('LOYAL'), C_GOOD;
	elseif v < SS_OFF_CONFIG.DISLOYAL_LABEL then
		return T('DISLOYAL'), C_RED;
	end;

	return T('NEUTRAL'), C_TEXT;
end;

local function statusText(i)
	local task = ssOfficers.getPendingTask();

	if task ~= nil and task.OFFICER == i then
		return T('ON_MISSION') .. ' ' .. task.NAME, C_ORDER;
	end;

	if ssOfficers.get(ssOffIdxOfficer(i, SS_OFF_F_SUP_USED)) > 0 then
		local cd = ssOfficers.supportCooldown(i);

		-- moze wezwac jeszcze raz, ale trwa odliczanie
		if cd > 0 and ssOfficers.supportUsesLeft(i) > 0 then
			local s = math.ceil(cd / 35);
			local mmss = string.format('%d:%02d', math.floor(s / 60), s % 60);
			local txt = string.gsub(T('AVAILABLE_CD'), '%%s', mmss);
			return txt, C_TEXT;
		end;

		return T('AVAILABLE_SUP'), C_TEXT;
	end;

	return T('AVAILABLE'), C_GOOD;
end;

local function nodePos(n)
	local T = SS_OFF_LAYOUT.TREE;
	local x = T.X + T.COL[n.COL];
	local y = T.Y + T.ROW[n.ROW];

	if n.COL == 2 and n.ROW >= 3 then
		local d = T.DIAMOND;
		return x + math.floor((T.NODE_W - d) / 2), y + math.floor((T.NODE_H - d) / 2), d, d, true;   -- romb
	end;

	return x, y, T.NODE_W, T.NODE_H, false;
end;

local function line(parent, x1, y1, x2, y2)
	local x, y = math.min(x1, x2), math.min(y1, y2);
	local w, h = math.max(2, math.abs(x2 - x1)), math.max(2, math.abs(y2 - y1));
	box(parent, x, y, w, h, RGBA(110, 115, 90, 220));
end;

function ssOffUI.drawTree(parent, i)
	local tree = ssOfficers.getTree(i);
	local byId = {};

	for k = 1, #tree do
		byId[tree[k].ID] = tree[k];
	end;

	-- polaczenia (pod wezlami)
	for k = 1, #tree do
		local n = tree[k];
		local x, y, w, h = nodePos(n);

		for _, r in ipairs(n.REQ or {}) do
			local p = byId[r];

			if p ~= nil then
				local px, py, pw, ph = nodePos(p);

				if p.COL == n.COL then
					line(parent, x + w / 2, py + ph, x + w / 2, y);       -- pionowo
				elseif p.ROW == n.ROW then
					-- do rombu z boku
					line(parent, px + (p.COL < n.COL and pw or 0), py + ph / 2, x + (p.COL < n.COL and 0 or w), py + ph / 2);
				else
					-- z 2. poziomu w bok i w dol do galezi
					line(parent, px + (p.COL < n.COL and pw or 0), py + ph / 2, x + w / 2, py + ph / 2);
					line(parent, x + w / 2, py + ph / 2, x + w / 2, y);
				end;
			end;
		end;
	end;

	for k = 1, #tree do
		local n = tree[k];
		local x, y, w, h, diamond = nodePos(n);
		local state = n.OWNED and 'owned' or (n.CAN_UNLOCK and 'avail' or 'locked');
		local iconMode = SS_OFF_LAYOUT.TREE.ICONS;
		local file = (diamond and 'diamond' or 'node') .. (iconMode and 'i_' or '_') .. state .. '.png';   -- jasne tlo pod ikony
		local el = image(parent, x, y, w, h, tex(file), 'ssOffUI.unlock(' .. i .. ',' .. n.ID .. ');');
		local cost = '';

		if not n.OWNED and n.COST > 0 then
			cost = ' (' .. T('COST') .. ': ' .. n.COST .. ')';
		end;

		setHint(el, n.NAME .. cost);

		local colour = (state == 'owned' and C_TITLE) or (state == 'avail' and C_ORDER) or C_DIM;

		local TR = SS_OFF_LAYOUT.TREE;

		if TR.ICONS then
			local iw, ih = TR.ICON_W, TR.ICON_H;

			if diamond then
				iw, ih = TR.ICON_D, TR.ICON_D;
			end;

			local ix, iy = math.floor((w - iw) / 2), math.floor((h - ih) / 2);
			local icon = n.ICON or tex('Tree/o' .. i .. '_n' .. n.ID .. '.png');

			getElementEX(el, anchorLT, XYWH(ix, iy, iw, ih), true, { texture = icon, nomouseevent = true });
		elseif diamond then
			label(el, 14, 16, w - 28, h - 32, Tahoma_10B, n.NAME, colour, { wordwrap = true, text_halign = ALIGN_MIDDLE, text_valign = ALIGN_MIDDLE });
		else
			label(el, 6, 4, w - 12, h - 8, Tahoma_10B, n.NAME, colour, { wordwrap = true, text_halign = ALIGN_MIDDLE, text_valign = ALIGN_MIDDLE });
		end;
	end;
end;

function ssOffUI.refresh()
	if not ssOffUI.open or ssOffUI.win == nil then
		return;
	end;

	local win = ssOffUI.win;
	local L = SS_OFF_LAYOUT;

	for i = 1, SS_OFF_OFFICERS do
		local o = ssOfficers.getOfficer(i);
		local parts = {};

		for w in string.gmatch(o.NAME, '%S+') do
			table.insert(parts, w);
		end;

		setText(win.radio.lcd[i].text, parts[#parts] or o.NAME);
		setTexture(win.radio.lcd[i], tex(ssOffUI.officer == i and 'radio_lcd_on.png' or 'radio_lcd.png'));
	end;

	local i = ssOffUI.officer;
	setVisible(win.report, i > 0);

	if i == 0 then
		return;
	end;

	local c = win.report.content;
	sgui_deletechildren(c.ID);

	local o = ssOfficers.getOfficer(i);
	local loyText, loyColour = loyaltyText(o.LOYALTY);
	local stText, stColour = statusText(i);

	-- ramka "Elektronika" z rosyjskiego GUI, na niej twarz "Elektronika" z rosyjskiego GUI
	local F = L.FACE;
	image(c, F.X, F.Y, F.W, F.H, SS_OFF_UI_RUS .. 'InfoPanel.png');
	image(c, F.X + F.FX, F.Y + F.FY, F.FW, F.FH, tex('face' .. i .. '.png'));

	label(c, L.NAME.X, L.NAME.Y, L.NAME.W, L.NAME.H, Tahoma_16B, o.NAME, C_TITLE, { wordwrap = true });
	local R = L.RANK;
	label(c, R.X, R.Y, R.VALUE_X, R.H, Tahoma_13B, T('RANK'), C_LABEL);
	label(c, R.X + R.VALUE_X, R.Y, R.W - R.VALUE_X, R.H, Tahoma_14, o.RANK, C_RED);

	local P = L.ROLE;
	label(c, P.X, P.Y, P.W, P.H, Tahoma_13B, T('SPEC'), C_LABEL);
	label(c, P.X, P.Y + P.VALUE_Y, P.W, P.VALUE_H, Tahoma_12, o.ROLE, C_TEXT, { wordwrap = true });

	local Y = L.LOYALTY;
	label(c, Y.X, Y.Y, Y.VALUE_X, Y.H, Tahoma_13B, T('LOYALTY'), C_LABEL);
	label(c, Y.X + Y.VALUE_X, Y.Y, Y.W - Y.VALUE_X, Y.H, Tahoma_13B, loyText, loyColour);

	local S = L.STATUS;
	label(c, S.X, S.Y, S.VALUE_X, S.H, Tahoma_13B, T('STATUS'), C_LABEL);
	win.statusValue = label(c, S.X + S.VALUE_X, S.Y, S.W - S.VALUE_X, S.H, Tahoma_13B, stText, stColour);
	win.statusText = stText;
	win.canSup = ssOfficers.canSupport(i) == SS_OFF_OK;

	-- zadanie od dowodztwa
	local task = ssOfficers.getPendingTask();

	if task ~= nil then
		local K = L.TASK;
		label(c, K.X, K.Y, K.VALUE_X, K.H, Tahoma_13B, T('ORDER'), C_LABEL);
		label(c, K.X + K.VALUE_X, K.Y, K.W - K.VALUE_X, K.H, Tahoma_13, task.NAME, C_ORDER);

		local D = L.TASK_DESC;
		label(c, D.X, D.Y, D.W, D.H, Tahoma_13B, T('DESC'), C_LABEL);
		label(c, D.X, D.Y + D.VALUE_Y, D.W, D.VALUE_H, Tahoma_12, task.DESC, C_TEXT, { wordwrap = true });
	end;

	local canSend = ssOfficers.canSend(i) == SS_OFF_OK;
	local canSup = ssOfficers.canSupport(i) == SS_OFF_OK;

	rusButton(c, L.BTN_SEND, T('SEND'), 'ssOffUI.send(' .. i .. ');', canSend);
	rusButton(c, L.BTN_SUPPORT, T('SUPPORT'), 'ssOffUI.support(' .. i .. ');', canSup);

	label(c, L.MESSAGE.X, L.MESSAGE.Y, L.MESSAGE.W, L.MESSAGE.H, Tahoma_12, ssOffUI.message, C_RED, { wordwrap = true });

	box(c, L.DIVIDER.X, L.DIVIDER.Y, L.DIVIDER.W, L.DIVIDER.H, RGBA(110, 115, 90, 160));

	-- prawa strona: punkty + drzewko
	image(c, L.POINTS.X, L.POINTS.Y, 24, 24, tex('points.png'));
	label(c, L.POINTS.X + 30, L.POINTS.Y + 2, 250, 22, Tahoma_14B, T('POINTS') .. ' ' .. o.POINTS, C_ORDER);
	ssOffUI.drawTree(c, i);
end;

local function result(err, okText)
	if err == SS_OFF_OK then
		ssOffUI.message = okText or '';
	else
		ssOffUI.message = errorText(err);
	end;

	ssOffUI.refresh();
end;

function ssOffUI.send(i)
	result(ssOfficers.send(i), T('SENT_OK'));
end;

function ssOffUI.support(i)
	result(ssOfficers.requestSupport(i), T('SUPPORT_OK'));
end;

function ssOffUI.unlock(i, id)
	result(ssOfficers.unlock(i, id), '');
end;

-- co sekunde: odliczanie wsparcia w statusie; gdy wsparcie znow dostepne, pelne odswiezenie
function ssOffUI.heartbeat()
	local win = ssOffUI.win;
	local i = ssOffUI.officer;

	if win == nil or i == nil or i == 0 or win.statusValue == nil then
		return;
	end;

	if (ssOfficers.canSupport(i) == SS_OFF_OK) ~= win.canSup then
		ssOffUI.refresh();
		return;
	end;

	local stText = statusText(i);

	if stText ~= win.statusText then
		win.statusText = stText;
		setText(win.statusValue, stText);
	end;
end;

-- odswiezanie po zmianach stanu (rejestrowane raz, takze po "oficer reload")
if not SS_OFF_UI_LISTENER then
	SS_OFF_UI_LISTENER = true;

	ssOfficers.addListener(function(EVENT, DATA)
		if EVENT == 'heartbeat' then
			ssOffUI.checkGameTick(DATA.TICK);
			ssOffUI.heartbeat();
		elseif EVENT ~= 'window' then
			ssOffUI.refresh();
		end;
	end);
end;

-- klawisz SS_OFF_HOTKEY
ssOfficers.setWindow(function()
	ssOffUI.toggleRadio();
end);

-- =====================================================================
-- NOWA MAPA / WCZYTANY ZAPIS
-- Celowo nie przez FROMOW_MAP_START: kazda misja z wlasnym map.lua
-- (Missions/__RU/*/map.lua) definiuje te funkcje od nowa i kasuje podpiecia z lua/.
-- =====================================================================

-- chowamy wszystko i prosimy SAIL o stan od nowa (na koncu synchronizacji
-- SAIL wola ssOff_RadioAvailable, wiec przycisk wraca, jesli radio jest dostepne)
function ssOffUI.resetMap()
	ssOffUI.radioAvailable = false;
	ssOffUI.officer = 0;
	ssOffUI.close();

	if ssOffUI.button ~= nil then
		setVisible(ssOffUI.button, false);
	end;

	ssOfficers.ready = false;
	ssOfficers.syncing = false;
	ssOfficers.lastSyncRequest = -1000;
end;

-- co klatke: wyjscie z ekranu gry (menu albo ekran wczytywania) = reset
function ssOffUI.tick()
	if game == nil then
		return;
	end;

	local inGame = getVisible(game) and true or false;

	if inGame and loading ~= nil and loading.ID ~= nil and getVisible(loading) then
		inGame = false;
	end;

	if ssOffUI.wasInGame and not inGame then
		ssOffUI.resetMap();
	end;

	ssOffUI.wasInGame = inGame;
end;

-- zapas: tick gry cofnal sie = wczytany zapis albo nowa misja
function ssOffUI.checkGameTick(tick)
	if ssOffUI.lastGameTick ~= nil and tick < ssOffUI.lastGameTick then
		ssOffUI.resetMap();
	end;

	ssOffUI.lastGameTick = tick;
end;

if not SS_OFF_UI_TICK_REGISTERED and SGUI_register_tick_callback ~= nil then
	SS_OFF_UI_TICK_REGISTERED = true;
	SGUI_register_tick_callback('ssOffUI.tick();');
end;
