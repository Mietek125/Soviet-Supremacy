--[[
	Sowiecka Supremacja - male symbole broni w alternatywnym interfejsie fabryki.

	Gra bierze symbol z numeru typu ataku (drugie pole ANIM w vehicles.txt):
	SGUI/vehComponents/weapons/icons/<numer>.png. Bronie obslugiwane przez Lua
	maja typ 32, stawiacz min 0, a mozdzierz dopisek ladunku (6+27) i takich
	obrazkow nie ma, wiec zamiast symbolu bylo widac N/A.
	Tu jest symbol dla kazdej takiej broni, wedlug jej SYMBOL z vehicles.txt.

	Zdjecia samych czesci (weapons/<ID>.png, chassis/<ID>.png) robi
	Vehicles/BLENDER/_inne/obrazki-fabryki/obrazki.py.
]]--

SS_WEAPON_ICONS = {
	['w-u-rocket']      = '4',   -- wyrzutnie rakiet, symbol jak w oryginale
	['w-a-rocket']      = '4',
	['w-r-rlaunch']     = '4',
	['w-r-rocket']      = '7',   -- dlugie rakiety
	['w-u-longrocket']  = '7',
	['w-r-lapser']      = '18',  -- spowalniacz i przyspieszacz czasu
	['w-a-sibflame']    = '10',  -- miotacz cieklego syberytu
	['n-r-crane']       = '14',  -- dzwigi
	['w-u-art']         = '2',   -- dziala
	['w-u-SiberiteGun'] = '2',
	['w-a-mortar']      = '6',   -- mozdzierz
	['n-a-mine']        = '13',  -- stawiacz min
};

if altFact and altFact.getWeaponIcon and not SS_OLD_getWeaponIcon then
	SS_OLD_getWeaponIcon = altFact.getWeaponIcon;

	function altFact.getWeaponIcon(DATA)
		return SS_WEAPON_ICONS[DATA.SYMBOL] or SS_OLD_getWeaponIcon(DATA);
	end;
end;
