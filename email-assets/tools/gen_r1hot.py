"""R1 / HOT drafts. Run: python3 gen_d1r2list.py <outdir>."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_hv import build
import r1hot_copy
out = sys.argv[1]; os.makedirs(out, exist_ok=True); man = []
for m in r1hot_copy.EMAILS:
    name = f'{m["plan"].upper()}-{m["no"]:02d}'
    open(os.path.join(out, name + '.html'), 'w').write(build(m, False))
    man.append(dict(name=name, plan=m['plan'].upper(), no=m['no'], subject=m['subject'], file=f'html-r1hot/{name}.html', code=m['code']))
json.dump(man, open(os.path.join(out, 'manifest-r1hot.json'), 'w'), indent=1)
print(len(man), 'files')
