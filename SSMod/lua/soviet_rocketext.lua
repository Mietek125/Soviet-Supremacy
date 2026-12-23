--[[
	Sowiecka Supremacja - wykrywanie amerykanskich dobudowek rakietowych drugiego poziomu (budynek 105).
	SAIL (Soviet_WeaponsLogic.src) zna tylko rodzaj budynku, taki sam na obu poziomach, wiec podaje tu numery
	jednostek, a Lua odsyla te, ktore sa budynkiem 105. Dziala dla dobudowek postawionych od razu na mapie.
]]--

SS_ROCKETEXT_LEVEL2 = 105;
SS_ROCKETEXT_CMD    = 186; -- Soviet_InterfaceCustomCommand (Soviet_Interface.src)

function ssRocketExtCheck(list)
	for _, id in ipairs(list) do
		local info = OW_GET_UNIT_INFO(id);
		if (info ~= nil) and (info.BUILDINGID == SS_ROCKETEXT_LEVEL2) then
			OW_CUSTOM_COMMAND(SS_ROCKETEXT_CMD, id, 0, 0, 0);
		end;
	end;
end;
