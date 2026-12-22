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

# Changes for readers who already got the 12 expired emails: no re-introduction, no "new" sample, no videos they saw.
OVERRIDES = {
    ('hv1', 3): dict(video=None),
    ('hv1', 1): dict(action_head='Your page keeps up with sales.', action_text='It updates as homes near you sell. Take a look around, and if something’s off, tell me.',
                     video=('kdR6wbWPMQU', 'This is what a camera can show that a record can’t.', 'A Windsor home, filmed the way buyers first see it')),
    ('hv1', 4): dict(video=None),
    ('hv2', 1): dict(body3='Your private property page is a good place to see where it stands today.',
                     list3=('3', 'What’s changed since.', 'A finished shop or a new barn roof rarely reaches the records.'),
                     action_head='See where it stands.',
                     video=('dVonJhu_zCo', 'This is how I show a property like yours: the setting first, then the house.', 'A 20-acre ranch in Pierce, setting first')),
    ('hv2', 2): dict(body1='While you’re there, take a look at the sample of what my sellers see when their property is on the market.'),
}

def apply_override(m, o):
    if 'video' in o: m['video'] = o['video']
    if 'action_head' in o: m['action']['head'] = o['action_head']
    if 'action_text' in o: m['action']['text'] = o['action_text']
    if 'body3' in o: m['body'][3] = o['body3']
    if 'body1' in o: m['body'][1] = o['body1']
    if 'list3' in o:
        h, items, note = m['list']; items = list(items); items[2] = o['list3']; m['list'] = (h, items, note)
    return m

def retag(m, code):
    """Swap every tracked label in the email for the monthly one (page ?c=, utm_campaign=), keeping -selling suffixes."""
    s = json.dumps(m)
    old = m['code']
    s = re.sub(re.escape(old) + r'(-selling)?', lambda x: code + (x.group(1) or ''), s)
    m = json.loads(s); m['code'] = code
    return m

# Regular homeowners (not expired graduates): introduction first, the year-in-review last, full videos.
ORDER_REGULAR = [('hv', 1), ('new', 1), ('new', 2), ('hv', 2), ('new', 3), ('new', 4), ('hv', 3), ('new', 5), ('new', 6), ('new', 7), ('new', 8), ('hv', 4)]
REGULAR = len(sys.argv) > 2 and sys.argv[2] == 'regular'
if REGULAR: ORDER, OVERRIDES = ORDER_REGULAR, {}
PREFIX = ('HV1', 'HV2', 'hv1m', 'hv2m', 'manifest-hv1-hv2-monthly.json', 'html-hv-regular-monthly') if REGULAR else ('HM1', 'HM2', 'hm1', 'hm2', 'manifest-hv-monthly.json', 'html-hv-monthly')
out = sys.argv[1]; os.makedirs(out, exist_ok=True); man = []
for brand_plan, hvplan, newplan, tag in ((PREFIX[0], 'hv1', 'hm1', PREFIX[2]), (PREFIX[1], 'hv2', 'hm2', PREFIX[3])):
    for month, (src, no) in enumerate(ORDER, 1):
        base = copy.deepcopy(HV[(hvplan, no)] if src == 'hv' else NEW[(newplan, no)])
        if src == 'hv' and (hvplan, no) in OVERRIDES: base = apply_override(base, OVERRIDES[(hvplan, no)])
        code = f'{tag}-{month:02d}' if REGULAR else f'{newplan}-m{month:02d}'
        m = retag(base, code); m['no'] = month
        for hi in (False, True):
            name = f'{brand_plan}-{month:02d}' + ('-N' if hi else '')
            h = build(m, hi)
            open(os.path.join(out, name + '.html'), 'w').write(h)
            man.append(dict(name=name, plan=brand_plan, no=month, day=30 * (month - 1), hi_there=hi, subject=m['subject'],
                            source=f'{src}{no}', file=f'{PREFIX[5]}/{name}.html', chars=len(h), code=code))
json.dump(man, open(os.path.join(out, PREFIX[4]), 'w'), indent=1)
print(len(man), 'files'); [print(x['name'], x['source'], x['subject']) for x in man if not x['hi_there']]
