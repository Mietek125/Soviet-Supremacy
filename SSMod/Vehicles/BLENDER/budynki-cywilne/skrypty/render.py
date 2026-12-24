"""render.py -- <dom|blok|ratusz> <katalog> [zapisz.blend]; zmienne ETAP i KIER jak w scena.py"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bryly import *; import importlib
a = sys.argv[sys.argv.index('--')+1:]; czysto(); os.makedirs(a[1], exist_ok=True); importlib.import_module(a[0]).buduj()
if os.environ.get('ETAP'): import etapy_c; etapy_c.wlacz(bpy.context.scene, a[0])
gotowe(bpy.context.scene, a[1], a[2] if len(a) > 2 else None)
