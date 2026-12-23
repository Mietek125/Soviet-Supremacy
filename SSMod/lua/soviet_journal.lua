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
