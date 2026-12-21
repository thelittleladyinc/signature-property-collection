"""Last step before the funnel emails go into Lofty: turn direct links into counted ones.

    python3 track_links.py OUT_DIR MANIFEST [MANIFEST ...]

Each direct YouTube, website, calendar and social link becomes
https://intelligence.homeownerdb.com/go/<email code>/<place> (sellerintelligence dashboard/src/lib/email-go.ts, which must
be live first and must know every place). Personal home page links, the phone number and "Manage my emails" stay as they
are. Only href values change. Stops on a link it does not know, so nothing goes out uncounted by accident.
"""
import html, json, re, sys
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

HOST = 'https://intelligence.homeownerdb.com/go'
VIDEOS = {
    'JvtRGf01JXU': 'video-ault', '2jNGXw5lzAM': 'video-loveland', 'wWTJgZXNZe8': 'video-loveland-backyard',
    'L-uEVzq1bv4': 'video-eaton', 'nidadH0ZWjU': 'video-how-i-work', '_ich5kS-VUY': 'video-red-feather',
    'e-_3Qs3liQ0': 'video-erie-home', 'JFfx8G9OxP0': 'video-erie-town', '2WJPuQvlhxM': 'video-golf',
    'NBR-GFs9y8c': 'video-land', 'N57_J3llZCQ': 'video-nunn', 'Dr5RN8_VfbU': 'video-gold-stone',
    'umlsSBWfhfg': 'video-sold-fast', 'MDfyzESb1Yk': 'video-snow-mesa', 'e7kMY1yV7GI': 'video-quitman',
    'MLbFLWZc-j4': 'video-greeley-corner', 'dCyU9WVBNZ0': 'video-carr', 'SAZceZQJrAs': 'video-windsor-cute',
    'bn3rConMMIM': 'video-home-value-tools', 'K8sjM8_7o5I': 'video-windsor-view', 'zFJtZuHf4fQ': 'video-negotiation',
    '5W3w3-0U4eg': 'video-dream-ranch', 'XzmrJS3zUI0': 'video-cabin-10-acres', 'JMsOXf8gg4Y': 'video-eaton-home',
    'PxB2iHNqT74': 'video-erie-short', 'dVonJhu_zCo': 'video-pierce-ranch', 'kdR6wbWPMQU': 'video-windsor-home',
}
# Known, but not on the live /go list yet: the link stays direct (it works, it is just not counted).
PENDING = {'oNZBc-MxzUg'}  # Denver Tennyson home, Signature email 3; becomes video-denver-tennyson
PLACES = {
    'calendly.com/thelittleladysellshomes/30min': 'calendar',
    'www.thelittleladysellshomes.com/search-homes.html': 'search-homes',
    'www.thelittleladysellshomes.com/sold-homes-map.html': 'sold-homes-map',
    'www.thelittleladysellshomes.com/newsletter.html': 'newsletter',
    'www.signaturepropertycollection.com': 'signature-site',
    'www.youtube.com/@thelittleladysellshomes': 'youtube',
    'www.facebook.com/thelittleladysellshomes': 'facebook',
    'www.instagram.com/thelittleladysellshomes': 'instagram',
    'www.tiktok.com/@thelittleladysellshomes': 'tiktok',
}
KEEP = re.compile(r'^(tel:|#custom_field_|https://noco-newsletter\.onrender\.com/email-choices$|https://intelligence\.homeownerdb\.com/go/)')
CODE = re.compile(r'^(?:e[23]o?|w1|re[12]|hv[12](?:m|y2))-(?:land|d?\d{2})$')


def place(url):
    u = urlsplit(html.unescape(url))
    if u.netloc == 'www.youtube.com' and u.path == '/watch':
        return VIDEOS.get(parse_qs(u.query)['v'][0])
    return PLACES.get((u.netloc + u.path).rstrip('/'))


def code_of(text, given):
    found = {re.sub('-selling$', '', c) for c in re.findall(r'(?:utm_campaign=|\?c=)([a-z0-9-]+)', text)}
    code = given or (found.pop() if len(found) == 1 else None)
    if not code or not CODE.match(code) or (found - {code}):
        raise SystemExit(f'email code unclear: {given} {found}')
    return code


def track(text, given=None):
    code, n = code_of(text, given), 0

    def swap(m):
        nonlocal n
        if KEEP.match(m[1]):
            return m[0]
        if any(f'watch?v={v}' in m[1] for v in PENDING):
            return m[0]
        p = place(m[1])
        if not p:
            raise SystemExit(f'unknown link in {code}: {m[1]}')
        n += 1
        return f'href="{HOST}/{code}/{p}"'

    return re.sub(r'href="([^"]*)"', swap, text), code, n


def main(out, manifests):
    out, rows = Path(out), []
    out.mkdir(parents=True, exist_ok=True)
    for man in map(Path, manifests):
        for r in json.loads(man.read_text()):
            text = (man.parent / f"{r['name']}.html").read_text()
            new, code, n = track(text, r.get('code'))
            blank = lambda s: re.sub(r'href="[^"]*"', '', s)
            assert blank(new) == blank(text), r['name']
            (out / f"{r['name']}.html").write_text(new)
            rows.append({**r, 'file': f"{out.name}/{r['name']}.html", 'code': code, 'chars': len(new), 'counted_links': n})
    assert len({r['name'] for r in rows}) == len(rows), 'two emails share a name'
    (out / 'manifest.json').write_text(json.dumps(rows, indent=1, ensure_ascii=False) + '\n')
    print(len(rows), 'emails,', sum(r['counted_links'] for r in rows), 'counted links')


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2:])
