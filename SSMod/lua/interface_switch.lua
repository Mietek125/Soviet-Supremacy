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

--[[
	Okienko "pobierz nowszego patcha".

	Wymagana wersja gry jest tylko w jednym miejscu: Req_Ver w Mods/SSMod.ini.
	Gdy gra jest starsza, okienko zaslania menu zaraz po wejsciu w moda. Zostaja dwa przyciski:
	strona z patchami i wyjscie z gry. Dane moda (GameInit) gra czyta dopiero przy wczytywaniu
	misji, wiec okienko zdazy sie pokazac takze wtedy, gdy stara wersja ich nie rozumie.

	Silnik nie umie otworzyc dowolnego adresu. OW_UPDATE_WEBSITE otwiera https://update.owsupport.com,
	a link do galezi Experimental jest na tej stronie. Teksty: loci 15700-15702.
]]--
ssVersion = { dialog = nil };

-- '3.0.16.373_OGL (Steam)' -> { 3, 0, 16, 373 }
function ssVersion.numbers(text)
	local list = {};

	for number in string.gmatch(tostring(text or ''), '%d+') do
		if #list < 4 then
			list[#list + 1] = tonumber(number);
		end;
	end;

	return list;
end;

function ssVersion.isOlder(current, required)
	local a, b = ssVersion.numbers(current), ssVersion.numbers(required);

	-- nieczytelna wersja: lepiej wpuscic gracza niz zablokowac moda przez pomylke
	if #a == 0 or #b == 0 then
		return false;
	end;

	for i = 1, 4 do
		local x, y = a[i] or 0, b[i] or 0;

		if x ~= y then
			return x < y;
		end;
	end;

	return false;
end;

function ssVersion.check()
	local current = getvalue(OWV_VERSION);
	local required = type(MOD_DATA) == 'table' and MOD_DATA.Req_Ver or nil;

	if getCustomDialog == nil or not ssVersion.isOlder(current, required) then
		return;
	end;

	ssVersion.dialog = getCustomDialog({
		COUNT = 2,
		QUESTION = loc_format(15700, { current, required }),
		LIST = {
			{ NAME = loc(15701), CALLBACK = 'ssVersion.download();' },
			{ NAME = loc(15702), CALLBACK = 'exit();' }
		},
		INSTANT = 1
	});
end;

-- kazdy przycisk chowa okienko, wiec po otwarciu strony pokazujemy je z powrotem
function ssVersion.download()
	setVisible(ssVersion.dialog, true);

	if OW_UPDATE_WEBSITE ~= nil then
		OW_UPDATE_WEBSITE();
	end;
end;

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

	-- Klasyczne menu gry samo pokazuje przy zbyt starej wersji okienko z jednym przyciskiem (wyjscie).
	-- Na czas wczytania classic_menu chowamy przed nim Req_Ver, bo mod ma wlasne (ssVersion nizej).
	local gameInclude = include;

	include = function(...)
		local hide = select(1, ...) == 'classicMenu/classic_menu' and type(MOD_DATA) == 'table';
		local required = hide and MOD_DATA.Req_Ver or nil;

		if hide then
			MOD_DATA.Req_Ver = nil;
		end;

		gameInclude(...);

		if hide then
			MOD_DATA.Req_Ver = required;
		end;
	end;

	include('classicMenu/classic_init');
	include = gameInclude;

	ssVersion.check();

	-- logo moda ma inne proporcje (1320x182) niz logo gry, wiec bez tego byloby splaszczone
	setXYWH(classic_logo, XYWH(LayoutWidth / 2 - 290, 64, 580, 80));
end;
