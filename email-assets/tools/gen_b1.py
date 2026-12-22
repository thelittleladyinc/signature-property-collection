"""B1 Buyer Intake drafts: B1-01..06 plus -N copies. Run: python3 gen_b1.py <outdir>."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_hv import build
import b1_copy
out = sys.argv[1]; os.makedirs(out, exist_ok=True); man = []
for m in b1_copy.EMAILS:
    for hi in (False, True):
        name = f'B1-{m["no"]:02d}' + ('-N' if hi else '')
        open(os.path.join(out, name + '.html'), 'w').write(build(m, hi))
        man.append(dict(name=name, plan='B1', no=m['no'], hi_there=hi, subject=m['subject'], file=f'html-b1/{name}.html', code=m['code']))
json.dump(man, open(os.path.join(out, 'manifest-b1.json'), 'w'), indent=1)
print(len(man), 'files')
