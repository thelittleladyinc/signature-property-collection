"""Monthly Home Value track for expired sellers: 12 emails per brand (4 HV emails + 8 new), one a month.
Run: python3 gen_monthly.py <outdir>. Names HM1-01..12 / HM2-01..12 plus -N copies; codes hm1-mNN."""
import copy, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_hv import build
import hv_copy, hv_monthly_copy

HV = {(m['plan'], m['no']): m for m in hv_copy.EMAILS}
NEW = {(m['plan'], m['no']): m for m in hv_monthly_copy.EMAILS}
# month -> source. 'hv' = quarterly email number, 'new' = monthly-only email number
ORDER = [('hv', 3), ('new', 1), ('hv', 2), ('new', 2), ('new', 3), ('hv', 1), ('new', 4), ('new', 5), ('hv', 4), ('new', 6), ('new', 7), ('new', 8)]

def retag(m, code):
    """Swap every tracked label in the email for the monthly one (page ?c=, utm_campaign=), keeping -selling suffixes."""
    s = json.dumps(m)
    old = m['code']
    s = re.sub(re.escape(old) + r'(-selling)?', lambda x: code + (x.group(1) or ''), s)
    m = json.loads(s); m['code'] = code
    return m

out = sys.argv[1]; os.makedirs(out, exist_ok=True); man = []
for brand_plan, hvplan, newplan in (('HM1', 'hv1', 'hm1'), ('HM2', 'hv2', 'hm2')):
    for month, (src, no) in enumerate(ORDER, 1):
        base = copy.deepcopy(HV[(hvplan, no)] if src == 'hv' else NEW[(newplan, no)])
        code = f'{newplan}-m{month:02d}'
        m = retag(base, code); m['no'] = month
        for hi in (False, True):
            name = f'{brand_plan}-{month:02d}' + ('-N' if hi else '')
            h = build(m, hi)
            open(os.path.join(out, name + '.html'), 'w').write(h)
            man.append(dict(name=name, plan=brand_plan, no=month, day=30 * (month - 1), hi_there=hi, subject=m['subject'],
                            source=f'{src}{no}', file=f'html-hv-monthly/{name}.html', chars=len(h), code=code))
json.dump(man, open(os.path.join(out, 'manifest-hv-monthly.json'), 'w'), indent=1)
print(len(man), 'files'); [print(x['name'], x['source'], x['subject']) for x in man if not x['hi_there']]
