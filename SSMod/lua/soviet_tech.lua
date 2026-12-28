--[[
	Technologie i budynki: ikony badan i rozbudow, symbole broni w fabryce, dobudowki rakietowe.

	Czesci pliku (kolejnosc ma znaczenie):
	  1. tech
	  2. facticons
	  3. rocketext
]]--

-- ######################################################################
-- 1. tech
-- ######################################################################

-- lua
IT_LR_Artillery = 80;
IT_LR_RadMat = 81;
IT_LR_NonCombat = 82;
IT_LR_Cargo = 83;
IT_LR_Track = 84;
IT_LR_Crane = 85;
IT_LR_Bulldozer = 86;
IT_LR_Hovercraft = 87;
IT_LR_MultiBarrels = 88;
IT_LR_ManualTurrets = 90;
IT_LR_StaticCrane = 91; 
IT_LR_CalliopeRocketry = 92; 
IT_LR_SiberiteGun = 93; 
IT_LR_RussianRadar = 94;
IT_LR_RemoteTurret = 95;
IT_LR_Comp4 = 96;
IT_LR_Comp5 = 97;
IT_LR_SalvoGun = 98;
IT_LR_IonLaser = 99;
IT_LR_MineSweeper = 100;
IT_LR_MineDetector = 101;
IT_LR_Miner = 102;
IT_LR_PowOpt = 103;
IT_LR_OilOre = 104;
IT_LR_SibOre = 105;
IT_LR_Devastator = 106;
IT_LR_TeslaPow = 107;
IT_LR_TeslaEng = 108;
IT_LR_Criogenic = 156;
IT_LR_Chem1 = 157;
IT_LR_Chem2 = 158;
IT_LR_Chem3 = 159;
IT_LR_Automation = 160;
IT_LR_RSS = 161;
IT_LR_LongGun = 162;
IT_LR_SibThrower = 163;
IT_LR_SuperheavyChassis = 164;
IT_LR_PlasmaLance = 165;

-- numery ikon musza byc takie same jak w CommButtons.dat (Buttons_Small.png ma te sama kolejnosc co buttons.png)
SOS_TECH = {
	{
		TECH = IT_LR_Artillery,
		BUTTON = 1,
	},
	{
		TECH = IT_LR_RadMat,
		BUTTON = 199
	},
    {
        TECH = IT_LR_NonCombat,
        BUTTON = 42
    },
    {
        TECH = IT_LR_Cargo,
        BUTTON = 28
    },
    {
        TECH = IT_LR_Track,
        BUTTON = 27
    },
    {
        TECH = IT_LR_Crane,
        BUTTON = 72
    },
    {
        TECH = IT_LR_Bulldozer,
        BUTTON = 170
    },
    {
        TECH = IT_LR_Hovercraft,
        BUTTON = 173
    },
    {
        TECH = IT_LR_MultiBarrels,
        BUTTON = 174
    },
    {
        TECH = IT_LR_ManualTurrets,
        BUTTON = 84
    },
    {
        TECH = IT_LR_ManualTurrets,
        BUTTON = 55
    },
    {
        TECH = IT_LR_StaticCrane,
        BUTTON = 175
    },
    {
        TECH = IT_LR_CalliopeRocketry,
        BUTTON = 198
    },
    {
        TECH = IT_LR_SiberiteGun,
        BUTTON = 197
    },
    {
        TECH = IT_LR_RussianRadar,
        BUTTON = 181
    },
    {
        TECH = IT_LR_RemoteTurret,
        BUTTON = 176
    },
    {
        TECH = IT_LR_Comp4,
        BUTTON = 194
    },
    {
        TECH = IT_LR_Comp5,
        BUTTON = 195
    },
    {
        TECH = IT_LR_SalvoGun,
        BUTTON = 190
    },
    {
        TECH = IT_LR_IonLaser,
        BUTTON = 204
    },
    {
        TECH = IT_LR_MineSweeper,
        BUTTON = 230
    },
    {
        TECH = IT_LR_MineDetector,
        BUTTON = 52
    },
    {
        TECH = IT_LR_Miner,
        BUTTON = 7
    },
    {
        TECH = IT_LR_PowOpt,
        BUTTON = 65
    },
    {
        TECH = IT_LR_OilOre,
        BUTTON = 37
    },
    {
        TECH = IT_LR_SibOre,
        BUTTON = 61
    },
    {
        TECH = IT_LR_Devastator,
        BUTTON = 202
    },
    {
        TECH = IT_LR_TeslaPow,
        BUTTON = 218
    },
    {
        TECH = IT_LR_TeslaEng,
        BUTTON = 219
    },
    {
        TECH = IT_LR_Criogenic,
        BUTTON = 220
    },
    {
        TECH = IT_LR_Chem1,
        BUTTON = 221
    },
    {
        TECH = IT_LR_Chem2,
        BUTTON = 222
    },
    {
        TECH = IT_LR_Chem3,
        BUTTON = 223
    },
    {
        TECH = IT_LR_SibThrower,
        BUTTON = 200
    },
    {
        TECH = IT_LR_Automation,
        BUTTON = 213
    },
    {
        TECH = IT_LR_RSS,
        BUTTON = 214
    },
    {
        TECH = IT_LR_LongGun,
        BUTTON = 216
    },
    {
        TECH = IT_LR_SuperheavyChassis,
        BUTTON = 196
    },
    {
        TECH = IT_LR_PlasmaLance,
        BUTTON = 224
    }				
}

function GetLabQueueIcon(ID)
    if (ID <= -1) then
        return getIconTypeIndex(BudLab2IT(-ID));
    elseif (ID >= 80) then
    	return getCustomIconTypeIndex(ID);
    else
        return getIconTypeIndex(_Tech2ITTable[ID]);
    end;
end;

function getCustomIconTypeIndex(TECH)
    for i = 1, #SOS_TECH do
    	if (SOS_TECH[i].TECH == TECH) then
    		return SOS_TECH[i].BUTTON;
    	end;
    end;

    return -1;
end;


-- ==========================================================================
-- POPRAWKA (Claude): ikony nowych rozbudow fabryki w interfejsie.
-- Gra rysuje ikone rozbudowy przez GetExtensionIcon(KIND) -> getIconTypeIndex(IT).
-- Domyslna wersja zna tylko oryginalne rozbudowy (KIND 16-25), wiec nowe
-- (KIND 44/45/47 z buildings.txt) nie mialy ikony. Ikony sa te same co
-- w przyciskach budowy z CommButtons.dat:
--   FE_Advanced   (278) -> ikona 126   KIND 44 "Am. advanced ext"
--   FE_Hovercraft (279) -> ikona 173   KIND 45 "Ar. hovercraft ext"
--   FE_Criogenic  (310) -> ikona 220   KIND 47 "Am. criogenic ext"
-- Wzorowane na sos_custom_tech.lua z SoS.
-- ==========================================================================

-- Stale z oryginalnego constants.lua (na wypadek, gdyby nie byly zaladowane)
bud_ext_track     = bud_ext_track     or 16;
bud_ext_gun       = bud_ext_gun       or 17;
bud_ext_rocket    = bud_ext_rocket    or 18;
bud_ext_noncombat = bud_ext_noncombat or 19;
bud_ext_radar     = bud_ext_radar     or 20;
bud_ext_siberium  = bud_ext_siberium  or 21;
bud_ext_radio     = bud_ext_radio     or 22;
bud_ext_stitch    = bud_ext_stitch    or 23;
bud_ext_computer  = bud_ext_computer  or 24;
bud_ext_laser     = bud_ext_laser     or 25;

bud_ext_advanced   = 44;
bud_ext_hovercraft = 45;
bud_ext_criogenic  = 47;
bud_ext_criogenic2 = 50; -- budynek 104 (wieza cisnien)
bud_lab_chemical   = 53; -- budynki 103 (USA), 107 (Arabowie) i 108 (Rosjanie)

IT_FE_Track     = IT_FE_Track     or 166;
IT_FE_Gun       = IT_FE_Gun       or 167;
IT_FE_Rocket    = IT_FE_Rocket    or 168;
IT_FE_NonCombat = IT_FE_NonCombat or 169;
IT_FE_Radar     = IT_FE_Radar     or 170;
IT_FE_Siberium  = IT_FE_Siberium  or 171;
IT_FE_Radio     = IT_FE_Radio     or 172;
IT_FE_Stitching = IT_FE_Stitching or 173;
IT_FE_Computer  = IT_FE_Computer  or 174;
IT_FE_Laser     = IT_FE_Laser     or 175;

-- Wlasne "typy ikon" (>= 500), tlumaczone w getIconTypeIndex na numer ikony przycisku.
SOVIET_BUD_ICONS = {
    [500] = 126, -- rozbudowa zaawansowana (FE_Advanced)
    [501] = 173, -- rozbudowa poduszkowcow (FE_Hovercraft)
    [502] = 220, -- rozbudowa kriogeniczna (FE_Criogenic)
    [503] = 217, -- laboratorium chemiczne (LabChemical)
    [504] = 220, -- rozbudowa kriogeniczna, budynek 104
};

SOVIET_EXT_ICON_TYPE = {
    [bud_ext_track]      = IT_FE_Track,
    [bud_ext_gun]        = IT_FE_Gun,
    [bud_ext_rocket]     = IT_FE_Rocket,
    [bud_ext_noncombat]  = IT_FE_NonCombat,
    [bud_ext_radar]      = IT_FE_Radar,
    [bud_ext_siberium]   = IT_FE_Siberium,
    [bud_ext_radio]      = IT_FE_Radio,
    [bud_ext_stitch]     = IT_FE_Stitching,
    [bud_ext_computer]   = IT_FE_Computer,
    [bud_ext_laser]      = IT_FE_Laser,
    [bud_ext_advanced]   = 500,
    [bud_ext_hovercraft] = 501,
    [bud_ext_criogenic]  = 502,
    [bud_ext_criogenic2] = 504,
};

function getIconTypeIndex(IT)
    if (IT == nil) or (IT <= -1) then
        return -1;
    elseif (IT >= 500) then
        -- rodzaj 44 maja i Amerykanie, i Rosjanie, a przyciski budowy maja rozne ikony
        if (IT == 500) and ((interface.current or {}).side == 'Amer') then
            return 216;
        end;
        return SOVIET_BUD_ICONS[IT] or -1;
    else
        return OW_GETICONTYPEINDEX(IT);
    end;
end;

function GetExtensionIcon(KIND)
    if (KIND == nil) or (KIND <= -1) then
        return -1;
    end;

    return SOVIET_EXT_ICON_TYPE[KIND] or -1;
end;

-- Ikona laboratorium chemicznego w panelu informacji (oryginalna BudLab2IT zna tylko rodzaje 9-15).
SOVIET_OLD_BudLab2IT = BudLab2IT;

function BudLab2IT(KIND)
    if (KIND == bud_lab_chemical) then
        return 503;
    end;

    return SOVIET_OLD_BudLab2IT(KIND);
end;

-- ######################################################################
-- 2. facticons
-- ######################################################################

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
	['w-u-cryo']        = '10',  -- miotacz kriogeniczny
	['n-r-crane']       = '14',  -- dzwigi
	['w-u-art']         = '2',   -- dziala
	['w-u-SiberiteGun'] = '2',
	['w-a-mortar']      = '6',   -- mozdzierz
	['n-a-mine']        = '13',  -- stawiacz min
	['w-r-plasmalance'] = '8',   -- lanca plazmowa
};

if altFact and altFact.getWeaponIcon and not SS_OLD_getWeaponIcon then
	SS_OLD_getWeaponIcon = altFact.getWeaponIcon;

	function altFact.getWeaponIcon(DATA)
		return SS_WEAPON_ICONS[DATA.SYMBOL] or SS_OLD_getWeaponIcon(DATA);
	end;
end;

-- ######################################################################
-- 3. rocketext
-- ######################################################################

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
