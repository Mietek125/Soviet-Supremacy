--[[
	Dialogi: okno pytan i portrety rozmowcow.

	Czesci pliku (kolejnosc ma znaczenie):
	  1. query
	  2. say
]]--

-- ######################################################################
-- 1. query
-- ######################################################################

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

-- ######################################################################
-- 2. say
-- ######################################################################

--[[
	Sowiecka Supremacja - dialogi na dolnym pasie filmu, z dwoma portretami.

	Gdy widac czarne pasy (InGameOn, DialogueOn):
	  - pierwszy rozmowca stoi po lewej i patrzy w prawo,
	  - drugi po prawej, w lustrzanym odbiciu, patrzy w lewo,
	  - mowiacy jest jasny, drugi przyciemniony, tekst stoi miedzy nimi,
	  - trzecia osoba zajmuje miejsce tego, kto mowil dawniej.
	Po zniknieciu pasow wszystko wraca na zwykle miejsce w lewym gornym rogu.
	Skrypty misji zostaja bez zmian.

	Wylacznik: opcje -> Dodatki moda -> Dialogi (SS_SETTING('portraits')). Po wylaczeniu dialogi
	zostaja tam, gdzie daje je gra.

	Skad twarze: gra ma jedna teksture mowiacego (DATA.TEXID) i maluje ja od nowa przy kazdej
	osobie, dlatego milczacy dostaje nieruchoma twarz swojej jednostki (OW_GET_UNIT_TEXTURE).
	Gdy jednostki juz nie ma, jego portret znika.

	Kwestie bez twarzy: gra nie mowi Lua, ze kwestia jest bez twarzy, wiec mowi to SAIL. W skryptach
	zamiast SayEX, SayNoFace, ForceSayNoFace i SayRadioNoFace uzywamy funkcji z tymi samymi
	argumentami z Libraries/Soviet_Interface.src: SSayEX, SSayNoFace, SForceSayNoFace,
	SSayRadioNoFace, SSayRadioNoFaceNoName. Wolaja one ssSay.noFace(jednostka) tuz przed kwestia.
	Taki mowiacy jest pomijany: nie dostaje portretu ani w trakcie kwestii, ani po niej, i nie
	zajmuje niczyjego miejsca.

	Wygladzanie: tekstura mowiacego ma w grze filtr GL_NEAREST, wiec powiekszona ma widoczne
	piksele, a filtr liniowy (twarze milczacych) rozmazuje. Dlatego kazda twarz powiekszamy sami,
	shaderem shaders/soviet_face (dwuszescienny, z wyostrzeniem SHARP), do bufora o dokladnym
	rozmiarze portretu na ekranie (ssSay.sharpFace) i pokazujemy bufor nad zwyklym portretem.
	Teksture mowiacego najpierw kopiujemy 1:1 do bufora 80x100 (ssSay.smoothFace); gdy shader nie
	dziala, widac te kopie z filtrem liniowym, a gdy i bufor zawiedzie, zwykly portret.
	Przy SCALE = 1 niczego nie przerabiamy: piksel w piksel jak w grze i w RHM.

	Zmiana mowiacego: gra maluje nowa twarz w teksturze ok. dwoch klatek wczesniej, niz mowi Lua,
	kto to (FROMOW_XICHT_UPDATE idzie przez kolejke). Dlatego juz przy FROMOW_XICHT_SAY, ktore
	przychodzi przed malowaniem, dotychczasowy mowiacy dostaje swoja nieruchoma twarz. Bez tego
	nowa twarz mignelaby na jego miejscu.

	Odbicie: wycinek tekstury o ujemnej szerokosci (setSubCoords). Silnik uzywa wycinka tylko
	wtedy, gdy oba rozmiary podane w setTextureFromID sa rowne.

	Dziala przy obu rodzajach okna dialogow z opcji gry. Nowe okno (game.say) na czas filmu
	schodzi z ekranu, a tekst pokazuje zwykly napis (game.xicht.say).

	Pierwowzor: RHM (SetupXicht w InGame/game_main.lua).
]]--

SS_SAY_LAYOUT = {
	TOP = 12,            -- odstep portretow od gornej krawedzi pasa
	BOTTOM = 6,          -- najmniejszy odstep tekstu od dolu ekranu
	GAP = 40,            -- odstep portretow od tekstu
	MIN_BAR = 170,       -- na nizszym pasie (male rozdzielczosci) nic nie przestawiamy
	SCALE = 1.5,         -- 1 = 80x100, rozmiar z gry (najostrzejszy); 1.5 = 120x150
	SHARP = 0.5,         -- wyostrzanie powiekszonych portretow: 0 = brak, 1 = bardzo mocne
	MIRROR = { false, true },    -- ktory portret odbic: lewy, prawy
	BRIGHT = 255,        -- jasnosc mowiacego
	DIM = 105,           -- jasnosc milczacego
	HOLD = 0.5,          -- s, tyle po kwestii mowiacy zostaje jasny
	HIDE = 4             -- s ciszy, po ktorych portrety znikaja (strony zostaja zapamietane)
};

ssSay = {
	film = false,
	enabled = nil,       -- stan wylacznika; nil = odczytac przy nastepnym filmie
	old = nil,           -- polozenie starego napisu i portretu sprzed filmu
	modern = nil,        -- polozenie nowego okna sprzed filmu
	data = nil,          -- ostatnie dane z gry, nil = nikt nie mowi
	live = false,        -- czy w teksturze gry jest na pewno twarz z ssSay.data
	silence = 0,         -- s od konca ostatniej kwestii
	serial = 0,
	last = 0,            -- strona ostatnio mowiacego: 1 lewa, 2 prawa, 0 nikt
	hidden = {},         -- numery jednostek, ktorych nastepna kwestia jest bez twarzy (z SAIL)
	mute = nil,          -- tekst biezacej kwestii bez twarzy
	muted = false,
	slots = { {}, {} }   -- key, unit, serial
};

-- czcionka tekstu w zaleznosci od wysokosci ekranu
function ssSay.font()
	if ScrHeight >= 2160 then
		return Tahoma_20B;
	elseif ScrHeight >= 1440 then
		return Tahoma_16B;
	end;

	return Tahoma_13B;
end;

-- ---------------------------------------------------------------- kto stoi gdzie

function ssSay.resetSlots()
	ssSay.slots = { {}, {} };
	ssSay.last = 0;
	ssSay.serial = 0;
end;

-- klucz osoby: numer jednostki, a w starszych wersjach gry (bez UNITID) imie z tekstu
function ssSay.key(data)
	if data.UNITID ~= nil and data.UNITID > 0 then
		return 'u' .. data.UNITID;
	end;

	local text = string.gsub(data.TEXT or '', '#C%x%x%x%x%x%x', '');
	local nl = string.find(text, '\n', 1, true);

	if nl ~= nil and nl > 1 then
		return 'n' .. string.sub(text, 1, nl - 1);
	end;

	return nil;
end;

function ssSay.assign(data)
	local key = ssSay.key(data);
	local s = ssSay.slots;
	local side;

	if key == nil then
		-- kolejna kwestia bez imienia: mowi dalej ta sama osoba
		side = math.max(1, ssSay.last);
		key = s[side].key or '?';
	elseif s[1].key == key then
		side = 1;
	elseif s[2].key == key then
		side = 2;
	elseif s[1].key == nil then
		side = 1;
	elseif s[2].key == nil then
		side = 2;
	elseif s[1].serial < s[2].serial then
		side = 1;
	else
		side = 2;
	end;

	ssSay.serial = ssSay.serial + 1;
	s[side] = { key = key, unit = data.UNITID or 0, serial = ssSay.serial };
	ssSay.last = side;
end;

-- z SAIL (Soviet_Interface.src), tuz przed kwestia bez twarzy
function ssSay.noFace(unit)
	ssSay.hidden[unit] = true;
end;

-- czy ta kwestia jest bez twarzy; gra moze podac te sama kwestie drugi raz
function ssSay.isMute(data)
	local unit = data.UNITID or 0;

	if ssSay.hidden[unit] then
		ssSay.hidden[unit] = nil;
		ssSay.mute = unit .. (data.TEXT or '');
	elseif ssSay.mute ~= unit .. (data.TEXT or '') then
		ssSay.mute = nil;
	end;

	return ssSay.mute ~= nil;
end;

function ssSay.speak(data)
	if ssSay.muted then
		ssSay.last = 0;
	else
		ssSay.assign(data);
	end;
end;

function ssSay.update(data)
	ssSay.data = data;
	ssSay.live = (data ~= nil);

	if data ~= nil then
		ssSay.silence = 0;
		ssSay.muted = ssSay.isMute(data);

		if ssSay.film then
			ssSay.speak(data);
		end;
	else
		ssSay.mute = nil;
	end;

	ssSay.drawFaces();
end;

-- zaczyna sie nowa kwestia, tekstura zaraz sie zmieni
function ssSay.freeze()
	ssSay.live = false;
	ssSay.drawFaces();
end;

-- ---------------------------------------------------------------- portrety

function ssSay.build()
	if ssSay.faces ~= nil then
		return;
	end;

	ssSay.faces = {};
	ssSay.smooth = {};
	ssSay.sharp = {};

	for side = 1, 2 do
		ssSay.faces[side] = getElementEX(game, anchorLT, XYWH(0, 0, 80, 100), false, {
			colour1 = WHITE(),
			texture_blend = false,
			subtexture = SS_SAY_LAYOUT.MIRROR[side],
			nomouseevent = true
		});
		ssSay.smooth[side] = getElementEX(game, anchorLT, XYWH(0, 0, 80, 100), false, {
			colour1 = WHITE(),
			subtexture = SS_SAY_LAYOUT.MIRROR[side],
			nomouseevent = true
		});
	end;
end;

-- aw, ah: rozmiar calej tekstury; w, h: czesc zajeta przez twarz
function ssSay.setFace(side, tex, aw, ah, w, h, face)
	face = face or ssSay.faces[side];

	if SS_SAY_LAYOUT.MIRROR[side] then
		setTextureFromID(face, tex, aw, ah, aw, ah);
		setSubCoords(face, SUBCOORD(w, ah - h, -w, h));
	else
		setTextureFromID(face, tex, aw, ah, w, h);
	end;
end;

function ssSay.unitFace(unit)
	if unit == nil or unit <= 0 or OW_GET_UNIT_TEXTURE == nil then
		return nil;
	end;

	local ok, data = pcall(OW_GET_UNIT_TEXTURE, unit);

	if ok and type(data) == 'table' and type(data.TEXTURE) == 'number' and data.TEXTURE > 0 then
		return data.TEXTURE;
	end;

	return nil;
end;

-- wygladzona twarz mowiacego; false = nie da sie, zostaje zwykla
function ssSay.smoothFace(side, data)
	-- OGL_VER_30 w grze bywa puste mimo nowej karty, wiec odrzucamy tylko znana stara wersje
	local v = (type(OGL_VERSION) == 'table') and OGL_VERSION[1] or 0;

	if ssSay.noSmooth or fboclass == nil or v == 1 or v == 2 then
		return false;
	end;

	if ssSay.fbo == nil then
		ssSay.noSmooth = true;   -- gdyby cos ponizej padlo, wiecej nie probujemy
		-- przezroczysty, z filtrem liniowym
		local fbo = fboclass.make(80, 100, true, true, 0, false, 0);

		if fbo.ID == nil or fbo.ID == 0 or fbo.ID == '' then
			return false;
		end;

		fbo:setClearColour(0, 0, 0, 0, true);
		-- widoczny element w ukrytym rodzicu, tak jak robi to podglad skali w opcjach gry
		ssSay.sourceBox = getElementEX(nil, anchorLT, XYWH(0, 0, 0, 0), false, {});
		ssSay.source = getElementEX(ssSay.sourceBox, anchorLT, XYWH(0, 0, 80, 100), true, {
			colour1 = WHITE(),
			texture_blend = false,
			nomouseevent = true
		});
		ssSay.fbo = fbo;
		ssSay.noSmooth = false;
	end;

	setTextureFromID(ssSay.source, data.TEXID, data.TEX_AW, data.TEX_AH, data.TEX_W, data.TEX_H);

	ssSay.fbo:doBegin();
		OGL_BEGIN();
			OGL_GLENABLE(GL_BLEND);
				OGL_QUAD_BEGIN2D(80, 100);
					SGUI_DRAWELEMENT(ssSay.source.ID);
				OGL_QUAD_END2D();
			OGL_GLDISABLE(GL_BLEND);
		OGL_END();
	ssSay.fbo:doEnd();

	ssSay.setFace(side, ssSay.fbo:getTextureID(), 80, 100, 80, 100, ssSay.smooth[side]);
	return true;
end;

-- program shadera; false = nie da sie go uzyc
function ssSay.sharpShader()
	if ssSay.shader == nil then
		ssSay.shader = false;    -- gdyby cos ponizej padlo, wiecej nie probujemy

		local glsl = loadGLSL('soviet_face');
		local qs, sharp = glsl:getLocation('QS'), glsl:getLocation('SHARP');

		if qs ~= nil and qs >= 0 and sharp ~= nil and sharp >= 0 then
			ssSay.shader = { glsl = glsl, qs = qs, sharp = sharp };
		end;
	end;

	return ssSay.shader;
end;

-- twarz z tekstury 80x100 powiekszona do rozmiaru portretu na ekranie; false = nie da sie
function ssSay.sharpFace(side, tex)
	if ssSay.noSharp or fboclass == nil or loadGLSL == nil then
		return false;
	end;

	local shader = ssSay.sharpShader();

	if not shader then
		return false;
	end;

	local w, h = getWidth(ssSay.faces[side]), getHeight(ssSay.faces[side]);
	local fbo = ssSay.sharp[side];

	if fbo == nil then
		fbo = fboclass.make(w, h, true, true, 0, false, 0);
		ssSay.sharp[side] = fbo;
	else
		fbo:resize(w, h);
	end;

	if fbo.ID == nil or fbo.ID == 0 or fbo.ID == '' then
		ssSay.noSharp = true;
		return false;
	end;

	fbo:setClearColour(0, 0, 0, 0, false);
	fbo:doBegin();
		OGL_BEGIN();
			OGL_GLDISABLE(GL_BLEND);
			OGL_QUAD_BEGIN2D(w, h);
				OGL_ACTIVE_TEXTURE(GL_TEXTURE0);
				OGL_TEXTURE_BINDID(tex);
				shader.glsl:use();
				shader.glsl:setUniform4F(shader.qs, 0, 0, w, h);
				shader.glsl:setUniform1F(shader.sharp, SS_SAY_LAYOUT.SHARP);
				OGL_DRAW_ARRAYS(GL_TRIANGLES, 0, 6);
			OGL_QUAD_END2D();
		OGL_END();
	fbo:doEnd();

	ssSay.setFace(side, fbo:getTextureID(), w, h, w, h, ssSay.smooth[side]);
	return true;
end;

-- jak pcall, ale blad wylacza dana metode na stale
function ssSay.try(flag, func, side, arg)
	local ok, done = pcall(func, side, arg);

	if not ok then
		ssSay[flag] = true;
		return false;
	end;

	return done;
end;

-- czy portret ma na ekranie rozmiar oryginalu
function ssSay.isNative(side)
	return getWidth(ssSay.faces[side]) == 80 and getHeight(ssSay.faces[side]) == 100;
end;

function ssSay.drawFace(side)
	local L, slot, face, data = SS_SAY_LAYOUT, ssSay.slots[side], ssSay.faces[side], ssSay.data;
	local speaks = (data ~= nil) and (ssSay.last == side);
	local shown, smooth = false, false;

	if slot.key ~= nil and ssSay.silence < L.HIDE then
		if speaks and ssSay.live and (data.TEXID or 0) > 0 then
			ssSay.setFace(side, data.TEXID, data.TEX_AW, data.TEX_AH, data.TEX_W, data.TEX_H);
			shown = true;

			if not ssSay.isNative(side) then
				smooth = ssSay.try('noSmooth', ssSay.smoothFace, side, data);

				if smooth then
					ssSay.try('noSharp', ssSay.sharpFace, side, ssSay.fbo:getTextureID());
				end;
			end;
		else
			-- co klatke od nowa: gra kasuje te teksture razem z jednostka
			local tex = ssSay.unitFace(slot.unit);

			if tex ~= nil then
				ssSay.setFace(side, tex, 80, 100, 80, 100);
				shown = true;

				if not ssSay.isNative(side) then
					smooth = ssSay.try('noSharp', ssSay.sharpFace, side, tex);
				end;
			end;
		end;
	end;

	if shown then
		local c = L.DIM;

		if speaks or (ssSay.last == side and data == nil and ssSay.silence < L.HOLD) then
			c = L.BRIGHT;
		end;

		setColour1(face, RGB(c, c, c));
		setColour1(ssSay.smooth[side], RGB(c, c, c));
	end;

	setVisible(face, shown);
	setVisible(ssSay.smooth[side], smooth);
end;

-- od razu, bez czekania na nastepna klatke
function ssSay.drawFaces()
	if ssSay.film then
		ssSay.drawFace(1);
		ssSay.drawFace(2);
	end;
end;

-- ---------------------------------------------------------------- wejscie i wyjscie z filmu

-- nowe okno dialogow: na czas filmu pod dolna krawedz ekranu
function ssSay.enterModern()
	if game.say == nil or game.say.CURRENT_SIZE == nil or game.say.base == nil then
		return;
	end;

	local size = game.say.CURRENT_SIZE;

	ssSay.modern = { size = size, y = size.BASE_Y };
	size.BASE_Y = ScrHeight + 100;
	setY(game.say.base, size.BASE_Y);
end;

function ssSay.leaveModern()
	local m = ssSay.modern;

	if m == nil then
		return;
	end;

	m.size.BASE_Y = m.y;
	ssSay.modern = nil;
	setY(game.say.base, game.say.CURRENT_SIZE.BASE_Y);
end;

function ssSay.usesModern()
	return game.say ~= nil and game.say.legacyBin ~= nil and not game.say.USE_Legacy;
end;

function ssSay.enter()
	local x, say = game.xicht, game.xicht.say;

	ssSay.build();
	ssSay.old = { x = getX(x), y = getY(x), sayX = getX(say), sayY = getY(say) };

	-- przy nowym oknie gra trzyma stary napis w ukrytym koszu
	if ssSay.usesModern() then
		setParent(say, game);
	end;

	sgui_set(say.ID, PROP_FONT_NAME, ssSay.font());
	sgui_set(say.ID, PROP_HALIGN, ALIGN_MIDDLE);

	-- wlasny portret gry poza ekran; ukryc sie go nie da, bo gra pokazuje go co klatke
	setXY(x, -2000, -2000);
	ssSay.enterModern();

	-- pas filmu nie moze zaslonic portretow ani tekstu
	sgui_bringtofront(ssSay.faces[1].ID);
	sgui_bringtofront(ssSay.faces[2].ID);
	sgui_bringtofront(ssSay.smooth[1].ID);
	sgui_bringtofront(ssSay.smooth[2].ID);
	sgui_bringtofront(say.ID);

	ssSay.resetSlots();
	ssSay.silence = 0;
	ssSay.film = true;

	if ssSay.data ~= nil then
		ssSay.speak(ssSay.data);
	end;
end;

function ssSay.leave()
	if not ssSay.film then
		return;
	end;

	local x, say, old = game.xicht, game.xicht.say, ssSay.old;

	setVisible(ssSay.faces[1], false);
	setVisible(ssSay.faces[2], false);
	setVisible(ssSay.smooth[1], false);
	setVisible(ssSay.smooth[2], false);
	setXY(x, old.x, old.y);
	setXY(say, old.sayX, old.sayY);
	sgui_set(say.ID, PROP_FONT_NAME, Tahoma_13);
	sgui_set(say.ID, PROP_HALIGN, ALIGN_LEFT);

	if ssSay.usesModern() then
		setParent(say, game.say.legacyBin);
	end;

	ssSay.leaveModern();
	ssSay.resetSlots();
	ssSay.film = false;
end;

-- ---------------------------------------------------------------- rozmieszczenie

-- tekst sam zmienia rozmiar, wiec liczone na biezaco
function ssSay.place()
	local L = SS_SAY_LAYOUT;
	local say = game.xicht.say;
	local bar = getY(game.filmbottom);
	local room = getHeight(game.filmbottom) - 2 * L.TOP;
	local scale = math.min(L.SCALE, room / 100);
	local w, h = math.floor(80 * scale), math.floor(100 * scale);

	-- gra liczy wysokosc napisu dopiero przy rysowaniu, wiec bez tego bylaby z poprzedniej kwestii
	sgui_autosizecheck(say.ID);

	local textW, textH = getWidth(say), getHeight(say);
	local y = math.floor(bar + L.TOP);     -- pelny piksel, inaczej portret sie rozmywa

	-- stala gorna krawedz: polozenie nie zalezy od dlugosci tekstu, wiec nic nie skacze
	local textY = y;

	-- portrety w stalym miejscu: liczone od najszerszego tekstu, nie od biezacego
	local half = math.max(550, textW) / 2 + L.GAP;
	local left = math.max(4, ScrWidth / 2 - half - w);

	-- bardzo dlugi tekst: wyzej, zeby nie uciekl za dol ekranu
	textY = math.min(textY, ScrHeight - L.BOTTOM - textH);

	local right = ScrWidth - left - w;

	setXYWHV(ssSay.faces[1], math.floor(left), y, w, h);
	setXYWHV(ssSay.smooth[1], math.floor(left), y, w, h);
	setXYWHV(ssSay.faces[2], math.floor(right), y, w, h);
	setXYWHV(ssSay.smooth[2], math.floor(right), y, w, h);
	setXY(say, math.floor((ScrWidth - textW) / 2), math.floor(textY));
end;

function ssSay.tick(frametime)
	local film = ssWin.inGame()
		and getVisible(game.filmbottom)
		and getHeight(game.filmbottom) >= SS_SAY_LAYOUT.MIN_BAR;

	-- odczyt z gs.ini raz na film, nie co klatke
	if not film then
		ssSay.enabled = nil;
	elseif ssSay.enabled == nil then
		ssSay.enabled = SS_SETTING('portraits');
	end;

	if not film or not ssSay.enabled then
		ssSay.leave();
		return;
	end;

	if not ssSay.film then
		ssSay.enter();
	elseif ssSay.modern ~= nil and ssSay.modern.size ~= game.say.CURRENT_SIZE then
		-- w trakcie filmu zmieniono w opcjach rozmiar dialogow
		ssSay.leaveModern();
		ssSay.enterModern();
	end;

	if ssSay.data == nil then
		ssSay.silence = ssSay.silence + frametime;
	end;

	ssSay.place();
	ssSay.drawFaces();
end;

if SS_SAY_OLD_UPDATE == nil then
	SS_SAY_OLD_UPDATE = FROMOW_XICHT_UPDATE;

	function FROMOW_XICHT_UPDATE(DATA)
		if SS_SAY_OLD_UPDATE ~= nil then
			SS_SAY_OLD_UPDATE(DATA);
		end;

		ssSay.update(DATA);
	end;
end;

if SS_SAY_OLD_SAY == nil then
	SS_SAY_OLD_SAY = FROMOW_XICHT_SAY;

	function FROMOW_XICHT_SAY(TEXT)
		if SS_SAY_OLD_SAY ~= nil then
			SS_SAY_OLD_SAY(TEXT);
		end;

		-- gra maluje klatke przed tickiem Lua: ustawiamy napis juz teraz, zeby pierwsza kwestia
		-- scenki nie mignela w zwyklym miejscu
		ssSay.freeze();
		ssSay.tick(0);
	end;
end;

if SS_SAY_OLD_FILMS == nil then
	SS_SAY_OLD_FILMS = FROMOW_SHOWFILMS;

	function FROMOW_SHOWFILMS(VIS)
		if SS_SAY_OLD_FILMS ~= nil then
			SS_SAY_OLD_FILMS(VIS);
		end;

		ssSay.tick(0);
	end;
end;

ssWin.onLeave(function() ssSay.data = nil; ssSay.hidden = {}; ssSay.mute = nil; ssSay.muted = false; end);
regTickCallback('ssSay.tick(%frametime)');
