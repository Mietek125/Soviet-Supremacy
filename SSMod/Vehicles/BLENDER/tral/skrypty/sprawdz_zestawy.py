"""sprawdz_zestawy.py: ktore zestawy czesci przechodza reguly wagi, nacji i DENY dla podwozi klasy 4 (reguly z OW-knowledge, je_mozne_tohle_vozidlo)"""
import re, os
t = open(os.path.dirname(os.path.abspath(__file__))+'/../../../../Data/GameInit/vehicles.txt', encoding='latin1').read()
def cz(k):
    o = {}; s = re.split(r'\b%s_TYPE +(\d+)' % k, t)
    for i in range(1, len(s), 2):
        x = re.split(r'END_OF_(?:CHASSIS|ENGINES|CONTROLS|WEAPONS)\b|\b(?:CHASSIS|ENGINE|CONTROL|WEAPON)_TYPE +\d', s[i+1])[0]; g = lambda r: re.search(r, x); o[int(s[i])] = dict(n=g(r'NAME "E\((.*?)\)C')[1], nac=(g(r'NATION +(\w+)') or [0, ''])[1], w=[int(v) for v in g(r'\bWEIGHT +([\d ]+)')[1].split()], deny={q: {int(v) for v in (g(r'DENY_%s +([\d ]+)' % q) or [0, ''])[1].split()} for q in ('CHASSIS', 'ENGINE', 'CONTROL')})
    return o
P, E, S, B = map(cz, ('CHASSIS', 'ENGINE', 'CONTROL', 'WEAPON')); ok = lambda p, c: c['w'][0] <= p['w'][0] <= c['w'][-1]
for i in (4, 24, 25, 26, 33):
    p = P[i]; print(i, p['n'], 'waga', p['w'][0], '| silniki', [e for e in E if ok(p, E[e]) and not (p['nac'] == 'Russian' and e == 2)], '| sterowania', [s for s in S if ok(p, S[s]) and not (p['nac'] == 'Russian' and s == 2)], '| bronie', [(b, B[b]['n']) for b in B if ok(p, B[b]) and B[b]['nac'] == p['nac'] and i not in B[b]['deny']['CHASSIS']])
