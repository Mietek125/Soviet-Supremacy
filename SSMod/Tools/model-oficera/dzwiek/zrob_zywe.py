"""Zywsze strzaly pistoletu oficera. python -B zrob_zywe.py <katalog wyj> <wzor.wav>"""
from zrob_strzaly import *
def zywy(T, hi, mid, low, dt, dec, seed):
    global rng; import zrob_strzaly as z; z.rng = np.random.default_rng(seed); n = int(T*FS); t = np.arange(n)/FS; e = lambda a, d: np.minimum(t/a, 1)*np.exp(-t/d)
    y = hi*band(n, 2500, 10000)*e(.0002, .010)+mid*band(n, 600, 3800)*e(.0004, dt)+.55*mid*band(n, 350, 1600)*e(.002, dec)+low*np.sin(2*np.pi*(125*t+3.2*(1-np.exp(-t/.012))))*e(.0006, .028)
    y += .25*hi*band(n, 1500, 6000)*e(.003, dec*.8)                         # szum powietrza w ogonie
    for d, g in ((.019, .34), (.043, .24), (.081, .15)): k = int(d*FS); q = np.zeros(n); q[k:] = y[:-k]; y = y+g*q
    k = int(.060*FS); q = np.zeros(n); u = t[:-k]; q[k:] = np.exp(-u/.007)*(np.sin(2*np.pi*2700*u)+.7*np.sin(2*np.pi*4300*u)); y += .10*q          # zamek
    y = np.tanh(2.2*y/np.abs(y).max()); k = int(.05*FS); y[-k:] *= np.linspace(1, 0, k)**2; y[:3] *= np.linspace(0, 1, 3); return y
if __name__ == '__main__':
    out, ref = sys.argv[1:3]; r, fs = rd(ref); L = lvl(r, fs)
    for n, a in (('zywy', (.55, 1., 1.15, .50, .034, .11, 11)), ('zywy_ostry', (.42, 1.6, 1., .28, .024, .075, 5))):
        y = zywy(*a); y = y*min(10**((L[0]-lvl(y, FS)[0])/20), .94/np.abs(y).max()); wr(out+'/oficer_strzal_%s.wav' % n, y); z = rd(out+'/oficer_strzal_%s.wav' % n)[0]; print(n, 'RMS50 %.1f szczyt %.1f dB' % lvl(z, FS), 'przester', int((abs(z) > .999).sum()), 'konce', round(z[0], 4), round(z[-1], 4))
