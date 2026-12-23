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
