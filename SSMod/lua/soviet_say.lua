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
	piksele (twarze milczacych sa filtrowane liniowo). Przerysowujemy ja co klatke do bufora
	z filtrem liniowym (ssSay.smoothFace) i pokazujemy bufor nad zwyklym portretem. Bufor jest
	przezroczysty: gdyby karta go nie narysowala, widac zwykly portret.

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

function ssSay.drawFace(side)
	local L, slot, face, data = SS_SAY_LAYOUT, ssSay.slots[side], ssSay.faces[side], ssSay.data;
	local speaks = (data ~= nil) and (ssSay.last == side);
	local shown, smooth = false, false;

	if slot.key ~= nil and ssSay.silence < L.HIDE then
		if speaks and ssSay.live and (data.TEXID or 0) > 0 then
			ssSay.setFace(side, data.TEXID, data.TEX_AW, data.TEX_AH, data.TEX_W, data.TEX_H);
			shown = true;

			local ok, done = pcall(ssSay.smoothFace, side, data);

			if ok then
				smooth = done;
			else
				ssSay.noSmooth = true;
			end;
		else
			-- co klatke od nowa: gra kasuje te teksture razem z jednostka
			local tex = ssSay.unitFace(slot.unit);

			if tex ~= nil then
				ssSay.setFace(side, tex, 80, 100, 80, 100);
				shown = true;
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
	local y = bar + L.TOP;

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
