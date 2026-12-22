--[[
	Sowiecka Supremacja - nowy wyglad okna pytan gry (Query, SelectiveQuery).

	Skrypty i teksty misji zostaja bez zmian:
	  dec := SelectiveQuery('PezetQuery', [1, 2, 3, 4]);      jak dotad, tresc w Txt0X.wri

	Panel stoi nad dolnym pasem filmu (bez filmu: nad interfejsem), kazda odpowiedz to wiersz.
	Wybor kliknieciem albo klawiszem 1-9 (takze z klawiatury numerycznej). Dlugie teksty
	sie zawijaja, a panel rosnie razem z nimi.

	Tym samym oknem gra pokazuje w misji takze inne swoje pytania (np. potwierdzenia).
	Poza misja (menu glowne) i w klasycznym interfejsie zostaje okno oryginalne.

	Kolory zaleza od strony gracza: Rosjanie czerwono-bordowe, Amerykanie cyjanowo-niebieskie,
	Arabowie zolto-zlote (tabela SS_QUERY_COLOURS).

	Pierwowzor wygladu: RHM (dialogchoice.lua, autor: Gelwe).
]]--

SS_QUERY_LAYOUT = {
	W = 760, PAD = 12, BOTTOM_GAP = 24,
	NO_FILM = 220,                     -- wysokosc interfejsu, gdy nie ma pasow filmu
	ROW_PAD = 7, ROW_GAP = 3,          -- odstep tekstu od krawedzi wiersza, przerwa miedzy wierszami
	NUMBER_W = 30
};

SS_QUERY_BACK  = BLACKA(60);           -- przyciemnienie mapy; oryginal ma 150
SS_QUERY_SHADE = RGBA(0, 0, 0, 150);

-- kolory wedlug strony gracza (strona musi miec Interface/SGUI/<strona>/FacePanel.png);
-- ..._ON = wiersz pod kursorem, BEVEL1 / BEVEL2 = jasna i ciemna krawedz panelu
SS_QUERY_COLOURS = {
	Rus = {                            -- czerwono-bordowe
		BEVEL1 = RGB(168, 50, 46),   BEVEL2  = RGB(56, 14, 18),
		TITLE  = RGB(226, 96, 84),
		ROW    = RGB(38, 14, 17),    ROW_ON  = RGB(98, 24, 32),
		EDGE   = RGB(98, 34, 38),    EDGE_ON = RGB(222, 78, 68),
		TEXT   = RGB(234, 204, 196), TEXT_ON = RGB(255, 224, 212)
	},
	Amer = {                           -- cyjanowo-niebieskie
		BEVEL1 = RGB(56, 140, 176),  BEVEL2  = RGB(14, 38, 58),
		TITLE  = RGB(92, 194, 226),
		ROW    = RGB(14, 28, 40),    ROW_ON  = RGB(22, 72, 98),
		EDGE   = RGB(32, 74, 98),    EDGE_ON = RGB(88, 200, 232),
		TEXT   = RGB(192, 220, 232), TEXT_ON = RGB(212, 246, 255)
	},
	Arab = {                           -- zolto-zlote
		BEVEL1 = RGB(176, 124, 62),  BEVEL2  = RGB(58, 38, 18),
		TITLE  = RGB(214, 162, 84),
		ROW    = RGB(36, 28, 18),    ROW_ON  = RGB(82, 56, 28),
		EDGE   = RGB(88, 64, 36),    EDGE_ON = RGB(214, 162, 84),
		TEXT   = RGB(232, 214, 176), TEXT_ON = RGB(255, 232, 160)
	}
};

ssQuery = { active = false, form = 0, rows = {}, colours = SS_QUERY_COLOURS.Rus };

function ssQuery.create()
	ssQuery.panel = getElementEX(dialog.back, anchorNone, XYWH(0, 0, SS_QUERY_LAYOUT.W, 100), false, {
		colour1 = WHITE(),
		bevel = true,
		bevel_colour1 = ssQuery.colours.BEVEL1,
		bevel_colour2 = ssQuery.colours.BEVEL2
	});
end;

-- tekst zawijany do szerokosci w; zwraca element i jego wysokosc
function ssQuery.text(parent, x, y, w, font, text, colour)
	local label = getLabelEX(parent, anchorLT, XYWH(x, y, 0, 0), font, text, {
		nomouseevent = true,
		shadowtext = true,
		wordwrap = true,
		autosize = true,
		automaxwidth = w,
		font_colour = colour
	});

	sgui_autosizecheck(label.ID);

	return label, getHeight(label);
end;

function ssQuery.hover(index, on)
	local C = ssQuery.colours;
	local row = ssQuery.rows[index];

	if row == nil then
		return;
	end;

	setColour1(row.edge, on and C.EDGE_ON or C.EDGE);
	setColour1(row.fill, on and C.ROW_ON or C.ROW);
	setFontColour(row.number, on and C.TEXT_ON or C.TEXT);
	setFontColour(row.label, on and C.TEXT_ON or C.TEXT);
end;

function ssQuery.addRow(index, y, text)
	local L, C = SS_QUERY_LAYOUT, ssQuery.colours;
	local w = L.W - L.PAD * 2;
	local row = {};
	local height;

	row.edge = getElementEX(ssQuery.panel, anchorLT, XYWH(L.PAD, y, w, 32), true, {
		colour1 = C.EDGE,
		callback_mouseclick = 'ssQuery.pick(' .. index .. ');',
		callback_mouseover = 'ssQuery.hover(' .. index .. ', true);',
		callback_mouseleave = 'ssQuery.hover(' .. index .. ', false);'
	});
	row.fill = getElementEX(row.edge, anchorLT, XYWH(1, 1, w - 2, 30), true, {
		colour1 = C.ROW,
		nomouseevent = true
	});
	row.number = ssQuery.text(row.fill, L.PAD, L.ROW_PAD, L.NUMBER_W, Tahoma_16B, index .. '.', C.TEXT);
	row.label, height = ssQuery.text(row.fill, L.PAD + L.NUMBER_W, L.ROW_PAD, w - L.PAD * 2 - L.NUMBER_W, Tahoma_16B, text, C.TEXT);

	height = height + L.ROW_PAD * 2;
	setHeight(row.fill, height);
	setHeight(row.edge, height + 2);
	ssQuery.rows[index] = row;

	return y + height + 2 + L.ROW_GAP;
end;

function ssQuery.bottom()
	if game.filmbottom ~= nil and getVisible(game.filmbottom) then
		return getY(game.filmbottom);
	end;

	return ScrHeight - SS_QUERY_LAYOUT.NO_FILM;
end;

function ssQuery.show(DATA)
	local L, C = SS_QUERY_LAYOUT, SS_QUERY_COLOURS[interface.current.side];

	-- krawedz panelu ma kolor strony, wiec po zmianie strony panel powstaje od nowa
	if ssQuery.panel ~= nil and ssQuery.colours ~= C then
		ssQuery.hide();
		sgui_delete(ssQuery.panel.ID);
		ssQuery.panel = nil;
	end;

	ssQuery.colours = C;

	if ssQuery.panel == nil then
		ssQuery.create();
	end;

	sgui_deletechildren(ssQuery.panel.ID);
	setTexture(ssQuery.panel, 'SGUI/' .. interface.current.side .. '/FacePanel.png');

	local shade = getElementEX(ssQuery.panel, anchorLT, XYWH(4, 4, L.W - 8, 92), true, {
		colour1 = SS_QUERY_SHADE,
		nomouseevent = true
	});
	local _, height = ssQuery.text(ssQuery.panel, L.PAD + 2, L.PAD, L.W - L.PAD * 2 - 4, Tahoma_14B, DATA.QUESTION, C.TITLE);
	local y = L.PAD + height + 10;

	ssQuery.rows = {};

	for i = 1, DATA.COUNT do
		y = ssQuery.addRow(i, y, DATA.LIST[i]);
	end;

	height = y - L.ROW_GAP + L.PAD;
	setHeight(ssQuery.panel, height);
	setHeight(shade, height - 8);

	ssQuery.form = DATA.FORMID;
	ssQuery.active = true;

	setColour1(dialog.back, SS_QUERY_BACK);
	ShowDialog(ssQuery.panel);         -- blokuje klikanie w mape; ustawia na srodku, wiec pozycja po nim
	setXY(ssQuery.panel, math.floor((ScrWidth - L.W) / 2), math.max(10, math.floor(ssQuery.bottom() - L.BOTTOM_GAP - height)));

	-- gdy okno zamknie sama gra
	OPENFORMLIST.add(DATA.FORMID, 'ssQuery.hide();');
end;

function ssQuery.hide()
	if not ssQuery.active then
		return;
	end;

	ssQuery.active = false;
	HideDialog(ssQuery.panel);
	setColour1(dialog.back, BLACKA(150));
end;

function ssQuery.pick(index)
	if not ssQuery.active or ssQuery.rows[index] == nil then
		return;
	end;

	ssQuery.hide();
	OW_FORM_CLOSE(ssQuery.form, index);
end;

ssWin.onLeave(ssQuery.hide);

if (FROMOW_SHOW_GAMEDIALOG ~= nil) and (SS_QUERY_OLD_SHOW == nil) then
	SS_QUERY_OLD_SHOW = FROMOW_SHOW_GAMEDIALOG;
	SS_QUERY_OLD_HIDE = FROMOW_HIDE_GAMEDIALOG;
	SS_QUERY_OLD_KEYDOWN = FROMSGUI_KEYDOWN;

	function FROMOW_SHOW_GAMEDIALOG(DATA)
		if ssWin.inGame() and SS_QUERY_COLOURS[interface.current.side] ~= nil then
			ssQuery.show(DATA);
		else
			SS_QUERY_OLD_SHOW(DATA);
		end;
	end;

	function FROMOW_HIDE_GAMEDIALOG()
		ssQuery.hide();
		SS_QUERY_OLD_HIDE();
	end;

	function FROMSGUI_KEYDOWN(KEY)
		-- gdy nad pytaniem otwarto inne okno (np. menu gry), cyfry niczego nie wybieraja
		if ssQuery.active and dialog.activeDialogs < 2 then
			local index = 0;

			if KEY >= 49 and KEY <= 57 then          -- 1-9
				index = KEY - 48;
			elseif KEY >= 97 and KEY <= 105 then     -- 1-9 na klawiaturze numerycznej
				index = KEY - 96;
			end;

			if ssQuery.rows[index] ~= nil then
				ssQuery.pick(index);
				return;
			end;
		end;

		return SS_QUERY_OLD_KEYDOWN(KEY);
	end;
end;
