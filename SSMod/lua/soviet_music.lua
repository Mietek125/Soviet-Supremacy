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
