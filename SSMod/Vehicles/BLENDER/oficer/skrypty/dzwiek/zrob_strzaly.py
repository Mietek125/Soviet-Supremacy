"""Synteza strzalu z pistoletu. python -B zrob_strzaly.py <katalog wyj> <wzor.wav>  (glosnosc dopasowana do wzoru: RMS 50 ms i szczyt)"""
import sys, struct, os, numpy as np
FS = 22050; rng = np.random.default_rng(7)
def rd(p):
    b = open(p, 'rb').read(); i = 12; fm = None
    while i+8 <= len(b):
        k, n = b[i:i+4], struct.unpack_from('<I', b, i+4)[0]
        if k == b'fmt ': fm = struct.unpack_from('<HHIIHH', b, i+8)
        if k == b'data': d = b[i+8:i+8+n]; break
        i += 8+n+(n & 1)
    x = np.frombuffer(d[:len(d)//2*2], '<i2').astype(float)/32768 if fm[5] == 16 else np.frombuffer(d, 'u1').astype(float)/128-1
    if fm[1] == 2: x = x[:len(x)//2*2].reshape(-1, 2).mean(1)
    return x, fm[2]
def wr(p, x): d = (np.clip(x, -1, 1)*32767).astype('<i2').tobytes(); open(p, 'wb').write(b'RIFF'+struct.pack('<I', 36+len(d))+b'WAVEfmt '+struct.pack('<IHHIIHH', 16, 1, 1, FS, FS*2, 2, 16)+b'data'+struct.pack('<I', len(d))+d)
def lvl(x, fs): n = int(.05*fs); c = np.cumsum(np.r_[0, x*x]); return 20*np.log10(np.sqrt(((c[n:]-c[:-n])/n).max())+1e-9), 20*np.log10(abs(x).max()+1e-9)
def band(n, lo, hi):
    f = np.fft.rfftfreq(n, 1/FS); X = np.fft.rfft(rng.standard_normal(n)); X *= 1/(1+(f/hi)**6)*(1-1/(1+(f/lo)**4)); y = np.fft.irfft(X, n); return y/np.abs(y).max()
def shot(T, crack, body, tail, f0, room, clink):
    n = int(T*FS); t = np.arange(n)/FS; e = lambda a, d: np.minimum(t/a, 1)*np.exp(-t/d)
    y = crack*band(n, 1500, 9500)*e(.0004, .007)+body*band(n, 180, 2600)*e(.0008, .032)+tail*band(n, 120, 1100)*e(.004, room)
    y += .9*np.sin(2*np.pi*(f0*t+f0*.9*.02*(1-np.exp(-t/.02))))*e(.001, .045)          # uderzenie gazow
    for d, g in ((.031, .30), (.067, .18)): k = int(d*FS); z = np.zeros(n); z[k:] = y[:-k]; y = y+g*z                    # odbicia
    if clink: k = int(.055*FS); z = np.zeros(n); q = t[:-k]; z[k:] = np.exp(-q/.010)*(np.sin(2*np.pi*3100*q)+.6*np.sin(2*np.pi*4650*q)); y += clink*z     # zamek
    y = np.tanh(1.6*y/np.abs(y).max()); k = int(.04*FS); y[-k:] *= np.linspace(1, 0, k)**2; return y-y.mean()*np.exp(-t/.1)
if __name__ == '__main__':
    out, ref = sys.argv[1:3]; r, fs = rd(ref); L = lvl(r, fs); print('wzor', os.path.basename(ref), fs, 'Hz', round(len(r)/fs, 2), 's RMS50 %.1f szczyt %.1f dB' % L)
    for n, a in (('1_suchy', (.45, 1., .9, .10, 150, .07, .10)), ('2_mocny', (.65, .9, 1., .22, 110, .13, .07)), ('3_gleboki', (.80, .55, 1., .35, 75, .19, .04))):
        y = shot(*a); g = 10**((L[0]-lvl(y, FS)[0])/20); g = min(g, .89/np.abs(y).max()); y = y*g; wr(out+'/oficer_strzal_%s.wav' % n, y); z, q = rd(out+'/oficer_strzal_%s.wav' % n); print(n, q, 'Hz 16 bit mono', round(len(z)/q, 2), 's RMS50 %.1f szczyt %.1f dB' % lvl(z, q), 'przesterowane probki', int((abs(z) > .999).sum()), 'poczatek/koniec', round(z[0], 4), round(z[-1], 4))
