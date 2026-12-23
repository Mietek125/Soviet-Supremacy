--[[
	Sowiecka Supremacja - ekran wczytywania misji na caly ekran (FullHD i wiecej).

	Wzor: rhm/lua/InGame/game_loading.lua (Gulwe). Bez zmian w .exe i bez zmian w misjach.

	Oryginal pokazuje obraz 1024x768 na srodku czarnego ekranu. Tutaj obraz, ramki i napisy sa
	powiekszane razem. Ramki (linia i polprzezroczyste tlo) rysuje ten plik, nie obraz.
	Pozycje tekstow (piksele obrazu 1024x768) sa w Loading_SidePos (interface.lua gry).

	Grafiki: Interface/LoadImgs/1024, 1920 i 2560 (1024x768, 1920x1440, 2560x1920),
	byle w proporcjach 4:3. Nowe obrazy robi sie BEZ ramek (Tools/LoadingScreenEditor).
	Starym obrazom z ramkami to nie szkodzi: ramki z Lua leza dokladnie na narysowanych.
]]--

-- false = obraz zachowuje proporcje 4:3 (po bokach czarne tlo, takie samo jak na grafikach)
-- true  = obraz rozciagniety na cala szerokosc, jak w RHM (mapa robi sie szersza)
SS_LOADING_STRETCH = false;

-- OBRAZY: Interface/LoadImgs/<folder>/<nazwa>.tga, foldery od najmniejszych (H = wysokosc obrazu).
-- Brany jest najmniejszy obraz nie mniejszy niz wyswietlany. Nazwa moze miec jezyk: RU02_PL.tga
-- przy polskiej grze, RU02_EN.tga przy kazdej innej. Bez jezyka (RU01.tga) = obraz dla wszystkich.
-- W 1024 zawsze zostawiac tez plik bez jezyka: o niego pyta sama gra
SS_LOADING_SIZES = {
	{ Folder = '1024', H = 768 },
	{ Folder = '1920', H = 1440 },
	{ Folder = '2560', H = 1920 },
};

-- RAMKI. false = nie rysuj ramek
SS_LOADING_FRAMES     = true;
SS_LOADING_FRAME_LINE = RGB(38, 127, 0);        -- kolor linii (taki sam jak na starych obrazach)
SS_LOADING_FRAME_BACK = RGBA(6, 20, 8, 170);    -- tlo pod tekstem; ostatnia liczba: 0 = brak, 255 = pelne
SS_LOADING_FRAME_SIZE = 1;                      -- grubosc linii na obrazie 1024x768, rosnie z ekranem

-- polozenie ramek na obrazie 1024x768, razem z linia. Klucz = strona (2 = Rosjanie);
-- strona bez wpisu nie ma ramek z Lua (obrazy z podstawowej gry maja narysowane wlasne)
SS_LOADING_FRAME_POS = {
	[2] = { Top = XYWH(27, 29, 413, 92), Brief = XYWH(47, 572, 223, 177) },
};

local BASE_W = 1024;
local BASE_H = 768;

ssLoading = ssLoading or { side = 2, top = false, brief = false };

-- czcionki .DFF maja rozmiar po pierwszym sredniku; inne zostaja bez zmian
function ssLoading.font(name, scale)
	local size = string.match(name, '%.[dD][fF][fF];([%d%.]+)');
	if size == nil then
		return name;
	end;
	return (string.gsub(name, ';[%d%.]+', string.format(';%.3f', tonumber(size) * scale), 1));
end;

-- ramki powstaja raz i sa dziecmi obrazu, wiec znikaja razem z ekranem wczytywania
function ssLoading.createFrames()
	if ssLoading.topFrame ~= nil then
		return;
	end;

	local function create()
		return getElementEX(loading.img, anchorLT, XYWH(0, 0, 10, 10), false, {
			colour1 = SS_LOADING_FRAME_BACK,
			nomouseevent = true,
		});
	end;

	ssLoading.topFrame = create();
	ssLoading.briefFrame = create();
end;

-- ustawia ramke i zwraca jej lewy gorny rog; nil = ramki ma nie byc
function ssLoading.placeFrame(frame, r, kx, ky, show)
	if not show then
		setVisible(frame, false);
		return nil;
	end;

	-- linia jest rysowana na zewnatrz elementu, dlatego element jest mniejszy o jej grubosc
	local line = math.max(1, math.floor(SS_LOADING_FRAME_SIZE * math.min(kx, ky) + 0.5));
	local x1, y1 = math.floor(r.X * kx + 0.5), math.floor(r.Y * ky + 0.5);
	local x2, y2 = math.floor((r.X + r.W) * kx + 0.5), math.floor((r.Y + r.H) * ky + 0.5);

	setXYWH(frame, XYWH(x1 + line, y1 + line, x2 - x1 - 2 * line, y2 - y1 - 2 * line));
	setColour1(frame, SS_LOADING_FRAME_BACK);
	setBorder(frame, BORDER_TYPE_OUTER, line, SS_LOADING_FRAME_LINE);
	setVisible(frame, true);

	return { frame = frame, X = x1 + line, Y = y1 + line };
end;

function ssLoading.layout()
	local sw, sh = ScrWidth, ScrHeight;
	if sw < BASE_W or sh < BASE_H then
		-- maly ekran: zostaje uklad gry, bez ramek z Lua
		if ssLoading.topFrame ~= nil then
			setVisible(ssLoading.topFrame, false);
			setVisible(ssLoading.briefFrame, false);
			setParent(loading_name, loading.img);
			setParent(loading_coord, loading.img);
			setParent(loading_brief, loading.img);
		end;
		return;
	end;

	local kx, ky = sw / BASE_W, sh / BASE_H;
	local k = math.min(kx, ky);
	if not SS_LOADING_STRETCH then
		kx, ky = k, k;
	end;

	local function put(el, r)
		setXYWH(el, XYWH(math.floor(r.X * kx + 0.5), math.floor(r.Y * ky + 0.5),
		                 math.floor(r.W * kx + 0.5), math.floor(r.H * ky + 0.5)));
	end;

	-- tekst w ramce jest jej dzieckiem (zawsze nad tlem), wiec jego pozycja liczy sie od rogu ramki
	local function putIn(el, r, corner)
		if corner == nil then
			setParent(el, loading.img);
			put(el, r);
			return;
		end;

		setParent(el, corner.frame);
		setXYWH(el, XYWH(math.floor(r.X * kx + 0.5) - corner.X, math.floor(r.Y * ky + 0.5) - corner.Y,
		                 math.floor(r.W * kx + 0.5), math.floor(r.H * ky + 0.5)));
	end;

	-- najpierw obraz: napisy sa do niego zakotwiczone i ruszaja sie razem z nim
	local w, h = math.floor(BASE_W * kx + 0.5), math.floor(BASE_H * ky + 0.5);
	setXYWH(loading.img, XYWH(math.floor((sw - w) / 2), math.floor((sh - h) / 2), w, h));

	local pos = Loading_SidePos[ssLoading.side] or Loading_SidePos[2];
	local frames = SS_LOADING_FRAME_POS[ssLoading.side];
	local show = SS_LOADING_FRAMES and frames ~= nil and not getvalue(OWV_MULTIPLAYER);
	local top, brief;

	ssLoading.createFrames();
	if frames ~= nil then
		-- bez tekstu nie ma ramki
		top = ssLoading.placeFrame(ssLoading.topFrame, frames.Top, kx, ky, show and ssLoading.top);
		brief = ssLoading.placeFrame(ssLoading.briefFrame, frames.Brief, kx, ky, show and ssLoading.brief);
	else
		setVisible(ssLoading.topFrame, false);
		setVisible(ssLoading.briefFrame, false);
	end;

	putIn(loading_name, pos.Name, top);
	putIn(loading_coord, pos.Coord, top);
	putIn(loading_brief, pos.Brief, brief);
	put(loading_text, XYWH(0, 696, BASE_W, 30));
	put(loading_phase, XYWH(0, 726, BASE_W, 20));
	put(loading.textName, XYWH(0, 10, BASE_W, 30));
	put(loading.textGameType, XYWH(0, 40, BASE_W, 30));

	setFontName(loading_name, ssLoading.font(Trebuchet_20, k));
	setFontName(loading_coord, ssLoading.font(Trebuchet_20, k));
	setFontName(loading_brief, ssLoading.font(Tahoma_13, k));
	setFontName(loading_text, ssLoading.font(Tahoma_30B, k));
	setFontName(loading_phase, ssLoading.font(Trebuchet_20, k));
end;

-- pliki .tga z folderu moda, nazwy malymi literami
function ssLoading.fileSet(folder)
	local set = {};
	local list = OW_FILELIST('Interface/LoadImgs/' .. folder, 'tga');
	if type(list) == 'table' then
		for _, file in pairs(list) do
			set[string.lower(tostring(file))] = true;
		end;
	end;
	return set;
end;

-- zamienia LoadImgs/1024/X na obraz w jezyku gry i w rozmiarze pasujacym do ekranu.
-- Kolejnosc: X_PL albo X_EN, potem X bez jezyka, na koncu drugi jezyk; kazdy w najlepszym rozmiarze
function ssLoading.pickImage(filename)
	local path = string.gsub(tostring(filename), '\\', '/');
	local start, name = string.match(path, '^(.-[lL][oO][aA][dD][iI][mM][gG][sS]/)1024/([^/]+)$');
	if name == nil then
		return filename;
	end;
	name = string.gsub(name, '%.%w+$', '');

	local h = BASE_H * math.min(ScrWidth / BASE_W, ScrHeight / BASE_H);
	if SS_LOADING_STRETCH then
		h = ScrHeight;
	end;

	local suffixes = { '_EN', '', '_PL' };
	if string.upper(tostring(getvalue(OWV_LANG))) == 'POL' then
		suffixes = { '_PL', '', '_EN' };
	end;

	local sets = {};
	for i, size in ipairs(SS_LOADING_SIZES) do
		sets[i] = ssLoading.fileSet(size.Folder);
	end;

	for _, suffix in ipairs(suffixes) do
		local result;
		for i, size in ipairs(SS_LOADING_SIZES) do
			if sets[i][string.lower(name .. suffix .. '.tga')] then
				result = start .. size.Folder .. '/' .. name .. suffix .. '.tga';
				if size.H >= h then
					break;
				end;
			end;
		end;
		if result ~= nil then
			return result;
		end;
	end;
	return filename;
end;

if SS_LOADING_OLD_TEXT == nil then
	SS_LOADING_OLD_TEXT  = FROMOW_SETLOADINGTEXT;
	SS_LOADING_OLD_IMAGE = FROMOW_SETLOADIMAGE;
end;

function FROMOW_SETLOADINGTEXT(Side, Name, Coord, Brief)
	SS_LOADING_OLD_TEXT(Side, Name, Coord, Brief);
	ssLoading.side = Side;
	ssLoading.top = (Name or '') ~= '' or (Coord or '') ~= '';
	ssLoading.brief = (Brief or '') ~= '';
	ssLoading.layout();
end;

function FROMOW_SETLOADIMAGE(filename)
	ssLoading.layout();
	SS_LOADING_OLD_IMAGE(ssLoading.pickImage(filename));
end;
