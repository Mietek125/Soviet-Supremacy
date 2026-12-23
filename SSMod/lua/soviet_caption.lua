--[[
	Sowiecka Supremacja - napis filmowy: miejsce i godzina, litera po literze,
	w lewym dolnym rogu nad dolnym pasem filmu (bez filmu: nad interfejsem).

	SAIL (Libraries/Soviet_Interface.src):
	  ShowCaption(15580, 6, 30);          miejsce (numer tekstu) i "Godzina 06:30"
	  ShowCaptionText(15580, 15581);      dwa dowolne teksty (drugi moze byc 0)

	Pierwowzor: RHM (caption.lua, autor: Gelwe).
]]--

SS_CAPTION_LAYOUT = {
	X = 60, GAP = 40, W = 1000,        -- GAP = odstep od dolnego pasa
	H1 = 30, H2 = 24,
	NO_FILM = 220,                      -- wysokosc interfejsu, gdy nie ma pasow filmu
	CHAR = 0.045, PAUSE = 0.4,          -- sekundy na litere, przerwa miedzy wierszami
	HOLD = 4.5, FADE = 1.5
};
SS_CAPTION_TIME = 15555;                -- "Godzina"

ssCaption = { active = false, clock = 0, c1 = {}, c2 = {} };

-- dzieli tekst UTF-8 na litery (polskie znaki maja po dwa bajty)
function ssCaption.split(text)
	local chars = {};

	for c in string.gmatch(text, '[%z\1-\127\192-\255][\128-\191]*') do
		chars[#chars + 1] = c;
	end;

	return chars;
end;

function ssCaption.typed(chars, n)
	return table.concat(chars, '', 1, math.max(0, math.min(#chars, n)));
end;

function ssCaption.create()
	local L = SS_CAPTION_LAYOUT;

	ssCaption.line1 = getLabelEX(game, anchorLT, XYWH(L.X, 0, L.W, L.H1), Trebuchet_20, '', {
		nomouseevent = true,
		shadowtext = true,
		font_colour = RGB(235, 232, 220)
	});
	ssCaption.line2 = getLabelEX(game, anchorLT, XYWH(L.X, 0, L.W, L.H2), Tahoma_16B, '', {
		nomouseevent = true,
		shadowtext = true,
		font_colour = RGB(190, 196, 205)
	});
end;

function ssCaption.hide()
	ssCaption.active = false;

	if ssCaption.line1 ~= nil then
		setVisible(ssCaption.line1, false);
		setVisible(ssCaption.line2, false);
	end;
end;

-- wolane z SAIL; hour < 0 = drugi wiersz z numeru tekstu second
function ssCaption_Show(first, second, hour, minute)
	if game == nil then
		return;
	end;

	if ssCaption.line1 == nil then
		ssCaption.create();
	end;

	local L = SS_CAPTION_LAYOUT;
	local text1, text2 = '', '';

	if first > 0 then
		text1 = loc(first);
	end;

	if hour >= 0 then
		text2 = string.format('%s %02d:%02d', loc(SS_CAPTION_TIME), hour % 24, minute % 60);
	elseif second > 0 then
		text2 = loc(second);
	end;

	ssCaption.c1 = ssCaption.split(text1);
	ssCaption.c2 = ssCaption.split(text2);

	local bottom = ScrHeight - L.NO_FILM;

	if game.filmbottom ~= nil and getVisible(game.filmbottom) then
		bottom = getY(game.filmbottom);
	end;

	bottom = bottom - L.GAP;

	setXY(ssCaption.line2, L.X, bottom - L.H2);
	setXY(ssCaption.line1, L.X, bottom - L.H2 - L.H1);

	for _, line in ipairs({ ssCaption.line1, ssCaption.line2 }) do
		setText(line, '');
		setAlpha(line, 255);
		setVisible(line, true);
		sgui_bringtofront(line.ID);
	end;

	ssCaption.clock = 0;
	ssCaption.active = true;
end;

function ssCaption.tick(frametime)
	if not ssCaption.active then
		return;
	end;

	local L = SS_CAPTION_LAYOUT;
	local start2 = 0;

	ssCaption.clock = ssCaption.clock + (tonumber(frametime) or 0);

	if #ssCaption.c1 > 0 then
		start2 = #ssCaption.c1 * L.CHAR + L.PAUSE;
	end;

	setText(ssCaption.line1, ssCaption.typed(ssCaption.c1, math.floor(ssCaption.clock / L.CHAR)));
	setText(ssCaption.line2, ssCaption.typed(ssCaption.c2, math.floor((ssCaption.clock - start2) / L.CHAR)));

	local over = ssCaption.clock - (start2 + #ssCaption.c2 * L.CHAR + L.HOLD);

	if over >= L.FADE then
		ssCaption.hide();
	elseif over > 0 then
		local alpha = math.floor(255 * (1 - over / L.FADE));

		setAlpha(ssCaption.line1, alpha);
		setAlpha(ssCaption.line2, alpha);
	end;
end;

ssWin.onLeave(ssCaption.hide);
regTickCallback('ssCaption.tick(%frametime)');
