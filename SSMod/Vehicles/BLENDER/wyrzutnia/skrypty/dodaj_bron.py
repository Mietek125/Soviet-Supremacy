"""Jednorazowa zmiana (2026-12-23): usuwa bron 102 (Calliope), dodaje bron 108 (wyrzutnia dlugich rakiet, w-u-longrocket). Kopie w Vehicles/BLENDER/wyrzutnia/skrypty/kopie.
Kazda zamiana musi trafic dokladnie raz; gdy choc jedna nie pasuje, nic nie jest zapisywane."""
import os, shutil
T = os.path.dirname(os.path.abspath(__file__)); M = os.path.join(T, '..', '..', '..', '..'); Z = {}
def zm(p, *par):
    b = open(os.path.join(M, p), 'rb').read(); u = b[:2] == b'\xff\xfe'; t = b[2:].decode('utf-16-le') if u else b.decode('latin1'); e = '\r\n' if '\r\n' in t else '\n'
    for a, c in par:
        a, c = [q.replace('\n', e) if u else q.replace('\n', e).encode('utf8').decode('latin1') for q in (a, c)]
        assert t.count(a) == 1, (p, t.count(a), a); t = t.replace(a, c)
    Z[p] = b'\xff\xfe'+t.encode('utf-16-le') if u else t.encode('latin1')
p = 'Data/GameInit/vehicles.txt'; t = open(os.path.join(M, p), 'rb').read().decode('latin1').replace('\r\n', '\n')
i = t.index('      WEAPON_TYPE  102\n'); stary = t[i:t.index('      WEAPON_TYPE  103', i)]; assert 'am-calliope' in stary and stary.count('WEAPON_TYPE') == 1
NOWA = """      WEAPON_TYPE  108
        NAME "E(Long rocket launcher)C(Long rocket launcher)"
        NATION American
        SYMBOL w-u-longrocket
        OIL 0
        SIBERIUM 0
        CANS 60
        TIME 90
        SOUND_NAME Rocket
        SOUND_TYPE 0
        SEL_XY 0 0
        ROTATE_TYPE Free_gyro
        SIGHT 9
        WEIGHT 2  4
        ATTACK
          MINMAX_RANGE  8  23
          FREQUENCY  2  210
          DAMAGE 200 60 80
          EFF 40 20 80
          ANIM  2  32  3
          ACCURACY 2 3 1
          LUA_ID 209
          LUA_WEAPONRANGETYPE 1
          LUA_PHASE_END 0
          LUA_WEAPONISROCKET 1
          LUA_ANIM_TYPE 1
          ATTACKGROUND
        END_OF_ATTACK
        PRODUCED_IN 18
        TECHNOLOGY 92
"""
zm(p, (stary, ''), ('        COMMBUTTONPAGE 93\n\tEND_OF_WEAPONS', '        COMMBUTTONPAGE 93\n'+NOWA+'\tEND_OF_WEAPONS'))
W = '      ID 107\n       TYP RANGE\n       UNIT %s\n       WEAPON %d\n'
zm('Data/GameInit/custom_upgrades.txt', *[(W % (u, 102), W % (u, 108)) for u in ('VEHICLE', 'BUILDING')])
zm('Data/GameInit/custom_projectiles.txt', ('missiles\\american_rocket_long', 'missiles\\american_rocket_big'))
zm('Data/GameInit/tech-knowledge.txt', ('rakiet Calliope', 'amerykańskich długich rakiet'))
zm('Data/GameInit/technologies.txt', ('"Calliope Rocketry"', '"Long rockets"'))
for k, a, b, n, x, y in (('', 'Calliope rocket', 'Long rocket launcher', 'Long rockets', 'Calliope Rocketry', ''), ('#POL/', 'Rakietnica calliope', 'Wyrzutnia długich rakiet', 'Długie rakiety', 'Rakietnica Calliope', '')):
    acc = 'Przyspieszacz czasu' if k else 'Time accelerator'
    zm('Data/GameInit/'+k+'VehicleNames.wri', ('Weapon 102 "%s"\n' % a, ''), ('Weapon 107 "%s"\n' % acc, 'Weapon 107 "%s"\nWeapon 108 "%s"\n' % (acc, b))); zm('Data/GameInit/'+k+'TechNames.wri', ('92 "%s"' % x, '92 "%s"' % n))
zm('Texts/LangEng.wri', ('6920=Research the Calliope-type rocket launcher.~Allows to build Calliope rocket launchers.', '6920=Research long rockets.~Allows to build long rocket launchers.'))
zm('Texts/LangPOL.wri', ('6920=Zbadaj rakietnicę typu Calliope.~Umożliwia budowę rakietnic Calliope.', '6920=Zbadaj długie rakiety.~Umożliwia budowę wyrzutni długich rakiet.'))
zm('campaigns/Hints.wri', ('Hint x CalliopeRocketry-hint\nCalliope rocket launcher\n\nThis is your first Calliope rocket launcher.\n\nThe American Calliope fires a salvo of 5 rockets in quick succession, then takes a long time to reload. It has a long range (8-18 hexes) and high damage against all targets, especially infantry and buildings.\n', 'Hint x LongRocket-hint\nLong rocket launcher\n\nThis is your first long rocket launcher.\n\nThe American launcher fires two long rockets, then takes a long time to reload. It has a very long range (8-23 hexes) and cannot hit targets that are too close.\n'), ('Cost: US - 45 0 0.\n\n---\nHint x SiberiteGun', 'Cost: US - 60 0 0.\n\n---\nHint x SiberiteGun'))
zm('campaigns/#pol/Hints.wri', ('Hint x CalliopeRocketry-hint\nWyrzutnia rakiet Calliope\n\nTo twoja pierwsza wyrzutnia rakiet Calliope.\n\nAmerykańska Calliope wystrzeliwuje salwę 5 rakiet w krótkich odstępach, a potem długo się przeładowuje. Ma duży zasięg (8-18 hexów) i wysokie obrażenia przeciw wszystkim celom, szczególnie przeciw piechocie i budynkom.\n', 'Hint x LongRocket-hint\nWyrzutnia długich rakiet\n\nTo twoja pierwsza wyrzutnia długich rakiet.\n\nAmerykańska wyrzutnia odpala dwie długie rakiety, a potem długo się przeładowuje. Ma bardzo duży zasięg (8-23 hexy), ale nie trafi celów, które są zbyt blisko.\n'), ('Koszt: US - 45 0 0.\n\n---\nHint x SiberiteGun', 'Koszt: US - 60 0 0.\n\n---\nHint x SiberiteGun'))
zm('Libraries/Soviet_GlobalVars.src', ('ru_minesweeper, us_calliope_rocketry, us_', 'ru_minesweeper, us_long_rocket, us_'), ('us_calliope_rocketry          := 102;\n', ''), ('us_ion_laser                  := 105;\n', 'us_ion_laser                  := 105;\nus_long_rocket                := 108;\n'), ('tech_StaticCrane, tech_CalliopeRocketry, ', 'tech_StaticCrane, tech_LongRockets, '), ('tech_CalliopeRocketry         := 92;', 'tech_LongRockets              := 92;'))
zm('Libraries/Soviet_HintSystem.src', ("LoadVariable('HintCalliopeRocketry', 0) and FilterAllUnits([[f_side, 3], [f_or, [f_weapon, 102], [f_bweapon, 102]]])", "LoadVariable('HintLongRocket', 0) and FilterAllUnits([[f_side, 3], [f_or, [f_weapon, 108], [f_bweapon, 108]]])"), ("HintSpec('CalliopeRocketry-hint', 3)", "HintSpec('LongRocket-hint', 3)"), ("SaveVariable(1, 'HintCalliopeRocketry')", "SaveVariable(1, 'HintLongRocket')"))
zm('lua/soviet_ranges.lua', ('{ ID = 107, WEAPONS = { 102 },', '{ ID = 107, WEAPONS = { 108 },'))
zm('lua/soviet_tech.lua', ('IT_LR_CalliopeRocketry = 92', 'IT_LR_LongRockets = 92'), ('TECH = IT_LR_CalliopeRocketry,', 'TECH = IT_LR_LongRockets,'))
zm('lua/Instances/weapons.lua', ("""--[[
 NOWA BAZOOKA ABY""", """--[[
 WYRZUTNIA DLUGICH RAKIET USA (bron 108 w vehicles.txt, LUA_ID 209): dziala jak wyrzutnia rakiet, inny pocisk
--]]

Weap_LongRocket              = BasicWeapon.make();
Weap_LongRocket.doFireWeapon = Weap_RocketLauncher.doFireWeapon;
Weap_LongRocket.getAmount    = Weap_RocketLauncher.getAmount;
Weap_LongRocket.doAttack     = Weap_RocketLauncher_Example.doAttack;

function Weap_LongRocket:doDrawAttack(TIME, X, Y, DIRECTION, STARTX, STARTY)
	-- 7 = american_rocket_big w custom_projectiles.txt
	OW_DRAW_ATTACK_EX(TIME, X, Y, DIRECTION, 7, UNIT.SIDE, 10, 4, 0);
end;

--[[
 NOWA BAZOOKA ABY"""), ('(bron 107, atak 2)\n\nWeaponList[230]', '(bron 107, atak 2)\nWeaponList[209] = Weap_LongRocket;       -- wyrzutnia dlugich rakiet USA (bron 108)\n\nWeaponList[230]'))
zm('Vehicles/BLENDER/_inne/ogien-rakiet/ogien_rakiet.py', ("'arabian_bazooka', 'russian_bazooka']", "'arabian_bazooka', 'russian_bazooka', 'american_rocket_big']"))
for p, b in Z.items():
    k = os.path.join(T, 'kopie', p); os.makedirs(os.path.dirname(k), exist_ok=True)
    if not os.path.exists(k): shutil.copy2(os.path.join(M, p), k)
    open(os.path.join(M, p), 'wb').write(b); print('ok', p)
