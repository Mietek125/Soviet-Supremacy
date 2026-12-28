--[[
	Sowiecka Supremacja - podglad produkcji i badan.

	Male kwadratowe, polprzezroczyste okienka na ekranie gry: po jednym dla
	kazdej fabryki/warsztatu gracza, ktory cos buduje, i kazdego laboratorium,
	ktore cos bada, oraz kazdego budynku w trakcie budowy lub rozbudowy.
	W okienku ikona pojazdu / technologii / budynku i pasek postepu. Po najechaniu myszka - podpowiedz z nazwa.

	Dane: OW_GET_MY_QUEUES() z silnika (OwarOGL_SGUI), czyli tabela budynkow
	gracza z polami KIND, KINDNAME, ACTIVITY, PHASE, PHASE_COUNT, QUEUE,
	QUEUECOUNT i FACTORYCURRENTBUILD (opis: OW-knowledge,
	docs/lua/lua-sowlua-rozne.md i docs/lua/lua-minimapa-budynki.md).
	Ikony liczone tak samo jak w panelu informacji (lua/InGame/game_info.lua):
	  - laboratorium: 'Buttons Small.png' + GetLabQueueIcon(ID) (pola 28x28),
	  - fabryka: obrazek pojazdu QUEUE[n].IMG2 (fallback 1024/none.png),
	  - budowa: portret budynku z panelu informacji (OW_GET_UNIT_TEXTURE),
	    a gdy go nie ma - ikona przycisku budowy.

	JAK DOPASOWAC WYGLAD SAMEMU
	Wszystko jest w tabeli SS_PROD_LAYOUT ponizej. Po zmianie zapisz plik
	i w konsoli gry wpisz "produkcja reload" (albo uruchom gre ponownie).

	Konsola:
	  produkcja on | off | reload | debug     (to samo: production ...)
	on / off zmienia to samo ustawienie co zakladka "Dodatki moda" w opcjach
	(lua/soviet_settings.lua, klucz 'production') i jest zapamietywane.

	Napisy: Texts/LangPOL.wri i LangEng.wri, numery 15500-15510 (SS_PROD_TXT).
]]--

SS_PROD_LAYOUT = {
	-- polozenie panelu
	-- ANCHOR: 'RADIO' = nad przyciskiem RADIO oficera (miejsce z SS_OFF_LAYOUT.BUTTON
	--         w soviet_officers_ui.lua, takze gdy przycisk jest schowany),
	--         'LT' lewy gorny rog ekranu, 'RT' prawy gorny, 'LB' lewy dolny, 'RB' prawy dolny.
	-- X, Y = odleglosc panelu od tych krawedzi (w pikselach);
	--        dla 'RADIO': X = przesuniecie w prawo, Y = odstep nad przyciskiem.
	ANCHOR    = 'RADIO',
	X         = 0,
	Y         = 4,

	-- jedno okienko
	SIZE      = 75,        -- bok kwadratu
	GAP       = 6,         -- odstep miedzy okienkami
	PAD       = 6,         -- margines w srodku okienka (ikona i pasek)

	-- w ktora strone rosnie stos: 'UP', 'DOWN', 'RIGHT', 'LEFT'
	-- najstarsze zadanie stoi na poczatku (dla 'UP' na samym dole)
	DIRECTION  = 'UP',
	PER_LINE   = 0,        -- ile okienek w kolumnie/rzedzie, potem nastepna (0 = ile wejdzie na ekran)
	MARGIN     = 34,       -- wolne miejsce przy przeciwnej krawedzi ekranu (gorny pasek gry)
	MAX        = 16,       -- najwiecej okienek naraz (najnowsze ponad limit czekaja)
	FALL_SPEED = 250,      -- szybkosc zjezdzania okienek, piksele na sekunde (0 = od razu)

	-- kolory: { czerwony, zielony, niebieski, przezroczystosc 0-255 }
	BG        = { 70, 70, 70, 150 },     -- tlo okienka (szarawe, polprzezroczyste)
	BORDER    = { 150, 150, 150, 120 },  -- ramka (BORDER_W = 0 wylacza)
	BORDER_W  = 1,

	-- pasek postepu na dole okienka
	BAR_H     = 8,
	BAR_BG    = { 0, 0, 0, 160 },
	BAR_FILL  = { 120, 210, 100, 230 },  -- zielony: w toku
	BAR_WAIT  = { 220, 150, 50, 230 },   -- pomaranczowy: czeka na surowce

	-- procent postepu (np. "37%") tuz nad paskiem, styl jak w panelu informacji
	SHOW_PERCENT   = true,
	PERCENT_Y      = 0,    -- przesuniecie napisu w pionie (ujemne = wyzej, dodatnie = nizej, na pasek)
	PERCENT_FONT   = Tahoma_14,
	PERCENT_H      = 15,   -- wysokosc napisu
	PERCENT_COLOUR = { 255, 255, 255, 255 },

	-- liczba kolejnych pozycji w kolejce ("+2") w prawym gornym rogu
	SHOW_QUEUE = true,
	QUEUE_FONT = Tahoma_14B,
	QUEUE_W    = 34,       -- pole napisu "+n"
	QUEUE_H    = 16,
	QUEUE_COLOUR = { 235, 235, 210, 255 },

	-- czy pokazywac takze budynki w budowie / rozbudowie
	SHOW_BUILDINGS = true,

	-- podpowiedz po najechaniu myszka (false = okienka w ogole nie lapia myszy)
	HINTS     = true,

	REFRESH   = 0.5,       -- co ile sekund odswiezac
};

SS_PROD_TXT = {
	RESEARCH = 15500,   -- "Badanie:"
	BUILD    = 15501,   -- "Produkcja:"
	QUEUE    = 15502,   -- "W kolejce:"
	WAIT     = 15503,   -- "Czeka na surowce"
	ON       = 15504,
	OFF      = 15505,
	RELOADED = 15506,
	USAGE    = 15507,
	NOAPI    = 15508,
	UPGRADE  = 15509,   -- "Ulepszenie:"
	CONSTRUCT = 15510,  -- "Budowa:"
};

-- rodzaje budynkow (constants.lua z gry)
local KIND_WORKSHOP = bud_workshop or 2;
local KIND_FACTORY  = bud_factory or 3;
local LAB_KINDS     = { [6] = true, [7] = true, [8] = true, [39] = true };  -- laby + wieza obcych

-- czynnosci (commpanel.lua z gry)
local ACT_NONE              = act_none or 0;
local ACT_BUILD             = act_build or 18;
local ACT_WAIT_FOR_MATERIAL = act_wait_for_material or 60;

-- zapasowe ikony budynkow (przyciski budowy), gdy nie ma portretu
local BUILD_ICONS = {
	[0] = IT_B_Depot, [1] = IT_B_Depot, [2] = IT_B_WorkShop, [3] = IT_B_WorkShop,
	[4] = IT_B_Armoury, [5] = IT_B_Armoury,
	[6] = IT_B_BasicLab, [7] = IT_B_BasicLab, [8] = IT_B_BasicLab,
	[26] = IT_B_PowerPlantOil, [27] = IT_B_PowerPlantSolar, [28] = IT_B_PowerPlantSiberium,
	[29] = IT_B_OilDrillingTower, [30] = IT_B_SiberiumMine,
	[31] = IT_B_BWorks, [32] = IT_B_Bunker, [33] = IT_B_Turret,
	[34] = IT_B_Teleport, [36] = IT_B_RemoteCT,
};

local previous = ssProd;

ssProd = {
	elapsed = 0,
	panel   = nil,
	boxes   = {},
	jobs    = {},   -- [numer budynku] = { key, seq, progress }
	lastSeq = 0,
	ticks   = 0,
};

if previous ~= nil then
	ssProd.jobs = previous.jobs or {};
	ssProd.lastSeq = previous.lastSeq or 0;
end;

-- ---------------------------------------------------------------------

local function T(key)
	local id = SS_PROD_TXT[key];

	if loc ~= nil and id ~= nil then
		local t = loc(id);

		if t ~= nil and t ~= '' then
			return t;
		end;
	end;

	return '#' .. tostring(id);
end;

local function C(t)
	return RGBA(t[1], t[2], t[3], t[4] or 255);
end;

local function print(text)
	if OW_CONSOLE_CALL_CALLBACK ~= nil then
		OW_CONSOLE_CALL_CALLBACK(0, text);
	end;
end;

local function deleteElement(el)
	if el ~= nil and el.ID ~= nil and sgui_delete ~= nil then
		sgui_delete(el.ID);
	end;
end;

local function screen()
	local w, h = 0, 0;

	if game ~= nil and getWidth ~= nil and getHeight ~= nil then
		w, h = getWidth(game), getHeight(game);
	end;

	if (w or 0) <= 0 or (h or 0) <= 0 then
		w, h = LayoutWidth or 1024, LayoutHeight or 768;
	end;

	return w, h;
end;

local function plain(parent, x, y, w, h, colour, visible)
	return getElementEX(parent, anchorLT, XYWH(x, y, w, h), (visible ~= false), {
		colour1 = colour,
		nomouseevent = true,
	});
end;

-- ---------------------------------------------------------------------
-- TWORZENIE
-- ---------------------------------------------------------------------

local function createBox(parent)
	local L = SS_PROD_LAYOUT;
	local S, P, B = L.SIZE, L.PAD, L.BORDER_W or 0;
	local props = { colour1 = C(L.BG) };

	if not L.HINTS then
		props.nomouseevent = true;
	end;

	local box = getElementEX(parent, anchorLT, XYWH(0, 0, S, S), false, props);

	if B > 0 then
		local bc = C(L.BORDER);
		plain(box, 0, 0, S, B, bc);
		plain(box, 0, S - B, S, B, bc);
		plain(box, 0, B, B, S - 2 * B, bc);
		plain(box, S - B, B, B, S - 2 * B, bc);
	end;

	-- ikona: kwadrat nad paskiem
	local iconH = S - 2 * P - L.BAR_H - 2;
	box.iconRect = { X = P, Y = P, W = S - 2 * P, H = iconH };
	box.icon = getElementEX(box, anchorLT, XYWH(P, P, S - 2 * P, iconH), true, { nomouseevent = true });

	-- portret budynku (osobny element: ma teksture z numeru, a nie z pliku)
	local f = math.min(S - 2 * P, iconH);
	box.face = getElementEX(box, anchorLT, XYWH(math.floor((S - f) / 2), P, f, f), false, { nomouseevent = true });

	-- pasek
	box.barW = S - 2 * P;
	box.barBG = plain(box, P, S - P - L.BAR_H, box.barW, L.BAR_H, C(L.BAR_BG));
	box.bar = plain(box, P, S - P - L.BAR_H, 0, L.BAR_H, C(L.BAR_FILL));

	-- "+n" w kolejce
	box.queue = getLabelEX(box, anchorLT, XYWH(S - L.QUEUE_W - 2, 2, L.QUEUE_W, L.QUEUE_H), L.QUEUE_FONT, '', {
		colour1 = BLACKA(0),
		font_colour = C(L.QUEUE_COLOUR),
		nomouseevent = true,
		scissor = true,
		text_halign = ALIGN_RIGHT,
	});

	-- procent postepu: ten sam styl co procent na pasku kolejki w panelu informacji
	-- (lua/InGame/game_info.lua: bialy, obrys i cien), tylko wieksza czcionka
	if L.SHOW_PERCENT then
		box.percent = getLabelEX(box, anchorLT, XYWH(0, S - P - L.BAR_H - 2 - L.PERCENT_H + (L.PERCENT_Y or 0), S, L.PERCENT_H), L.PERCENT_FONT, '', {
			colour1 = BLACKA(0),
			font_colour = C(L.PERCENT_COLOUR),
			nomouseevent = true,
			text_halign = ALIGN_MIDDLE,
		});

		if set_Property ~= nil and PROP_OUTLINE ~= nil then
			set_Property(box.percent.ID, PROP_OUTLINE, true);
			set_Property(box.percent.ID, PROP_SHADOWTEXT, true);
		end;

		if set_Outline2Settings ~= nil and PROP_OUTLINE2 ~= nil then
			set_Outline2Settings(box.percent.ID, { colour = RGB(0, 0, 0), min = 0.0, max = 0.1 });
			sgui_set(box.percent.ID, PROP_OUTLINE2, true);
		end;
	end;

	box.key = nil;
	box.hint = nil;
	box.waiting = nil;
	box.percentText = nil;

	return box;
end;

function ssProd.create()
	if game == nil or ssProd.panel ~= nil then
		return;
	end;

	-- panel (rodzic) zmienia rozmiar tak, zeby obejmowal tylko widoczne okienka:
	-- dzieci poza prostokatem rodzica nie dostaja myszy, a pusty rodzic
	-- nie zaslania mapy
	ssProd.panel = getElementEX(game, anchorLT, XYWH(0, 0, 1, 1), false, {
		colour1 = BLACKA(0),
		nomouseevent = not SS_PROD_LAYOUT.HINTS,
	});

	ssProd.boxes = {};

	for i = 1, SS_PROD_LAYOUT.MAX do
		ssProd.boxes[i] = createBox(ssProd.panel);
	end;
end;

function ssProd.destroy()
	deleteElement(ssProd.panel);
	ssProd.panel = nil;
	ssProd.boxes = {};
end;

-- ---------------------------------------------------------------------
-- UKLAD
-- ---------------------------------------------------------------------

-- lewy dolny punkt odniesienia: gorna krawedz przycisku RADIO (soviet_officers_ui.lua).
-- Liczy sie tylko polozenie z tabeli, wiec dziala tez, gdy przycisk jest schowany.
local function radioOrigin()
	local B = SS_OFF_LAYOUT ~= nil and SS_OFF_LAYOUT.BUTTON or nil;

	if B == nil then
		return 3, 275;
	end;

	return B.X, B.BOTTOM;
end;

-- polozenie panelu i okienek dla n okienek; pozycje na ekranie trafiaja do box.sx, box.sy
local function layoutPanel(n)
	local L = SS_PROD_LAYOUT;
	local step = L.SIZE + L.GAP;
	local sw, sh = screen();
	local a = L.ANCHOR or 'RADIO';
	local ox, oy = L.X, L.Y;

	if a == 'RADIO' then
		local rx, rb = radioOrigin();
		a = 'LB';
		ox, oy = ox + rx, oy + rb;
	end;

	local right = string.find(a, 'R') ~= nil;
	local bottom = string.find(a, 'B') ~= nil;
	local dir = L.DIRECTION or 'UP';
	local vertical = (dir == 'UP') or (dir == 'DOWN');
	local per = L.PER_LINE or 0;

	-- 0 = tyle, ile sie zmiesci na ekranie
	if per <= 0 then
		per = math.floor(((vertical and (sh - oy) or (sw - ox)) - L.MARGIN + L.GAP) / step);
	end;

	if per > n then
		per = n;
	end;

	if per < 1 then
		per = 1;
	end;

	local along = per * step - L.GAP;
	local across = math.ceil(n / per) * step - L.GAP;
	local pw = vertical and across or along;
	local ph = vertical and along or across;
	local px = right and (sw - ox - pw) or ox;
	local py = bottom and (sh - oy - ph) or oy;

	ssProd.px, ssProd.py = px, py;
	setXYWH(ssProd.panel, { X = px, Y = py, W = pw, H = ph });

	for i = 1, n do
		local line = math.floor((i - 1) / per);
		local pos = (i - 1) - line * per;
		local x, y;

		if vertical then
			x, y = line * step, pos * step;
		else
			x, y = pos * step, line * step;
		end;

		-- nastepny rzad/kolumna odsuwa sie od krawedzi, przy ktorej stoi panel
		if (dir == 'LEFT') or (vertical and right) then
			x = pw - L.SIZE - x;
		end;

		if (dir == 'UP') or (not vertical and bottom) then
			y = ph - L.SIZE - y;
		end;

		ssProd.boxes[i].sx = px + x;
		ssProd.boxes[i].sy = py + y;
	end;
end;

-- ustawia okienko: docelowe miejsce + przesuniecie (dx, dy), z ktorego jeszcze zjezdza
local function placeBox(box)
	local S = SS_PROD_LAYOUT.SIZE;

	setXYWH(box, {
		X = math.floor(box.sx - ssProd.px + box.dx + 0.5),
		Y = math.floor(box.sy - ssProd.py + box.dy + 0.5),
		W = S, H = S,
	});
end;

local function approach(v, step)
	if v > step then
		return v - step;
	elseif v < -step then
		return v + step;
	end;

	return 0;
end;

-- co klatke: zjezdzanie okienek na nowe miejsca
function ssProd.animate(frametime)
	local speed = SS_PROD_LAYOUT.FALL_SPEED or 0;

	for i = 1, (ssProd.shown or 0) do
		local box = ssProd.boxes[i];

		if box ~= nil and (box.dx ~= 0 or box.dy ~= 0) then
			if speed <= 0 then
				box.dx, box.dy = 0, 0;
			else
				box.dx = approach(box.dx, speed * frametime);
				box.dy = approach(box.dy, speed * frametime);
			end;

			placeBox(box);
		end;
	end;
end;

-- ---------------------------------------------------------------------
-- DANE
-- ---------------------------------------------------------------------

-- postep 0..1; silnik podaje surowa faze (PHASE) i liczbe faz (PHASE_COUNT)
local function progressOf(b)
	local p = tonumber(b.PHASE) or 0;
	local n = tonumber(b.PHASE_COUNT) or 0;

	if n <= 0 then
		return 0;
	end;

	p = p / n;

	if p < 0 then
		p = 0;
	elseif p > 1 then
		p = 1;
	end;

	return p;
end;

local function isLab(kind)
	return LAB_KINDS[kind] == true;
end;

local function isFactory(kind)
	return kind == KIND_WORKSHOP or kind == KIND_FACTORY;
end;

-- zbiera budynki, ktore cos robia: { id, kind, lab, entry, count, progress, waiting, hint }
function ssProd.collect()
	local list = {};

	if OW_GET_MY_QUEUES == nil then
		return list;
	end;

	local ok, data = pcall(OW_GET_MY_QUEUES);

	if not ok or type(data) ~= 'table' then
		return list;
	end;

	for id, b in pairs(data) do
		local kind = tonumber(b.KIND) or -1;
		local count = tonumber(b.QUEUECOUNT) or 0;
		local q = b.QUEUE;
		local lab = isLab(kind);

		if SS_PROD_LAYOUT.SHOW_BUILDINGS and tonumber(b.ACTIVITY) == ACT_BUILD then
			-- budynek w budowie lub rozbudowie
			local p = progressOf(b);

			table.insert(list, {
				id = tonumber(id) or 0,
				kind = kind,
				build = true,
				entry = { ID = 'B' .. kind },
				count = 1,
				waiting = false,
				idle = false,
				progress = p,
				hint = T('CONSTRUCT') .. ' ' .. (b.KINDNAME or '') .. string.format(' (%.1f%%)', p * 100),
			});
		elseif count >= 1 and type(q) == 'table' and q[1] ~= nil and (lab or isFactory(kind)) then
			local e = q[1];
			local valid;

			if lab then
				valid = (tonumber(e.ID) or -1) ~= -1 and (tonumber(e.ID) or 0) ~= 0;
			else
				valid = e.IMG ~= nil and e.IMG ~= '';
			end;

			if valid then
				local act = tonumber(b.ACTIVITY) or ACT_NONE;
				local item = {
					id = tonumber(id) or 0,  -- klucz tabeli = numer jednostki (BUILDINGID to co innego)
					kind = kind,
					lab = lab,
					entry = e,
					count = count,
					waiting = (act == ACT_WAIT_FOR_MATERIAL),
					idle = (act == ACT_NONE),
					progress = 0,
				};

				if act ~= ACT_NONE and not item.waiting then
					item.progress = progressOf(b);
				end;

				-- podpowiedz
				local hint = b.KINDNAME or '';

				if lab then
					local tid = tonumber(e.ID) or 0;
					local what = (tid < 0) and T('UPGRADE') or T('RESEARCH');
					hint = hint .. '\n' .. what .. ' ' .. (e.NAME or '');
				else
					local parts = {};
					local f = b.FACTORYCURRENTBUILD;

					if type(f) == 'table' then
						for k = 1, 3 do
							if f[k] ~= nil and f[k] ~= '' then
								table.insert(parts, f[k]);
							end;
						end;
					end;

					hint = hint .. '\n' .. T('BUILD') .. ' ' .. table.concat(parts, ', ');
				end;

				if item.waiting then
					hint = hint .. '\n' .. T('WAIT');
				else
					-- procent z jednym miejscem po przecinku, jak w podpowiedzi paska EXP
					-- (game_info.updateExpBars: '%.1f%%')
					hint = hint .. string.format(' (%.1f%%)', item.progress * 100);
				end;

				if count > 1 then
					hint = hint .. '\n' .. T('QUEUE') .. ' ' .. (count - 1);
				end;

				item.hint = hint;
				table.insert(list, item);
			end;
		end;
	end;

	-- przy remisie (zadania zauwazone w tej samej chwili) decyduje numer budynku
	table.sort(list, function(a, b)
		return a.id < b.id;
	end);

	ssProd.assignOrder(list);

	table.sort(list, function(a, b)
		return a.seq < b.seq;
	end);

	return list;
end;

-- Nadaje zadaniom numery wg kolejnosci rozpoczecia (najstarsze = najmniejszy).
-- Zadanie = budynek + to, co teraz robi. Gdy budynek bierze nastepna rzecz
-- z kolejki, jest to nowe zadanie, wiec idzie na koniec (na gore stosu).
function ssProd.assignOrder(list)
	local jobs = {};

	for _, item in ipairs(list) do
		local e = item.entry;
		local key = tostring(e.ID) .. '|' .. tostring(e.IMG) .. '|' .. tostring(e.IMG2);
		local job = ssProd.jobs[item.id];

		-- ta sama rzecz drugi raz z rzedu (np. dwa takie same pojazdy): postep spada
		local restarted = job ~= nil and not item.idle and (job.progress - item.progress) > 0.3;

		if job == nil or job.key ~= key or restarted then
			ssProd.lastSeq = ssProd.lastSeq + 1;
			job = { key = key, seq = ssProd.lastSeq, progress = 0 };
		end;

		if not item.idle then
			job.progress = item.progress;
		end;

		item.seq = job.seq;
		jobs[item.id] = job;
	end;

	ssProd.jobs = jobs;
end;

-- ---------------------------------------------------------------------
-- RYSOWANIE
-- ---------------------------------------------------------------------

-- numer tekstury portretu budynku albo 0
local function faceOf(id)
	if OW_GET_UNIT_TEXTURE == nil then
		return 0;
	end;

	local t = OW_GET_UNIT_TEXTURE(id);

	return type(t) == 'table' and tonumber(t.TEXTURE) or 0;
end;

-- numer ikony przycisku budowy dla rodzaju budynku albo -1
local function buildIcon(kind)
	if kind >= 9 and kind <= 15 then
		return getIconTypeIndex(BudLab2IT(kind));
	elseif BUILD_ICONS[kind] ~= nil then
		return getIconTypeIndex(BUILD_ICONS[kind]);
	end;

	return getIconTypeIndex(GetExtensionIcon(kind));
end;

local function setIcon(box, item)
	local e = item.entry;
	local face = item.build and faceOf(item.id) or 0;
	local key;

	if item.build then
		key = e.ID .. '|' .. face;
	elseif item.lab then
		key = 'L' .. tostring(e.ID);
	else
		key = 'F' .. tostring(e.IMG) .. '|' .. tostring(e.IMG2);
	end;

	if box.key == key then
		return;
	end;

	box.key = key;

	local r = box.iconRect;
	local el = box.icon;

	setVisible(box.face, face > 0);

	if face > 0 then
		setTextureFromID(box.face, face, 64, 64, 64, 64);
		setVisible(el, false);
		return;
	end;

	if item.build or item.lab or e.IMG == 'PLACEWEAPON' then
		local idx;

		if item.build then
			idx = buildIcon(item.kind);
		elseif item.lab then
			idx = GetLabQueueIcon(tonumber(e.ID) or 0);
		else
			idx = getIconTypeIndex(GetExtensionIcon(bud_ext_gun or 17));
		end;

		-- ikony przyciskow sa kwadratowe: srodkujemy kwadrat w polu ikony
		local s = math.min(r.W, r.H);
		setXYWH(el, { X = r.X + math.floor((r.W - s) / 2), Y = r.Y + math.floor((r.H - s) / 2), W = s, H = s });

		if (idx or -1) >= 0 then
			setInterfaceTexture(el, ssSmallButtons());
			setSubTexture(el, true);
			setSubCoords(el, SUBCOORD(0, idx * 28, 28, 28));
			setVisible(el, true);
		else
			setVisible(el, false);
		end;
	else
		setXYWH(el, { X = r.X, Y = r.Y, W = r.W, H = r.H });
		setTexture(el, e.IMG2 or '');
		setInterfaceTextureFallback(el, '1024/none.png');
		setSubTexture(el, false);
		setVisible(el, true);
	end;
end;

function ssProd.refresh()
	if ssProd.panel == nil then
		ssProd.create();

		if ssProd.panel == nil then
			return;
		end;
	end;

	local list = {};

	if SS_SETTING('production') then
		list = ssProd.collect();
	end;

	local L = SS_PROD_LAYOUT;
	local n = 0;

	for _ in ipairs(list) do
		n = n + 1;
	end;

	if n > L.MAX then
		n = L.MAX;
	end;

	if n == 0 then
		if ssProd.shown ~= 0 then
			setVisible(ssProd.panel, false);
			ssProd.shown = 0;
		end;

		return;
	end;

	-- gdzie na ekranie stoja teraz poszczegolne zadania (takze w trakcie zjezdzania)
	local old = {};

	for i = 1, (ssProd.shown or 0) do
		local box = ssProd.boxes[i];
		old[box.seq] = { x = box.sx + box.dx, y = box.sy + box.dy };
	end;

	layoutPanel(n);

	for i = 1, n do
		local box = ssProd.boxes[i];
		local from = old[list[i].seq];

		box.seq = list[i].seq;
		box.dx, box.dy = 0, 0;

		if from ~= nil and (L.FALL_SPEED or 0) > 0 then
			box.dx, box.dy = from.x - box.sx, from.y - box.sy;
		end;

		placeBox(box);
	end;

	for i = 1, L.MAX do
		local box = ssProd.boxes[i];
		local item = list[i];

		if i <= n then
			setIcon(box, item);

			-- czeka na surowce: caly pasek w kolorze BAR_WAIT
			if box.waiting ~= item.waiting then
				box.waiting = item.waiting;
				setColour1(box.bar, C(item.waiting and L.BAR_WAIT or L.BAR_FILL));
			end;

			if item.waiting then
				setWidth(box.bar, box.barW);
			else
				setWidth(box.bar, math.floor(box.barW * item.progress + 0.5));
			end;

			-- procent jak w panelu informacji (game_info: math.floor(PHASE * 100) .. '%')
			if box.percent ~= nil then
				local pt = '';

				-- (procenty mozna wylaczyc w opcjach: lua/soviet_settings.lua)
				if not item.waiting and SS_SETTING('percent') then
					pt = math.floor(item.progress * 100) .. '%';
				end;

				if box.percentText ~= pt then
					box.percentText = pt;
					setText(box.percent, pt);
				end;
			end;

			local qt = '';

			if L.SHOW_QUEUE and item.count > 1 then
				qt = '+' .. (item.count - 1);
			end;

			if box.queueText ~= qt then
				box.queueText = qt;
				setText(box.queue, qt);
			end;

			if L.HINTS and box.hint ~= item.hint then
				box.hint = item.hint;
				setHint(box, item.hint);
			end;

			if not box.shown then
				box.shown = true;
				setVisible(box, true);
			end;
		elseif box.shown then
			box.shown = false;
			setVisible(box, false);
		end;
	end;

	if ssProd.shown == nil or ssProd.shown == 0 then
		setVisible(ssProd.panel, true);
	end;

	ssProd.shown = n;
end;

-- czy widac teraz ekran gry (trwa misja i nie ma ekranu wczytywania).
-- Celowo nie przez FROMOW_MAP_START/END: kazda misja z wlasnym map.lua
-- (Missions/__RU/*/map.lua) definiuje te funkcje od nowa i kasuje podpiecia z lua/.
function ssProd.inGame()
	if game == nil or not getVisible(game) then
		return false;
	end;

	if loading ~= nil and loading.ID ~= nil and getVisible(loading) then
		return false;
	end;

	return true;
end;

-- co klatke silnik wola ssProd.tick; odswiezamy co SS_PROD_LAYOUT.REFRESH sekund
function ssProd.tick(frametime)
	local dt = tonumber(frametime) or 0;

	ssProd.ticks = ssProd.ticks + 1;
	ssProd.animate(dt);
	ssProd.elapsed = ssProd.elapsed + dt;

	if ssProd.elapsed < (SS_PROD_LAYOUT.REFRESH or 0.5) then
		return;
	end;

	ssProd.elapsed = 0;

	if not ssProd.inGame() then
		-- menu albo wczytywanie: chowamy panel i zapominamy kolejnosc zadan
		if ssProd.panel ~= nil and ssProd.shown ~= 0 then
			setVisible(ssProd.panel, false);
			ssProd.shown = 0;
		end;

		ssProd.jobs = {};
		return;
	end;

	ssProd.refresh();
end;

function ssProd.setEnabled(on)
	SS_SETTING_SET('production', on);
	ssProd.refresh();
end;

-- "produkcja reload": wczytuje ten plik od nowa (po zmianach w SS_PROD_LAYOUT)
function ssProd.reload()
	ssProd.destroy();
	include('soviet_production');
	ssProd.refresh();
end;

-- "produkcja debug": surowe dane z silnika i stan panelu (tekst techniczny, bez locow)
local function dump(v, depth)
	if type(v) ~= 'table' then
		return tostring(v);
	end;

	if depth <= 0 then
		return '{...}';
	end;

	local parts = {};

	for k, x in pairs(v) do
		table.insert(parts, tostring(k) .. '=' .. dump(x, depth - 1));
	end;

	table.sort(parts);

	return '{' .. table.concat(parts, ', ') .. '}';
end;

function ssProd.debug()
	local sw, sh = screen();

	print('enabled=' .. tostring(SS_SETTING('production')) .. ' inGame=' .. tostring(ssProd.inGame())
		.. ' ticks=' .. ssProd.ticks .. ' screen=' .. sw .. 'x' .. sh);

	if ssProd.panel == nil then
		print('panel=nil');
	else
		print('panel visible=' .. tostring(getVisible(ssProd.panel)) .. ' x=' .. tostring(ssProd.px)
			.. ' y=' .. tostring(ssProd.py) .. ' boxes=' .. tostring(ssProd.shown));
	end;

	local ok, data = pcall(OW_GET_MY_QUEUES);

	if not ok or type(data) ~= 'table' then
		print('OW_GET_MY_QUEUES: ' .. tostring(data));
		return;
	end;

	local n = 0;

	for id, b in pairs(data) do
		n = n + 1;
		print('[' .. tostring(id) .. '] ' .. dump(b, 3));
	end;

	print('OW_GET_MY_QUEUES: ' .. n);
end;

-- ---------------------------------------------------------------------
-- PODPIECIE
-- ---------------------------------------------------------------------

-- tick rejestrujemy tylko raz (takze po "produkcja reload")
if not SS_PROD_TICK_REGISTERED and SGUI_register_tick_callback ~= nil then
	SS_PROD_TICK_REGISTERED = true;
	SGUI_register_tick_callback('ssProd.tick(%frametime)');
end;

-- ---------------------------------------------------------------------
-- KONSOLA
-- ---------------------------------------------------------------------

ssProdConsole = {};

function ssProdConsole:produkcja(PARAMETERS)
	local cmd = PARAMETERS[1] and string.lower(PARAMETERS[1]) or '';

	if OW_GET_MY_QUEUES == nil then
		print(T('NOAPI'));
		return;
	end;

	if cmd == 'on' or cmd == 'wl' or cmd == '1' then
		ssProd.setEnabled(true);
		print(T('ON'));
	elseif cmd == 'off' or cmd == 'wyl' or cmd == '0' then
		ssProd.setEnabled(false);
		print(T('OFF'));
	elseif cmd == 'debug' then
		ssProd.debug();
	elseif cmd == 'reload' then
		ssProd.reload();
		print(T('RELOADED'));
	else
		print(T('USAGE'));
	end;
end;

if OW_CONSOLE_ADD_COMMAND ~= nil and not SS_PROD_CONSOLE_REGISTERED then
	SS_PROD_CONSOLE_REGISTERED = true;

	local help = T('USAGE');

	OW_CONSOLE_ADD_COMMAND('produkcja', ssProdConsole.produkcja, ssProdConsole, help, true);
	OW_CONSOLE_ADD_COMMAND('production', ssProdConsole.produkcja, ssProdConsole, help, true);
end;
