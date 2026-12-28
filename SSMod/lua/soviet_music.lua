--[[
	Komendy konsoli: muzyka i sigma.

	Czesci pliku (kolejnosc ma znaczenie):
	  1. music
	  2. sigma
]]--

-- ######################################################################
-- 1. music
-- ######################################################################

--[[
	Sowiecka Supremacja - komenda konsolowa do pomijania utworu muzycznego.

	Muzyke w misji gra silnik (Ugamesound.MusicTick): losuje utwor z music.txt
	wg strony (music_nat) i klasy (music_class / wybor automatyczny).
	Lua nie ma funkcji "nastepny utwor", wiec komenda wylacza muzyke
	(OW_FORCEMUSICDISABLE(true)) i po chwili wlacza ja z powrotem
	(OW_FORCEMUSICDISABLE(false)) - silnik startuje wtedy od nowa i losuje
	utwor z biezacej klasy. Losowanie moze trafic ten sam utwor.

	Konsola:
	  muzyka next   (albo: music next, muzyka nastepny)
]]--

SS_MUSIC_RESTART_DELAY = 0.5;

ssMusic = {};

local function ssMusicLoc(id, fallback)
	if loc ~= nil then
		local t = loc(id);

		if t ~= nil and t ~= '' then
			return t;
		end;
	end;

	return fallback;
end;

local function ssMusicPrint(text)
	if OW_CONSOLE_CALL_CALLBACK ~= nil then
		OW_CONSOLE_CALL_CALLBACK(0, text);
	end;
end;

-- pomija biezacy utwor; zwraca false, gdy silnik nie ma potrzebnej funkcji
function ssMusic.next()
	if OW_FORCEMUSICDISABLE == nil then
		return false;
	end;

	OW_FORCEMUSICDISABLE(true);

	if timer ~= nil and timer.single ~= nil then
		timer:single(SS_MUSIC_RESTART_DELAY, 'OW_FORCEMUSICDISABLE(false);');
	else
		OW_FORCEMUSICDISABLE(false);
	end;

	return true;
end;

ssMusicConsole = {};

function ssMusicConsole:muzyka(PARAMETERS)
	local cmd = PARAMETERS[1] and string.lower(PARAMETERS[1]) or '';

	if cmd == 'next' or cmd == 'nastepny' or cmd == 'skip' then
		if ssMusic.next() then
			ssMusicPrint(ssMusicLoc(15400, 'Music: next track.'));
		else
			ssMusicPrint(ssMusicLoc(15401, 'Music: cannot switch the track.'));
		end;

		return;
	end;

	ssMusicPrint(ssMusicLoc(15402, 'Usage: muzyka next'));
end;

if OW_CONSOLE_ADD_COMMAND ~= nil then
	local help = ssMusicLoc(15402, 'Usage: muzyka next');

	OW_CONSOLE_ADD_COMMAND('muzyka', ssMusicConsole.muzyka, ssMusicConsole, help);
	OW_CONSOLE_ADD_COMMAND('music', ssMusicConsole.muzyka, ssMusicConsole, help);
end;

-- ######################################################################
-- 2. sigma
-- ######################################################################

--[[
	Sowiecka Supremacja - komenda konsolowa "sigma": mem na caly ekran (animacja z podpisem, muzyka).
	Dziala w menu i w misji. W misji gra stoi, dopoki okno jest otwarte.
	Zamyka klikniecie albo Esc; potem wraca zwykla muzyka.

	Pliki:
	  Interface/SGUI/sigma/sigma.png   klatki animacji w jednym obrazie, wierszami od lewej
	                                   gornej; bez niego widac szary placeholder.png
	  Sound/Hudba/sigma.wav            muzyka (moze byc tez sigma.ogg; mp3 silnik nie czyta)
	Po podmianie obrazka popraw IMG_W, IMG_H, COLS, FRAMES i FPS (zwykly obrazek: COLS = FRAMES = 1).

	Teksty: 15410 podpis (tylko przy CAPTION = true; w obecnej animacji podpis jest narysowany),
	15411 opis komendy, 15412 brak pliku z muzyka, 15413 jak zamknac.
]]--

SS_SIGMA = {
	IMG_W = 297, IMG_H = 585,           -- rozmiar jednej klatki w pikselach
	COLS = 13, FRAMES = 83, FPS = 20,   -- klatek w wierszu, wszystkich, na sekunde
	CAPTION = false,                    -- podpis pod obrazkiem
	MAX_W = 0.8, MAX_H = 0.8,           -- ile ekranu moze zajac obrazek
	GAP = 16, TEXT_H = 32, HINT_H = 20,
	IMAGE = 'SGUI/sigma/sigma.png',
	NO_IMAGE = 'SGUI/sigma/placeholder.png',
	MUSIC = { 'Hudba/sigma.ogg', 'Hudba/sigma.wav' }
};

ssSigma = { active = false, sound = nil, panel = nil, image = nil, clock = 0, frame = 0 };

-- frame liczone od 0
function ssSigma.showFrame(frame)
	local S = SS_SIGMA;

	ssSigma.frame = frame;
	setSubCoords(ssSigma.image, SUBCOORD((frame % S.COLS) * S.IMG_W, math.floor(frame / S.COLS) * S.IMG_H, S.IMG_W, S.IMG_H));
end;

function ssSigma.tick(frametime)
	if not ssSigma.active then
		return;
	end;

	ssSigma.clock = ssSigma.clock + (tonumber(frametime) or 0);

	local frame = math.floor(ssSigma.clock * SS_SIGMA.FPS) % SS_SIGMA.FRAMES;

	if frame ~= ssSigma.frame then
		ssSigma.showFrame(frame);
	end;
end;

-- pierwszy plik, ktory da sie wczytac; OAL_LOAD zwraca -1, gdy pliku nie ma
function ssSigma.play()
	if OW_OAL_LOAD == nil then
		return false;
	end;

	for _, file in ipairs(SS_SIGMA.MUSIC) do
		local id = OW_OAL_LOAD(file, true, true, '', VOLUME_MUSIC);

		if id ~= nil and tonumber(id) ~= -1 then
			ssSigma.sound = id;
			OW_OAL_PLAY(id);
			return true;
		end;
	end;

	return false;
end;

function ssSigma.create()
	local S = SS_SIGMA;
	local textH = S.CAPTION and S.TEXT_H or 0;
	local below = S.GAP + textH + S.HINT_H;
	local scale = math.min(ScrWidth * S.MAX_W / S.IMG_W, ScrHeight * S.MAX_H / S.IMG_H);
	local w, h = math.floor(S.IMG_W * scale), math.floor(S.IMG_H * scale);
	local x, y = math.floor((ScrWidth - w) / 2), math.floor((ScrHeight - h - below) / 2);

	ssSigma.panel = getElementEX(nil, anchorLT, XYWH(0, 0, ScrWidth, ScrHeight), true, {
		colour1 = RGB(0, 0, 0),
		callback_mouseclick = 'ssSigma.close();'
	});

	ssSigma.image = getElementEX(ssSigma.panel, anchorLT, XYWH(x, y, w, h), true, {
		colour1 = WHITE(),
		texture = S.IMAGE,
		texture_fallback = S.NO_IMAGE,
		subtexture = true,
		nomouseevent = true
	});
	ssSigma.clock = 0;
	ssSigma.showFrame(0);

	if S.CAPTION then
		getLabelEX(ssSigma.panel, anchorLT, XYWH(0, y + h + S.GAP, ScrWidth, S.TEXT_H), Trebuchet_20, loc(15410), {
			nomouseevent = true,
			font_colour = WHITE(),
			text_halign = ALIGN_MIDDLE
		});
	end;

	getLabelEX(ssSigma.panel, anchorLT, XYWH(0, y + h + S.GAP + textH, ScrWidth, S.HINT_H), Tahoma_13, loc(15413), {
		nomouseevent = true,
		font_colour = RGB(120, 120, 120),
		text_halign = ALIGN_MIDDLE
	});

	sgui_bringtofront(ssSigma.panel.ID);
end;

-- konsola lezy nad oknami, wiec ja chowamy
function ssSigma.hideConsole()
	if owconsole == nil or not getVisible(owconsole) then
		return;
	end;

	clearFocus();
	setVisible(owconsole, false);

	if OW_SET_CONSOLE_IGNORE_KEYBOARD ~= nil then
		OW_SET_CONSOLE_IGNORE_KEYBOARD(false);
	end;
end;

function ssSigma.open()
	if ssSigma.active then
		return;
	end;

	ssSigma.active = true;
	ssSigma.hideConsole();
	ssSigma.create();

	if ssWin.inGame() then
		ssWin.pause('sigma');
	end;

	if ssSigma.play() then
		OW_FORCEMUSICDISABLE(true);
	else
		OW_CONSOLE_CALL_CALLBACK(0, loc(15412));
	end;
end;

function ssSigma.close()
	if not ssSigma.active then
		return;
	end;

	ssSigma.active = false;

	if ssSigma.sound ~= nil then
		OW_OAL_STOP(ssSigma.sound);
		OW_OAL_FREE(ssSigma.sound);
		ssSigma.sound = nil;
		OW_FORCEMUSICDISABLE(false);
	end;

	ssWin.resume('sigma');
	sgui_delete(ssSigma.panel.ID);
	ssSigma.panel = nil;
	ssSigma.image = nil;
end;

ssWin.onLeave(ssSigma.close);
regTickCallback('ssSigma.tick(%frametime)');

if (FROMSGUI_KEYDOWN ~= nil) and (SS_SIGMA_OLD_KEYDOWN == nil) then
	SS_SIGMA_OLD_KEYDOWN = FROMSGUI_KEYDOWN;

	function FROMSGUI_KEYDOWN(KEY)
		if ssSigma.active then
			if KEY == 27 then   -- Esc
				ssSigma.close();
			end;
			return;
		end;

		return SS_SIGMA_OLD_KEYDOWN(KEY);
	end;
end;

ssSigmaConsole = {};

function ssSigmaConsole:sigma()
	ssSigma.open();
end;

if OW_CONSOLE_ADD_COMMAND ~= nil then
	OW_CONSOLE_ADD_COMMAND('sigma', ssSigmaConsole.sigma, ssSigmaConsole, loc(15411));
end;
