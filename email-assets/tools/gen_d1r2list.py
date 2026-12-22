"""D1 / R2 / LIST drafts. Run: python3 gen_d1r2list.py <outdir>."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_hv import build
import d1r2list_copy
out = sys.argv[1]; os.makedirs(out, exist_ok=True); man = []
for m in d1r2list_copy.EMAILS:
    name = f'{m["plan"].upper()}-{m["no"]:02d}'
    open(os.path.join(out, name + '.html'), 'w').write(build(m, False))
    man.append(dict(name=name, plan=m['plan'].upper(), no=m['no'], subject=m['subject'], file=f'html-d1r2list/{name}.html', code=m['code']))
json.dump(man, open(os.path.join(out, 'manifest-d1r2list.json'), 'w'), indent=1)
print(len(man), 'files')
