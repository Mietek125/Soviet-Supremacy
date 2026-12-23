--[[
	Sowiecka Supremacja - nazwa silnika Tesli i Wiezy Tesli w panelu jednostki

	Pojazd z silnikiem Tesli (4) jest w grze podmieniany na taki sam z silnikiem slonecznym (2),
	zob. Libraries/Soviet_TeslaPower.src, wiec panel pokazywalby "Silnik sloneczny".
	Rosjanie nie maja silnika slonecznego, wiec kazdy rosyjski pojazd z silnikiem 2 to pojazd Tesli.

	Wieza Tesli (budynek 123) ma rodzaj 27 jak elektrownia sloneczna, a nazwy gra bierze z rodzaju.
]]--

SS_TESLA_ENGINE_NAME = 6953; -- numer tekstu w Texts/LangPOL.wri i LangEng.wri
SS_TESLA_TOWER_NAME  = 6954;

function ssTeslaNames(DATA)
	if DATA == nil then
		return;
	end;

	-- czlowiek w pojezdzie: opis pojazdu jest w INSIDEUNIT
	ssTeslaNames(DATA.INSIDEUNIT);

	if DATA.TYP == 2 and tonumber(DATA.ENGINE) == 2 and tonumber(DATA.NATION) == 3 and DATA.INFO ~= nil then
		DATA.INFO[2] = loc(SS_TESLA_ENGINE_NAME);
	end;

	if DATA.TYP == 3 and tonumber(DATA.KIND) == 27 and tonumber(DATA.NATION) == 3 and DATA.INFO ~= nil then
		DATA.INFO[1] = loc(SS_TESLA_TOWER_NAME);
		DATA.KINDNAME = DATA.INFO[1];
	end;
end;

SS_TESLA_OLD_INFOPANEL_UPDATE = FROMOW_INFOPANEL_UPDATE;

function FROMOW_INFOPANEL_UPDATE(DATA)
	ssTeslaNames(DATA);

	if SS_TESLA_OLD_INFOPANEL_UPDATE ~= nil then
		SS_TESLA_OLD_INFOPANEL_UPDATE(DATA);
	end;
end;
