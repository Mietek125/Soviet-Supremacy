--[[
	Sowiecka Supremacja - licznik sekretow misji (gwiazdka i "1/3") w ramce obok zegara.
	Gwiazdka jest czerwona; po znalezieniu wszystkich gwiazdka i liczby robia sie zlote.

	Dane podaje SAIL (Libraries/Soviet_Functions.src):
	  SetSecretsTotal(3);  - na starcie misji, ile sekretow ma mapa (0 = bez licznika)
	  FoundSecret(1);      - gdy gracz znajdzie sekret nr 1 (ten sam numer liczy sie raz)
	Biblioteka wysyla co sekunde: ToLua('displaySecrets(znalezione, wszystkie);')
	(takze po wczytaniu zapisu, bo stan trzyma SAIL).

	Mozna wylaczyc w opcjach: lua/soviet_settings.lua, klucz 'secrets'.
	Teksty: 15531-15533 w Texts/LangPOL.wri i LangEng.wri.

	Grafika (Interface/SGUI), zrobiona z timer.png:
	  <Amer|Arab|Rus>/secrets.png       73x26, trzecie okienko ramki zegara; nachodzi
	                                    na prawy brzeg timer.png od piksela 97
	  <Amer|Arab|Rus>/secrets_alone.png 75x26, samodzielna ramka, gdy zegar jest wylaczony
	  secret_red.png, secret_gold.png   15x15
]]--

-- W = szerokosc, SHIFT = przesuniecie wzgledem zegara, X = poczatek okienka w grafice
SS_SECRETS_JOINT = { TEXTURE = 'secrets.png',       W = 73, SHIFT = 97, X = 5 };
SS_SECRETS_ALONE = { TEXTURE = 'secrets_alone.png', W = 75, SHIFT = 0,  X = 7 };

ssSecrets = { found = 0, total = 0 };

if (game ~= nil) and (game.ui ~= nil) and (game.ui.timer ~= nil) and (game.ui.secrets == nil) then
	game.ui.secrets = getElementEX(
		game.ui,
		anchorT,
		XYWH(getX(game.ui.timer) + SS_SECRETS_JOINT.SHIFT, 0, SS_SECRETS_JOINT.W, 26),
		false,
		{
			texture = ssPanelTexture(SS_SECRETS_JOINT.TEXTURE)
		}
	);

	game.ui.secrets.star = getElementEX(
		game.ui.secrets,
		anchorLT,
		XYWH(SS_SECRETS_JOINT.X + 2, 5, 15, 15),
		true,
		{
			texture = 'SGUI/secret_red.png',
			nomouseevent = true
		}
	);

	game.ui.secrets.label = getLabelEX(
		game.ui.secrets,
		anchorLT,
		XYWH(SS_SECRETS_JOINT.X + 17, 6, 39, 14),
		nil,
		'',
		{
			colour1 = WHITEA(),
			font_name = Tahoma_13B,
			border_colour = WHITEA(),
			font_colour = WHITE(),
			nomouseevent = true,
			scissor = true,
			text_halign = ALIGN_MIDDLE
		}
	);
end;

-- pokazuje / chowa licznik; przy zegarze jako trzecie okienko, bez zegara w osobnej ramce
function ssSecretsRefresh()
	if (game == nil) or (game.ui == nil) or (game.ui.secrets == nil) then
		return;
	end;

	local box = game.ui.secrets;
	local show = (ssSecrets.total > 0) and SS_SETTING('secrets');

	if show then
		local mode = SS_SECRETS_ALONE;

		if SS_SETTING('timer') then
			mode = SS_SECRETS_JOINT;
		end;

		setTexture(box, ssPanelTexture(mode.TEXTURE));
		setWidth(box, mode.W);
		setX(box, getX(game.ui.timer) + mode.SHIFT);
		setX(box.star, mode.X + 2);
		setX(box.label, mode.X + 17);

		local text = ssSecrets.found .. '/' .. ssSecrets.total;

		setText(box.label, text);
		setHint(box, loc(15533) .. ': ' .. text);

		if ssSecrets.found >= ssSecrets.total then
			setTexture(box.star, 'SGUI/secret_gold.png');
			setFontColour(box.label, RGB(255, 215, 0));
		else
			setTexture(box.star, 'SGUI/secret_red.png');
			setFontColour(box.label, WHITE());
		end;
	end;

	setVisible(box, show);
end;

-- wolane z SAIL (co sekunde)
function displaySecrets(found, total)
	ssSecrets.found = tonumber(found) or 0;
	ssSecrets.total = tonumber(total) or 0;
	ssSecretsRefresh();
end;
