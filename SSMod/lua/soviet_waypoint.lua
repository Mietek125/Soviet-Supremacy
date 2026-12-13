--[[
	Sowiecka Supremacja - waypoint fabryki (issue #28)
	Przeniesione z Sand of Siberia (lua/sos_waypoint.lua + fragment lua/sos_ingame.lua, autor: Serpent).

	Przycisk "GoToParking" (IT_TARGETABLESAIL 256, CommButtons.dat) -> SAIL
	Soviet_SetFactoryWaypoint (Libraries/Soviet_WeaponsLogic.src), ktory przez ToLua wola
	resetFactoryWaypoint() / setFactoryWaypointXY(SIDE, ID, X, Y).
	Gdy gracz zaznaczy fabryke, nad punktem zbiorki rysuje sie znacznik
	Interface/SGUI/waypoint/FactoryWaypoint<SIDE>.png.
]]--

FACTORY_WAYPOINTS = {};
FACTORY_ACTIVE_WAYPOINT = {
	ID = 0,
	UNIT_ID = 0,
	X = 0,
	Y = 0
};

SS_SELECTED_UNIT = nil;

function displayFactoryWaypointXY(SIDE, UNIT_ID, X, Y)
	if FACTORY_ACTIVE_WAYPOINT.X ~= X or FACTORY_ACTIVE_WAYPOINT.Y ~= Y then
		clearFactoryWaypoint();

		local hex = OW_HEXTOSCREEN(X, Y);

		gamewindow.overlay.waypoint = getElementEX(
			gamewindow.overlay,
			anchorNone,
			XYWH(hex.X - 15, hex.Y - 12, 30, 24),
			true,
			{
				texture = 'SGUI/waypoint/FactoryWaypoint' .. SIDE .. '.png'
			}
		);

		FACTORY_ACTIVE_WAYPOINT = {
			ID = gamewindow.overlay.waypoint.ID,
			UNIT_ID = UNIT_ID,
			X = X,
			Y = Y
		};
	end;
end;

function clearFactoryWaypoint()
	if FACTORY_ACTIVE_WAYPOINT.ID > 0 then
		sgui_delete(FACTORY_ACTIVE_WAYPOINT.ID);

		FACTORY_ACTIVE_WAYPOINT = {
			ID = 0,
			UNIT_ID = 0,
			X = 0,
			Y = 0
		};
	end;
end;

function setFactoryWaypointXY(SIDE, ID, X, Y)
	ID = tonumber(ID);

	FACTORY_WAYPOINTS[ID] = {
		tonumber(SIDE),
		ID,
		tonumber(X),
		tonumber(Y)
	};
end;

function resetFactoryWaypoint()
	FACTORY_WAYPOINTS = {};
end;

-- zapamietanie zaznaczonej jednostki (panel informacyjny)
SS_OLD_FROMOW_INFOPANEL_UPDATE = FROMOW_INFOPANEL_UPDATE;

function FROMOW_INFOPANEL_UPDATE(DATA)
	if SS_OLD_FROMOW_INFOPANEL_UPDATE ~= nil then
		SS_OLD_FROMOW_INFOPANEL_UPDATE(DATA);
	end;

	SS_SELECTED_UNIT = DATA;
end;

-- co klatke: pokaz/ukryj znacznik waypointu zaznaczonej fabryki
function ssWaypointOnTick(FRAMETIME)
	if SS_OLD_GAMEWINDOW_ONTICK ~= nil then
		SS_OLD_GAMEWINDOW_ONTICK(FRAMETIME);
	end;

	if not getVisible(game) then
		return;
	end;

	if SS_SELECTED_UNIT == nil then
		clearFactoryWaypoint();
		return;
	end;

	local selectedUnitID = tonumber(SS_SELECTED_UNIT.ID) or 0;
	local unitKindID = tonumber(SS_SELECTED_UNIT.KIND);
	local unitSide = tonumber(SS_SELECTED_UNIT.SIDE);
	local side = getvalue(OWV_MYSIDE);

	-- KIND 3 = fabryka
	if selectedUnitID > 0 and unitKindID == 3 and FACTORY_WAYPOINTS[selectedUnitID] ~= nil
		and (side == 9 or side == unitSide)
		and (FACTORY_ACTIVE_WAYPOINT.UNIT_ID == 0 or FACTORY_ACTIVE_WAYPOINT.UNIT_ID == selectedUnitID) then
		local point = FACTORY_WAYPOINTS[selectedUnitID];
		displayFactoryWaypointXY(point[1], point[2], point[3], point[4]);
	else
		clearFactoryWaypoint();
	end;
end;

if (gamewindow ~= nil) and (gamewindow.overlay ~= nil) then
	SS_OLD_GAMEWINDOW_ONTICK = gamewindow.overlay.onTick;
	gamewindow.overlay.onTick = ssWaypointOnTick;
end;
