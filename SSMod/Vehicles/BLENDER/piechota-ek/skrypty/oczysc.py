"""Usuwa ze sciezek w plikach .blend nazwe uzytkownika. python -B oczysc.py <blender.exe> ../../../../Vehicles/BLENDER/saperzy/*.blend"""
import sys, re, os, subprocess
import zstandard
def czytaj(p): b = open(p, 'rb').read(); return zstandard.ZstdDecompressor().stream_reader(b).read() if b[:4] == b'\x28\xb5\x2f\xfd' else b
WZ = re.compile(rb'[A-Za-z]:[\\/]Users[\\/][ -~]*')
for p in sys.argv[2:]:
    b = czytaj(p); n = len(WZ.findall(b))
    if not n: print(p, 'czysty'); continue
    t = p+'.tmp.blend'; open(t, 'wb').write(WZ.sub(lambda m: b'\0'*len(m[0]), b))
    subprocess.run([sys.argv[1], '-b', '--factory-startup', t, '--python-expr', "import bpy; bpy.context.preferences.filepaths.save_version = 0; bpy.ops.wm.save_as_mainfile(filepath=%r, compress=True)" % os.path.abspath(p)], stdout=subprocess.DEVNULL, check=True)
    os.remove(t); b = czytaj(p); print(p, 'usuniete', n, 'zostalo', len(WZ.findall(b)), os.path.getsize(p))
