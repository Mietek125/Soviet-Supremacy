--[[
	Sowiecka Supremacja - grupy 1-9 z numerkami nad jednostkami (issue #28)
	Przeniesione z Sand of Siberia (fragment lua/sos_ingame.lua, autor: Serpent).

	Silnik wola FROMOW_GROUPFORMED po utworzeniu grupy (Ctrl+1..9),
	a LFC_GET_UNITPANEL_ICONS przy rysowaniu jednostki - zwracamy numer ikony grupy
	(14 + numer grupy; 24 = jednostka w kilku grupach).
	Po wczytaniu mapy SAIL (Soviet_MapStart) czysci te tablice.
]]--

LFC_UNITS_GROUPS = {{}, {}, {}, {}, {}, {}, {}, {}, {}, {}};
LFC_UNITS_CUSTOM_ICON = {};

function FROMOW_GROUPFORMED(GROUPID, COUNT, ARRAY)
	LFC_UNITS_GROUPS[GROUPID + 1] = ARRAY;
end;

function LFC_GET_UNITPANEL_ICONS_CALLBACK(UNIT, LICON, RICON)
	if (#LFC_UNITS_CUSTOM_ICON == 0 and #LFC_UNITS_GROUPS == 0) then
		return LICON, RICON;
	end;

	local ID = tonumber(UNIT.ID);
	local customIcon = -1;
	local groupIcon = -1;

	for i = 1, #LFC_UNITS_GROUPS do
		if LFC_UNITS_GROUPS[i] ~= nil then
			for j = 1, #LFC_UNITS_GROUPS[i] do
				if (ID == LFC_UNITS_GROUPS[i][j]) then
					if groupIcon > -1 then
						groupIcon = 24; -- w kilku grupach
						break;
					end;

					groupIcon = i + 13;
				end;
			end;
		end;
	end;

	for i = 1, #LFC_UNITS_CUSTOM_ICON do
		if (ID == LFC_UNITS_CUSTOM_ICON[i][1]) then
			customIcon = LFC_UNITS_CUSTOM_ICON[i][2];
			break;
		end;
	end;

	return LICON, RICON, customIcon, groupIcon;
end;

OW_LFC_ADD(LFC_GET_UNITPANEL_ICONS, LFC_GET_UNITPANEL_ICONS_CALLBACK, nil);
