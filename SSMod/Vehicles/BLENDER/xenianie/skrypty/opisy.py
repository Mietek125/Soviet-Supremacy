"""opisy.py: punkty zaczepienia (x, y, z w ukladzie modelu, ziemia z = 9); wspolne dla modeli i pakowania"""
KOLA = dict(lw=[('x-small', 32, 0, 9), ('x-big', -15.5, 21.8, 9), ('x-big', -15.5, -21.8, 9)], mh=[('x-fan', 1, 22, 23.2), ('x-prop', -31, 18, 33), ('x-fan', 1, -22, 23.2), ('x-prop', -31, -18, 33)],
            morph=[('x-morph', 19, 21.5, 9), ('x-morph', -19, 21.5, 9), ('x-morph', 19, -21.5, 9), ('x-morph', -19, -21.5, 9)], ht=[('x-med', 23, 20.6, 9), ('x-halftrack', -18, 20.6, 9), ('x-med', 23, -20.6, 9), ('x-halftrack', -18, -20.6, 9)], heavyt=[('x-heavytrack', -4, 25.4, 9), ('x-heavytrack', -4, -25.4, 9)])
PKT_BRON = dict(lw=(-16, 0, 31), mh=(-13, 0, 36.6), morph=(-14, 0, 35.6), ht=(-12, 0, 36.6), heavyt=(-22, 0, 43.4))
GLOWA = dict(lw=(3, 0, 25), mh=(1.6, 0, 32.4), morph=(2, 0, 31), ht=(4, 0, 32), heavyt=(7, 0, 34))
SILNIK = dict(lw=(-25, 24, 6), mh=(-27, 31, 8.5), morph=(-28, 30, 7), ht=(-32, 31, 9), heavyt=(-58, 34, 13))
KABINA = dict(lw=(4, 25.4, 4.6), mh=(3, 32.6, 5.6), morph=(3, 31.4, 5), ht=(5.6, 31.8, 5.8), heavyt=(8.6, 34.4, 6.4))
SYMBOL = dict(lw='x-lw', mh='x-mhover', morph='x-morphling', ht='x-ht', heavyt='x-heavyt')
SILNIKI = dict(lw=('comb', 'solar'), mh=('comb', 'solar', 'siber'), morph=('comb', 'solar'), ht=('comb', 'solar', 'siber'), heavyt=('comb', 'siber'))
