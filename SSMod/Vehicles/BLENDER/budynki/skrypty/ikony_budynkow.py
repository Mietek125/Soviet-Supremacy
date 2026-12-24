"""ikony_budynkow.py [--laby] [--zapisz] [--nadpisz]: ikony 215 wieza cisnien (rozbudowa kriogeniczna), 218 laboratorium chemiczne.
Uzywa malowania z Vehicles/BLENDER/tesla/skrypty/ikony.py (tylko czyta ten plik) z innymi numerami i ksztaltami; podglad: rendery/ikony_podglad.png"""
import os, sys; LABY = '--laby' in sys.argv      # --laby: tymczasowe ikony 216 laboratorium hangarowe i 217 szklane
T0 = os.path.dirname(os.path.abspath(__file__)); TE = T0+'/../../tesla/skrypty'; sys.path.insert(0, TE); os.makedirs(T0+'/rendery', exist_ok=True)
k = open(TE+'/ikony.py', encoding='utf-8').read(); assert k.count('NR = (213, 214)') == 1 and k.count('(wieza, silnik)') == 2 and k.count('T = os.path.dirname(os.path.abspath(__file__))') == 1
k = k.replace('NR = (213, 214)', 'NR = (216, 217)' if LABY else 'NR = (215, 218)').replace('(wieza, silnik)', '(hangar, szklany)' if LABY else '(cisnien, kolba)').replace('T = os.path.dirname(os.path.abspath(__file__))', 'T = T0')
F = '''
def troj(X, Y, x0, x1, yd, yg): c = (x0+x1)/2; return (Y < yd) & (Y > yg) & (np.abs(X-c) < (x1-x0)/2*(Y-yg)/(yd-yg))
def cisnien(X, Y):
    z = troj(X, Y, 9, 32, 11, 5) | pros(X, Y, 10.5, 12, 30.5, 21) & ~pros(X, Y, 10.5, 15.8, 30.5, 17) | pros(X, Y, 9.5, 21, 31.5, 23)
    return z | lam(X, Y, [(13, 23), (10, 36)], 1) | lam(X, Y, [(28, 23), (31, 36)], 1) | lam(X, Y, [(12.4, 25), (30, 34)], .7) | lam(X, Y, [(28.6, 25), (11, 34)], .7) | pros(X, Y, 19.6, 23, 21.4, 36) | pros(X, Y, 8, 35, 33, 36.6)
def hangar(X, Y):
    z = elip(X, Y, 20.5, 32, 14.5, 20) & (Y < 32) & ~(elip(X, Y, 20.5, 32, 11.8, 16.8)); d = pros(X, Y, 11.5, 19.5, 29.5, 32) & elip(X, Y, 20.5, 32, 10.6, 15.4)
    for x in (14.6, 18.6, 22.4, 26.4): d &= ~pros(X, Y, x-.55, 0, x+.55, 41)
    return z | d | pros(X, Y, 5, 33, 36, 35)
def szklany(X, Y):
    z = troj(X, Y, 5, 36, 20, 8)
    for x in (11.5, 16, 20.5, 25, 29.5): z &= ~pros(X, Y, x-.55, 0, x+.55, 18.4)
    z &= ~pros(X, Y, 0, 14, 41, 15); return z | pros(X, Y, 8, 21.4, 33, 34) & ~pros(X, Y, 11, 24, 16, 29) & ~pros(X, Y, 25, 24, 30, 29) & ~pros(X, Y, 18.4, 25, 22.6, 34)
def kolba(X, Y):
    z = lam(X, Y, [(6.5, 13), (20.5, 5.5), (34.5, 13)], 1.2) | pros(X, Y, 16.4, 12.4, 24.6, 14.2) | troj(X, Y, 8.6, 32.4, 35, 10) & (Y > 20) | pros(X, Y, 17.6, 14, 23.4, 22)
    w = pros(X, Y, 19.2, 14.4, 21.8, 21) | troj(X, Y, 12, 29, 33, 11.5) & (Y > 20.6) & (Y < 25.5); z &= ~w
    for x, y, r in ((17.4, 30.5, 1.5), (22.6, 28.4, 1.2), (24, 32, 1)): z &= ~elip(X, Y, x, y, r, r)
    return z
'''
exec(compile(k.replace("if __name__ == '__main__':", F+"\nif True:"), 'ikony_budynkow', 'exec'))
