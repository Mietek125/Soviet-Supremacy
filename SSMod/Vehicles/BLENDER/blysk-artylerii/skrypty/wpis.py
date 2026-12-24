"""Wpisy blysku artylerii: python wpis.py <vehicles.txt> <weapons.lua>. Zmienia tylko swoje linie."""
import sys, re
def zapisz(p, f):
    d = open(p, 'rb').read(); nl = b'\r\n' if b'\r\n' in d else b'\n'; n = f(d, nl); assert n != d; open(p, 'wb').write(n)
def veh(d, nl):
    a = b'        FIRE_SYMBOL 5 "strelbaM"'; assert d.count(a) == 1 and b'FIRE_SYMBOL 6' not in d; d = d.replace(a, a+nl+b'        FIRE_SYMBOL 6 "strelbaH"')
    i = d.index(b'SYMBOL w-u-art'); j = d.index(b'END_OF_ATTACK', i); b, n = re.subn(rb'ANIM  1  32  3', b'ANIM  1  32  6', d[i:j]); assert n == 1; return d[:i]+b+d[j:]
def lua(d, nl):
    a = b'Weap_Artillery.doDrawAttack = Weap_Mortar.doDrawAttack;'; assert d.count(a) == 1 and b'Weap_Artillery:doIdle' not in d
    t = ['', '', '-- Blysk strzalu (strelbaH) silnik rysuje w fazach 1-12, wiec faza nie moze zerowac sie zaraz po strzale.', '-- Co drugi tick, zeby blysk ciezkiego dziala trwal 2 razy dluzej niz zwyklego.', 'function Weap_Artillery:doIdle()', '\tif UNIT.SHOOTING_PHASE > 0 and math.mod(OW_GET_TICK(),2) == 0 then', '\t\tUNIT.SHOOTING_PHASE = UNIT.SHOOTING_PHASE + 1;', '\t\tif UNIT.SHOOTING_PHASE > 12 then', '\t\t\tUNIT.SHOOTING_PHASE = 0;', '\t\tend;', '\tend;', 'end;']
    return d.replace(a, a+nl.join(x.encode() for x in t))
zapisz(sys.argv[1], veh); zapisz(sys.argv[2], lua)
