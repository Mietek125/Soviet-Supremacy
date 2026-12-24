"""Tylko odczyt paczek gry: python wyciagnij_owp.py <katalog gry> <katalog wyjsciowy> <regex nazwy> [-l = sama lista]"""
import sys, os, re, struct, zlib, glob, mmap
gra, out, rx = sys.argv[1:4]; rx = re.compile(rx, re.I); lista = '-l' in sys.argv
def wpisy(d):
    end = len(d)
    if d[end-13:end-9] == b'OWP2': end -= 13
    else:
        k = d[end-60:end].rfind(b'OWP3')
        if k >= 0: end = end-60+k
    pk, ts, ver, n, _ = struct.unpack('<5I', d[end-20:end])
    if ver != 5: return
    t = zlib.decompress(d[end-20-pk:end-20])
    for i in range(n):
        r = t[i*152:i*152+152]; yield r[25:25+r[24]].decode('latin1'), r[2], *struct.unpack_from('<III', r, 8)
def kol(p):     # Data* najpierw, potem Patch* rosnaco - pozniejsze nadpisuja
    b = os.path.basename(p).lower(); m = re.match(r'patch(\d*)', b); return (1, int(m[1] or 0)) if m else (0, b)
for p in sorted({os.path.normcase(x): x for x in glob.glob(gra+'/*.owp')+glob.glob(gra+'/*.OWP')}.values(), key=lambda p: (kol(p)[0], str(kol(p)[1]).zfill(12))):
    with open(p, 'rb') as f:
        d = mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ)
        for nm, met, ss, sz, off in wpisy(d):
            if not rx.search(nm): continue
            if lista: print(os.path.basename(p), nm, sz); continue
            b = bytearray(d[off:off+ss])
            if met == 2:
                b[:4] = struct.pack('<I', struct.unpack_from('<I', b)[0] ^ zlib.crc32(bytes(b[4:]))); b = zlib.decompress(bytes(b))
            q = os.path.join(out, nm.replace('\\', '/')); os.makedirs(os.path.dirname(q), exist_ok=True); open(q, 'wb').write(b)
