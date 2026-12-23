--[[
	Sowiecka Supremacja - w tym modzie zawsze dziala klasyczne menu gry.

	Ten plik zastepuje lua/interface_switch.lua z gry (Patch3.owp). Oryginal czyta wybor gracza
	(owar.ini, UseClassicGUI) i tylko przy "klasycznym" dolacza classicMenu/classic_init. Tutaj
	klasyczne menu jest dolaczane zawsze, a wyboru gracza nie czytamy ani nie zapisujemy,
	wiec podstawowa gra i inne mody zostaja przy swoim interfejsie. Bez zmian w .exe.

	Gra dolacza ten plik tuz przed mod.lua, dlatego pliki soviet_* widza juz gotowe klasyczne menu.
	Klasyczne menu jest brane z gry (nie ma kopii w modzie), wiec aktualizuje sie razem z nia.
]]--

INTERFACE_NONE = -1;
INTERFACE_MODERN = 0;
INTERFACE_CLASSIC = 1;

if IS_EDITOR then
	-- edytor map nie pokazuje menu: zostaje tak, jak w grze
	function setIsClassic(VALUE)
		OW_set(SETTING_USECLASSICGUI, VALUE);
		sgui_debug(0);
	end;

	if OW_get(SETTING_USECLASSICGUI) == INTERFACE_NONE then
		include('firstStart');
	elseif OW_get(SETTING_USECLASSICGUI) == INTERFACE_CLASSIC then
		include('classicMenu/classic_init');
	end;
else
	-- przelacznik interfejsu z opcji nic nie robi; jego miejsce w klasycznych opcjach
	-- zajmuje przycisk "Dodatki moda" (soviet_settings.lua)
	function setIsClassic(VALUE)
	end;

	include('classicMenu/classic_init');

	-- logo moda ma inne proporcje (1320x182) niz logo gry, wiec bez tego byloby splaszczone
	setXYWH(classic_logo, XYWH(LayoutWidth / 2 - 290, 64, 580, 80));
end;
