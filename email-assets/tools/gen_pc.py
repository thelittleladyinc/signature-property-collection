"""Past Client Care drafts: PC-01 (Little Lady) / PC-01S (Signature) plus -N copies. Run: python3 gen_pc.py <outdir>."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_hv import build
import pc_copy
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
for m in pc_copy.EMAILS:
    for hi in (False, True):
        name = ('PC-01S' if m['brand'] == 'signature' else 'PC-01') + ('-N' if hi else '')
        open(os.path.join(out, name + '.html'), 'w').write(build(m, hi)); print(name, m['subject'])
