--[[
This file is used by the 3nd LUA Instance for custom weapon logic.
--]]

TYPE_HUMAN    = 1;
TYPE_VEHICLE  = 2;
TYPE_BUILDING = 3;

ATT_FRIEND    = 1;
ATT_NEUTRAL   = 0;
ATT_ENEMY     = 2;

EXPLOSION_VEHICLE= 1;
EXPLOSION_CANNON_OR_BAZOOKA_IMPACT = 2;
EXPLOSION_MORTAR_IMPACT= 3;
EXPLOSION_MATERIALIZE= 4;
EXPLOSION_MINE = 5;
EXPLOSION_SIBERITE = 7;
EXPLOSION_BUILDING = 8;
EXPLOSION_TIME_BAZOOKA_IMPACT= 9;
EXPLOSION_SMALL_BUILDING = 10;
EXPLOSION_HIT_MISSILE_BIG= 11;
EXPLOSION_OIL_BARREL = 12;
EXPLOSION_ROCKET_HIT_SMALL = 13;

UPG_OILMININGSPEED=1;
UPG_SOLARENGINEDISCHARGING=2;
UPG_OILENGINECONSUMPTION=3;
UPG_SOLARENGINESPEED=4;
UPG_OILENGINESPEED=5;
UPG_CONSTRUCTIONSPEED=6;
UPG_BUILDINGSQUALITY=7;
UPG_VEHICLECONSTRUCTIONSPEED=8;
UPG_HANDWEAPONRANGEBONUS=9;
UPG_HANDWEAPONSTRENGTHVSARMOR=10;
UPG_MACHINEGUNFIRERATE=11;
UPG_GUNSTRENGTH=12;
UPG_ROCKETLAUNCHERRANGEBONUS=13;
UPG_HEAVYGUNAIMINGTIME=14;
UPG_BEHEMOTHFIREPOWER=15;
UPG_EXPLOSIVESSTRENGTH=16;
UPG_ADVANCEDCHASSISARMOR=17;
UPG_BAZOOKERRANGESIGHT=18;
UPG_MORTARACCURACY=19;
UPG_SNIPERRANGESIGHT=20;
UPG_SIBERITEENGINESPEED=21;
UPG_SIBERITEMININGSPEED=22;
UPG_SIBERITEPLANTPOWER=23;
UPG_SIBERITEROCKETCONSTRUCTIONTIME=24;
UPG_SIBERITEDECAYSTRENGTH=25;
UPG_COMPUTERVEHICLESIGHT=26;
UPG_AISKILL=27;
UPG_MORPHLINGSPEED=28;
UPG_HACKINGSPEED=29;
UPG_HUMANSIGHT=30;
UPG_RADARRANGE=31;
UPG_REMOTECONTROLSKILL=32;
UPG_REMOTECONTROLSIGHT=33;
UPG_LASERDAMAGE=34;
UPG_HIDDENCAMERARANGE=35;
UPG_TAUFIELD=36;
UPG_TAURAD=37;
UPG_LAPSER=38;
UPG_SPACESHIFTINGDISTANCE=39;
UPG_LIMTELEPORTDISTANCE=40;
UPG_TELEPORTRECHARGETIME=41;
UPG_TAMINGSPEED=42;
UPG_APEMANDRIVERSKILL=43;
UPG_STIMDRUGS=44;
UPG_BIODETECTION=45;
UPG_HEALSPEED=46;
UPG_SOPOROFICDURATION=47;
UPG_SIBERITEROCKETRANGE=48;
UPG_LASERRANGE=49;
UPG_SOLARPLANTPOWER=50;
UPG_CONTAMRANGE=51;
UPG_CONTAMDURATION=52;
UPG_CONTAMRANGE=71;
UPG_CONTAMDURATION=72;
UPG_CRYOFREEZETIME=120; -- ile tickow trwa zamrozenie zolnierza tej strony (rozwiniecia chemiczne skracaja)
UPG_SIBGUNCONTAMSTRENGTH=109; -- sila radiacji dziala syberytowego (syb 2: 120%)

AA_SABRE = 1;
AA_CARBINE = 2;
AA_SLEEP_OFF = 1;
AA_SLEEP_ON= 2;
AA_DISMANTLE = 2;
AA_SPACESHIFTING = 2;
AA_TIMESHIFTING= 3;

TASK_SOPORIFIC     = 'n';
TASK_SPACESHIFTING = '%';
TASK_TIMESHIFTING  = '&';
TASK_ATTACK        = 'A';
TASK_ATTACK_PLACE  = '|';

ANIMTYPE_SLONZERE=1;
ANIMTYPE_OPICAKDOLU=2;
ANIMTYPE_OPICAKNAHORU=3;
ANIMTYPE_OPICAKZERE=4;
ANIMTYPE_OPICAKDREPI=5;
ANIMTYPE_OPICAKHOP=6;
ANIMTYPE_VAKOMYSSNIFA=7;
ANIMTYPE_VAKOMYSCHVOSTI=8;
ANIMTYPE_MASTODONTRVE=9;
ANIMTYPE_MASTODONTZERE=10;
ANIMTYPE_MASTODONTKLEKA=11;
ANIMTYPE_MASTODONTKLECI=12;
ANIMTYPE_MASTODONTVSTAT=13;
ANIMTYPE_MASTODONT_ATTACK=14;
ANIMTYPE_APE_ATTACK=15;
ANIMTYPE_BULDOZERUTOK=16;
ANIMTYPE_PHORORHLAVA=17;
ANIMTYPE_PHORORPIJE=18;
ANIMTYPE_TIGER_ATTACK=19;
ANIMTYPE_FROG_BLOW=20;
ANIMTYPE_FROG_ATTACK=21;
ANIMTYPE_NOBLE_ATTACK1=22;
ANIMTYPE_NOBLE_ATTACK2=23;
ANIMTYPE_NOBLE_ATTACK3=24;
ANIMTYPE_NOBLE_ATTACK4=25;
ANIMTYPE_PAKUN_ATTACK=26;
ANIMTYPE_PAKUN_ZERE=27;

SPECSOUND_MAKEINVISIBLE      = 0;
SPECSOUND_TELEPORTATION      = 1;
SPECSOUND_LIMTELEPORTATION   = 2;
SPECSOUND_APEMANATTACK       = 3;
SPECSOUND_TIGERSELECT        = 4;
SPECSOUND_TIGERATTACK        = 5;
SPECSOUND_VAKOMYSSELECT      = 6;
SPECSOUND_VAKOMYSDEATH       = 7;
SPECSOUND_MASTODONTATTACK    = 8;
SPECSOUND_EONSELECT          = 9;
SPECSOUND_EONWORK            = 10;
SPECSOUND_NOBLEATTACK        = 11;

SAILEVENT_UNITGOESTORED = 1;
SAILEVENT_UNITDESTROYED = 2;
SAILEVENT_UNITKAMIKAZED = 3;
SAILEVENT_UNITGOESTOSLEEP = 4;
SAILEVENT_VEHICLECONSTRUCTED = 5;
SAILEVENT_VEHICLECONSTRUCTIONSTARTED = 6;
SAILEVENT_WEAPONPLACED = 7;
SAILEVENT_BUILDINGCOMPLETE = 8;
SAILEVENT_UPGRADECOMPLETE = 9;
SAILEVENT_RESEARCHCOMPLETE = 10;
SAILEVENT_SIBDEPOSITCONTAMINATED = 11;
SAILEVENT_SIBERITEROCKETEXPLODED = 12;
SAILEVENT_VEHICLECAPTURED = 13;
SAILEVENT_BUILDINGCAPTURED = 14;
SAILEVENT_UNITTELEPORTED = 15;
SAILEVENT_DESTINATIONUNREACHABLE = 16;
SAILEVENT_APEMANTAMED = 17;
SAILEVENT_MASTODONTAMED = 18;
SAILEVENT_TIGERTAMED = 19;
SAILEVENT_SIBERITEDEPOSITDESTROYED = 20;
SAILEVENT_ENDTHEMISSIONRAISED = 21;
SAILEVENT_DIALOGUESKIPPED = 22;
SAILEVENT_SAILEVENT = 23;
SAILEVENT_MCDONE = 24;
SAILEVENT_DEINVISIBLED = 25;
SAILEVENT_HUMANDESTROYED = 26;
SAILEVENT_VEHICLEDESTROYED = 27;
SAILEVENT_ENTERBUILDING = 28;
SAILEVENT_LEAVEBUILDING = 29;
SAILEVENT_CONTACT = 30;
SAILEVENT_ACTIVEUNITCHANGED = 31;
SAILEVENT_MCREGISTRYRESULTCHANGES = 32;
SAILEVENT_MCDEFENDTAKESUNIT = 33;
SAILEVENT_MCDEFENDRETURNSUNIT = 34;
SAILEVENT_MCATTACKOUTOFFUEL = 35;
SAILEVENT_MCATTACKDONE = 36;
SAILEVENT_MCPATROLOUTOFFUEL = 37;
SAILEVENT_MCPATROLSEESENEMY = 38;
SAILEVENT_BUILDINGSTARTED = 39;
SAILEVENT_ARTIFACTRESEARCHCOMPLETE = 40;
SAILEVENT_ARTIFACTUSED = 41;
SAILEVENT_ARTIFACTLOADED = 42;
SAILEVENT_ARTIFACTUNLOADED = 43;
SAILEVENT_BEHEMOTHCONSTRUCTED = 44;
SAILEVENT_SPONTANEOUSTELEPORTED = 45;
SAILEVENT_SPECRESEARCHCOMPLETE = 46;
SAILEVENT_SPECRESEARCHCANCEL = 47;
SAILEVENT_COMMAND = 48;
SAILEVENT_MCSVEHICLEADDED = 49;
SAILEVENT_MCSNEEDCRATES = 50;
SAILEVENT_MCREPAIRTAKESUNIT = 51;
SAILEVENT_MCREPAIRRETURNSUNIT = 52;
SAILEVENT_MCREPAIRCAPTUREDVEHICLE = 53;
SAILEVENT_MCREPAIRSAVEDVEHICLE = 54;
SAILEVENT_MCWITHDRAWTAKESUNIT = 55;
SAILEVENT_MCWITHDRAWRETURNSUNIT = 56;
SAILEVENT_RESEARCHSTARTED = 57;
SAILEVENT_RESEARCHCANCEL = 58;
SAILEVENT_UNITGOESFROMRED = 59;
SAILEVENT_STARTHEAL = 60;
SAILEVENT_EVACUATEVEHICLE = 61;
SAILEVENT_DIPLOMACYCHANGED = 62;
SAILEVENT_UNITBURY = 63;
SAILEVENT_CUSTOMCOMMAND = 64;
SAILEVENT_ENTERVEHICLE = 65;
SAILEVENT_LEAVEVEHICLE = 66;
SAILEVENT_ENTERVEHICLEFROMBUILDING = 67;
SAILEVENT_CRATESPAWN          = 68;
SAILEVENT_VEHICLERECYCLED     = 69;
SAILEVENT_UNITDESTROYED_EXTRA = 70;
SAILEVENT_TARGETABLESAIL      = 71;
SAILEVENT_CAMERAPLACED        = 72;
SAILEVENT_OILEXTRACTED        = 73;
SAILEVENT_SIBEXTRACTED        = 74;
SAILEVENT_EVACUATEBUILDING    = 75;
SAILEVENT_COMMANDUNITXY       = 76;
SAILEVENT_TAKEMATERIALS       = 77;
SAILEVENT_CHANGEPROF          = 78;
SAILEVENT_SAILEVENTCUSTOM     = 79;
SAILEVENT_MAPSTART            = 80;
SAILEVENT_COMMPANELCOMMAND    = 81;
SAILEVENT_UPGRADESTARTED      = 82;

dxh = {[0]=0,[1]=1,[2]=1,[3]=0,[4]=-1,[5]=-1,[6]=0,};
dyh = {[0]=-1,[1]=0,[2]=1,[3]=1,[4]=0,[5]=-1,[6]=0,};

SETTING_ROCKET_RANGE               = 3;
SETTING_SPACESHIFITNG_RANGE        = 5;
SETTING_SPACESHIFITNG_THROW_DIST   = {[0]=10,[1]=9,[2]=8,[3]=6,[4]=4,[5]=2};
SETTING_TIMESHIFITNG_RANGE         = 5;
SETTING_TIMESHIFITNG_DURATION      = 200;
SETTING_KAMIKAZE_RANGE             = 4;
SETTING_SIBERITEEXPLOSION_DURATION = 125;
SETTING_SIBERITEEXPLOSION_DAMAGE   = {[1]=2000,[2]=20000,[3]=17000};
SETTING_MINE_RANGE                 = 3;

SETTING_CONTAMINATION_RANGE           = 10;
SETTING_CONTAMINATION_PERIOD          = 10;
SETTING_CONTAMINATION_EXPLOSIONDAMAGE = {[1]=1500,[2]=1200,[3]=900};

SETTING_CONTAMINATION_TEST_DAMAGE = {[1]=10,[2]=10,[3]=10};

---------------------------
-- SOWIECKA SUPREMACJA   --
-- ustawienia broni Lua  --
---------------------------

-- true = zapisuje do debug logu obrazenia/ulepszenia min (do kalibracji)
SETTING_DEBUG_LUAWEAPONS = false;
-- true = zapisuje do debug logu KAZDE trafienie (bron, DAMAGE z silnika, mnoznik, HP celu przed/po).
-- Do porownania broni zwyklych z bronmi Lua. Wylacz po tescie - duzo pisze.
SETTING_DEBUG_DAMAGE = false;
DEBUG_DAMAGE_DUMPS = 0;

-- Obrazenia od wybuchu nowych min (czlowiek, pojazd, budynek), jednostki jak w txt.
-- Zwykla mina ma MINE_DAMAGE 1000 1000 1000 (game.txt). Skalowane ulepszeniem
-- materialow wybuchowych (UPGRADE 16: 100 / 115 / 140 %).
SETTING_TEPMINE_DAMAGE   = {[1]=250,[2]=250,[3]=150};
SETTING_CONTAMINE_DAMAGE = {[1]=350,[2]=350,[3]=200};
SETTING_TIMEMINE_DAMAGE  = {[1]=250,[2]=250,[3]=150};

-- Mina spowalniajaca: bazowy zasieg i czas (skalowane UPGRADE 37 Tau-rad: 100/150/200 %)
SETTING_TIMEMINE_RANGE    = 5;
SETTING_TIMEMINE_DURATION = 200;

-- Radiacja z broni Lua: ID -> zasieg (musi zgadzac sie z weapontypeextra.txt)
SETTING_CUSTOM_CONTAM_RANGE  = {[102]=3,[103]=4,[104]=5};
SETTING_CUSTOM_CONTAM_IDS    = {[1]=-102,[2]=-103,[3]=-104};
SETTING_CUSTOM_CONTAM_DAMAGE = {[1]=50,[2]=0,[3]=0};
-- mnoznik czasu radiacji (UPGRADE 72 daje 30/90/150 tickow, 35 tickow = 1 s)
SETTING_CUSTOM_CONTAM_DURATION_MULT = 1;

-- Miotacz cieklego syberytu (203): kazde trafienie zostawia radiacje (jak dzialo syberytowe),
-- ale na danym polu najwyzej raz na SETTING_SIBFLAME_CONTAM_COOLDOWN tickow (plomien trafia wiele razy).
SETTING_SIBFLAME_CONTAM_CHANCE   = 100; -- % szansy na trafienie
SETTING_SIBFLAME_CONTAM_COOLDOWN = 35;  -- ticki (1 s)
SIBFLAME_CONTAM_LAST = {};

-- Odzywki "Grozna radiacja" (EXCL 50 = XC w Exclamations.txt)
SETTING_RADIATION_EXCLAMATION     = 50;
SETTING_RADIATION_EXCL_COOLDOWN   = 525; -- ticki (15 s) na jedna postac
SAILCUSTOM_RADIATION_EXCLAMATION  = 7101; -- numer zdarzenia dla On SailEventCustom
RADIATION_EXCL_LAST = {};

-- Mina usypiajaca (233, przycisk PlaceSoporificCharge): usypia ludzi i kierowcow pojazdow
-- w promieniu SETTING_SLEEPMINE_RANGE na czas z ulepszenia 47 (jak amunicja usypiajaca snajpera).
-- Samo usypianie robi SAIL (ForceSleep w Soviet_WeaponsLogic.src, zdarzenie 7102).
SETTING_SLEEPMINE_DAMAGE   = {[1]=250,[2]=250,[3]=150}; -- wybuch jak mina teleportacyjna/spowalniajaca (0/0/0 = sam gaz)
SETTING_SLEEPMINE_RANGE    = 4;
-- Czas snu jak przy usypiajacej amunicji snajpera: UPGRADE 47 (upgr_SoporoficDuration,
-- technologie broni 1-3: 2 / 4 / 6 / 8 s) x mnoznik ponizej.
SETTING_SLEEPMINE_DURATION_MULT = 1;
SETTING_SLEEPMINE_DURATION_DEF  = 2; -- sekundy, gdy nie da sie odczytac ulepszenia
SETTING_SLEEPMINE_FRIENDLY = true; -- true = usypia wszystkich, takze wlasna strone; false = wszystkich poza wlasna strona
SAILCUSTOM_SLEEP_UNIT      = 7102; -- numer zdarzenia dla On SailEventCustom
SAILCUSTOM_SLEEP_GAS       = 7103; -- dym (particle) + dzwiek wybuchu miny usypiajacej


function debugLog(TEXT)
	if SETTING_DEBUG_LUAWEAPONS then
		LUA_TO_DEBUGLOG('[SSMod weapons] '..TEXT);
	end;
end;

function dmgToStr(D)
	if D == nil then
		return 'nil';
	end;
	return tostring(D[1])..'/'..tostring(D[2])..'/'..tostring(D[3]);
end;

-- Mina nie zawsze ma "strzelca" - UNIT moze byc nil albo bez ID/SIDE.
function getShooterSideAndId()
	if (UNIT ~= nil) and (UNIT.ID ~= nil) then
		return (UNIT.SIDE or 0), UNIT.ID;
	end;
	return 0, 0;
end;

-- Rejestruje radiacje broni Lua (-102/-103/-104) wg ulepszen strony.
-- DMGUPG (opcjonalnie): numer ulepszenia, ktore skaluje obrazenia radiacji (wartosc w %).
function registerCustomContamination(X, Y, SIDE, SHOOTERID, DMGUPG)
	local lvl = OW_GET_UPGRADE_VALUE(UPG_CONTAMRANGE,SIDE);
	local duration = OW_GET_UPGRADE_VALUE(UPG_CONTAMDURATION,SIDE);

	if (lvl == nil) or (lvl < 1) then
		lvl = 1;
	elseif lvl > 3 then
		lvl = 3;
	end;

	if (duration == nil) or (duration <= 0) then
		duration = 30;
	end;
	duration = math.floor(duration*SETTING_CUSTOM_CONTAM_DURATION_MULT);

	debugLog('CONTAM side='..tostring(SIDE)..' lvl='..lvl..' duration='..duration);

	local damage = SETTING_CUSTOM_CONTAM_DAMAGE;
	if DMGUPG ~= nil then
		local upg = OW_GET_UPGRADE_VALUE(DMGUPG,SIDE);
		if (upg ~= nil) and (upg > 0) and (upg ~= 100) then
			damage = {};
			for i=1,3 do
				damage[i] = math.floor(SETTING_CUSTOM_CONTAM_DAMAGE[i]*upg/100);
			end;
		end;
	end;

	OW_REGISTER_SPECIAL_ATTACK_EX(duration,SETTING_CUSTOM_CONTAM_IDS[lvl],X,Y,6,0,damage);
end;

-- Wysyla do SAIL prosbe o odzywke "Grozna radiacja" (z ograniczeniem czestotliwosci).
-- ===== diagnostyka obrazen =====
function dumpTable(T)
	if type(T) ~= 'table' then
		return tostring(T);
	end;
	local out = '';
	for k,v in pairs(T) do
		if type(v) ~= 'table' and type(v) ~= 'function' then
			out = out..tostring(k)..'='..tostring(v)..' ';
		elseif type(v) == 'table' then
			out = out..tostring(k)..'={..} ';
		end;
	end;
	return out;
end;

DEBUG_TARGET_DUMPS = 0;
function unitHpString(ID)
	local T = OW_GET_UNIT(ID);
	if T == nil then
		return 'nil';
	end;
	if DEBUG_TARGET_DUMPS < 3 then
		DEBUG_TARGET_DUMPS = DEBUG_TARGET_DUMPS + 1;
		LUA_TO_DEBUGLOG('[DMG] TARGET '..ID..': '..dumpTable(T));
	end;
	return 'HEALTH='..tostring(T.HEALTH)..' LIVES='..tostring(T.LIVES)..' HP='..tostring(T.HP)..' TYP='..tostring(T.TYP);
end;

function debugDamageInit()
	if OW_WEAPON_APPLY_ATTACK_EX_ORIG ~= nil then
		return;
	end;
	OW_WEAPON_APPLY_ATTACK_EX_ORIG = OW_WEAPON_APPLY_ATTACK_EX;
	OW_WEAPON_APPLY_ATTACK_EX = function(TID, DMG, KOEF, EXPKOEF, ATT)
		local before = unitHpString(TID);
		local r;
		if ATT == nil then
			r = OW_WEAPON_APPLY_ATTACK_EX_ORIG(TID, DMG, KOEF, EXPKOEF);
		else
			r = OW_WEAPON_APPLY_ATTACK_EX_ORIG(TID, DMG, KOEF, EXPKOEF, ATT);
		end;
		LUA_TO_DEBUGLOG('[DMG]   apply target='..tostring(TID)..' DMG='..dmgToStr(DMG)..' koef='..tostring(KOEF)..' expkoef='..tostring(EXPKOEF)..' | przed: '..before..' | po: '..unitHpString(TID));
		return r;
	end;

	OW_WEAPON_APPLY_ATTACK_ORIG = OW_WEAPON_APPLY_ATTACK;
	OW_WEAPON_APPLY_ATTACK = function(KOEF, EXPKOEF)
		local tid = nil;
		if (UNIT ~= nil) and (UNIT.ATTACK_TARGET ~= nil) then
			tid = UNIT.ATTACK_TARGET.ID or UNIT.ATTACK_TARGET;
		end;
		local before = 'brak celu';
		if type(tid) == 'number' then before = unitHpString(tid); end;
		local r = OW_WEAPON_APPLY_ATTACK_ORIG(KOEF, EXPKOEF);
		local after = '';
		if type(tid) == 'number' then after = unitHpString(tid); end;
		LUA_TO_DEBUGLOG('[DMG]   apply(zwykly) shooter='..tostring(UNIT and UNIT.ID)..' target='..tostring(tid)..' koef='..tostring(KOEF)..' | przed: '..before..' | po: '..after);
		return r;
	end;
end;

function radiationExclamation(UNITID)
	local tick = OW_GET_TICK();
	local last = RADIATION_EXCL_LAST[UNITID];

	if (last ~= nil) and (tick - last < SETTING_RADIATION_EXCL_COOLDOWN) and (tick >= last) then
		return;
	end;

	RADIATION_EXCL_LAST[UNITID] = tick;
	OW_SAILEVENT7(SAILEVENT_SAILEVENTCUSTOM,SAILCUSTOM_RADIATION_EXCLAMATION,UNITID,SETTING_RADIATION_EXCLAMATION,0,0,0,0);
end;

CHASSIS_MASTODONT = 31;

CLASS_NOBLE = 11;
CLASS_APEMAN= 12;
CLASS_TIGER = 14;
CLASS_APEMAN_ENGINEER = 16;

ACT_NONE=0;--NOTHING
ACT_FORWARD_LEFT=1;--FORWARD_LEFT
ACT_FORWARD=2;--FORWARD
ACT_FORWARD_RIGHT=3;--FORWARD_RIGHT
ACT_BACK_RIGHT=4;--BACK_RIGHT
ACT_BACK=5;--BACK
ACT_BACK_LEFT=6;--BACK_LEFT
ACT_LEFT=7;--LEFT
ACT_RIGHT=8;--RIGHT
ACT_WAIT=9;--WAIT
ACT_CHANGE_TRACKS=10;--CHANGE_TRACKS
ACT_ANIMATE=11;--ANIMATE
ACT_FLY_UP=12;--FLY_UP
ACT_FLY_DOWN=13;--FLY_DOWN
ACT_HEAL=14;--HEAL
ACT_REPAIR_VEHICLE=15;--REPAIR_VEHICLE
ACT_UP=16;--UP
ACT_DOWN=17;--DOWN
ACT_BUILD=18;--CONSTRUCT_HIMSELF
ACT_HELP_BUILD=19;--HELP_TO_CONSTRUCT
ACT_REPAIR_BUILDING=20;--REPAIR_BUILDING
ACT_MATERIALIZE=21;--MATERIALIZE
ACT_CHANGE_CLASS=22;--REQUALIFY
ACT_FACTORY_CONSTRUCT=23;--CONSTRUCT_VEHICLE/TURRET
ACT_FACTORY_INSIDE=24;--CLEAN_ENTRANCE
ACT_FACTORY_LEAVE=25;--MOVE_OUT
ACT_RESEARCH=26;--RESEARCH
ACT_MINE=27;--MINE
ACT_MAKE_POWER=28;--MAKE_POWER
ACT_SUSPEND=29;--SUSPEND
ACT_STAND_BY=30;--STAND_BY
ACT_ON_HOLD=31;--ON_HOLD
ACT_ATTACK=32;--ATTACK
ACT_ATTACK_LEFT=33;--LEFT_AND_ATTACK
ACT_ATTACK_RIGHT=34;--RIGHT_AND_ATTACK
ACT_TAME=35;--TAME
ACT_CAPTURE=36;--CAPTURE
ACT_WAIT_FOR_WEAPON=37;--WAIT_FOR_WEAPON
ACT_PUSH_VEHICLE=38;--PUSH
ACT_BULLDOZER_FORWARD=39;
ACT_BULLDOZER_BACKWARDS=40;
ACT_PLACE_MINE=41;
ACT_MAKE_INVISIBLE=42;
ACT_INVISIBLE=43;
ACT_HACK=44;
ACT_SHIFT_UNIT=45;
ACT_TELEPORT_UNIT=46;
ACT_CONTAMINATE=47;
ACT_TELEPORT_RECHARGE=48;
ACT_PP_NO_OIL=49;--NO_OIL
ACT_DISMANTLE=50;
ACT_ENTER_FACTORY=51;
ACT_RECYCLE=52;
ACT_PLACE_BEHEMOTH=53;
ACT_WAIT_FOR_CONSTRUCTION=54;
ACT_SIBERITE_ROCKET_IGNITION=55;
ACT_EON=56;
ACT_BEHEMOTH_POWER_UP=57;
ACT_CUSTOM=58;
ACT_UNPLACED=59;
ACT_WAIT_FOR_MATERIAL=60;
ACT_LOOKAROUND=61;
ACT_ANIMATE_CUSTOM=62;--ANIMATE

SPEC_OIL=1;
SPEC_SIBERIUM=2;
SPEC_POWERHIGH=3;
SPEC_POWERMED=4;
SPEC_POWERLOW=5;
SPEC_POWERZERO=6;
SPEC_NEEDSCIENTIST=7;
SPEC_NEEDMECHANIC=8;
SPEC_NEEDEXTENSION=9;
SPEC_TELEPORTEXIT=10;
SPEC_TELEPORTEXITNOPLACED=11;
SPEC_VEHICLEINSIDE=12;
SPEC_NEEDAPEMAN=13;

WEAPONTYPE_LASER             = 8;
WEAPONTYPE_TIMESLOWDOWN      = 21;
WEAPONTYPE_SIBERITEEXPLOSION = 24;
WEAPONTYPE_DOUBLELASER2      = 28;
WEAPONTYPE_LUAWEAPON         = 32;

WEAPONTYPE_PRISM             = -100;
WEAPONTYPE_PRISM2            = -101;
WEAPONTYPE_TEST              = -102;

RVZD = OW_GET_RVZD();


WeaponList = {};
UNIT= nil; -- Will be filled with the unit who is shooting. Also will be returned at end.
WEAP_ID = -1;-- Will be filled with the lua weapon ID

BasicWeapon = {};
function BasicWeapon.make()
	return {doIdle = BasicWeapon.doIdle,doShoot = BasicWeapon.doShoot,doFireWeapon = BasicWeapon.doFireWeapon, 
	doDrawAttack = BasicWeapon.doDrawAttack, doAttack = BasicWeapon.doAttack, doProcessActivity = BasicWeapon.doProcessActivity,
	doUpdateParameters = BasicWeapon.doUpdateParameters,
	doAttack_MakeUnitList = BasicWeapon.doAttack_MakeUnitList, doAttack_MakeUnitListEX = BasicWeapon.doAttack_MakeUnitListEX};
end;

function BasicWeapon:doIdle()
	UNIT.SHOOTING_PHASE = 0;
end;

function BasicWeapon:doShoot(ATTACKTARGET, X, Y)
	UNIT.SHOOTING_PHASE = 1;
	OW_FIRE_WEAPON(X,Y,true);
	OW_WEAPON_SOUND();
end;

function BasicWeapon:doFireWeapon(ATTACKTARGET, X, Y, FIRST)
	OW_WEAPON_APPLY_ATTACK(1,1);
end;

function BasicWeapon:doDrawAttack(TIME, X, Y, DIRECTION, STARTX, STARTY)
end;

function BasicWeapon:doAttack(TIME, X, Y, DIRECTION, DAMAGE)	
end;

function BasicWeapon:doProcessActivity()	
	return false;
end;

function BasicWeapon:doUpdateParameters() -- can be used to modify damage based on upgrades
end;



function BasicWeapon:doAttack_MakeUnitList(TIME, X, Y, DIRECTION, DAMAGE, FRIENDLYFIRE)	
	local XY = {};
	local d2 = math.mod(DIRECTION+5,6);
	
	XY[1] = {x=X,y=Y};
	XY[2] = {x=X+dxh[DIRECTION],y=Y+dyh[DIRECTION]};
	XY[3] = {x=X+dxh[d2],y=Y+dyh[d2]};
	
	local hx,hy,hex, j;
	local units = BasicList.make();
	
	for i=1,3 do
		hx,hy = XY[i].x,XY[i].y;
		hex = OW_GET_HEX(hx,hy);		
		
		if OW_VALID_HEX(hx,hy) and (hex.UNIT ~= nil) and (FRIENDLYFIRE or (hex.UNIT.ID ~= UNIT.ID)) then
			j = 1;
			while (j <= units.COUNT) and (units.LIST[j].ID ~= hex.UNIT.ID) do
				j = j + 1;
			end;
			
			if j > units.COUNT then
				units:add({ID=hex.UNIT.ID,AMOUNT=1});
			else
				if hex.UNIT.typ ~= TYPE_HUMAN then
					units.LIST[j].AMOUNT = units.LIST[j].AMOUNT+1;
				end;
			end;
		end;
	end;
	
	return units;
end;

function BasicWeapon:doAttack_MakeUnitListEX(TIME, XY, COUNT, DIRECTION, DAMAGE, FRIENDLYFIRE)
	local hx,hy,hex, j;
	local units = BasicList.make();
	
	for i=1,COUNT do
		hx,hy = XY[i].x,XY[i].y;
		hex = OW_GET_HEX(hx,hy);
		
		if OW_VALID_HEX(hx,hy) and (hex.UNIT ~= nil) and (FRIENDLYFIRE or (hex.UNIT.ID ~= UNIT.ID)) then
			j = 1;
			while (j <= units.COUNT) and (units.LIST[j].ID ~= hex.UNIT.ID) do
				j = j + 1;
			end;
			
			if j > units.COUNT then
				units:add({ID=hex.UNIT.ID,AMOUNT=1});
			else
				if hex.UNIT.typ ~= TYPE_HUMAN then
					units.LIST[j].AMOUNT = units.LIST[j].AMOUNT+1;
				end;
			end;
		end;
	end;
	
	return units;
end;

SpecialWeapon = {};
function SpecialWeapon.make()
	return {doAttack = SpecialWeapon.doAttack, doAttack_MakeUnitList = BasicWeapon.doAttack_MakeUnitList, doAttack_MakeUnitListEX = BasicWeapon.doAttack_MakeUnitListEX};
end;

function SpecialWeapon:doAttack(TIME, X, Y, DIRECTION, DAMAGE)
	OW_SET_SPECIAL_ATTACK_TIME(TIME-1);
end;

--OW_DRAW_ATTACK_EX(TIME, X, Y, DIRECTION, PROJECTILE, PALETTE, MODE, AFTER_MODE, Z_OFF, USE_SECOND_BARREL = FALSE, START_X = -1, START_Y = -1);
--Z_OFF = 75 

---------------------------
--WEAPONS--
---------------------------

Weap_Head_Melee = BasicWeapon.make();
function Weap_Head_Melee:doShoot(ATTACKTARGET, X, Y)
	UNIT.SHOOTING_PHASE = UNIT.SHOOTING_PHASE + 1;
	
	local DA = WeaponList:getDefAttack();
	
	if UNIT.SHOOTING_PHASE == math.floor(DA.FIRING_TIME*7/10) then
		OW_FIRE_WEAPON(X,Y,UNIT.SHOOTING_PHASE==1);
	end;
end;

Weap_MachineGun = BasicWeapon.make();
function Weap_MachineGun:doShoot(ATTACKTARGET, X, Y)
	if UNIT.SHOOTING_PHASE == 0 then
		OW_WEAPON_SOUND();
	end;

	UNIT.SHOOTING_PHASE = UNIT.SHOOTING_PHASE + 1;
	
	if math.mod(UNIT.SHOOTING_PHASE,4)==1 then
		OW_FIRE_WEAPON(X,Y,UNIT.SHOOTING_PHASE==1);
	end;
end;

Weap_Gun = BasicWeapon.make();
function Weap_Gun:doIdle()
	if UNIT.SHOOTING_PHASE > 0 then
		UNIT.SHOOTING_PHASE = UNIT.SHOOTING_PHASE + 1;
		if UNIT.SHOOTING_PHASE > 12 then
			UNIT.SHOOTING_PHASE = 0;
		end;
	end;
end;

function Weap_Gun:doFireWeapon(ATTACKTARGET, X, Y, FIRST)
	local sm = math.random(6);
	local tim = OW_DISTANCE(UNIT.XS,UNIT.YS,X,Y);
	OW_REGISTER_ATTACK(tim,WEAPONTYPE_LUAWEAPON,X,Y,sm);
end;

function Weap_Gun:doAttack(TIME, X, Y, DIRECTION, DAMAGE)
	local units = self:doAttack_MakeUnitList(TIME, X, Y, DIRECTION, DAMAGE, true);
	
	for i=1,units.COUNT do
		OW_WEAPON_APPLY_ATTACK_EX(units.LIST[i].ID,DAMAGE,units.LIST[i].AMOUNT/3,1);
	end;
	
	-- bazooki (4 i 202) maja wlasny wybuch z OW_DRAW_ATTACK(_EX), bez drugiego wybuchu dziala
	if (WEAP_ID ~= 4) and (WEAP_ID ~= 202) then
		OW_DRAW_EXPLOSION(X,Y,DIRECTION,EXPLOSION_CANNON_OR_BAZOOKA_IMPACT,1,0);
	end;
end;

function Weap_Gun:doDrawAttack(TIME, X, Y, DIRECTION, STARTX, STARTY)
	--OW_DRAW_ATTACK(TIME, X, Y, DIRECTION, 8);
	--OW_DRAW_ATTACK(TIME, X, Y, DIRECTION, 10);
	--OW_DRAW_ATTACK(TIME, X, Y, DIRECTION, 7);
end;

Weap_Rifle = BasicWeapon.make();
function Weap_Rifle:doShoot(ATTACKTARGET, X, Y)
	UNIT.SHOOTING_PHASE = UNIT.SHOOTING_PHASE + 1;
	local DA = WeaponList:getDefAttack();
	
	if UNIT.SHOOTING_PHASE == DA.FIRING_TIME-30 then
		if UNIT.USE_ATTACK == AA_SLEEP_ON then
			OW_CHANGE_ACTIVE_ATTACK(AA_SLEEP_ON);
		end;
		OW_FIRE_WEAPON(X,Y,true);
		OW_WEAPON_SOUND();
		UNIT.SHOOTING_PHASE = -30;
		if UNIT.USE_ATTACK == AA_SLEEP_ON then
			if (UNIT.TASKS.COUNT > 0) and (UNIT.TASKS[1].TYP == TASK_SOPORIFIC) then
				if ((ATTACKTARGET.TYP == TYPE_HUMAN) and (ATTACKTARGET.SLEPT > 0)) or ((ATTACKTARGET.TYP == TYPE_VEHICLE) and (ATTACKTARGET.DRIVER ~= nil) and (ATTACKTARGET.DRIVER.SLEPT > 0)) then
					OW_REMOVE_FIRST_TASK();
				end;
			end;
		
			OW_CHANGE_ACTIVE_ATTACK(AA_SLEEP_OFF);
		end;
	end;
end;

Weap_Bazooka = BasicWeapon.make();
Weap_Bazooka.doIdle = Weap_Gun.doIdle;
Weap_Bazooka.doFireWeapon = Weap_Gun.doFireWeapon;

function Weap_Bazooka:doShoot(ATTACKTARGET, X, Y)
	UNIT.SHOOTING_PHASE = 1;
	
	if UNIT.USE_ATTACK == AA_SPACESHIFTING then
		OW_CHANGE_ACTIVE_ATTACK(AA_SPACESHIFTING);
	elseif UNIT.USE_ATTACK == AA_TIMESHIFTING then
		OW_CHANGE_ACTIVE_ATTACK(AA_TIMESHIFTING);
	end;
	
	OW_FIRE_WEAPON(X,Y,true);
	OW_WEAPON_SOUND();
end;

function Weap_Bazooka:doAttack(TIME, X, Y, DIRECTION, DAMAGE)
	Weap_Gun:doAttack(TIME, X, Y, DIRECTION, DAMAGE);

	if isInArray(UNIT.USE_ATTACK,{AA_SPACESHIFTING,AA_TIMESHIFTING}) and not UNIT.KEEP_ATTACK_TYPE then
		if (UNIT.TASKS.COUNT > 0) and (isInArray(UNIT.TASKS[1].TYP,{TASK_SPACESHIFTING,TASK_TIMESHIFTING})) then
			OW_REMOVE_FIRST_TASK();
		end;
		
		OW_CHANGE_ACTIVE_ATTACK(1);
	end;
end;

function Weap_Bazooka:doDrawAttack(TIME, X, Y, DIRECTION, STARTX, STARTY)
	OW_DRAW_ATTACK(TIME, X, Y, DIRECTION, WEAP_ID);
end;

Weap_Pistol = BasicWeapon.make();
function Weap_Pistol:doIdle()
	if UNIT.SHOOTING_PHASE == 1 then
		UNIT.SHOOTING_PHASE = UNIT.SHOOTING_PHASE +1
	else
		UNIT.SHOOTING_PHASE = 0;
	end;
end;

function Weap_Pistol:doShoot(ATTACKTARGET, X, Y)
	UNIT.SHOOTING_PHASE = UNIT.SHOOTING_PHASE + 1;
	local DA = WeaponList:getDefAttack();
	
	if UNIT.SHOOTING_PHASE == DA.FIRING_TIME-10 then
		OW_FIRE_WEAPON(X,Y,true);
		OW_WEAPON_SOUND();
		UNIT.SHOOTING_PHASE = -10;
	end;
end;

Weap_Mortar = BasicWeapon.make();

function Weap_Mortar:doIdle()
	if UNIT.SHOOTING_PHASE > 0 then
		UNIT.SHOOTING_PHASE = UNIT.SHOOTING_PHASE + 1;
		if UNIT.SHOOTING_PHASE > 20 then
			UNIT.SHOOTING_PHASE = 0;
		end;
	end;
end;

function Weap_Mortar:doDrawAttack(TIME, X, Y, DIRECTION, STARTX, STARTY)
	OW_DRAW_ATTACK(TIME, X, Y, DIRECTION, WEAP_ID);
end;

function Weap_Mortar:getsm()
	if OW_GET_UPGRADE_VALUE(UPG_MORTARACCURACY,UNIT.SIDE) > 0 then
		return 6
	else 
		return math.random(7);
	end;
end;

function Weap_Mortar:doFireWeapon(ATTACKTARGET, X, Y, FIRST)
	local sm = self:getsm();
	local tim = OW_DISTANCE(UNIT.XS,UNIT.YS,X,Y);
	if OW_INVALID_HEX(X+dxh[sm],Y+dyh[sm]) then
		sm = 6;
	end;
	OW_REGISTER_ATTACK(tim*3,WEAPONTYPE_LUAWEAPON,X+dxh[sm],Y+dyh[sm],6);
end;

function Weap_Mortar:doAttack(TIME, X, Y, DIRECTION, DAMAGE)
	local hx,hy,hex, j;
	local units = BasicList.make();
	
	for i=1,6 do
		hx,hy = X+dxh[i],Y+dyh[i];
		hex = OW_GET_HEX(hx,hy);		
		
		if OW_VALID_HEX(hx,hy) and (hex.UNIT ~= nil) then
			j = 1;
			while (j <= units.COUNT) and (units.LIST[j].ID ~= hex.UNIT.ID) do
				j = j + 1;
			end;
			
			if j > units.COUNT then
				units:add({ID=hex.UNIT.ID,AMOUNT=1});
			else
				if hex.UNIT.typ ~= TYPE_HUMAN then
					units.LIST[j].AMOUNT = units.LIST[j].AMOUNT+1;
				end;
			end;
		end;
	end;
	
	for i=1,units.COUNT do
		OW_WEAPON_APPLY_ATTACK_EX(units.LIST[i].ID,DAMAGE,units.LIST[i].AMOUNT/6,1);
	end;
end;

Weap_RocketLauncher = BasicWeapon.make();
function Weap_RocketLauncher:doFireWeapon(ATTACKTARGET, X, Y, FIRST)
	local sm = math.random(6);
	local tim = OW_DISTANCE(UNIT.XS,UNIT.YS,X,Y);
	OW_REGISTER_ATTACK(tim*2,WEAPONTYPE_LUAWEAPON,X,Y,sm);
end;

function Weap_RocketLauncher:doDrawAttack(TIME, X, Y, DIRECTION, STARTX, STARTY)
    --OW_DRAW_ATTACK(TIME, X, Y, DIRECTION, WEAP_ID);
    OW_DRAW_ATTACK_EX(TIME, X, Y, DIRECTION, 1, 0, 10, 4, 0);
end;

function Weap_RocketLauncher:getAmount(R)
	return math.round(100*(SETTING_ROCKET_RANGE-R)/(SETTING_ROCKET_RANGE));
end;


function Weap_RocketLauncher:doAttack(TIME, X, Y, DIRECTION, DAMAGE)
	local hx,hy,hex, j;
	local units = BasicList.make();
	
	hex = OW_GET_HEX(X,Y);
	
	if OW_VALID_HEX(X,Y) and (hex.UNIT ~= nil) then
		units:add({ID=hex.UNIT.ID,AMOUNT=100});
	end;
	
	for i=1,SETTING_ROCKET_RANGE do
		hx,hy = X+dxh[4]*i,Y+dyh[4]*i;

		for dir = 0, 5 do
			for d = 1, i do
				-- POPRAWKA: hex odswiezany dla kazdego pola (wczesniej liczony raz na pierscien => wielokrotne obrazenia)
				if OW_VALID_HEX(hx,hy) then hex = OW_GET_HEX(hx,hy); else hex = nil; end;
				if (hex ~= nil) and (hex.UNIT ~= nil) then
					j = 1;
					while (j <= units.COUNT) and (units.LIST[j].ID ~= hex.UNIT.ID) do
						j = j + 1;
					end;
			
					if j > units.COUNT then
						units:add({ID=hex.UNIT.ID,AMOUNT=self:getAmount(i)});
					else
						if hex.UNIT.typ ~= TYPE_HUMAN then
							units.LIST[j].AMOUNT = units.LIST[j].AMOUNT+self:getAmount(i);
						end;
					end;
				end;
				hx = hx+dxh[dir];
				hy = hy+dyh[dir];
			end;
		end;
	end;
	
	for i=1,units.COUNT do
		OW_WEAPON_APPLY_ATTACK_EX(units.LIST[i].ID,DAMAGE,units.LIST[i].AMOUNT/100,1);
	end;
end;

Weap_Laser = BasicWeapon.make();
function Weap_Laser:doFireWeapon(ATTACKTARGET, X, Y, FIRST)
	local tim = OW_DISTANCE(UNIT.XS,UNIT.YS,X,Y);
	OW_REGISTER_ATTACK(3+math.floor(tim/3),WEAPONTYPE_LUAWEAPON,X,Y,6);
end;

function Weap_Laser:doDrawAttack(TIME, X, Y, DIRECTION, STARTX, STARTY)
	OW_DRAW_ATTACK(TIME, X, Y, DIRECTION, WEAP_ID);
end;

function Weap_Laser:doAttack(TIME, X, Y, DIRECTION, DAMAGE)
	local hex;
	hex = OW_GET_HEX(X,Y);
	
	if OW_VALID_HEX(X,Y) and (hex.UNIT ~= nil) then
		if hex.UNIT.typ ~= TYPE_HUMAN then
			OW_WEAPON_APPLY_ATTACK_EX(hex.UNIT.ID,DAMAGE,1,1);
		else
			OW_WEAPON_APPLY_ATTACK_EX(hex.UNIT.ID,DAMAGE,1/3,1);
		end;
	end;
end;

Weap_MultiArrow = BasicWeapon.make();
function Weap_MultiArrow:doFireWeapon(ATTACKTARGET, X, Y, FIRST)
	local bt= OW_GET_BALISTA_TARGETS(UNIT.XS,UNIT.YS,X,Y);
	local tim = OW_DISTANCE(UNIT.XS,UNIT.YS,X,Y);
	
	for i=1,5 do
		if bt[i].X >= 0 then
			OW_REGISTER_ATTACK(tim*3,WEAPONTYPE_LUAWEAPON,bt[i].X,bt[i].Y,bt[i].SM);
		end;
	end;
end;

function Weap_MultiArrow:doDrawAttack(TIME, X, Y, DIRECTION, STARTX, STARTY)
	OW_DRAW_ATTACK(TIME, X, Y, DIRECTION, WEAP_ID);
end;

function Weap_MultiArrow:doAttack(TIME, X, Y, DIRECTION, DAMAGE)
	local hex;
	
	if DIRECTION == 6 then
		local units = self:doAttack_MakeUnitList(TIME, X, Y, DIRECTION, DAMAGE, true);
		for i=1,units.COUNT do
			OW_WEAPON_APPLY_ATTACK_EX(units.LIST[i].ID,DAMAGE,units.LIST[i].AMOUNT/3,1);
		end;
	else
		hex = OW_GET_HEX(X,Y);
		if OW_VALID_HEX(X,Y) and (hex.UNIT ~= nil) and (UNIT.ID ~= hex.UNIT.ID) then
			OW_WEAPON_APPLY_ATTACK_EX(hex.UNIT.ID,DAMAGE,1,1);
		end;
	end;
end;

Weap_Flame = BasicWeapon.make();
function Weap_Flame:doShoot(ATTACKTARGET, X, Y)
	if UNIT.SHOOTING_PHASE == 0 then
		OW_WEAPON_SOUND();
	end;
	UNIT.SHOOTING_PHASE = UNIT.SHOOTING_PHASE + 1;
	
	if math.mod(UNIT.SHOOTING_PHASE,2) == 0 then
		OW_FIRE_WEAPON(X,Y,UNIT.SHOOTING_PHASE==1);
	end;
end;

Weap_Flame.variation = {[0]=6,[1]=0,[2]=1,[3]=2,[4]=3,[5]=4,[6]=5,[7]=6,[8]=6,[9]=6};

function Weap_Flame:doFireWeapon(ATTACKTARGET, X, Y, FIRST)
	local tim = OW_DISTANCE(UNIT.XS,UNIT.YS,X,Y)*4+10;	
	local sm = OW_GET_DIRECTION(UNIT.XS,UNIT.YS,X,Y);	
	
	OW_REGISTER_ATTACK(tim,WEAPONTYPE_LUAWEAPON,X,Y,sm);
end;

function Weap_Flame:doDrawAttack(TIME, X, Y, DIRECTION, STARTX, STARTY)
	OW_DRAW_ATTACK(math.floor((TIME*5)/4), X, Y, DIRECTION, WEAP_ID);
end;

function Weap_Flame:doAttack(TIME, X, Y, DIRECTION, DAMAGE)
	local hex;
	
	if TIME <= 2 then
		self.variation[0] = 6;
	else
		self.variation[0] = DIRECTION;
	end;
	
	local DIR = self.variation[math.random(10)];
	
	local HX,HY = X+dxh[DIR],Y+dyh[DIR];
	
	hex = OW_GET_HEX(HX,HY);
	
	if OW_VALID_HEX(HX,HY) then
		if (hex.UNIT ~= nil) and (UNIT.ID ~= hex.UNIT.ID) then
			OW_WEAPON_APPLY_ATTACK_EX(hex.UNIT.ID,DAMAGE,1,1);
		end;
	
		local CanRemoveTask = (hex.ENV ~= nil) and (UNIT.ATTACK_TARGET == nil);
	
		if OW_CAN_BE_BURNED(HX,HY) then
			OW_BURN_ENVIRONMENT(HX,HY);
		else
			OW_DESTROY_ENVIRONMENT(HX,HY);
		end;
	
		hex = OW_GET_HEX(HX,HY);
	
		if CanRemoveTask and (hex.ENV == nil) then
			OW_REMOVE_FIRST_TASK();
		end;
	
		OW_CUT_HEX_GRASS(HX,HY,5);
		OW_CHANGE_SHADE_HEX_GRASS(HX,HY,-200);	
	end;
end;

Weap_Melee = BasicWeapon.make();
function Weap_Melee:doIdle()
	if UNIT.SHOOTING_PHASE > 0 then
		if UNIT.TYP == TYPE_VEHICLE then
			OW_WEAPON_SOUND_STOP();
		end;
	end;
	UNIT.SHOOTING_PHASE = 0;
end;

function Weap_Melee:doShoot(ATTACKTARGET, X, Y)
	if UNIT.SHOOTING_PHASE == 0 then
		OW_WEAPON_SOUND();
	end;
	UNIT.SHOOTING_PHASE = UNIT.SHOOTING_PHASE + 1;
	
	if math.mod(UNIT.SHOOTING_PHASE,4) == 1 then
		OW_FIRE_WEAPON(X,Y,UNIT.SHOOTING_PHASE==1);
	end;
end;

function Weap_Melee:doFireWeapon(ATTACKTARGET, X, Y, FIRST)
	OW_WEAPON_APPLY_ATTACK(1,1);
	
	if FIRST then
		local DA = WeaponList:getDefAttack();
		local t  = DA.AIMING_TIME+DA.FIRING_TIME;
	
		if unitIsMastodont(UNIT) then
			setUnitAnimate(ANIMTYPE_MASTODONT_ATTACK,t);
			if not OW_IS_UNIT_SPEC_SOUND_PLAYING() then
				OW_UNIT_PLAY_SPEC_SOUND(SPECSOUND_MASTODONTATTACK);
			end;
		elseif unitIsTiger(UNIT) then
			setUnitAnimate(ANIMTYPE_TIGER_ATTACK,t);
			
			UNIT.WEAPON_DIR = OW_GET_DIRECTION(UNIT.XS,UNIT.YS,X,Y)-UNIT.DIR;
			if UNIT.WEAPON_DIR > 1 then
				UNIT.WEAPON_DIR = UNIT.WEAPON_DIR - 6;
			end;
			if UNIT.WEAPON_DIR < -2 then
				UNIT.WEAPON_DIR = 0;
			end;
			
			OW_UNIT_PLAY_SPEC_SOUND(SPECSOUND_TIGERATTACK);
		elseif unitIsMeleeApe(UNIT) then
			setUnitAnimate(ANIMTYPE_APE_ATTACK,t);
			OW_UNIT_PLAY_SPEC_SOUND(SPECSOUND_APEMANATTACK);
		elseif unitIsNoble(UNIT) then
			setUnitAnimate(ANIMTYPE_NOBLE_ATTACK1+math.random(4),20);
			OW_UNIT_PLAY_SPEC_SOUND(SPECSOUND_NOBLEATTACK);
		end;
	end;
end;

Weap_Bulldozer = BasicWeapon.make();
Weap_Bulldozer.doIdle = Weap_Melee.doIdle;

function Weap_Bulldozer:doShoot(ATTACKTARGET, X, Y)
	local DA = WeaponList:getDefAttack();

	if UNIT.SHOOTING_PHASE == 0 then
		OW_ENGINE_SOUND();
	end;
	UNIT.SHOOTING_PHASE = UNIT.SHOOTING_PHASE + 1;
	
	local hex = OW_GET_HEX(UNIT.ATTACK_SITE_X,UNIT.ATTACK_SITE_Y);
	
	if (math.mod(UNIT.SHOOTING_PHASE,4) == 1) and ((UNIT.ATTACK_TARGET ~= nil) or (hex.ENV ~= nil)) then
		OW_FIRE_WEAPON(X,Y,UNIT.SHOOTING_PHASE==1);
	end;
	
	if (UNIT.SHOOTING_TICK == math.floor(DA.FIRING_TIME/4)) then	
		if (hex.ENV ~= nil) then
			OW_DESTROY_ENVIRONMENT(UNIT.ATTACK_SITE_X,UNIT.ATTACK_SITE_Y);
		end;
		
		if (UNIT.TASKS.COUNT > 0) and (UNIT.TASKS[1].TYP == TASK_ATTACK_PLACE) and (UNIT.TASKS[1].X == UNIT.ATTACK_SITE_X) and (UNIT.TASKS[1].Y == UNIT.ATTACK_SITE_Y) then
			OW_REMOVE_FIRST_TASK();
		end;	
	end;
end;

function Weap_Bulldozer:doFireWeapon(ATTACKTARGET, X, Y, FIRST)
	local sm = UNIT.DIR;
	
	local nx,ny = UNIT.XS+2*dxh[sm],UNIT.YS+2*dyh[sm];	
	OW_REGISTER_ATTACK(1,WEAPONTYPE_LUAWEAPON,nx,ny,sm);

	if FIRST then
		local DA = WeaponList:getDefAttack();
	
		UNIT.ACTIVITY     = ACT_BULLDOZER_FORWARD;
		UNIT.PHASE        = 1;
		UNIT.PHASE_COUNT  = DA.FIRING_TIME;
		UNIT.NEW_ACTIVITY = true;
	end;
end;

function Weap_Bulldozer:doAttack(TIME, X, Y, DIRECTION, DAMAGE)
	local XY = {};
	XY[1] = {x=X,y=Y};
	XY[2] = {x=X+dxh[math.mod(DIRECTION+2,6)],y=Y+dyh[math.mod(DIRECTION+2,6)]};
	XY[3] = {x=X+dxh[math.mod(DIRECTION+4,6)],y=Y+dyh[math.mod(DIRECTION+4,6)]};

	local units = self:doAttack_MakeUnitListEX(TIME, XY, 3, DIRECTION, DAMAGE, true);
	
	for i=1,units.COUNT do
		OW_WEAPON_APPLY_ATTACK_EX(units.LIST[i].ID,DAMAGE,1,1);
	end;
end;

Weap_SpaceShifting              = BasicWeapon.make();
Weap_SpaceShifting.doIdle       = Weap_Bazooka.doIdle;
Weap_SpaceShifting.doFireWeapon = Weap_Bazooka.doFireWeapon;
Weap_SpaceShifting.doShoot      = Weap_Bazooka.doShoot;
Weap_SpaceShifting.doDrawAttack = Weap_Bazooka.doDrawAttack;

function Weap_SpaceShifting:doAttack(TIME, X, Y, DIRECTION, DAMAGE)
	local units   = OW_GET_UNITS_WITHIN_RANGE(SETTING_SPACESHIFITNG_RANGE,X,Y);
	local upgrade = OW_GET_UPGRADE_VALUE(UPG_SPACESHIFTINGDISTANCE,UNIT.SIDE);
	local dir,target;
	
	for i=1,units.COUNT do		
		target = units.UNITS[i];
		
		if target.DISTANCE <= 0 then
			dir = math.random(6);
		else
			dir = OW_GET_DIRECTION(X,Y,target.XS,target.YS);
		end;
		
		OW_SPACESHIFT_UNIT(target.ID,math.floor(SETTING_SPACESHIFITNG_THROW_DIST[target.DISTANCE]*upgrade/100),dir)
	end;
end;

Weap_TimeShifting              = BasicWeapon.make();
Weap_TimeShifting.doIdle       = Weap_Bazooka.doIdle;
Weap_TimeShifting.doFireWeapon = Weap_Bazooka.doFireWeapon;
Weap_TimeShifting.doShoot      = Weap_Bazooka.doShoot;
Weap_TimeShifting.doDrawAttack = Weap_Bazooka.doDrawAttack;

function Weap_TimeShifting:doAttack(TIME, X, Y, DIRECTION, DAMAGE)
	local upgrade  = OW_GET_UPGRADE_VALUE(UPG_TAURAD,UNIT.SIDE);	
	local duration = math.floor(SETTING_TIMESHIFITNG_DURATION*upgrade/100);
	local range    = math.floor(SETTING_TIMESHIFITNG_RANGE*upgrade/100);
	
	OW_REGISTER_SPECIAL_ATTACK(duration,WEAPONTYPE_TIMESLOWDOWN,X,Y,0,range);
	OW_REGISTER_TIMESHIFTING(X,Y,range);
end;

Weap_DoubleLaser          = BasicWeapon.make();
Weap_DoubleLaser.doAttack = Weap_Laser.doAttack;

function Weap_DoubleLaser:doFireWeapon(ATTACKTARGET, X, Y, FIRST)
	local tim = 10;
	DMG = {};
	DMG[1] = UNIT.DAMAGE[1]*4;
	DMG[2] = UNIT.DAMAGE[2]*4;
	DMG[3] = UNIT.DAMAGE[3]*4;
	OW_REGISTER_ATTACK_EX(10,WEAPONTYPE_LUAWEAPON,X,Y,6,DMG);
end;

function Weap_DoubleLaser:doShoot(ATTACKTARGET, X, Y)
end;

function Weap_DoubleLaser:doDrawAttack(TIME, X, Y, DIRECTION, STARTX, STARTY)
	OW_DRAW_ATTACK(TIME, X, Y, DIRECTION, WEAP_ID);
end;

function Weap_DoubleLaser:doProcessActivity()

	local DA = WeaponList:getDefAttack();	
	local AT = nil;
	
	if not OW_GET_STOP_ACTION() and OW_UNIT_READY_FOR_FIRE() and (UNIT.WEAPON_LOADED == 0) and ((math.mod(UNIT.ID+OW_GET_TICK(),DA.AIMING_TIME2) == 0)) then
		AT = OW_UNIT_SELECT_ATTACK_TARGET();
	end;
	
	if (AT ~= nil) and OW_UNIT_TARGET_IN_RANGE() then
		OW_FIRE_WEAPON(AT.XS,AT.YS,true,WEAPONTYPE_DOUBLELASER2);
	end;
	
	UNIT.ATTACK_TARGET = 0;

	return true;
end;

Weap_DoubleLaser2              = BasicWeapon.make();
Weap_DoubleLaser2.doAttack     = Weap_DoubleLaser.doAttack;
Weap_DoubleLaser2.doFireWeapon = Weap_DoubleLaser.doFireWeapon;

function Weap_DoubleLaser2:doShoot(ATTACKTARGET, X, Y)
end;

function Weap_DoubleLaser2:doDrawAttack(TIME, X, Y, DIRECTION, STARTX, STARTY)
	OW_DRAW_ATTACK(TIME, X, Y, DIRECTION, WEAP_ID);
end;

Weap_Kamikaze = BasicWeapon.make();

function Weap_Kamikaze:doUpdateParameters() -- can be used to modify damage based on upgrades
	local upg = OW_GET_UPGRADE_VALUE(UPG_EXPLOSIVESSTRENGTH,UNIT.SIDE)/100;
	for i=1,3 do
		UNIT.DAMAGE[i] = math.floor(UNIT.DAMAGE[i]*upg);
	end;
end;

function Weap_Kamikaze:doShoot(ATTACKTARGET, X, Y)
	OW_WEAPON_SOUND();
	UNIT.SHOOTING_PHASE = UNIT.SHOOTING_PHASE + 1;
	OW_FIRE_WEAPON(X,Y,UNIT.SHOOTING_PHASE == 1);
end;

function Weap_Kamikaze:doFireWeapon(ATTACKTARGET, X, Y, FIRST)
	OW_REGISTER_ATTACK(1,WEAPONTYPE_LUAWEAPON,X,Y,6);
end;

function Weap_Kamikaze:doAttack(TIME, X, Y, DIRECTION, DAMAGE)
	local prange = 0;
	if UNIT.typ == TYPE_VEHICLE then
		prange = 1;
	end;
	
	local hx,hy,hex;
	local units = BasicList.make();
	
	for vzd = 1+prange, SETTING_KAMIKAZE_RANGE+prange do
		hx,hy = X+dxh[4]*vzd, Y+dyh[4]*vzd;
		for dir = 0,5 do
			for i = 1,vzd do
				if OW_VALID_HEX(hx,hy) then
					if UNIT.typ == TYPE_VEHICLE then
						if vzd <= 3 then
							OW_DESTROY_ENVIRONMENT(hx,hy);
						else
							OW_BURN_ENVIRONMENT(hx,hy);
						end;
					end;
					
					hex = OW_GET_HEX(hx,hy);
					if (hex.UNIT ~= nil) and (hex.UNIT.ID ~= UNIT.ID) then
						j = 1;
						while (j <= units.COUNT) and (units.LIST[j].ID ~= hex.UNIT.ID) do
							j = j + 1;
						end;
			
						if j > units.COUNT then
							units:add({ID=hex.UNIT.ID,AMOUNT=math.round(100*(SETTING_KAMIKAZE_RANGE-vzd+1+prange)/SETTING_KAMIKAZE_RANGE)});
						else
							if hex.UNIT.typ ~= TYPE_HUMAN then
								units.LIST[j].AMOUNT = units.LIST[j].AMOUNT+math.round(100*(SETTING_KAMIKAZE_RANGE-vzd+1+prange)/SETTING_KAMIKAZE_RANGE);
							end;
						end;
					end;
				end;
				hx = hx + dxh[dir];
				hy = hy + dyh[dir];
			end;			
		end;
	end;
	
	for i = 1,units.COUNT do
		OW_WEAPON_APPLY_ATTACK_EX(units.LIST[i].ID,DAMAGE,units.LIST[i].AMOUNT/100,1/2);
	end;
	
	OW_HEX_EXPLOSION_EFFECT(X,Y);
	OW_DRAW_EXPLOSION(X,Y,6,EXPLOSION_MINE,1,0);
	OW_SAILEVENT1(SAILEVENT_UNITKAMIKAZED,UNIT.ID);
	OW_DESTROY_UNIT(UNIT.ID);
end;

Weap_SiberiteRocket = BasicWeapon.make();

function Weap_SiberiteRocket:doDrawAttack(TIME, X, Y, DIRECTION, STARTX, STARTY)
	OW_DRAW_ATTACK(TIME, X, Y, DIRECTION, WEAP_ID);
end;

function Weap_SiberiteRocket:doShoot(ATTACKTARGET, X, Y)
	UNIT.ACTIVITY          = ACT_ANIMATE;
	UNIT.ACTIVITY_TARGET_X = X;
	UNIT.ACTIVITY_TARGET_Y = Y;
	UNIT.PHASE             = 1;
	UNIT.PHASE_COUNT       = 20;
	UNIT.NEW_ACTIVITY      = true;
	OW_WEAPON_SOUND();	
	if (UNIT.TASKS.COUNT > 0) and isInArray(UNIT.TASKS[1].TYP,{TASK_ATTACK,TASK_ATTACK_PLACE}) then
		OW_REMOVE_FIRST_TASK();
	end;
end;

function Weap_SiberiteRocket:doFireWeapon(ATTACKTARGET, X, Y, FIRST)
	local sm = math.random(6);
	local tim = OW_DISTANCE(UNIT.XS,UNIT.YS,X,Y)*2;
	OW_REGISTER_ATTACK(tim,WEAPONTYPE_LUAWEAPON,X,Y,sm);
end;

function Weap_SiberiteRocket:doAttack(TIME, X, Y, DIRECTION, DAMAGE)
	OW_REGISTER_SPECIAL_ATTACK_EX(SETTING_SIBERITEEXPLOSION_DURATION,WEAPONTYPE_SIBERITEEXPLOSION,X,Y,0,0,SETTING_SIBERITEEXPLOSION_DAMAGE);
	if UNIT.ID > 0 then
		OW_SAILEVENT3(SAILEVENT_UNITKAMIKAZED,UNIT.ID,X,Y);
	end;
end;

Weap_Dismantle = BasicWeapon.make();

function Weap_Dismantle:doUpdateParameters() -- can be used to modify damage based on upgrades
	UNIT.DAMAGE = OW_GET_HUMAN_DISMANTLE_DAMAGE(); -- note: returns 0's for damage if its not a human
end;

function Weap_Dismantle:doShoot(ATTACKTARGET, X, Y)
	UNIT.SHOOTING_PHASE = 1;
	OW_FIRE_WEAPON(X,Y,true);
end;

function Weap_Dismantle:doFireWeapon(ATTACKTARGET, X, Y, FIRST)
	OW_WEAPON_APPLY_ATTACK(1,0.5);
end;

Weap_RifleLaser = BasicWeapon.make();
Weap_RifleLaser.doShoot      = Weap_Rifle.doShoot;
Weap_RifleLaser.doFireWeapon = Weap_Laser.doFireWeapon;
Weap_RifleLaser.doAttack     = Weap_Laser.doAttack;

function Weap_RifleLaser:doDrawAttack(TIME, X, Y, DIRECTION, STARTX, STARTY)
	OW_DRAW_ATTACK(TIME, X, Y, DIRECTION, WEAPONTYPE_LASER);
end;

--[[
 WEAPON REPAIR
--]]

Weap_Repair = BasicWeapon.make();

function Weap_Repair:doShoot(ATTACKTARGET, X, Y)
end;

function Weap_Repair:doFireWeapon(ATTACKTARGET, X, Y, FIRST)
end;

function Weap_Repair:doProcessActivity()

	local DA = WeaponList:getDefAttack();
	local T = nil;
	
	local ATT = OW_GET_ATTITUDES();
	
	local BEST = nil;
	
	local units = OW_GET_UNITS_WITHIN_RANGE(5,UNIT.XS,UNIT.YS);
	
	for i=1,units.COUNT do
		T = OW_GET_UNIT(units.UNITS[i].ID);
		
		if (T.HEALTH < T.MAXHEALTH) and (ATT[T.SIDE][UNIT.SIDE] == ATT_FRIEND) and isInArray(T.TYP,{TYPE_VEHICLE,TYPE_BUILDING}) then			
			if (BEST == nil) or (T.MAXHEALTH-T.HEALTH) > BEST.MAXHEALTH-BEST.HEALTH then
				BEST = T;
			end;
		end;
	end;
	
	local dorepair = not OW_GET_STOP_ACTION() and OW_UNIT_READY_FOR_FIRE_IGNORE_NONCOMBAT() and (UNIT.WEAPON_LOADED == 0) and ((math.mod(UNIT.ID+OW_GET_TICK(),DA.AIMING_TIME2) == 0));
	
	if BEST ~= nil then
		if dorepair then
			OW_SET_UNIT_HEALTH(BEST.ID,BEST.HEALTH+20);
			OW_FIRE_WEAPON_EX(BEST.ID,BEST.XS,BEST.YS,true);
		end;
		
		if UNIT.ACTIVITY == ACT_REPAIR_BUILDING then		
			UNIT.PHASE = UNIT.PHASE + 1;
			if UNIT.PHASE > UNIT.PHASE_COUNT then
				UNIT.PHASE = UNIT.PHASE_COUNT;
			end;
		elseif not isInArray(UNIT.ACTIVITY,{ACT_FORWARD_LEFT,ACT_FORWARD,ACT_FORWARD_RIGHT,ACT_BACK_RIGHT,ACT_BACK,ACT_BACK_LEFT,ACT_LEFT,ACT_RIGHT})  then
			UNIT.ACTIVITY        = ACT_REPAIR_BUILDING;
			UNIT.PHASE           = 1;
			UNIT.PHASE_COUNT     = 50;
			UNIT.NEW_ACTIVITY    = true;
			UNIT.ACTIVITY_TARGET = 0;
		end;
	elseif UNIT.ACTIVITY == ACT_REPAIR_BUILDING then
		UNIT.ACTIVITY        = ACT_NONE;
		UNIT.PHASE           = 1;
		UNIT.PHASE_COUNT     = 1;
		UNIT.NEW_ACTIVITY    = true;
		UNIT.ACTIVITY_TARGET = 0;
	end;
	
	UNIT.ATTACK_TARGET = 0;

	return true;
end;

--[[
 WEAPON VEHICLE REPAIR MODULE
--]]

Weap_VehicleRepairModule = BasicWeapon.make();

function Weap_VehicleRepairModule:doShoot(ATTACKTARGET, X, Y)
end;

function Weap_VehicleRepairModule:doFireWeapon(ATTACKTARGET, X, Y, FIRST)
end;

function Weap_VehicleRepairModule:doProcessActivity()

	local DA = WeaponList:getDefAttack();
	local T = nil;
	
	local ATT = OW_GET_ATTITUDES();
	
	local BEST = nil;
	
	local units = OW_GET_UNITS_WITHIN_RANGE(5,UNIT.XS,UNIT.YS);
	
	for i=1,units.COUNT do
		T = OW_GET_UNIT(units.UNITS[i].ID);
		
		if (T.HEALTH < T.MAXHEALTH) and (ATT[T.SIDE][UNIT.SIDE] == ATT_FRIEND) and T.TYP == TYPE_VEHICLE then			
			if (BEST == nil) or (T.MAXHEALTH-T.HEALTH) > BEST.MAXHEALTH-BEST.HEALTH then
				BEST = T;
			end;
		end;
	end;
	
	local dorepair = not OW_GET_STOP_ACTION() and OW_UNIT_READY_FOR_FIRE_IGNORE_NONCOMBAT() and (UNIT.WEAPON_LOADED == 0) and ((math.mod(UNIT.ID+OW_GET_TICK(),DA.AIMING_TIME2) == 0));
	
	if BEST ~= nil then
		if dorepair then
			OW_SET_UNIT_HEALTH(BEST.ID,BEST.HEALTH+20);
			OW_FIRE_WEAPON_EX(BEST.ID,BEST.XS,BEST.YS,true);
		end;
		
		if UNIT.ACTIVITY == ACT_REPAIR_BUILDING then		
			UNIT.PHASE = UNIT.PHASE + 1;
			if UNIT.PHASE > UNIT.PHASE_COUNT then
				UNIT.PHASE = UNIT.PHASE_COUNT;
			end;
		elseif not isInArray(UNIT.ACTIVITY,{ACT_FORWARD_LEFT,ACT_FORWARD,ACT_FORWARD_RIGHT,ACT_BACK_RIGHT,ACT_BACK,ACT_BACK_LEFT,ACT_LEFT,ACT_RIGHT})  then
			UNIT.ACTIVITY        = ACT_REPAIR_BUILDING;
			UNIT.PHASE           = 1;
			UNIT.PHASE_COUNT     = 50;
			UNIT.NEW_ACTIVITY    = true;
			UNIT.ACTIVITY_TARGET = 0;
		end;
	elseif UNIT.ACTIVITY == ACT_REPAIR_BUILDING then
		UNIT.ACTIVITY        = ACT_NONE;
		UNIT.PHASE           = 1;
		UNIT.PHASE_COUNT     = 1;
		UNIT.NEW_ACTIVITY    = true;
		UNIT.ACTIVITY_TARGET = 0;
	end;
	
	UNIT.ATTACK_TARGET = 0;

	return true;
end;

--[[
 WEAPON PRISM
--]]

Weap_Prism = BasicWeapon.make();
function Weap_Prism:doFireWeapon(ATTACKTARGET, X, Y, FIRST)
	local tim = OW_DISTANCE(UNIT.XS,UNIT.YS,X,Y);
	OW_REGISTER_ATTACK(3+math.floor(tim/3),WEAPONTYPE_PRISM,X,Y,6);
end;

function Weap_Prism:doDrawAttack(TIME, X, Y, DIRECTION, STARTX, STARTY)
	OW_DRAW_ATTACK(TIME, X, Y, DIRECTION, WEAPONTYPE_LASER, false, STARTX, STARTY);
end;

function Weap_Prism:doAttack(TIME, X, Y, DIRECTION, DAMAGE)
	local hex;
	hex = OW_GET_HEX(X,Y);
	   local T = nil;
	
	local ATT = OW_GET_ATTITUDES();
	
	if OW_VALID_HEX(X,Y) and (hex.UNIT ~= nil) then
		if hex.UNIT.typ ~= TYPE_HUMAN then
			OW_WEAPON_APPLY_ATTACK_EX(hex.UNIT.ID,DAMAGE,1,1);
		else
			OW_WEAPON_APPLY_ATTACK_EX(hex.UNIT.ID,DAMAGE,1/3,1);
		end;
		
		local units = OW_GET_UNITS_WITHIN_RANGE(4,X,Y);
		local u;
		
		for i = 1,units.COUNT do
			u = units.UNITS[i];
			T = OW_GET_UNIT(u.ID);
			if u.ID ~= hex.UNIT.ID and (ATT[T.SIDE][UNIT.SIDE] ~= ATT_FRIEND) then
				OW_REGISTER_ATTACK(3+math.floor(u.DISTANCE/3),WEAPONTYPE_PRISM2,u.XS,u.YS,6,X,Y);
			end;
		end;

---		OW_REGISTER_SPECIAL_ATTACK_EX(35*5,WEAPONTYPE_TEST,X,Y,6,0,SETTING_CONTAMINATION_TEST_DAMAGE,UNIT.ID); -- contamination test
	end;
end;

Weap_Prism2              = BasicWeapon.make();
Weap_Prism2.doFireWeapon = Weap_Laser.doFireWeapon;
Weap_Prism2.doAttack     = Weap_Laser.doAttack;

function Weap_Prism2:doDrawAttack(TIME, X, Y, DIRECTION, STARTX, STARTY)
	OW_DRAW_ATTACK(TIME, X, Y, DIRECTION, WEAPONTYPE_LASER, false, STARTX, STARTY);
end;

SpecWeap_Mine = SpecialWeapon.make();
function SpecWeap_Mine:doAttack(TIME, X, Y, DIRECTION, DAMAGE)
	local side, unitid = 0, 0;
	if (UNIT.ID ~= nil) then
		side   = UNIT.SIDE;
		unitid = UNIT.ID;
	end;	
	
	local upgrade = OW_GET_UPGRADE_VALUE(UPG_EXPLOSIVESSTRENGTH,side);
	
	for i=1,3 do
		DAMAGE[i] = DAMAGE[i]*upgrade;
	end;
	
	local hx,hy,hex;
	local units = BasicList.make();
	
	if OW_VALID_HEX(X,Y) then
		hex = OW_GET_HEX(X,Y);
		if (hex.UNIT ~= nil) then
			units:add({ID=hex.UNIT.ID,AMOUNT=100});
		end;
	end;
	
	for vzd = 1, SETTING_MINE_RANGE do
		hx,hy = X+dxh[4]*vzd, Y+dyh[4]*vzd;
		for dir = 0,5 do
			for i = 1,vzd do
				if OW_VALID_HEX(hx,hy) then
					if vzd == 1 then
						OW_DESTROY_ENVIRONMENT(hx,hy);
					end;
					
					hex = OW_GET_HEX(hx,hy);
					if (hex.UNIT ~= nil) then
						j = 1;	
						while (j <= units.COUNT) and (units.LIST[j].ID ~= hex.UNIT.ID) do
							j = j + 1;
						end;
			
						if j > units.COUNT then
							units:add({ID=hex.UNIT.ID,AMOUNT=math.round(100*(SETTING_MINE_RANGE-vzd+1)/SETTING_MINE_RANGE)});
						else
							if hex.UNIT.typ ~= TYPE_HUMAN then
								units.LIST[j].AMOUNT = units.LIST[j].AMOUNT+math.round(100*(SETTING_MINE_RANGE-vzd+1)/SETTING_MINE_RANGE);
							end;
						end;
					end;
				end;
				hx = hx + dxh[dir];
				hy = hy + dyh[dir];
			end;			
		end;
	end;
	
	for i = 1,units.COUNT do
		OW_WEAPON_APPLY_ATTACK_EX(units.LIST[i].ID,DAMAGE,units.LIST[i].AMOUNT/100,1/3,unitid);
	end;
	
	OW_HEX_EXPLOSION_EFFECT(X,Y);
	OW_DRAW_EXPLOSION(X,Y,6,EXPLOSION_MINE,1,0);
	
	OW_SET_SPECIAL_ATTACK_TIME(0);
end;

--[[
 SPECIALWEAPON CONTAMINATION
--]]

SpecWeap_Contamination = SpecialWeapon.make();
function SpecWeap_Contamination:doAttack(TIME, X, Y, DIRECTION, DAMAGE)
	TIME = TIME-1;
	
	local units = OW_GET_UNITS_WITHIN_RANGE(100,X,Y);
	local unit, vzd, T;	
	local hex;
	
	if (TIME > 0) then
		for i = 1,units.COUNT do
			unit = units.UNITS[i];
			vzd  = math.floor(RVZD[X-unit.XS][Y-unit.YS] / 86);
			if (vzd <= SETTING_CONTAMINATION_RANGE) and (math.mod(unit.ID+OW_GET_TICK(),SETTING_CONTAMINATION_PERIOD) == 0) then
				if (vzd == 0) then
					vzd = 1;
				end;
				--TODO: Disable Exclamations
				OW_WEAPON_APPLY_ATTACK_EX(unit.ID,DAMAGE,(SETTING_CONTAMINATION_RANGE-vzd+1)/(SETTING_CONTAMINATION_RANGE+1),1);
				--TODO: Enable Exclamations
				--TODO: ProcessExclamation ex_deposit_contaminated
			end;
		end;
	else
		for i = 1,units.COUNT do
			unit = units.UNITS[i];
			vzd  = unit.DISTANCE;
			T    = OW_GET_UNIT(unit.ID);
			if (vzd <= SETTING_CONTAMINATION_RANGE) and (isInArray(T.TYP,{TYPE_VEHICLE,TYPE_BUILDING}) or (T.INSIDE_UNIT == nil)) then
				if (vzd == 0) then
					vzd = 1;
				end;
				--TODO: Disable Exclamations
				OW_WEAPON_APPLY_ATTACK_EX(unit.ID,SETTING_CONTAMINATION_EXPLOSIONDAMAGE,(SETTING_CONTAMINATION_RANGE-vzd+1)/(SETTING_CONTAMINATION_RANGE+1),1);
				--TODO: Enable Exclamations
			end;
			
			if (vzd <= SETTING_CONTAMINATION_RANGE*2) then
				--TODO: ProcessExclamation ex_deposit_destroyed
			end;
		end;
		OW_DESTROY_SOURCE(X,Y,SPEC_SIBERIUM);
		OW_SAILEVENT2(SAILEVENT_SIBERITEDEPOSITDESTROYED,X,Y);
		
		hex = OW_GET_HEX(X,Y);
		if (hex.UNIT ~= nil) then
			OW_SET_UNIT_HEALTH(hex.UNIT.ID,0);
		end;
	end;
	
	if OW_GET_SOURCE(X,Y,-1) ~= SPEC_SIBERIUM then
		TIME = 0;
	end;
	
	OW_SET_SPECIAL_ATTACK_TIME(TIME);
end;

--[[
 =====================================================================
  SOWIECKA SUPREMACJA - WLASNE BRONIE LUA (poprawione przez Claude)
  Radiacja (102-104), miny 230-232, pole czasu (235),
  dzialo alaskitowe (98), rozpylacz toksyn (97).
 =====================================================================
--]]

--[[
 SPECIALWEAPON CONTAMINATION CUSTOM (-102/-103/-104)
 Zasieg brany z WEAPON_ID (3/4/5 hexy, tak jak w weapontypeextra.txt),
 a nie z SETTING_CONTAMINATION_RANGE (10), ktory jest dla zloza syberytu.
--]]

SpecWeap_Contamination_Custom = SpecialWeapon.make();
function SpecWeap_Contamination_Custom:doAttack(TIME, X, Y, DIRECTION, DAMAGE)
	TIME = TIME-1;

	local range = SETTING_CUSTOM_CONTAM_RANGE[WEAP_ID] or 3;
	local units = OW_GET_UNITS_WITHIN_RANGE(range,X,Y);
	local unit, vzd, T;

	for i = 1,units.COUNT do
		unit = units.UNITS[i];
		vzd  = unit.DISTANCE;
		if (vzd <= range) and (math.mod(unit.ID+OW_GET_TICK(),SETTING_CONTAMINATION_PERIOD) == 0) then
			T = OW_GET_UNIT(unit.ID);
			-- radiacja rani tylko ludzi stojacych na zewnatrz (pojazdy i budynki nie dostaja
			-- obrazen od radiacji, ludzie w budynkach/pojazdach sa oslonieci jak w oryginale)
			if (T ~= nil) and (T.TYP == TYPE_HUMAN) and (T.INSIDE_UNIT == nil) then
				if (vzd == 0) then
					vzd = 1;
				end;
				OW_WEAPON_APPLY_ATTACK_EX(unit.ID,DAMAGE,(range-vzd+1)/(range+1),1);
				if T.TYP == TYPE_HUMAN then
					radiationExclamation(unit.ID);
				end;
			end;
		end;
	end;

	if TIME < 0 then
		TIME = 0;
	end;
	OW_SET_SPECIAL_ATTACK_TIME(TIME);
end;

--[[
 WSPOLNY WYBUCH MINY (obrazenia od wybuchu dla min 230-232)
 Obrazenia biora sie z SETTING_*MINE_DAMAGE (w jednostkach z plikow txt),
 skalowane ulepszeniem materialow wybuchowych (100 / 115 / 140 = %).
--]]

function customMineExplosion(X, Y, BASEDAMAGE, SIDE, UNITID, INCOMINGDAMAGE)
	local upgrade = OW_GET_UPGRADE_VALUE(UPG_EXPLOSIVESSTRENGTH,SIDE);
	if (upgrade == nil) or (upgrade <= 0) then
		upgrade = 100;
	end;

	local damage = {};
	for i=1,3 do
		damage[i] = math.floor(BASEDAMAGE[i]*upgrade/100);
	end;

	debugLog('MINE '..WEAP_ID..' side='..tostring(SIDE)..' upg='..tostring(upgrade)..' inDMG='..dmgToStr(INCOMINGDAMAGE)..' outDMG='..dmgToStr(damage));

	local hx,hy,hex,j;
	local units = BasicList.make();

	if OW_VALID_HEX(X,Y) then
		hex = OW_GET_HEX(X,Y);
		if (hex.UNIT ~= nil) then
			units:add({ID=hex.UNIT.ID,AMOUNT=100});
		end;
	end;

	for vzd = 1, SETTING_MINE_RANGE do
		hx,hy = X+dxh[4]*vzd, Y+dyh[4]*vzd;
		for dir = 0,5 do
			for i = 1,vzd do
				if OW_VALID_HEX(hx,hy) then
					if vzd == 1 then
						OW_DESTROY_ENVIRONMENT(hx,hy);
					end;

					hex = OW_GET_HEX(hx,hy);
					if (hex.UNIT ~= nil) then
						j = 1;
						while (j <= units.COUNT) and (units.LIST[j].ID ~= hex.UNIT.ID) do
							j = j + 1;
						end;

						if j > units.COUNT then
							units:add({ID=hex.UNIT.ID,AMOUNT=math.round(100*(SETTING_MINE_RANGE-vzd+1)/SETTING_MINE_RANGE)});
						else
							if hex.UNIT.typ ~= TYPE_HUMAN then
								units.LIST[j].AMOUNT = units.LIST[j].AMOUNT+math.round(100*(SETTING_MINE_RANGE-vzd+1)/SETTING_MINE_RANGE);
							end;
						end;
					end;
				end;
				hx = hx + dxh[dir];
				hy = hy + dyh[dir];
			end;
		end;
	end;

	for i = 1,units.COUNT do
		OW_WEAPON_APPLY_ATTACK_EX(units.LIST[i].ID,damage,units.LIST[i].AMOUNT/100,1/3,UNITID);
	end;

	OW_HEX_EXPLOSION_EFFECT(X,Y);
	OW_DRAW_EXPLOSION(X,Y,6,EXPLOSION_MINE,1,0);
end;

--[[
 NOWE MINY - MINA TELEPORTACYJNA (230)
--]]

SpecWeap_TepMine = SpecialWeapon.make();

function SpecWeap_TepMine:doAttack(TIME, X, Y, DIRECTION, DAMAGE)
	local side, unitid = getShooterSideAndId();

	customMineExplosion(X, Y, SETTING_TEPMINE_DAMAGE, side, unitid, DAMAGE);

	-- teleportacja (jak Weap_SpaceShifting, ale bez UNIT.SIDE, ktorego mina moze nie miec)
	local upgradeTp = OW_GET_UPGRADE_VALUE(UPG_SPACESHIFTINGDISTANCE,side);
	if (upgradeTp == nil) or (upgradeTp <= 0) then
		upgradeTp = 100;
	end;

	local unitsTp = OW_GET_UNITS_WITHIN_RANGE(SETTING_SPACESHIFITNG_RANGE,X,Y);
	local dir,target,dist;

	for i=1,unitsTp.COUNT do
		target = unitsTp.UNITS[i];
		dist   = SETTING_SPACESHIFITNG_THROW_DIST[target.DISTANCE];

		if dist ~= nil then
			if target.DISTANCE <= 0 then
				dir = math.random(6);
			else
				dir = OW_GET_DIRECTION(X,Y,target.XS,target.YS);
			end;

			OW_SPACESHIFT_UNIT(target.ID,math.floor(dist*upgradeTp/100),dir);
		end;
	end;

	OW_SET_SPECIAL_ATTACK_TIME(0);
end;

--[[
 NOWE MINY - MINA RADIACYJNA (231)
--]]

SpecWeap_ContaMine = SpecialWeapon.make();

function SpecWeap_ContaMine:doAttack(TIME, X, Y, DIRECTION, DAMAGE)
	local side, unitid = getShooterSideAndId();

	customMineExplosion(X, Y, SETTING_CONTAMINE_DAMAGE, side, unitid, DAMAGE);
	registerCustomContamination(X, Y, side);

	OW_SET_SPECIAL_ATTACK_TIME(0);
end;

--[[
 NOWE MINY - MINA SPOWALNIAJACA (232)
 Dziala jak bazooka czasowa:
  - OW_REGISTER_SPECIAL_ATTACK(duration, 21, ...) = samo spowolnienie, trwa "duration" tickow,
  - OW_REGISTER_TIMESHIFTING(X,Y,range)            = iskierki (particle), czas trwania ustala silnik.
 Kazde wywolanie OW_REGISTER_TIMESHIFTING dokłada nowe iskierki, dlatego wywolujemy je TYLKO RAZ
 (wczesniejsze "odswiezanie" co 10 tickow powodowalo niekonczace sie particle).
 Oryginalny blad (spowolnienie krotsze niz particle): mina brala ulepszenie Tau-rad z UNIT.SIDE,
 a mina nie ma strzelca => duration ~0. Teraz strona jest odczytywana bezpiecznie.
 Jesli spowolnienie dalej konczy sie przed iskierkami, zwieksz SETTING_TIMEMINE_DURATION.
--]]

SpecWeap_TimeMine = SpecialWeapon.make();

function SpecWeap_TimeMine:doAttack(TIME, X, Y, DIRECTION, DAMAGE)
	local side, unitid = getShooterSideAndId();

	customMineExplosion(X, Y, SETTING_TIMEMINE_DAMAGE, side, unitid, DAMAGE);

	local upgrade = OW_GET_UPGRADE_VALUE(UPG_TAURAD,side);
	if (upgrade == nil) or (upgrade <= 0) then
		upgrade = 100;
	end;

	local duration = math.floor(SETTING_TIMEMINE_DURATION*upgrade/100);
	local range    = math.floor(SETTING_TIMEMINE_RANGE*upgrade/100);

	debugLog('TIMEMINE side='..tostring(side)..' upg='..tostring(upgrade)..' duration='..duration..' range='..range);

	OW_REGISTER_SPECIAL_ATTACK(duration,WEAPONTYPE_TIMESLOWDOWN,X,Y,0,range);
	OW_REGISTER_TIMESHIFTING(X,Y,range);

	OW_SET_SPECIAL_ATTACK_TIME(0);
end;

--[[
 NOWE MINY - MINA USYPIAJACA (233)
 Wybuch gazu bez obrazen (domyslnie). Kazda nieprzyjazna jednostka w zasiegu
 dostaje zdarzenie 7102 -> SAIL usypia czlowieka (albo kierowce pojazdu)
 przez ForceSleep i budzi go po czasie z ulepszenia 47 (2/4/6/8 s).
--]]

SpecWeap_SleepMine = SpecialWeapon.make();

function SpecWeap_SleepMine:doAttack(TIME, X, Y, DIRECTION, DAMAGE)
	local side, unitid = getShooterSideAndId();

	if (SETTING_SLEEPMINE_DAMAGE[1] > 0) or (SETTING_SLEEPMINE_DAMAGE[2] > 0) or (SETTING_SLEEPMINE_DAMAGE[3] > 0) then
		customMineExplosion(X, Y, SETTING_SLEEPMINE_DAMAGE, side, unitid, DAMAGE);
	else
		OW_DRAW_EXPLOSION(X,Y,6,EXPLOSION_TIME_BAZOOKA_IMPACT,1,0);
	end;

	-- dym nad mina i w 3 losowych miejscach + dzwiek (robi SAIL: AddParticleCloud_XY / PlaySoundXY)
	OW_SAILEVENT7(SAILEVENT_SAILEVENTCUSTOM,SAILCUSTOM_SLEEP_GAS,X,Y,side,0,0,0);

	local seconds = OW_GET_UPGRADE_VALUE(UPG_SOPOROFICDURATION,side);
	if (seconds == nil) or (seconds <= 0) then
		seconds = SETTING_SLEEPMINE_DURATION_DEF;
	end;
	local duration = math.floor(seconds*35*SETTING_SLEEPMINE_DURATION_MULT);

	local units = OW_GET_UNITS_WITHIN_RANGE(SETTING_SLEEPMINE_RANGE,X,Y);
	local T;

	for i=1,units.COUNT do
		T = OW_GET_UNIT(units.UNITS[i].ID);

		if (T ~= nil) and ((T.TYP == TYPE_HUMAN) or (T.TYP == TYPE_VEHICLE)) then
			if SETTING_SLEEPMINE_FRIENDLY or (side == 0) or (T.SIDE ~= side) then
				debugLog('SLEEPMINE side='..tostring(side)..' target='..T.ID);
				OW_SAILEVENT7(SAILEVENT_SAILEVENTCUSTOM,SAILCUSTOM_SLEEP_UNIT,T.ID,duration,side,0,0,0);
			end;
		end;
	end;

	OW_SET_SPECIAL_ATTACK_TIME(0);
end;

--[[
 ALASKITE GUN (98)
--]]

Weap_GunAlaskite              = BasicWeapon.make();
Weap_GunAlaskite.doIdle       = Weap_Gun.doIdle;
Weap_GunAlaskite.doFireWeapon = Weap_Gun.doFireWeapon;
Weap_GunAlaskite.doDrawAttack = Weap_Gun.doDrawAttack;

function Weap_GunAlaskite:doAttack(TIME, X, Y, DIRECTION, DAMAGE)
	local units = self:doAttack_MakeUnitList(TIME, X, Y, DIRECTION, DAMAGE, true);

	for i=1,units.COUNT do
		OW_WEAPON_APPLY_ATTACK_EX(units.LIST[i].ID,DAMAGE,units.LIST[i].AMOUNT/3,1);
	end;

	OW_DRAW_EXPLOSION(X,Y,DIRECTION,EXPLOSION_CANNON_OR_BAZOOKA_IMPACT,1,0);

	local side, shooter = getShooterSideAndId();
	registerCustomContamination(X, Y, side, shooter, UPG_SIBGUNCONTAMSTRENGTH);
end;

--[[
 TOXIN SPRAYER (97)
--]]

Weap_ToxinSprayer              = BasicWeapon.make();
Weap_ToxinSprayer.doFireWeapon = Weap_Laser.doFireWeapon;

function Weap_ToxinSprayer:doDrawAttack(TIME, X, Y, DIRECTION, STARTX, STARTY)
	OW_DRAW_ATTACK(TIME, X, Y, DIRECTION, WEAPONTYPE_LASER, false, STARTX, STARTY);
end;

function Weap_ToxinSprayer:doAttack(TIME, X, Y, DIRECTION, DAMAGE)
	local hex = OW_GET_HEX(X,Y);

	if OW_VALID_HEX(X,Y) and (hex.UNIT ~= nil) then
		if hex.UNIT.typ ~= TYPE_HUMAN then
			OW_WEAPON_APPLY_ATTACK_EX(hex.UNIT.ID,DAMAGE,1,1);
		else
			OW_WEAPON_APPLY_ATTACK_EX(hex.UNIT.ID,DAMAGE,1/3,1);
		end;
	end;

	-- wczesniej: OW_REGISTER_SPECIAL_ATTACK_LUAWEAPON(duration,range,...) z TABLICA
	-- jako ID broni, wiec radiacja nigdy sie nie rejestrowala
	registerCustomContamination(X, Y, getShooterSideAndId());
end;

--[[
 Rakiety nowo-stare aby miały kolory i inny model
--]]

Weap_RocketLauncher_Example              = BasicWeapon.make();
Weap_RocketLauncher_Example.doFireWeapon = Weap_RocketLauncher.doFireWeapon;
Weap_RocketLauncher_Example.getAmount    = Weap_RocketLauncher.getAmount;

function Weap_RocketLauncher_Example:doAttack(TIME, X, Y, DIRECTION, DAMAGE)
    local hx,hy,hex, j;
    local units = BasicList.make();

    hex = OW_GET_HEX(X,Y);
    
    if OW_VALID_HEX(X,Y) and (hex.UNIT ~= nil) then
        units:add({ID=hex.UNIT.ID,AMOUNT=100});
    end;
    
    for i=1,SETTING_ROCKET_RANGE do
        hx,hy = X+dxh[4]*i,Y+dyh[4]*i;

        for dir = 0, 5 do
            for d = 1, i do
                if OW_VALID_HEX(hx,hy) then hex = OW_GET_HEX(hx,hy); else hex = nil; end;
                if (hex ~= nil) and (hex.UNIT ~= nil) then
                    j = 1;
                    while (j <= units.COUNT) and (units.LIST[j].ID ~= hex.UNIT.ID) do
                        j = j + 1;
                    end;
            
                    if j > units.COUNT then
                        units:add({ID=hex.UNIT.ID,AMOUNT=self:getAmount(i)});
                    else
                        if hex.UNIT.typ ~= TYPE_HUMAN then
                            units.LIST[j].AMOUNT = units.LIST[j].AMOUNT+self:getAmount(i);
                        end;
                    end;
                end;
                hx = hx+dxh[dir];
                hy = hy+dyh[dir];
            end;
        end;
    end;
    
    for i=1,units.COUNT do
		OW_WEAPON_APPLY_ATTACK_EX(units.LIST[i].ID,DAMAGE,units.LIST[i].AMOUNT/100,1);
	end;
end;

function Weap_RocketLauncher_Example:doDrawAttack(TIME, X, Y, DIRECTION, STARTX, STARTY)
	local Proj = UNIT.NATION;
	
	if (Proj < 1) or (Proj > 3) then
		Proj = 2;
	end;
		
	OW_DRAW_ATTACK_EX(TIME, X, Y, DIRECTION, UNIT.NATION, UNIT.SIDE, 10, 1, 0);
end;

--[[
 WYRZUTNIE DLUGICH RAKIET (LUA_ID 209): USA = bron 106, Rosja = bron 47 w vehicles.txt.
 Dzialaja jak wyrzutnia rakiet, tylko z innym pociskiem (zaleznie od nacji)
--]]

Weap_LongRocket              = BasicWeapon.make();
Weap_LongRocket.doFireWeapon = Weap_RocketLauncher.doFireWeapon;
Weap_LongRocket.getAmount    = Weap_RocketLauncher.getAmount;
Weap_LongRocket.doAttack     = Weap_RocketLauncher_Example.doAttack;

function Weap_LongRocket:doDrawAttack(TIME, X, Y, DIRECTION, STARTX, STARTY)
	-- custom_projectiles.txt: 7 = american_rocket_long, 8 = russian_rocket_long
	-- UNIT.NATION: 1 = USA, 2 = Arabowie, 3 = Rosja
	local Proj = 7;

	if UNIT.NATION == 3 then
		Proj = 8;
	end;

	OW_DRAW_ATTACK_EX(TIME, X, Y, DIRECTION, Proj, UNIT.SIDE, 10, 4, 0);
end;

--[[
 NOWA BAZOOKA ABY RAKIETY MIAŁY KOLORY
--]]

Weap_Bazooka_Example              = BasicWeapon.make();
Weap_Bazooka_Example.doShoot      = Weap_Bazooka.doShoot; -- przelaczanie na pocisk przestrzenny/czasowy (ataki 2 i 3)
Weap_Bazooka_Example.doAttack     = Weap_Bazooka.doAttack;
Weap_Bazooka_Example.getAmount    = Weap_Bazooka.getAmount;
Weap_Bazooka_Example.doIdle       = Weap_Bazooka.doIdle;

-- Lot pocisku jak w zwyklej bazooce: silnik (vystreli) liczy dla broni 4, 15 i 16
-- czas = odleglosc * 2, a Weap_Gun (dzialo) tylko odleglosc, wiec rakieta leciala 2x szybciej.
function Weap_Bazooka_Example:doFireWeapon(ATTACKTARGET, X, Y, FIRST)
	local sm = math.random(6);
	local tim = OW_DISTANCE(UNIT.XS,UNIT.YS,X,Y)*2;
	OW_REGISTER_ATTACK(tim,WEAPONTYPE_LUAWEAPON,X,Y,sm);
end;

function Weap_Bazooka_Example:doDrawAttack(TIME, X, Y, DIRECTION, STARTX, STARTY)
	-- UNIT.NATION: 1 = USA, 2 = Arabowie, 3 = Rosja.
	-- Pociski bazooki w custom_projectiles.txt: 4 / 5 / 6, czyli nacja + 3.
	local Proj = UNIT.NATION + 3;

	if (Proj < 4) or (Proj > 6) then
		Proj = 5;
	end;

	OW_DRAW_ATTACK_EX(TIME, X, Y, DIRECTION, Proj, UNIT.SIDE, 10, 1, 0);
end;

--[[
 NOWY TESTOWY MIOTACZ FLAME
--]]
Weap_SibFlame              = BasicWeapon.make();
Weap_SibFlame.doFireWeapon = Weap_Flame.doFireWeapon;
Weap_SibFlame.variation    = Weap_Flame.variation;
Weap_SibFlame.getAmount    = Weap_Flame.getAmount;

-- Miotacz cieklego syberytu: obrazenia jak zwykly miotacz + szansa na radiacje
function Weap_SibFlame:doAttack(TIME, X, Y, DIRECTION, DAMAGE)
	Weap_Flame.doAttack(self, TIME, X, Y, DIRECTION, DAMAGE);

	-- radiacja tylko dla ludzi (SETTING_CUSTOM_CONTAM_DAMAGE = 50/0/0), tak jak w dziale syberytowym
	local key  = X..':'..Y;
	local tick = OW_GET_TICK();
	local last = SIBFLAME_CONTAM_LAST[key];

	if ((last == nil) or (tick < last) or (tick - last >= SETTING_SIBFLAME_CONTAM_COOLDOWN))
	   and (math.random(100) < SETTING_SIBFLAME_CONTAM_CHANCE) then
		SIBFLAME_CONTAM_LAST[key] = tick;
		registerCustomContamination(X, Y, getShooterSideAndId());
	end;
end;

function Weap_SibFlame:doDrawAttack(TIME, X, Y, DIRECTION, STARTX, STARTY)

    OW_DRAW_ATTACK_EX(math.floor((TIME*5)/4), X, Y, DIRECTION, 10, 0, 14, 0, 0, false, STARTX, STARTY);
    
end;


--[[
 Miotacz kriogeniczny (bron 107, USA): strumien lodu liczony jak ogien zwyklego miotacza,
 ale nie pali drzew i trawy, a trafione istoty zywe (ludzie i malpy, nie pojazdy) spowalnia.
 Spowolnienie to wbudowany atak specjalny 31 (Suppression): przez podany czas wszyscy piesi
 w promieniu 3 heksow od miejsca trafienia maja polowe szybkosci (Umikroutils Unit_can_process_tick).
 Dziala tez na wlasnych. Zalogi w pojazdach i budynkach go nie czuja.
--]]
SETTING_CRYO_SLOW_DURATION = 105; -- ile tickow trwa spowolnienie (35 = 1 sekunda)
SETTING_CRYO_SLOW_COOLDOWN = 35;  -- co ile tickow odnawiac je na tym samym heksie

-- Zamrazanie: po SETTING_CRYO_FREEZE_HITS trafieniach z rzedu istota staje w bezruchu, potem taje, a potem
-- przez chwile nie da sie jej zamrozic drugi raz. To wlasny efekt (SpecWeap_CryoFreeze, WeaponList[212]),
-- a nie spowalniacz czasu: bez jego iskier i bez odpornosci z jego technologii.
-- Czas bezruchu w tickach to UPGRADE 120 (upgrades.txt) strony zamrazanego: kazde rozwiniecie technologii
-- chemicznych skraca go, 175 / 140 / 105 / 70 = 5 / 4 / 3 / 2 s.
SETTING_CRYO_FREEZE_HITS     = 6;   -- po ilu trafieniach zamarza (seria to 20 strzalow, w sam cel trafia srednio 8)
SETTING_CRYO_FREEZE_BREAK    = 90;  -- po takiej przerwie w trafieniach (ticki) liczy sie od nowa; przeladowanie trwa 60
SETTING_CRYO_THAW_PERCENT    = 100; -- spowolnienie po odmrozeniu w % czasu bezruchu, wiec tez skracaja je technologie
SETTING_CRYO_FREEZE_IMMUNE   = 175; -- ile tickow po odtajaniu nie mozna zamrozic ponownie
SETTING_CRYO_ICE             = 58;  -- ID pierwszego obrazka lodu: 58 = pelny, 59-63 = coraz mniejszy
SETTING_CRYO_ICE_COUNT       = 6;   -- liczba obrazkow; rozkladaja sie rowno na czas bezruchu i lod znika, gdy postac rusza

-- Platki sniegu wokol spowolnionych
SETTING_CRYO_SNOW            = 64;  -- ID pierwszej garsci platkow
SETTING_CRYO_SNOWS           = 4;   -- liczba roznych garsci
SETTING_CRYO_SNOW_EVERY      = 8;   -- co ile tickow leci nowa garsc (wiecej = rzadszy snieg)
SETTING_CRYO_SNOW_TIME       = 48;  -- ile tickow leci garsc (klatki sa policzone na te liczbe)

SPECWEAPON_CRYO_FREEZE = 212;
SPECWEAPON_CRYO_SNOW   = 213;
CRYO_SLOW_RANGE        = 3;       -- zasieg wbudowanego ataku 31, stala w silniku
CRYO_SNOW              = {};      -- ID -> {STOP = do kiedy pada, LAST = ostatni tick, w ktorym efekt dzialal}
CRYO_HOLD              = 1000;    -- mnoznik faz wstrzymanej czynnosci
CRYO_STAND             = 1000000; -- PHASE_COUNT wstrzymanego stania
CRYO_HITS              = {};      -- ID -> {COUNT, LAST = tick ostatniego trafienia}
CRYO_IMMUNE            = {};      -- ID -> do ktorego ticku nie mozna zamrozic

WEAPONTYPE_SUPPRESSION = 31;
CRYO_SLOW_LAST         = {}; -- 'x:y' -> tick ostatniego spowolnienia

-- Spowolnienie wokol heksa i snieg na wszystkich, ktorych objelo. Wlascicielem efektu jest spowolniona istota,
-- wiec snieg idzie za nia. OW_GET_UNITS_WITHIN_RANGE pomija UNIT, stad ID do dopisania.
function cryoSnow(ID, X, Y, DURATION)
	local U = OW_GET_UNIT(ID);

	if (U == nil) or (U.TYP ~= TYPE_HUMAN) or (U.INSIDE_UNIT ~= nil) then
		return;
	end;

	local tick = OW_GET_TICK();
	local snow = CRYO_SNOW[ID];

	-- efekt juz dziala: tylko przedluz (LAST sprzed chwili, a nie z innej misji)
	if (snow ~= nil) and (snow.LAST <= tick) and (tick-snow.LAST <= 2) then
		snow.STOP = math.max(snow.STOP,tick+DURATION);
		return;
	end;

	CRYO_SNOW[ID] = {STOP = tick+DURATION, LAST = tick};
	OW_REGISTER_SPECIAL_ATTACK_EX_LUAWEAPON(DURATION,SPECWEAPON_CRYO_SNOW,X,Y,0,0,{[1]=ID,[2]=0,[3]=0},ID);
end;

function cryoSlow(X, Y, DURATION, ID)
	OW_REGISTER_SPECIAL_ATTACK(DURATION,WEAPONTYPE_SUPPRESSION,X,Y,0,0);

	if ID ~= nil then
		cryoSnow(ID,X,Y,DURATION+2); -- zapas, zeby snieg nie rwal sie miedzy odnowieniami
	end;

	local units = OW_GET_UNITS_WITHIN_RANGE(CRYO_SLOW_RANGE,X,Y);
	for i = 1,units.COUNT do
		cryoSnow(units.UNITS[i].ID,X,Y,DURATION+2);
	end;
end;

Weap_CryoFlame              = BasicWeapon.make();
Weap_CryoFlame.doShoot      = Weap_Flame.doShoot;
Weap_CryoFlame.doFireWeapon = Weap_Flame.doFireWeapon;
Weap_CryoFlame.variation    = Weap_Flame.variation;

function Weap_CryoFlame:doAttack(TIME, X, Y, DIRECTION, DAMAGE)
	-- rozrzut na sasiednie heksy jak w Weap_Flame.doAttack
	if TIME <= 2 then
		self.variation[0] = 6;
	else
		self.variation[0] = DIRECTION;
	end;

	local DIR   = self.variation[math.random(10)];
	local HX,HY = X+dxh[DIR],Y+dyh[DIR];

	if not OW_VALID_HEX(HX,HY) then
		return;
	end;

	local hex = OW_GET_HEX(HX,HY);

	if (hex.UNIT == nil) or (UNIT.ID == hex.UNIT.ID) then
		return;
	end;

	OW_WEAPON_APPLY_ATTACK_EX(hex.UNIT.ID,DAMAGE,1,1);

	if hex.UNIT.TYP == TYPE_HUMAN then
		self:chill(hex.UNIT.ID,hex.UNIT.SIDE,HX,HY);

		local key  = HX..':'..HY;
		local tick = OW_GET_TICK();
		local last = CRYO_SLOW_LAST[key];

		if (last == nil) or (tick < last) or (tick - last >= SETTING_CRYO_SLOW_COOLDOWN) then
			CRYO_SLOW_LAST[key] = tick;
			cryoSlow(HX,HY,SETTING_CRYO_SLOW_DURATION);
		end;
	end;
end;

-- Liczy trafienia i zamraza. Wlascicielem ataku jest ofiara: silnik wola potem SpecWeap_CryoFreeze co tick
-- z ofiara w UNIT i przepisuje do niej zmienione pola (czynnosc, fazy). Jej ID idzie tez w DAMAGE[1],
-- czas spowolnienia po odmrozeniu w DAMAGE[2], a czas bezruchu w DAMAGE[3].
function Weap_CryoFlame:chill(ID, SIDE, X, Y)
	local tick   = OW_GET_TICK();
	local immune = CRYO_IMMUNE[ID];
	local freeze = OW_GET_UPGRADE_VALUE(UPG_CRYOFREEZETIME,SIDE);
	local thaw   = math.max(1,math.floor(freeze*SETTING_CRYO_THAW_PERCENT/100));
	local total  = freeze+thaw;

	-- drugi warunek: liczba z poprzedniej misji albo sprzed wczytania zapisu
	if (immune ~= nil) and (tick < immune) and (immune-tick <= 1000) then
		return;
	end;

	local hits = CRYO_HITS[ID];

	if (hits == nil) or (tick < hits.LAST) or (tick-hits.LAST > SETTING_CRYO_FREEZE_BREAK) then
		hits = {COUNT = 0, LAST = tick};
		CRYO_HITS[ID] = hits;
	end;

	hits.COUNT = hits.COUNT+1;
	hits.LAST  = tick;

	if hits.COUNT < SETTING_CRYO_FREEZE_HITS then
		return;
	end;

	CRYO_HITS[ID]   = nil;
	CRYO_IMMUNE[ID] = tick+total+SETTING_CRYO_FREEZE_IMMUNE;
	cryoSnow(ID,X,Y,freeze+2); -- snieg pada tez przez cale zamrozenie, potem przedluza go tajanie
	OW_REGISTER_SPECIAL_ATTACK_EX_LUAWEAPON(total,SPECWEAPON_CRYO_FREEZE,X,Y,0,0,{[1]=ID,[2]=thaw,[3]=freeze},ID);
end;

--[[
 Zamrozona istota (ludzie, malpy, zwierzeta; nie zalogi pojazdow i budynkow). Dziala co tick, juz po ruchu jednostek:
  - czynnosc w toku (krok, obrot, leczenie...) dostaje fazy pomnozone przez CRYO_HOLD, wiec silnik nie zdazy jej
    ruszyc ani skonczyc, a jednostka zostaje w tej samej pozie i miejscu;
  - stojaca jednostka dostaje czekanie (54), przy ktorym silnik nie pozwala strzelac; zwierzeta nie maja dla niego
    klatek, wiec zwykle czekanie (9);
  - karabiny i ciosy silnik puszcza przy kazdej czynnosci, ale tylko w fazie strzalu 1, 5, 9..., wiec stoi ona na -4.
 Rozkazy zostaja w kolejce i ruszaja po odmrozeniu. Stan siedzi w samych fazach, wiec przezywa zapis gry.
--]]
CRYO_NO_HOLD = {[16]=true,[17]=true,[21]=true,[22]=true,[45]=true,[46]=true,[51]=true}; -- wejscia, wyjscia, teleport
CRYO_ANIMALS = {[13]=true,[14]=true,[18]=true,[19]=true,[20]=true,[21]=true};           -- klasy zwierzat

SpecWeap_CryoFreeze = SpecialWeapon.make();

function SpecWeap_CryoFreeze:hold()
	local act   = UNIT.ACTIVITY;
	local count = UNIT.PHASE_COUNT;

	if CRYO_NO_HOLD[act] then
		return;
	end;

	if count >= CRYO_STAND then
		UNIT.PHASE = 1;
	elseif count >= CRYO_HOLD then
		UNIT.PHASE = math.max(1,math.floor(UNIT.PHASE/CRYO_HOLD)*CRYO_HOLD);
	elseif (act == ACT_NONE) or (act == ACT_WAIT) or (act == ACT_ANIMATE) or (act == 32) or (act == 62) then
		if CRYO_ANIMALS[UNIT.CLASS] then
			UNIT.ACTIVITY = ACT_WAIT;
		else
			UNIT.ACTIVITY = 54;
		end;
		UNIT.PHASE        = 1;
		UNIT.PHASE_COUNT  = CRYO_STAND;
		UNIT.NEW_ACTIVITY = true;
	else
		count = math.max(1,count);
		UNIT.PHASE       = math.max(1,math.min(UNIT.PHASE,count-1)*CRYO_HOLD);
		UNIT.PHASE_COUNT = count*CRYO_HOLD;
	end;

	UNIT.SHOOTING_PHASE = -4;
end;

function SpecWeap_CryoFreeze:release()
	local count = UNIT.PHASE_COUNT;

	if (count == nil) or (count < CRYO_HOLD) then
		return;
	end;

	if count >= CRYO_STAND then
		UNIT.ACTIVITY     = ACT_NONE;
		UNIT.PHASE        = 1;
		UNIT.PHASE_COUNT  = 1;
		UNIT.NEW_ACTIVITY = true;
	else
		UNIT.PHASE       = math.max(1,math.floor(UNIT.PHASE/CRYO_HOLD));
		UNIT.PHASE_COUNT = math.floor(count/CRYO_HOLD);
	end;

	UNIT.SHOOTING_PHASE = 0;
end;

-- Obrazek na jeden tick, jak wybuch lancy (Weap_PlasmaLance:drawBoom)
function SpecWeap_CryoFreeze:drawIce(ID)
	local hx = UNIT.XS+1;
	if not OW_VALID_HEX(hx,UNIT.YS) then
		hx = UNIT.XS-1;
	end;
	OW_DRAW_ATTACK_EX(15,hx,UNIT.YS,6,ID,0,14,-1,0,false,UNIT.XS,UNIT.YS);
end;

function SpecWeap_CryoFreeze:doAttack(TIME, X, Y, DIRECTION, DAMAGE)
	-- ofiara zniknela albo jej ID ma juz ktos inny
	if (UNIT == nil) or (UNIT.ID == nil) or (UNIT.ID ~= DAMAGE[1]) or (UNIT.TYP ~= TYPE_HUMAN) then
		OW_SET_SPECIAL_ATTACK_TIME(0);
		return;
	end;

	-- ciezko ranny musi moc upasc, a w pojezdzie i budynku lod nie dziala
	if (UNIT.HEALTH <= 250) or (UNIT.INSIDE_UNIT ~= nil) then
		self:release();
		OW_SET_SPECIAL_ATTACK_TIME(0);
		return;
	end;

	TIME = TIME-1;

	local thaw = DAMAGE[2];

	if TIME >= thaw then
		self:hold();

		local frozen = DAMAGE[3]-1-(TIME-thaw); -- ile tickow juz stoi

		self:drawIce(SETTING_CRYO_ICE+math.max(0,math.min(SETTING_CRYO_ICE_COUNT-1,math.floor(frozen*SETTING_CRYO_ICE_COUNT/DAMAGE[3]))));
	else
		self:release();

		local gone = thaw-1-TIME; -- ile tickow po odmrozeniu

		if math.mod(gone,35) == 0 then
			cryoSlow(UNIT.XS,UNIT.YS,math.min(35,TIME+1),UNIT.ID);
		end;
	end;

	OW_SET_SPECIAL_ATTACK_TIME(math.max(0,TIME));
end;

-- Snieg wokol spowolnionej istoty. Przyciemnic samej postaci sie nie da: palety ludzi nie sa dostepne z Lua.
SpecWeap_CryoSnow = SpecialWeapon.make();

function SpecWeap_CryoSnow:doAttack(TIME, X, Y, DIRECTION, DAMAGE)
	local tick = OW_GET_TICK();
	local snow = nil;

	if (UNIT ~= nil) and (UNIT.ID ~= nil) and (UNIT.ID == DAMAGE[1]) and (UNIT.HEALTH > 250) and (UNIT.INSIDE_UNIT == nil) then
		snow = CRYO_SNOW[UNIT.ID];

		-- po wczytaniu zapisu tabeli nie ma, zostaje czas zapisany w ataku
		if (snow == nil) or (snow.LAST > tick) or (tick-snow.LAST > 2) then
			snow = {STOP = tick+TIME-1};
			CRYO_SNOW[UNIT.ID] = snow;
		end;
		snow.LAST = tick;
	end;

	if (snow == nil) or (tick >= snow.STOP) then
		CRYO_SNOW[DAMAGE[1]] = nil;
		OW_SET_SPECIAL_ATTACK_TIME(0);
		return;
	end;

	if math.mod(tick+UNIT.ID,SETTING_CRYO_SNOW_EVERY) == 0 then
		local hx  = UNIT.XS+1;
		local nr  = math.mod(math.floor((tick+UNIT.ID)/SETTING_CRYO_SNOW_EVERY),SETTING_CRYO_SNOWS);
		if not OW_VALID_HEX(hx,UNIT.YS) then
			hx = UNIT.XS-1;
		end;
		OW_DRAW_ATTACK_EX(SETTING_CRYO_SNOW_TIME,hx,UNIT.YS,6,SETTING_CRYO_SNOW+nr,0,14,-1,0,false,UNIT.XS,UNIT.YS);
	end;

	OW_SET_SPECIAL_ATTACK_TIME(snow.STOP-tick);
end;

function Weap_CryoFlame:doDrawAttack(TIME, X, Y, DIRECTION, STARTX, STARTY)
	-- 57 = missiles\cryo_flame w custom_projectiles.txt, tryb 14 = wlasny strumien miotacza
	OW_DRAW_ATTACK_EX(math.floor((TIME*5)/4), X, Y, DIRECTION, 57, 0, 14, 0, 0, false, STARTX, STARTY);
end;


--[[
 NOWA TESTOWA ARTA
--]]
Weap_Artillery              = BasicWeapon.make();
Weap_Artillery.getsm        = Weap_Mortar.getsm;
Weap_Artillery.doFireWeapon = Weap_Mortar.doFireWeapon;
Weap_Artillery.getAmount    = Weap_Mortar.getAmount;
Weap_Artillery.doAttack     = Weap_Mortar.doAttack;
Weap_Artillery.doDrawAttack = Weap_Mortar.doDrawAttack;

-- Blysk strzalu (strelbaH) silnik rysuje w fazach 1-12, wiec faza nie moze zerowac sie zaraz po strzale.
-- Co drugi tick, zeby blysk ciezkiego dziala trwal 2 razy dluzej niz zwyklego.
function Weap_Artillery:doIdle()
	if UNIT.SHOOTING_PHASE > 0 and math.mod(OW_GET_TICK(),2) == 0 then
		UNIT.SHOOTING_PHASE = UNIT.SHOOTING_PHASE + 1;
		if UNIT.SHOOTING_PHASE > 12 then
			UNIT.SHOOTING_PHASE = 0;
		end;
	end;
end;

function Weap_Artillery:doDrawAttack(TIME, X, Y, DIRECTION, STARTX, STARTY)
	local Proj = UNIT.NATION;

	if (Proj < 1) or (Proj > 3) then
		Proj = 2;
	end;

	-- 9 = american_artillery_shell w custom_projectiles.txt; tryb 11 = wlasny pocisk (tryb 2 zawsze rysuje mozdzierz)
	OW_DRAW_ATTACK_EX(TIME, X, Y, DIRECTION, 9, 0, 11, 4, 75);
end;

--[[

OW_DRAW_ATTACK_EX(TIME, X, Y, DIRECTION, PROJECTILE, PALETTE, MODE, AFTER_MODE, Z_OFF, USE_SECOND_BARREL = FALSE, START_X = -1, START_Y = -1);
Z_OFF = 75 for mortar and siberite rocket. Its the arc of the shots.
When PALETTE is 0 it has no side colours. When above its the side.

PROJECTILE and PALETTE are ignored when MODE is not 10,11,12,13.

MODE
1 = Bazooka
2 = Mortar
3 = Balista 
4 = Siberite Rocket (American)
5 = Flamethrower
6 = Siberite Rocket (Russian)
7 = American Rocket
8 = Russian Rocket
9 = Arabian Rocket
10 = Custom Bazooka
11 = Custom Projectile
12 = Custom Siberite Rocket
13 = Custom Rocket
14 = Custom Flame

AFTER_MODE (Explosion left behind)
-1 = Do Nothing
1 = Bazooka
2 = Mortar
3 = Time Bazooka (Not used by OW. Don't know what it does)
4 = Rocket

--]]

--[[
 AHEAD
--]]

Weap_RocketLauncher_Example_AHEAD              = BasicWeapon.make();
Weap_RocketLauncher_Example_AHEAD.doFireWeapon = Weap_RocketLauncher.doFireWeapon;
Weap_RocketLauncher_Example_AHEAD.getAmount    = Weap_RocketLauncher.getAmount;
Weap_RocketLauncher_Example_AHEAD.doAttack     = Weap_RocketLauncher.doAttack;



function Weap_RocketLauncher_Example_AHEAD:doDrawAttack(TIME, X, Y, DIRECTION, STARTX, STARTY)	
	OW_DRAW_ATTACK_EX(TIME, X, Y, DIRECTION, 1, UNIT.SIDE, 10, 4, 0);
end;

function Weap_RocketLauncher_Example_AHEAD:doAttack(TIME, X, Y, DIRECTION, DAMAGE)
	local hx,hy,hex, j;
	local units = BasicList.make();
	
	hex = OW_GET_HEX(X,Y);
	
	if OW_VALID_HEX(X,Y) and (hex.UNIT ~= nil) then
		units:add({ID=hex.UNIT.ID,AMOUNT=100});
	end;
	
	for i=1,SETTING_ROCKET_RANGE do
		hx,hy = X+dxh[4]*i,Y+dyh[4]*i;

		for dir = 0, 5 do
			for d = 1, i do
				-- POPRAWKA: hex odswiezany dla kazdego pola (wczesniej liczony raz na pierscien => wielokrotne obrazenia)
				if OW_VALID_HEX(hx,hy) then hex = OW_GET_HEX(hx,hy); else hex = nil; end;
				if (hex ~= nil) and (hex.UNIT ~= nil) then
					j = 1;
					while (j <= units.COUNT) and (units.LIST[j].ID ~= hex.UNIT.ID) do
						j = j + 1;
					end;
			
					if j > units.COUNT then
						units:add({ID=hex.UNIT.ID,AMOUNT=self:getAmount(i)});
					else
						if hex.UNIT.typ ~= TYPE_HUMAN then
							units.LIST[j].AMOUNT = units.LIST[j].AMOUNT+self:getAmount(i);
						end;
					end;
				end;
				hx = hx+dxh[dir];
				hy = hy+dyh[dir];
			end;
		end;
	end;
	
	for i=1,units.COUNT do
		OW_WEAPON_APPLY_ATTACK_EX(units.LIST[i].ID,DAMAGE,units.LIST[i].AMOUNT/100,1);
	end;
	
	if OW_VALID_HEX(X,Y) and (hex.UNIT ~= nil) then
		units = OW_GET_UNITS_WITHIN_RANGE(10,X,Y);
		local u;
		
		for i = 1,units.COUNT do
			u = units.UNITS[i];
			if u.ID ~= hex.UNIT.ID then
				OW_REGISTER_ATTACK(3+math.floor(u.DISTANCE/3),WEAPONTYPE_PRISM2,u.XS,u.YS,6,X,Y);
			end;
		end;
	end;
end;


--[[
 Spowalniacz czasu jako bron Lua (bron 96 w vehicles.txt, dwa ataki):
   atak 1, LUA_ID 205 = Weap_TimeLapserLua    -> pole wlaczone
   atak 2, LUA_ID 206 = Weap_TimeLapserLuaOff -> pole wylaczone
 Przycisk na karcie komend (SAIL Soviet_LapserToggle) przelacza tylko aktywny atak.

 Wlasne pole spowalniacza silnik stawia tylko broni nr 49, wiec tutaj liczymy je
 w Lua tak samo jak silnik (Umikroutils Place_TimeLapser / Place_TimeShifting /
 Unit_can_process_tick, odczytane z OwarOGL_SGUI_DEBUG.exe):
   - sila spowalniacza S = ulepszenie 38 (Lapser: 100/150/200) * TIMELAPSER_MAXLIMIT / 100,
   - na heksie w odleglosci 2..45 (MAXRANGE ataku; sam spowalniacz i heksy tuz obok
     nic od niego nie dostaja) dodaje round(S * 73960 / RVZD^2), czyli S*10/odleglosc^2,
   - wartosci od wszystkich spowalniaczy sie SUMUJA,
   - jednostka na heksie z suma >= TIMELAPSER_MINLIMIT zwalnia o TIMELAPSER_INTENSITY (stale).
 Spowolnienie zadajemy strefa spowolnienia czasu o promieniu 0 na kazdym takim heksie
 (atak specjalny 21 + OW_REGISTER_TIMESHIFTING). Jej sila w silniku to
 TIMESHIFTING_STRENGTH * pozostaly_czas / (TIMESHIFTING_DURATION * ulepszenie 37 / 100),
 wiec czas strefy dobieramy tak, by srednio dawala TIMELAPSER_INTENSITY.
 Kazdy wlaczony spowalniacz wpisuje sie do LAPSER_REG, a heks rejestruje tylko ten
 spowalniacz, ktory daje na nim najwiecej (remis: nizszy numer), zeby nie dublowac stref.
 Roznice wobec oryginalu: pole odswiezane co SETTING_LAPSER_REFRESH tickow i po
 wylaczeniu/odjechaniu gasnie jeszcze, dopoki sila strefy nie spadnie ponizej
 TIMESHIFTING_MINLIMIT (przy 50 ok. 3 s, przy 450 ok. 0,7 s); spowalniacze 49
 (stare, z silnika) nie sumuja sie z tymi.
--]]
SETTING_LAPSER_MAXLIMIT    = 1000; -- TIMELAPSER_MAXLIMIT z game.txt
SETTING_LAPSER_MINLIMIT    = 150;  -- TIMELAPSER_MINLIMIT z game.txt
SETTING_LAPSER_INTENSITY   = 500;  -- TIMELAPSER_INTENSITY z game.txt
SETTING_LAPSER_TS_STRENGTH = 900;  -- TIMESHIFTING_STRENGTH z game.txt
SETTING_LAPSER_TS_DURATION = 200;  -- TIMESHIFTING_DURATION z game.txt
SETTING_LAPSER_TS_MINLIMIT = 450;  -- TIMESHIFTING_MINLIMIT z game.txt (strefa slabsza niz to juz nie spowalnia)
SETTING_LAPSER_MAXRANGE    = 45;   -- MINMAX_RANGE ataku spowalniacza (oryginal: 1 45)
SETTING_LAPSER_REFRESH     = 25;   -- co ile tickow stawiac nowe strefy

LAPSER_LAST_TICK = {}; -- ID -> tick ostatniego odswiezenia
LAPSER_REG       = {}; -- ID -> {X, Y, S, TICK} wlaczonych spowalniaczy

function lapserIsSet(V)
	return (V ~= nil) and (V ~= false) and (V ~= 0);
end;

-- Odpowiednik warunku z silnika (unit_ready_plus2): jest kto steruje i jest paliwo.
function lapserReady(U)
	if U.TYP ~= TYPE_VEHICLE then
		return true;
	end;

	if lapserIsSet(U.OUT_OF_FUEL) then
		return false;
	end;

	if U.CONTROLLER == 3 then -- komputer
		return true;
	elseif U.CONTROLLER == 2 then -- zdalne
		return lapserIsSet(U.REMOTEDRIVER);
	end;

	return lapserIsSet(U.DRIVER);
end;

-- Wklad jednego spowalniacza (S w XS,YS) na heksie X,Y, jak w Place_TimeShifting.
function lapserValue(L, X, Y)
	local d = OW_DISTANCE(L.X, L.Y, X, Y);
	if (d < 2) or (d > SETTING_LAPSER_MAXRANGE) then
		return 0;
	end;

	local r = RVZD[X-L.X][Y-L.Y];
	if (r == nil) or (r <= 0) then
		return 0;
	end;

	return math.floor(L.S*73960/(r*r) + 0.5);
end;

function lapserForget(ID)
	LAPSER_REG[ID]       = nil;
	LAPSER_LAST_TICK[ID] = nil;
end;

Weap_TimeLapserLua = BasicWeapon.make();

function Weap_TimeLapserLua:doShoot(ATTACKTARGET, X, Y)
	UNIT.SHOOTING_PHASE = 0; -- spowalniacz nie strzela
end;

function Weap_TimeLapserLua:doFireWeapon(ATTACKTARGET, X, Y, FIRST)
end;

function Weap_TimeLapserLua:doProcessActivity()
	local tick = OW_GET_TICK();
	local id   = UNIT.ID;
	local last = LAPSER_LAST_TICK[id];

	if (last ~= nil) and (tick >= last) and (tick - last < SETTING_LAPSER_REFRESH) then
		return false;
	end;

	if not lapserReady(UNIT) then
		lapserForget(id);
		return false;
	end;

	LAPSER_LAST_TICK[id] = tick;

	local upg38 = OW_GET_UPGRADE_VALUE(UPG_LAPSER,UNIT.SIDE);
	if (upg38 == nil) or (upg38 <= 0) then
		upg38 = 100;
	end;

	local me = {ID=id, X=UNIT.XS, Y=UNIT.YS, S=math.floor(upg38*SETTING_LAPSER_MAXLIMIT/100), TICK=tick};
	LAPSER_REG[id] = me;

	-- inne wlaczone spowalniacze w zasiegu (wpisy starsze niz 2 odswiezenia sa nieaktualne)
	local others = {};
	local n = 1;
	for oid, L in pairs(LAPSER_REG) do
		if (oid ~= id) and ((tick < L.TICK) or (tick - L.TICK > 2*SETTING_LAPSER_REFRESH)) then
			LAPSER_REG[oid] = nil;
		elseif (oid ~= id) and (OW_DISTANCE(L.X, L.Y, me.X, me.Y) <= 2*SETTING_LAPSER_MAXRANGE) then
			table.insert(others, L);
			n = n + 1;
		end;
	end;

	-- heks rejestruje ten, kto daje na nim najwiecej, wiec przy sumie >= MINLIMIT
	-- i n spowalniaczach nasz wklad musi byc >= MINLIMIT/n: S*10/d^2 >= MINLIMIT/n
	local radius = math.floor(math.sqrt(me.S*10*n/SETTING_LAPSER_MINLIMIT)) + 1;
	if radius > SETTING_LAPSER_MAXRANGE then
		radius = SETTING_LAPSER_MAXRANGE;
	end;

	local upg37 = OW_GET_UPGRADE_VALUE(UPG_TAURAD,UNIT.SIDE);
	if (upg37 == nil) or (upg37 <= 0) then
		upg37 = 100;
	end;

	-- sila strefy maleje liniowo z czasem: sila(t) = STRENGTH*t/(DURATION*upg37/100).
	-- t0 daje INTENSITY, tmin daje MINLIMIT. Srednio (od D do D-REFRESH) ma wyjsc INTENSITY,
	-- ale tuz przed odswiezeniem strefa nie moze spasc ponizej MINLIMIT.
	local tick1 = SETTING_LAPSER_TS_DURATION*upg37/100/SETTING_LAPSER_TS_STRENGTH;
	local t0   = SETTING_LAPSER_INTENSITY*tick1;
	local tmin = SETTING_LAPSER_TS_MINLIMIT*tick1;
	local duration = math.floor(t0 + SETTING_LAPSER_REFRESH/2 + 0.5);
	if duration < math.ceil(tmin) + SETTING_LAPSER_REFRESH + 1 then
		duration = math.ceil(tmin) + SETTING_LAPSER_REFRESH + 1;
	end;

	local x, y, v, best, sum, ov, k, L;
	for dx = -radius, radius do
		for dy = -radius, radius do
			x = me.X + dx;
			y = me.Y + dy;
			v = lapserValue(me, x, y);
			if (v > 0) and OW_VALID_HEX(x, y) then
				sum  = v;
				best = true;
				for k = 1, table.getn(others) do
					L  = others[k];
					ov = lapserValue(L, x, y);
					sum = sum + ov;
					if (ov > v) or ((ov == v) and (L.ID < id)) then
						best = false;
					end;
				end;

				-- pole przyspieszacza czasu (bron 97) znosi spowolnienie z Lua-spowalniacza
				if best and (sum >= SETTING_LAPSER_MINLIMIT) and not accelCovers(x, y, tick) then
					OW_REGISTER_SPECIAL_ATTACK(duration,WEAPONTYPE_TIMESLOWDOWN,x,y,0,0);
					OW_REGISTER_TIMESHIFTING(x,y,0);
				end;
			end;
		end;
	end;

	return false;
end;

Weap_TimeLapserLuaOff = BasicWeapon.make();
Weap_TimeLapserLuaOff.doShoot      = Weap_TimeLapserLua.doShoot;
Weap_TimeLapserLuaOff.doFireWeapon = Weap_TimeLapserLua.doFireWeapon;

function Weap_TimeLapserLuaOff:doProcessActivity()
	lapserForget(UNIT.ID);
	return false;
end;

--[[
 Przyspieszacz czasu jako bron Lua (bron 97 w vehicles.txt, dwa ataki, model spowalniacza):
   atak 1, LUA_ID 207 = Weap_TimeAccelLua    -> pole wlaczone
   atak 2, LUA_ID 208 = Weap_TimeAccelLuaOff -> pole wylaczone
 Przycisk na karcie komend (SAIL Soviet_AccelToggle, CommPanelCommand 109/110) przelacza atak.

 Silnik NIE umie przyspieszyc jednostki: Umikroutils@Unit_can_process_tick daje jednostce
 najwyzej 1 tick na tick gry (spowolnienie X >= 0, szansa (1000-X)/1000). Prawdziwe
 przyspieszenie wymaga latki OwarOGL_SGUI.exe. Do tego czasu pole przyspieszacza:
   - wpisuje sie do ACCEL_REG (X, Y, sila S jak u spowalniacza, promien),
   - znosi strefy Lua-spowalniacza (bron 96) na heksach w swoim polu (accelCovers),
   - accelValueAt(X,Y) oddaje sume sil pol na heksie (pod przyszla latke exe).
 Pola spowalniacza 49 (stare, z silnika) i strzalow czasowych nie znosi.
--]]
SETTING_ACCEL_MINLIMIT = 150; -- jak TIMELAPSER_MINLIMIT: slabsze pole nie dziala
SETTING_ACCEL_REFRESH  = 25;  -- co ile tickow odswiezac wpis pola

ACCEL_LAST_TICK = {}; -- ID -> tick ostatniego odswiezenia
ACCEL_REG       = {}; -- ID -> {ID, X, Y, S, R, SIDE, TICK} wlaczonych przyspieszaczy

function accelForget(ID)
	ACCEL_REG[ID]       = nil;
	ACCEL_LAST_TICK[ID] = nil;
end;

-- suma sil wszystkich aktualnych pol przyspieszaczy na heksie X,Y
function accelValueAt(X, Y, TICK)
	local sum = 0;
	for aid, A in pairs(ACCEL_REG) do
		if (TICK ~= nil) and ((TICK < A.TICK) or (TICK - A.TICK > 2*SETTING_ACCEL_REFRESH)) then
			ACCEL_REG[aid] = nil;
		elseif OW_DISTANCE(A.X, A.Y, X, Y) <= A.R then
			sum = sum + lapserValue(A, X, Y);
		end;
	end;
	return sum;
end;

function accelCovers(X, Y, TICK)
	if next(ACCEL_REG) == nil then
		return false;
	end;
	return accelValueAt(X, Y, TICK) >= SETTING_ACCEL_MINLIMIT;
end;

Weap_TimeAccelLua = BasicWeapon.make();
Weap_TimeAccelLua.doShoot      = Weap_TimeLapserLua.doShoot;
Weap_TimeAccelLua.doFireWeapon = Weap_TimeLapserLua.doFireWeapon;

function Weap_TimeAccelLua:doProcessActivity()
	local tick = OW_GET_TICK();
	local id   = UNIT.ID;
	local last = ACCEL_LAST_TICK[id];

	if (last ~= nil) and (tick >= last) and (tick - last < SETTING_ACCEL_REFRESH) then
		return false;
	end;

	if not lapserReady(UNIT) then
		accelForget(id);
		return false;
	end;

	ACCEL_LAST_TICK[id] = tick;

	local upg38 = OW_GET_UPGRADE_VALUE(UPG_LAPSER,UNIT.SIDE);
	if (upg38 == nil) or (upg38 <= 0) then
		upg38 = 100;
	end;

	local S = math.floor(upg38*SETTING_LAPSER_MAXLIMIT/100);
	local R = math.floor(math.sqrt(S*10/SETTING_ACCEL_MINLIMIT)) + 1;
	if R > SETTING_LAPSER_MAXRANGE then
		R = SETTING_LAPSER_MAXRANGE;
	end;

	ACCEL_REG[id] = {ID=id, X=UNIT.XS, Y=UNIT.YS, S=S, R=R, SIDE=UNIT.SIDE, TICK=tick};

	return false;
end;

Weap_TimeAccelLuaOff = BasicWeapon.make();
Weap_TimeAccelLuaOff.doShoot      = Weap_TimeLapserLua.doShoot;
Weap_TimeAccelLuaOff.doFireWeapon = Weap_TimeLapserLua.doFireWeapon;

function Weap_TimeAccelLuaOff:doProcessActivity()
	accelForget(UNIT.ID);
	return false;
end;

--[[
 Lanca plazmowa (bron 98 w vehicles.txt, LUA_ID 210): laduje strzal, strzela raz, przeladowuje sie.
 FREQUENCY 105 245 = 3 s ladowania i 7 s przeladowania (35 tickow = 1 s). Przez czas ladowania silnik
 wola doShoot co tick, a SHOOTING_TICK maleje do 0; strzal pada dopiero w ostatnim ticku.
 Rezonator (kula z tylu broni) to drugi wylot w klatkach .gmz: tam rysowana jest lampka, krazace "muchy"
 i start impulsow biegnacych miedzy szynami. Po utracie celu wszystko gasnie, a impulsy wracaja do rezonatora.
 Silnik pamieta przerwane ladowanie, dopoki WEAPON_LOADED nie spadnie do 0 (7 s), i tyle trwa rozladowywanie;
 gdy cel wroci wczesniej, ladowanie idzie dalej, a lampka dogania je do strzalu.
 Wlasny wybuch w miejscu trafienia (pociski 37-56, skrypty/wybuch.py) rysuje doIdle strzelca, klatka po klatce;
 gdy strzelec zginie w trakcie, wybuch sie urywa.
 Efekty to pociski 12-36 z custom_projectiles.txt (tryb 14), promien to CUSTOMLASER 5 (Efects/lasers/lasseg_5.gma).
 Grafiki i dzwiek robi Vehicles/BLENDER/lanca-plazmowa/skrypty/lanca.py, model: model.py i spakuj.py;
 Dzwiek broni (plasmalance.wav) to samo ladowanie, ucinane przy strzale i po utracie celu. Strzal to osobny plik
 Sound/Effects/Buildings/Select/EON.wav, puszczany przez SPECSOUND_EONSELECT, ktorego gra sama nie uzywa.
--]]
SETTING_LANCE_CORE       = 12; -- ID najslabszej lampki
SETTING_LANCE_CORES      = 8;  -- liczba stopni jasnosci
SETTING_LANCE_FLY        = 20; -- ID pierwszej klatki "much"
SETTING_LANCE_FLIES      = 16; -- liczba klatek petli
SETTING_LANCE_PULSE      = 36; -- ID impulsu
SETTING_LANCE_HEIGHT     = 64; -- wysokosc rezonatora nad ziemia w pikselach ekranu (zeby impuls lecial wzdluz szyn)
SETTING_LANCE_BREAK      = 8;  -- po tylu tickach przerwy wyciszyc ladowanie

SETTING_LANCE_BOOM       = 37; -- ID pierwszej klatki wybuchu
SETTING_LANCE_BOOMS      = 20; -- liczba klatek wybuchu
SETTING_LANCE_BOOM_TICKS = 2;  -- ile tickow trwa klatka (razem ok. 1,1 s)

LANCE_BOOM   = {}; -- ID -> {X, Y, START = tick trafienia}
LANCE_SOUND  = {}; -- ID -> ile tickow trwa przerwa w ladowaniu (nil = dzwiek nie gra)
LANCE_CHARGE = {}; -- ID -> {LEVEL = to, co widac (0-1), TOP = LEVEL z chwili utraty celu}

Weap_PlasmaLance = BasicWeapon.make();

function Weap_PlasmaLance:doIdle()
	UNIT.SHOOTING_PHASE = 0;
	self:drawBoom();

	local pause = LANCE_SOUND[UNIT.ID];
	if pause ~= nil then
		if pause >= SETTING_LANCE_BREAK then
			OW_WEAPON_SOUND_STOP();
			LANCE_SOUND[UNIT.ID] = nil;
		else
			LANCE_SOUND[UNIT.ID] = pause + 1;
		end;
	end;

	local charge = LANCE_CHARGE[UNIT.ID];
	if charge == nil then
		return;
	end;

	if (UNIT.WEAPON_LOADED <= 0) or (UNIT.SHOOTING_TICK <= 0) then
		LANCE_CHARGE[UNIT.ID] = nil;
		return;
	end;

	local part = math.min(1,UNIT.WEAPON_LOADED/WeaponList:getDefAttack().AIMING_TIME);
	charge.LEVEL = charge.TOP*part*part;
	self:drawCharge(charge.LEVEL, true);
end;

function Weap_PlasmaLance:doShoot(ATTACKTARGET, X, Y)
	local left = UNIT.SHOOTING_TICK;
	local full = WeaponList:getDefAttack().FIRING_TIME;

	if left <= 0 then
		LANCE_SOUND[UNIT.ID]  = nil;
		LANCE_CHARGE[UNIT.ID] = nil;
		UNIT.SHOOTING_PHASE   = 1;
		OW_WEAPON_SOUND_STOP();
		OW_UNIT_PLAY_SPEC_SOUND(SPECSOUND_EONSELECT);
		OW_FIRE_WEAPON(X,Y,true);
		return;
	end;

	UNIT.SHOOTING_PHASE = 0;

	if left >= full-1 then
		LANCE_CHARGE[UNIT.ID] = nil;
	end;
	if LANCE_SOUND[UNIT.ID] == nil then
		OW_WEAPON_SOUND();
	end;
	LANCE_SOUND[UNIT.ID] = 0;

	local charge = LANCE_CHARGE[UNIT.ID];
	if charge == nil then
		charge = {LEVEL = 0, TOP = 0};
		LANCE_CHARGE[UNIT.ID] = charge;
	end;

	charge.LEVEL = charge.LEVEL + (1-charge.LEVEL)/(left+1);
	charge.TOP   = charge.LEVEL;
	self:drawCharge(charge.LEVEL, false);
end;

-- Obrazek na jeden tick w rezonatorze (SECOND = true) albo u wylotu. Przy czasie 15 pierwsza z 16 klatek trwa
-- dokladnie 1 tick i stoi w punkcie startu; cel musi tylko lezec gdzie indziej.
function Weap_PlasmaLance:drawPicture(ID, SECOND)
	OW_DRAW_ATTACK_EX(15,UNIT.XS,UNIT.YS,6,ID,0,14,-1,0,SECOND);
end;

-- Biezaca klatka wybuchu na jeden tick. Cel pocisku to dowolny sasiedni heks (byle inny niz start).
function Weap_PlasmaLance:drawBoom()
	local boom = LANCE_BOOM[UNIT.ID];
	if boom == nil then
		return;
	end;

	local frame = math.floor((OW_GET_TICK()-boom.START)/SETTING_LANCE_BOOM_TICKS);
	if (frame < 0) or (frame >= SETTING_LANCE_BOOMS) then
		LANCE_BOOM[UNIT.ID] = nil;
		return;
	end;

	local hx = boom.X+1;
	if not OW_VALID_HEX(hx,boom.Y) then
		hx = boom.X-1;
	end;
	OW_DRAW_ATTACK_EX(15,hx,boom.Y,6,SETTING_LANCE_BOOM+frame,0,14,-1,0,false,boom.X,boom.Y);
end;

function Weap_PlasmaLance:drawCharge(LEVEL, BACK)
	if LEVEL < 0.02 then
		return;
	end;

	local tick = OW_GET_TICK();

	-- lampka lekko migocze
	local core = math.floor(LEVEL*SETTING_LANCE_CORES);
	if (core > 0) and (math.mod(tick,5) == 0) then
		core = core - 1;
	end;
	core = math.min(core,SETTING_LANCE_CORES-1);
	self:drawPicture(SETTING_LANCE_CORE+core, true);

	-- przy pelniejszym ladunku swieci tez wylot szyn
	if LEVEL > 0.5 then
		self:drawPicture(SETTING_LANCE_CORE+math.floor((LEVEL-0.5)*8), false);
	end;

	-- 2, 4 albo 6 much: ta sama petla przesunieta w czasie
	local frame = math.floor(tick/2)+UNIT.ID;
	if BACK then
		frame = SETTING_LANCE_FLIES*100000-frame;
	end;
	for i = 0,math.min(2,math.floor(LEVEL*3)) do
		self:drawPicture(SETTING_LANCE_FLY+math.mod(frame+i*5,SETTING_LANCE_FLIES), true);
	end;

	-- impulsy coraz czesciej: co 10 tickow na poczatku, co 3 przy pelnym ladunku
	if math.mod(tick,10-math.floor(LEVEL*7)) == 0 then
		self:drawPulse(BACK);
	end;
end;

-- Impuls leci w kierunku broni (BACK = od wylotu z powrotem). Cel jest ok. 14 albo 7 heksow dalej i podniesiony
-- o wysokosc rezonatora; widac tylko poczatek drogi, dlugosc szyn.
function Weap_PlasmaLance:drawPulse(BACK)
	local angle = math.rad(60-10*UNIT.WEAPON_DIR);
	if BACK then
		angle = angle+math.pi;
	end;

	for i = 2,1,-1 do
		local dx = math.cos(angle)*200*i;
		local dy = -math.sin(angle)*149*i-SETTING_LANCE_HEIGHT;
		local hy = math.floor(dy/18+0.5);
		local hx = math.floor((dx+14*hy)/28+0.5);

		if ((hx ~= 0) or (hy ~= 0)) and OW_VALID_HEX(UNIT.XS+hx,UNIT.YS+hy) then
			OW_DRAW_ATTACK_EX(28*i,UNIT.XS+hx,UNIT.YS+hy,6,SETTING_LANCE_PULSE,0,14,-1,0,not BACK);
			return;
		end;
	end;
end;

function Weap_PlasmaLance:doFireWeapon(ATTACKTARGET, X, Y, FIRST)
	local tim = OW_DISTANCE(UNIT.XS,UNIT.YS,X,Y);
	OW_REGISTER_ATTACK(3+math.floor(tim/3),WEAPONTYPE_LUAWEAPON,X,Y,6);
end;

function Weap_PlasmaLance:doDrawAttack(TIME, X, Y, DIRECTION, STARTX, STARTY)
	OW_DRAW_ATTACK(TIME, X, Y, DIRECTION, WEAPONTYPE_LASER);
end;

function Weap_PlasmaLance:doAttack(TIME, X, Y, DIRECTION, DAMAGE)
	local hex;

	if not OW_VALID_HEX(X,Y) then
		return;
	end;

	hex = OW_GET_HEX(X,Y);
	if hex.UNIT ~= nil then
		OW_WEAPON_APPLY_ATTACK_EX(hex.UNIT.ID,DAMAGE,1,1);
	end;

	if UNIT == nil then
		OW_DRAW_EXPLOSION(X,Y,DIRECTION,EXPLOSION_CANNON_OR_BAZOOKA_IMPACT,1,0);
		return;
	end;

	-- z gry tylko dzwiek: animacja rusza od ostatniej, prawie pustej klatki (lapser.gma ma ich 16)
	OW_DRAW_EXPLOSION(X,Y,6,EXPLOSION_TIME_BAZOOKA_IMPACT,1,16);
	LANCE_BOOM[UNIT.ID] = {X = X, Y = Y, START = OW_GET_TICK()};
	self:drawBoom();
end;

---------------------------
--     WEAPON INDEX      --
---------------------------

WeaponList[ 0] = Weap_Head_Melee;
WeaponList[ 1] = Weap_MachineGun;
WeaponList[ 2] = Weap_Gun;
WeaponList[ 3] = Weap_Rifle;
WeaponList[ 4] = Weap_Bazooka;
WeaponList[ 5] = Weap_Pistol;
WeaponList[ 6] = Weap_Mortar;
WeaponList[ 7] = Weap_RocketLauncher;
WeaponList[ 8] = Weap_Laser;
WeaponList[ 9] = Weap_MultiArrow;
WeaponList[10] = Weap_Flame;
WeaponList[11] = Weap_Melee;
WeaponList[12] = Weap_Bulldozer;
WeaponList[13] = SpecWeap_Mine;
-- 14 is Crane which isn't a proper weapon
WeaponList[15] = Weap_SpaceShifting;
WeaponList[16] = Weap_TimeShifting;
WeaponList[17] = Weap_DoubleLaser;
-- 18 is Time Lapser which isn't a proper weapon
WeaponList[19] = Weap_Kamikaze;
WeaponList[20] = SpecWeap_Contamination;
-- 21 is TimeSlowDown which isn't a proper weapon
-- 22 is SelfDestruction which isn't a proper weapon
WeaponList[23] = Weap_SiberiteRocket;
-- 24 is SiberiteExplosion which isn't a proper weapon
-- 25 is SiberiteExplosion_Contamination which isn't a proper weapon
WeaponList[26] = Weap_Dismantle;
-- 27 is OilBarrel which isn't a proper weapon
WeaponList[28] = Weap_DoubleLaser2;
WeaponList[29] = Weap_RifleLaser;
WeaponList[30] = Weap_Gun; -- Artillery, NOTE: Identical to Gun. What is different in the EXE version is that its indirect ranged weapon. That is controlled in the ATTACK section with LUA_WEAPONRANGETYPE
-- 31 is Suppression which isn't a proper weapon
-- 32 is LUA_WEAPON which isn't a proper weapon

WeaponList[96] = Weap_VehicleRepairModule;
WeaponList[97] = Weap_ToxinSprayer;
WeaponList[98] = Weap_GunAlaskite;
WeaponList[99]  = Weap_Repair;
WeaponList[100] = Weap_Prism;
WeaponList[101] = Weap_Prism2;
WeaponList[102] = SpecWeap_Contamination_Custom;
WeaponList[103] = SpecWeap_Contamination_Custom;
WeaponList[104] = SpecWeap_Contamination_Custom;

WeaponList[200] = Weap_RocketLauncher_Example;
WeaponList[201] = Weap_RocketLauncher_Example_AHEAD;
WeaponList[202] = Weap_Bazooka_Example;
WeaponList[203] = Weap_SibFlame;
WeaponList[204] = Weap_Artillery;
WeaponList[205] = Weap_TimeLapserLua;    -- spowalniacz czasu, pole wlaczone (bron 96, atak 1)
WeaponList[206] = Weap_TimeLapserLuaOff; -- spowalniacz czasu, pole wylaczone (bron 96, atak 2)
WeaponList[207] = Weap_TimeAccelLua;     -- przyspieszacz czasu, pole wlaczone (bron 97, atak 1)
WeaponList[208] = Weap_TimeAccelLuaOff;  -- przyspieszacz czasu, pole wylaczone (bron 97, atak 2)
WeaponList[209] = Weap_LongRocket;       -- wyrzutnie dlugich rakiet: USA (bron 106) i Rosja (bron 47)
WeaponList[210] = Weap_PlasmaLance;      -- lanca plazmowa (bron 98)
WeaponList[211] = Weap_CryoFlame;        -- miotacz kriogeniczny (bron 107)

WeaponList[212] = SpecWeap_CryoFreeze;   -- zamrozona istota (nie bron: atak specjalny miotacza kriogenicznego)
WeaponList[213] = SpecWeap_CryoSnow;     -- snieg wokol spowolnionej istoty (jw.)
WeaponList[230] = SpecWeap_TepMine;
WeaponList[231] = SpecWeap_ContaMine;
WeaponList[232] = SpecWeap_TimeMine;
WeaponList[233] = SpecWeap_SleepMine; -- mina usypiajaca (PlaceSoporificCharge)
-- 234 = mina zblizeniowa (PlaceProximityMine) - usunieta, do zrobienia od nowa


---------------------------
-- EDIT ABOVE THIS POINT --
---------------------------

function math.random(MINVALUE,MAXVALUE)
	if (MAXVALUE == nil) or (MAXVALUE < MINVALUE) then
		return OW_RANDOM(MINVALUE);
	else
		return MINVALUE+OW_RANDOM(MAXVALUE-MINVALUE+1);
	end;
end;

function math.round(VALUE)
	return OW_ROUND(VALUE);
end;

function isInArray(value, thearray)
	for _, v in ipairs(thearray) do
		if v == value then
			return true;
		end;
	end;

	return false;
end;

BasicList = {};
function BasicList.make()
	return {COUNT=0,LIST={},add=BasicList.add};
end;

function BasicList:add(DATA)
	self.COUNT = self.COUNT+1;
	self.LIST[self.COUNT] = DATA;
end;

function WeaponList:getDefAttack()
	return UNIT.DEFATTACK[UNIT.ACTIVEATTACK];
end;

function WeaponList:get(WEAPON_ID,ISSPECWEAPON)
	if (WEAPON_ID == nil) then
		if UNIT.DEFATTACK == nil then
			WEAP_ID = 0; -- UNIT is nil, can't get weapon ID
			return nil;
		else
			WEAP_ID = self:getDefAttack().LUA.ID;
		end;
	else
		WEAP_ID = WEAPON_ID;
	end;
	
	local r = self[WEAP_ID];
	
	if (r == nil) and (ISSPECWEAPON ~= nil) and (ISSPECWEAPON == true) then
		return SpecialWeapon; -- This prevents the attack from never ending as it will force it to decrease its time
	end;
	
	return r;
end;

function unitIsMastodont(U)
	return (U ~= nil) and (U.TYP == TYPE_VEHICLE) and (U.CHASSIS == CHASSIS_MASTODONT);
end;

function unitIsTiger(U)
	return (U ~= nil) and (U.TYP == TYPE_HUMAN) and (U.CLASS == CLASS_TIGER);
end;

function unitIsMeleeApe(U)
	return (U ~= nil) and (U.TYP == TYPE_HUMAN) and (isInArray(U.CLASS,{CLASS_APEMAN,CLASS_APEMAN_ENGINEER}));
end;

function unitIsNoble(U)
	return (U ~= nil) and (U.TYP == TYPE_HUMAN) and (U.CLASS == CLASS_NOBLE);
end;

function setUnitAnimate(TYP,COUNT)
	UNIT.ACTIVITY     = ACT_ANIMATE;
	UNIT.ANIM_TYPE    = TYP;
	UNIT.PHASE        = 1;
	UNIT.PHASE_COUNT  = COUNT;
	UNIT.NEW_ACTIVITY = true;
end;


function doIdle(SHOOTER)
	UNIT = SHOOTER;
	local lWeap = WeaponList:get();
	
	if lWeap == nil then
		
	else
		lWeap:doIdle();
	end;
	
	return UNIT;
end;

function doShoot(SHOOTER, ATTACKTARGET, X, Y)
	UNIT = SHOOTER;
	local lWeap = WeaponList:get();
	
	if lWeap == nil then
		
	else
		lWeap:doShoot(ATTACKTARGET, X, Y);
	end;
	
	return UNIT;
end;

function doFireWeapon(SHOOTER, ATTACKTARGET, X, Y, FIRST)
	UNIT = SHOOTER;

	if SETTING_DEBUG_DAMAGE then
		debugDamageInit();
	end;

	local lWeap = WeaponList:get();
	
	if lWeap == nil then
		
	else
		lWeap:doFireWeapon(ATTACKTARGET, X, Y, FIRST);
	end;
	
	return UNIT;
end;

function doDrawAttack(SHOOTER, TIME, X, Y, DIRECTION, STARTX, STARTY, WEAPON_ID)
	UNIT = SHOOTER;

	if (WEAPON_ID ~= nil) and (WEAPON_ID ~= WEAPONTYPE_LUAWEAPON) then
		lWeap = WeaponList:get(math.abs(WEAPON_ID));
	else	
		lWeap = WeaponList:get(nil);
	end;
	
	if lWeap == nil then
		
	else
		lWeap:doDrawAttack(TIME, X, Y, DIRECTION, STARTX, STARTY);
	end;
	
	return UNIT;
end;

function doAttack(SHOOTER, TIME, X, Y, DIRECTION, DAMAGE, WEAPON_ID, STARTX, STARTY, ISSPECWEAPON)
	UNIT = SHOOTER;

	if SETTING_DEBUG_DAMAGE then
		debugDamageInit();
		local sid, sx = 'nil', '';
		if (SHOOTER ~= nil) then
			sid = tostring(SHOOTER.ID);
			if (SHOOTER.DEFATTACK ~= nil) and (SHOOTER.ACTIVEATTACK ~= nil) and (SHOOTER.DEFATTACK[SHOOTER.ACTIVEATTACK] ~= nil) and (SHOOTER.DEFATTACK[SHOOTER.ACTIVEATTACK].LUA ~= nil) then
				sx = ' luaID='..tostring(SHOOTER.DEFATTACK[SHOOTER.ACTIVEATTACK].LUA.ID);
			end;
		end;
		LUA_TO_DEBUGLOG('[DMG] doAttack WEAPON_ID='..tostring(WEAPON_ID)..sx..' spec='..tostring(ISSPECWEAPON)..' shooter='..sid..' TIME='..tostring(TIME)..' DAMAGE='..dmgToStr(DAMAGE));
		if DEBUG_DAMAGE_DUMPS < 2 then
			DEBUG_DAMAGE_DUMPS = DEBUG_DAMAGE_DUMPS + 1;
			LUA_TO_DEBUGLOG('[DMG] SHOOTER: '..dumpTable(SHOOTER));
		end;
	end;

	local lWeap;
	
	if (WEAPON_ID ~= nil) and (WEAPON_ID ~= WEAPONTYPE_LUAWEAPON) then
		lWeap = WeaponList:get(math.abs(WEAPON_ID),ISSPECWEAPON);
	else	
		lWeap = WeaponList:get(nil,ISSPECWEAPON);
	end;
	
	if lWeap == nil then
		
	else
		lWeap:doAttack(TIME, X, Y, DIRECTION, DAMAGE);
	end;

	return UNIT;
end;

function doProcessActivity(SHOOTER)
	UNIT = SHOOTER;

	local lWeap   = WeaponList:get();
	local handled = false;	
	
	if lWeap == nil then
		
	else
		handled = lWeap:doProcessActivity();
	end;
	
	return handled, UNIT;
end;

function doUpdateParameters(SHOOTER)
	UNIT = SHOOTER;

	local lWeap   = WeaponList:get();
	local handled = false;	
	
	if lWeap == nil then
		
	else
		lWeap:doUpdateParameters();
	end;
	
	return UNIT;
end;