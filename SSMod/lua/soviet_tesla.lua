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
