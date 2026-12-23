--[[
	Sowiecka Supremacja - swiatla na mapie: lampy ze snopem i poswiaty (np. nad zlozem EON).
	Rysowane na mapie dodawaniem koloru (rozjasniaja to, co pod nimi), nie rzucaja cieni.
	Najlepiej wygladaja na ciemnych mapach.

	SAIL (Libraries/Soviet_Interface.src), kazda funkcja Add... zwraca numer swiatla:
	  lampa := AddLamp(x, y, dokadX, dokadY);     latarnia ze snopem w strone drugiego heksu
	  p := AddEonGlow(x, y);                      zielona poswiata
	  p := AddGlow(x, y, 255, 120, 40, 200);      kolor RGB i szerokosc w pikselach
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
function ssLights_Sync(power, list)
	if gamewindow == nil or gamewindow.overlay == nil then
		return;
	end;

	local seen = {};

	ssLights.power = power / 100;

	for _, d in ipairs(list) do
		local id = d[1];
		local key = table.concat(d, ',');

		seen[id] = true;

		if ssLights.items[id] ~= nil and ssLights.items[id].key ~= key then
			ssLights.delete(id);
		end;

		if ssLights.items[id] == nil then
			ssLights.items[id] = { data = d, key = key, phase = id * 1.7, burst = 0 };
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
			else
				local wave = (math.sin(ssLights.clock * L.SHIMMER_SPEED + item.phase) + 1) / 2;
				local p = ssLights.power * (1 - L.SHIMMER_DEPTH * wave) * (1 + L.BURST_GAIN * item.burst / L.BURST_TIME);

				item.burst = math.max(0, item.burst - dt);
				ssLights.paint(item.pool, L.GLOW_POWER * p, d[5], d[6], d[7]);
			end;
		end;
	end;
end;

ssWin.onLeave(ssLights.clear);
regTickCallback('ssLights.tick(%frametime)');
