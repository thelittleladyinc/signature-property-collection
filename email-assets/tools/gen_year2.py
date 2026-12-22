"""Home Value year 2: HV1-Y2-01..12 / HV2-Y2-01..12 plus -N copies. Run: python3 gen_year2.py <outdir>."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_hv import build
import hv_year2_copy

out = sys.argv[1]; os.makedirs(out, exist_ok=True); man = []
for m in hv_year2_copy.EMAILS:
    plan = 'HV1-Y2' if m['plan'] == 'hv1y2' else 'HV2-Y2'
    for hi in (False, True):
        name = f'{plan}-{m["no"]:02d}' + ('-N' if hi else '')
        h = build(m, hi)
        open(os.path.join(out, name + '.html'), 'w').write(h)
        man.append(dict(name=name, plan=plan, no=m['no'], day=30 * (m['no'] - 1), hi_there=hi, subject=m['subject'],
                        file=f'html-hv-year2/{name}.html', chars=len(h), code=m['code']))
json.dump(man, open(os.path.join(out, 'manifest-hv-year2.json'), 'w'), indent=1)
print(len(man), 'files'); [print(x['name'], x['subject']) for x in man if not x['hi_there']]
