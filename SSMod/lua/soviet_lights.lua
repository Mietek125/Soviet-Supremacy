--[[
	Swiatla na mapie i Wieza Tesli.

	Czesci pliku (kolejnosc ma znaczenie):
	  1. lights
	  2. tesla
]]--

-- ######################################################################
-- 1. lights
-- ######################################################################

--[[
	Sowiecka Supremacja - swiatla na mapie: lampy ze snopem i poswiaty (np. nad zlozem EON).
	Rysowane na mapie dodawaniem koloru (rozjasniaja to, co pod nimi), nie rzucaja cieni.
	Najlepiej wygladaja na ciemnych mapach.

	SAIL (Libraries/Soviet_Interface.src), kazda funkcja Add... zwraca numer swiatla:
	  lampa := AddLamp(x, y, dokadX, dokadY);     latarnia ze snopem w strone drugiego heksu
	  p := AddEonGlow(x, y);                      zielona poswiata
	  p := AddGlow(x, y, 255, 120, 40, 200);      kolor RGB i szerokosc w pikselach
	  p := AddUnitGlow(jednostka, 90, 255, 140, 120);  poswiata, ktora idzie razem z jednostka
	  p := AddSoftGlow(x, y, 90, 255, 110, 30);        lagodna poswiata budynku, na ziemi i na nim; ostatnie = wysokosc
	  GlowBurst(p);                               rozblysk poswiaty (2 s)
	  RemoveLight(numer);  SetLightsPower(50);    moc wszystkich swiatel w procentach

	Swiatla nie znaja mgly wojny: widac je takze na nieodkrytym terenie.

	Grafika: Interface/SGUI/Lights (lampbeam_00..15.png 256x256 co 22,5 stopnia od prawej
	strony ekranu w dol, lightglow.png, glowpool.png), na czarnym tle, bo czern niczego
	nie rozjasnia.
	Pierwowzor: RHM (lamps.lua, eonglow.lua, autor: Gelwe); grafika narysowana od nowa.
]]--

SS_LIGHTS = {
	BEAM_SIZE = 256, BEAM_RISE = 4, BEAM_POWER = 0.45,
	BULB_SIZE = 22, BULB_POWER = 0.85,
	HALO_SIZE = 90, HALO_POWER = 0.2,
	POLE_W = 3, POLE_H = 30,
	LAMP = { 255, 205, 140 },
	FLICKER_SPEED = 7, FLICKER_DEPTH = 0.05,
	GLOW_POWER = 0.35, GLOW_RATIO = 0.6,       -- wysokosc poswiaty = szerokosc * RATIO
	SHIMMER_SPEED = 0.9, SHIMMER_DEPTH = 0.15,
	BURST_TIME = 2, BURST_GAIN = 1.5,
	UNIT_POOL = 0.6, UNIT_BODY = 0.5,          -- poswiata na jednostce: na ziemi i na postaci
	SOFT_GROUND = 230, SOFT_GROUND_POWER = 0.22,   -- lagodna poswiata budynku: szerokosc i moc na ziemi
	SOFT_BODY = 110,   SOFT_BODY_POWER = 0.32,     -- i na samym budynku
	SOFT_SPEED = 1.2,  SOFT_DEPTH = 0.12,          -- powolne falowanie: jedna fala ok. 5 s, jasnosc spada najwyzej o 12%
	UNIT_RISE = 16, UNIT_FOLLOW = 7,           -- wysokosc nad heksem i szybkosc doganiania jednostki
	REFRESH = 0.04                              -- co ile sekund odswiezac jasnosc
};

ssLights = { items = {}, power = 1, clock = 0, wait = 0 };

function ssLights.layer(texture)
	local e = getElementEX(gamewindow.overlay, anchorNone, XYWH(0, 0, 1, 1), false, {
		nomouseevent = true,
		texture = texture,
		colour1 = RGB(0, 0, 0)
	});

	set_BlendFunc(e.ID, 1, 1);   -- GL_ONE, GL_ONE: dodawanie koloru
	return e;
end;

function ssLights.put(e, cx, cy, w, h)
	setXYWHV(e, math.floor(cx - w / 2), math.floor(cy - h / 2), w, h);
	setVisible(e, true);
end;

-- numer obrazka snopa dla kierunku na ekranie (os Y mapy jest splaszczona do 0,6)
function ssLights.direction(from, to)
	local angle = math.atan2((to.Y - from.Y) / 0.6, to.X - from.X);

	return math.floor(angle / (math.pi / 8) + 0.5) % 16;
end;

-- tworzy elementy swiatla; false, gdy silnik nie zna jeszcze pozycji heksu
function ssLights.build(item)
	local L, d = SS_LIGHTS, item.data;
	local at = OW_HEXTOSCREEN(d[3], d[4]);

	if at == nil then
		return false;
	end;

	if d[2] == 1 then
		local to = OW_HEXTOSCREEN(d[5], d[6]);

		if to == nil then
			return false;
		end;

		local pole = getElementEX(gamewindow.overlay, anchorNone, XYWH(0, 0, L.POLE_W, L.POLE_H), false, {
			nomouseevent = true,
			colour1 = RGB(38, 38, 44)
		});

		item.beam = ssLights.layer(string.format('SGUI/Lights/lampbeam_%02d.png', ssLights.direction(at, to)));
		item.halo = ssLights.layer('SGUI/Lights/lightglow.png');
		item.bulb = ssLights.layer('SGUI/Lights/lightglow.png');
		item.elements = { pole, item.beam, item.halo, item.bulb };

		ssLights.put(pole, at.X, at.Y - L.POLE_H / 2, L.POLE_W, L.POLE_H);
		ssLights.put(item.beam, at.X, at.Y - L.BEAM_RISE, L.BEAM_SIZE, L.BEAM_SIZE);
		ssLights.put(item.halo, at.X, at.Y, L.HALO_SIZE, L.HALO_SIZE);
		ssLights.put(item.bulb, at.X, at.Y - L.POLE_H, L.BULB_SIZE, L.BULB_SIZE);
	elseif d[2] == 3 then
		item.pool = ssLights.layer('SGUI/Lights/glowpool.png');
		item.body = ssLights.layer('SGUI/Lights/lightglow.png');
		item.elements = { item.pool, item.body };
		item.cx, item.cy = at.X, at.Y;
	elseif d[2] == 4 then
		item.pool = ssLights.layer('SGUI/Lights/glowpool.png');
		item.body = ssLights.layer('SGUI/Lights/lightglow.png');
		item.elements = { item.pool, item.body };
		ssLights.put(item.pool, at.X, at.Y, L.SOFT_GROUND, math.floor(L.SOFT_GROUND * L.GLOW_RATIO));
		ssLights.put(item.body, at.X, at.Y - d[8], L.SOFT_BODY, L.SOFT_BODY);
	else
		item.pool = ssLights.layer('SGUI/Lights/glowpool.png');
		item.elements = { item.pool };
		ssLights.put(item.pool, at.X, at.Y, d[8], math.floor(d[8] * L.GLOW_RATIO));
	end;

	return true;
end;

function ssLights.delete(id)
	local item = ssLights.items[id];

	if item ~= nil and item.elements ~= nil then
		for _, e in ipairs(item.elements) do
			sgui_delete(e.ID);
		end;
	end;

	ssLights.items[id] = nil;
end;

function ssLights.clear()
	for id, _ in pairs(ssLights.items) do
		ssLights.delete(id);
	end;
end;

-- wolane z SAIL co sekunde: moc w procentach i pelna lista swiatel
--   lampa    {numer, 1, x, y, dokadX, dokadY}
--   poswiata {numer, 2, x, y, r, g, b, szerokosc}
--   lagodna poswiata budynku {numer, 4, x, y, r, g, b, wysokosc}
--   poswiata na jednostce {numer, 3, x, y, r, g, b, szerokosc}, x i y zmieniaja sie w ruchu
function ssLights_Sync(power, list)
	if gamewindow == nil or gamewindow.overlay == nil then
		return;
	end;

	local seen = {};

	ssLights.power = power / 100;

	for _, d in ipairs(list) do
		local id = d[1];
		local key = table.concat(d, ',');

		-- ruch jednostki nie tworzy swiatla od nowa
		if d[2] == 3 then
			key = table.concat({ d[1], d[2], d[5], d[6], d[7], d[8] }, ',');
		end;

		seen[id] = true;

		if ssLights.items[id] ~= nil and ssLights.items[id].key ~= key then
			ssLights.delete(id);
		end;

		if ssLights.items[id] == nil then
			ssLights.items[id] = { data = d, key = key, phase = id * 1.7, burst = 0 };
		else
			ssLights.items[id].data = d;
		end;
	end;

	for id, _ in pairs(ssLights.items) do
		if not seen[id] then
			ssLights.delete(id);
		end;
	end;
end;

function ssLights_Burst(id)
	if ssLights.items[id] ~= nil then
		ssLights.items[id].burst = SS_LIGHTS.BURST_TIME;
	end;
end;

-- poswiata na jednostce plynnie dogania heks, na ktorym jednostka stoi
function ssLights.follow(item, dt)
	local L, d = SS_LIGHTS, item.data;
	local at = OW_HEXTOSCREEN(d[3], d[4]);

	if at ~= nil then
		local k = math.min(1, dt * L.UNIT_FOLLOW);

		item.cx = item.cx + (at.X - item.cx) * k;
		item.cy = item.cy + (at.Y - item.cy) * k;
	end;

	ssLights.put(item.pool, item.cx, item.cy, d[8], math.floor(d[8] * L.GLOW_RATIO));
	ssLights.put(item.body, item.cx, item.cy - L.UNIT_RISE, math.floor(d[8] * 0.6), math.floor(d[8] * 0.6));
end;

function ssLights.paint(e, power, r, g, b)
	power = math.max(0, power);

	setColour1(e, RGB(
		math.min(255, math.floor(r * power)),
		math.min(255, math.floor(g * power)),
		math.min(255, math.floor(b * power))
	));
end;

function ssLights.tick(frametime)
	if next(ssLights.items) == nil then
		return;
	end;

	local L = SS_LIGHTS;
	local dt = tonumber(frametime) or 0;

	ssLights.clock = ssLights.clock + dt;
	ssLights.wait = ssLights.wait + dt;

	if ssLights.wait < L.REFRESH or not ssWin.inGame() then
		return;
	end;

	dt = ssLights.wait;
	ssLights.wait = 0;

	for _, item in pairs(ssLights.items) do
		if item.elements ~= nil or ssLights.build(item) then
			local d = item.data;

			if d[2] == 1 then
				local wave = (math.sin(ssLights.clock * L.FLICKER_SPEED + item.phase) + 1) / 2;
				local p = ssLights.power * (1 - L.FLICKER_DEPTH * wave);

				ssLights.paint(item.beam, L.BEAM_POWER * p, 255, 255, 255);   -- kolor snopa jest w obrazku
				ssLights.paint(item.halo, L.HALO_POWER * p, L.LAMP[1], L.LAMP[2], L.LAMP[3]);
				ssLights.paint(item.bulb, L.BULB_POWER * p, L.LAMP[1], L.LAMP[2], L.LAMP[3]);
			elseif d[2] == 4 then
				local wave = (math.sin(ssLights.clock * L.SOFT_SPEED + item.phase) + 1) / 2;
				local p = ssLights.power * (1 - L.SOFT_DEPTH * wave);

				ssLights.paint(item.pool, L.SOFT_GROUND_POWER * p, d[5], d[6], d[7]);
				ssLights.paint(item.body, L.SOFT_BODY_POWER * p, d[5], d[6], d[7]);
			else
				local wave = (math.sin(ssLights.clock * L.SHIMMER_SPEED + item.phase) + 1) / 2;
				local p = ssLights.power * (1 - L.SHIMMER_DEPTH * wave) * (1 + L.BURST_GAIN * item.burst / L.BURST_TIME);

				item.burst = math.max(0, item.burst - dt);

				if d[2] == 3 then
					ssLights.follow(item, dt);
					ssLights.paint(item.pool, L.UNIT_POOL * p, d[5], d[6], d[7]);
					ssLights.paint(item.body, L.UNIT_BODY * p, d[5], d[6], d[7]);
				else
					ssLights.paint(item.pool, L.GLOW_POWER * p, d[5], d[6], d[7]);
				end;
			end;
		end;
	end;
end;

ssWin.onLeave(ssLights.clear);
regTickCallback('ssLights.tick(%frametime)');

-- ######################################################################
-- 2. tesla
-- ######################################################################

--[[
	Sowiecka Supremacja - nazwa silnika Tesli i Wiezy Tesli w panelu jednostki

	Pojazd z silnikiem Tesli (4) jest w grze podmieniany na taki sam z silnikiem slonecznym (2),
	zob. Libraries/Soviet_TeslaPower.src, wiec panel pokazywalby "Silnik sloneczny".
	Rosjanie nie maja silnika slonecznego, wiec kazdy rosyjski pojazd z silnikiem 2 to pojazd Tesli.

	Wieza Tesli (budynek 123) ma rodzaj 27 jak elektrownia sloneczna, a nazwy gra bierze z rodzaju.
]]--

SS_TESLA_ENGINE_NAME = 6953; -- numer tekstu w Texts/LangPOL.wri i LangEng.wri
SS_TESLA_TOWER_NAME  = 6954;

function ssTeslaNames(DATA)
	if DATA == nil then
		return;
	end;

	-- czlowiek w pojezdzie: opis pojazdu jest w INSIDEUNIT
	ssTeslaNames(DATA.INSIDEUNIT);

	if DATA.TYP == 2 and tonumber(DATA.ENGINE) == 2 and tonumber(DATA.NATION) == 3 and DATA.INFO ~= nil then
		DATA.INFO[2] = loc(SS_TESLA_ENGINE_NAME);
	end;

	if DATA.TYP == 3 and tonumber(DATA.KIND) == 27 and tonumber(DATA.NATION) == 3 and DATA.INFO ~= nil then
		DATA.INFO[1] = loc(SS_TESLA_TOWER_NAME);
		DATA.KINDNAME = DATA.INFO[1];
	end;
end;

SS_TESLA_OLD_INFOPANEL_UPDATE = FROMOW_INFOPANEL_UPDATE;

function FROMOW_INFOPANEL_UPDATE(DATA)
	ssTeslaNames(DATA);

	if SS_TESLA_OLD_INFOPANEL_UPDATE ~= nil then
		SS_TESLA_OLD_INFOPANEL_UPDATE(DATA);
	end;
end;

-- ---------------------------------------------------------------------
-- MIGOCZACE SWIATLO przy ladowaniu: poswiata pod wieza, na jej glowicy i na pojezdzie.
-- Libraries/Soviet_TeslaPower.src (TeslaUpdateLights) wysyla co 18 tickow pelna liste ladowan
-- widocznych dla gracza: {wieza, x, y, strona, pojazd, x, y}, a pusta liste, gdy nic sie nie laduje.
-- Rysuje przez ssLights (soviet_lights.lua): te same obrazki, dodawanie koloru i moc z SetLightsPower.
-- ---------------------------------------------------------------------

SS_TESLA_LIGHT = {
	STYLE = 'mmamammmmammamamaaamammma', -- jasnosc kolejnych krokow: a = ciemno, m = pelna, z = ok. 2x (jak w Quake)
	STEP = 0.07,                         -- ile sekund trwa jedna litera
	MIN = 0.35,                          -- jasnosc przy literze a, zeby swiatlo nie gaslo calkiem
	GROUND_SIZE = 230, GROUND_POWER = 0.45,
	HEAD_SIZE = 110,   HEAD_POWER = 0.6, HEAD_RISE = 64,
	VEH_SIZE = 130,    VEH_POWER = 0.4,
	COLOURS = {                          -- strony 1-9, odcienie jak w wiazce (Tools/model-tesla/wiazka.py)
		{ 39, 111, 255 },
		{ 255, 255, 90 },
		{ 255, 45, 45 },
		{ 90, 255, 255 },
		{ 255, 183, 39 },
		{ 255, 90, 255 },
		{ 39, 255, 39 },
		{ 255, 255, 255 },
		{ 126, 0, 255 }
	}
};

ssTeslaLight = { items = {}, clock = 0, wait = 0 };

function ssTeslaLight.delete(key)
	local item = ssTeslaLight.items[key];

	if item ~= nil then
		for _, l in ipairs(item.layers) do
			sgui_delete(l.e.ID);
		end;
	end;

	ssTeslaLight.items[key] = nil;
end;

function ssTeslaLight.clear()
	for key, _ in pairs(ssTeslaLight.items) do
		ssTeslaLight.delete(key);
	end;
end;

function ssTeslaLight.add(key, side, layers)
	local item = { side = side, phase = math.random(0, 24), layers = {} };

	for i, l in ipairs(layers) do
		item.layers[i] = { e = ssLights.layer(l[1]), w = l[2], h = l[3], rise = l[4], power = l[5] };
	end;

	ssTeslaLight.items[key] = item;
	return item;
end;

function ssTeslaLight.move(item, x, y)
	if item.x == x and item.y == y then
		return;
	end;

	local at = OW_HEXTOSCREEN(x, y);

	if at == nil then
		return;
	end;

	item.x, item.y = x, y;

	for _, l in ipairs(item.layers) do
		ssLights.put(l.e, at.X, at.Y - l.rise, l.w, l.h);
	end;
end;

function ssTeslaLight_Sync(list)
	if gamewindow == nil or gamewindow.overlay == nil then
		return;
	end;

	local L, seen = SS_TESLA_LIGHT, {};

	for _, d in ipairs(list) do
		local tower, vehicle = 'w' .. d[1], 'p' .. d[5];

		seen[tower], seen[vehicle] = true, true;

		ssTeslaLight.move(ssTeslaLight.items[tower] or ssTeslaLight.add(tower, d[4], {
			{ 'SGUI/Lights/glowpool.png', L.GROUND_SIZE, math.floor(L.GROUND_SIZE * 0.6), 0, L.GROUND_POWER },
			{ 'SGUI/Lights/lightglow.png', L.HEAD_SIZE, L.HEAD_SIZE, L.HEAD_RISE, L.HEAD_POWER }
		}), d[2], d[3]);

		ssTeslaLight.move(ssTeslaLight.items[vehicle] or ssTeslaLight.add(vehicle, d[4], {
			{ 'SGUI/Lights/glowpool.png', L.VEH_SIZE, math.floor(L.VEH_SIZE * 0.6), 0, L.VEH_POWER }
		}), d[6], d[7]);
	end;

	for key, _ in pairs(ssTeslaLight.items) do
		if not seen[key] then
			ssTeslaLight.delete(key);
		end;
	end;
end;

function ssTeslaLight.tick(frametime)
	if next(ssTeslaLight.items) == nil then
		return;
	end;

	local L = SS_TESLA_LIGHT;
	local dt = tonumber(frametime) or 0;

	ssTeslaLight.clock = ssTeslaLight.clock + dt;
	ssTeslaLight.wait = ssTeslaLight.wait + dt;

	if ssTeslaLight.wait < 0.04 or not ssWin.inGame() then
		return;
	end;

	ssTeslaLight.wait = 0;

	local step = math.floor(ssTeslaLight.clock / L.STEP);

	for _, item in pairs(ssTeslaLight.items) do
		local n = (step + item.phase) % string.len(L.STYLE) + 1;
		local level = L.MIN + (1 - L.MIN) * (string.byte(L.STYLE, n) - 97) / 12;
		local c = L.COLOURS[item.side] or L.COLOURS[3];

		for _, l in ipairs(item.layers) do
			ssLights.paint(l.e, l.power * level * ssLights.power, c[1], c[2], c[3]);
		end;
	end;
end;

ssWin.onLeave(ssTeslaLight.clear);
regTickCallback('ssTeslaLight.tick(%frametime)');
