--[[
	Sowiecka Supremacja - kolorowe znaczki min

	Silnik (OwarOGL_SGUI.exe) rysuje kazda mine jednym z dwoch znaczkow
	(Misc/loga/logo_mina, logo_mina_remote), bez wzgledu na rodzaj miny.
	Ten plik dorysowuje nad mina kolorowa animacje jej rodzaju, przykrywajac
	czerwony znaczek silnika (ten sam ksztalt i punkt zaczepienia).

	Liste min prowadzi SAIL (Libraries/Soviet_WeaponsLogic.src, Soviet_SyncMineMarkers)
	i przekazuje ja przez ToLua('setMineMarkers({...})').
	Wpis: {X, Y, RODZAJ, STRONA, {strony, ktore wykryly mine}}

	Klatki: Interface/SGUI/Mines/<rodzaj>_00..15.png (25x29, punkt zaczepienia 12,16),
	przerobione z Misc/loga/logo_mina_<rodzaj>.gma.
]]--

SS_MINE_TYPES = {
	[1] = 'auto',        -- mina postawiona przez pojazd-miner (fioletowa)
	[2] = 'pollution',   -- mina skazajaca 231 (zielona)
	[3] = 'slowness',    -- mina spowalniajaca 232 (zolta)
	[4] = 'sophorific',  -- mina usypiajaca 233 (niebieska)
	[5] = 'teleport'     -- mina teleportujaca 230 (turkusowa)
};

SS_MINE_FRAMES     = 16;
SS_MINE_FRAME_TIME = 0.06;  -- sekundy na klatke
SS_MINE_W          = 25;
SS_MINE_H          = 29;
SS_MINE_ANCHOR_X   = 12;
SS_MINE_ANCHOR_Y   = 16;
SS_MINE_DX         = 0;     -- korekta polozenia, gdyby znaczek nie pokrywal sie ze znaczkiem silnika
SS_MINE_DY         = 0;

SS_MINE_MARKERS = {};       -- klucz 'x_y' -> {X, Y, T, SIDE, REV, EL}
SS_MINE_FRAME   = 0;
SS_MINE_TIME    = 0;

function mineMarkerTexture(T, FRAME)
	return 'SGUI/Mines/' .. SS_MINE_TYPES[T] .. '_' .. string.format('%02d', FRAME) .. '.png';
end;

function mineMarkerVisible(M)
	local side = getvalue(OWV_MYSIDE);

	if side == 9 or M.SIDE == 0 or side == M.SIDE then
		return true;
	end;

	for _, s in ipairs(M.REV) do
		if s == side then
			return true;
		end;
	end;

	return false;
end;

function deleteMineMarker(KEY)
	local m = SS_MINE_MARKERS[KEY];

	if m ~= nil and m.EL ~= nil then
		sgui_delete(m.EL.ID);
	end;

	SS_MINE_MARKERS[KEY] = nil;
end;

function updateMineMarker(M)
	if not mineMarkerVisible(M) then
		if M.EL ~= nil then
			setVisible(M.EL, false);
		end;

		return;
	end;

	if M.EL == nil then
		local hex = OW_HEXTOSCREEN(M.X, M.Y);

		M.EL = getElementEX(
			gamewindow.overlay,
			anchorNone,
			XYWH(hex.X - SS_MINE_ANCHOR_X + SS_MINE_DX, hex.Y - SS_MINE_ANCHOR_Y + SS_MINE_DY, SS_MINE_W, SS_MINE_H),
			true,
			{
				nomouseevent = true,
				texture = mineMarkerTexture(M.T, SS_MINE_FRAME)
			}
		);
	else
		setVisible(M.EL, true);
	end;
end;

-- wolane z SAIL: pelna lista min, ktore maja kolorowy znaczek
function setMineMarkers(LIST)
	if gamewindow == nil or gamewindow.overlay == nil then
		return;
	end;

	local seen = {};

	for _, v in ipairs(LIST) do
		local x, y, t = tonumber(v[1]), tonumber(v[2]), tonumber(v[3]);

		if SS_MINE_TYPES[t] ~= nil then
			local key = x .. '_' .. y;
			local m = SS_MINE_MARKERS[key];

			seen[key] = true;

			if m ~= nil and m.T ~= t then
				deleteMineMarker(key);
				m = nil;
			end;

			if m == nil then
				m = {X = x, Y = y, T = t};
				SS_MINE_MARKERS[key] = m;
			end;

			m.SIDE = tonumber(v[4]) or 0;
			m.REV = v[5] or {};
		end;
	end;

	for key, _ in pairs(SS_MINE_MARKERS) do
		if not seen[key] then
			deleteMineMarker(key);
		end;
	end;

	for _, m in pairs(SS_MINE_MARKERS) do
		updateMineMarker(m);
	end;
end;

function clearMineMarkers()
	for key, _ in pairs(SS_MINE_MARKERS) do
		deleteMineMarker(key);
	end;
end;

-- co klatke: animacja znaczkow
function ssMinesOnTick(FRAMETIME)
	if SS_OLD_MINES_ONTICK ~= nil then
		SS_OLD_MINES_ONTICK(FRAMETIME);
	end;

	if next(SS_MINE_MARKERS) == nil then
		return;
	end;

	local dt = tonumber(FRAMETIME) or 0;

	if dt > 1 then
		dt = dt / 1000; -- na wypadek, gdyby silnik podawal milisekundy
	end;

	SS_MINE_TIME = SS_MINE_TIME + dt;

	if SS_MINE_TIME < SS_MINE_FRAME_TIME then
		return;
	end;

	SS_MINE_TIME = 0;
	SS_MINE_FRAME = (SS_MINE_FRAME + 1) % SS_MINE_FRAMES;

	for _, m in pairs(SS_MINE_MARKERS) do
		if m.EL ~= nil and getVisible(m.EL) then
			setTexture(m.EL, mineMarkerTexture(m.T, SS_MINE_FRAME));
		end;
	end;
end;

if (gamewindow ~= nil) and (gamewindow.overlay ~= nil) then
	SS_OLD_MINES_ONTICK = gamewindow.overlay.onTick;
	gamewindow.overlay.onTick = ssMinesOnTick;
end;
