# Builds the two dynamic panels (player card + live board) from the GitHub API.
# Runs in GitHub Actions; falls back to safe defaults if the API is unavailable.
import datetime
import json
import math
import os
import sys
import urllib.request

sys.path.insert(0, os.path.dirname(__file__))
from common import R, TX, L, svg, write, sprite, KNIGHT, CMAP  # noqa: E402

USER = 'ivaylozhivkov88'
TOKEN = os.environ.get('GITHUB_TOKEN', '')


def api(path):
    req = urllib.request.Request('https://api.github.com' + path, headers={
        'Accept': 'application/vnd.github+json', 'User-Agent': 'profile-build',
        **({'Authorization': f'Bearer {TOKEN}'} if TOKEN else {})})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


commits, repos, latest = 3019, 13, ('thornvael', '')
try:
    commits = api(f'/search/commits?q=author:{USER}&per_page=1')['total_count']
except Exception as e:
    print('commits fallback', e)
try:
    rl = api(f'/users/{USER}/repos?per_page=100&sort=pushed')
    repos = len([r for r in rl if not r['fork']])
    for r in rl:
        if r['name'] != USER and not r['fork']:
            latest = (r['name'], r['pushed_at'][:10])
            break
except Exception as e:
    print('repos fallback', e)

now = datetime.datetime.now(datetime.timezone.utc)
stamp = now.strftime('%Y-%m-%d %H:%M UTC')

# ---- level system: LVL = floor(sqrt(commits / 10)); bar = progress to the next one
lvl = int(math.sqrt(commits / 10))
lo, hi = lvl * lvl * 10, (lvl + 1) * (lvl + 1) * 10
pct = max(0.02, min(1.0, (commits - lo) / (hi - lo)))
titles = [(0, 'APPRENTICE'), (5, 'ADVENTURER'), (10, 'CODE KNIGHT'),
          (15, 'ANDROID WIZARD'), (25, 'ARCHMAGE')]
title = [t for m, t in titles if lvl >= m][-1]

W = 1200

# ---------------------------------------------------------------- player card
H = 356
b = R(0, 0, W, H, 'pn', 'hr', 1, rx=10)

# avatar with viewfinder corners
ax, ay, asz = 40, 44, 140
b += R(ax, ay, asz, asz, 'bg', 'ln', 1, rx=6)
for cx, cy, dx, dy in ((ax + 10, ay + 10, 1, 1), (ax + asz - 10, ay + 10, -1, 1),
                       (ax + 10, ay + asz - 10, 1, -1), (ax + asz - 10, ay + asz - 10, -1, -1)):
    b += L(cx, cy, cx + 9 * dx, cy, 'a', 1, 0.7)
    b += L(cx, cy, cx, cy + 9 * dy, 'a', 1, 0.7)
b += f'<g transform="translate({ax + 34},{ay + 34})">{sprite(KNIGHT, CMAP, 9)}</g>'
b += TX(ax + asz / 2, ay + asz + 22, f'LVL {lvl}', 15, 'a', 'middle', 2.2, cls='mono', weight=600)
b += TX(ax + asz / 2, ay + asz + 40, title, 11.5, 'd', 'middle', 1.8, cls='mono')

# identity: a progress strip, not a second name plate
b += TX(216, 82, title.title(), 38, 't', ls=-0.3, weight=600)
b += TX(218, 108, f'PROGRESS  ·  {commits:,} COMMITS  ·  LEVEL {lvl}', 12.5, 'd', ls=2.5, cls='mono')
b += TX(1156, 108, f'NEXT LEVEL {hi:,}', 12, 'm', 'end', 2.2, cls='mono')

# xp
b += R(216, 132, 940, 6, 'hr', rx=3)
b += R(216, 132, max(6, 940 * pct), 6, 'a', rx=3,
       ex='style="transform-origin:216px 135px;animation:grow 1.4s cubic-bezier(.2,.8,.2,1) both"')

# stats
stats = [('APPS ON GOOGLE PLAY', '6'), ('DOWNLOADS', '4,500+'), ('PUBLIC REPOS', str(repos))]
for i, (lab, v) in enumerate(stats):
    x = 216 + i * 320
    if i:
        b += L(x - 22, 168, x - 22, 216, 'hr', 1)
    b += TX(x, 198, v, 34, 't', cls='mono', weight=600)
    b += TX(x, 220, lab, 12, 'd', ls=2.2, cls='mono')

b += L(40, 254, 1160, 254, 'hr', 1)
b += TX(40, 286, 'ACHIEVEMENTS', 11.5, 'd', ls=3, cls='mono')
ach = ['4,500+ downloads', 'Ad mediation live', 'Subscriptions live', '13-language app']
for i, a in enumerate(ach):
    x = 216 + i * 240
    b += TX(x, 286, '&#10003;', 13, 'a', cls='mono', weight=600)
    b += TX(x + 19, 286, a, 15, 'm')
b += TX(40, 324, 'BUILT BY GITHUB ACTIONS FROM THE PUBLIC API', 11, 'd', ls=2.2, cls='mono')
b += TX(1160, 324, 'PROGRESS', 11, 'd', 'end', 2.5, cls='mono')
write('assets/rpg.svg', svg(W, H, b, f'Player card, level {lvl}'))

# ---------------------------------------------------------------- live board
news = []
try:
    news = json.load(open('news.json', encoding='utf-8'))[:3]
except Exception:
    pass

H = 292 + len(news) * 40
b = R(0, 0, W, H, 'pn', 'hr', 1, rx=10)
b += R(40, 46, 6, 6, 'g', rx=3, ex='style="animation:pulse 2.6s ease-in-out infinite"')
b += TX(58, 53, 'UPDATED ' + stamp + ' BY GITHUB ACTIONS', 12, 'd', ls=2.2, cls='mono')
b += TX(1160, 52, 'AUTO-REFRESH EVERY 6H', 12, 'd', 'end', 2.2, cls='mono')
b += L(40, 74, 1160, 74, 'hr', 1)

tiles = [('TOTAL COMMITS', f'{commits:,}'), ('PUBLIC REPOS', str(repos)),
         ('LAST SHIPPED', latest[0].upper()[:18]), ('LAST PUSH', latest[1] or 'n/a')]
for i, (lab, v) in enumerate(tiles):
    x = 40 + i * 283
    if i:
        b += L(x - 24, 100, x - 24, 164, 'hr', 1)
    b += TX(x, 140, v, 38 if len(v) < 14 else 28, 't', cls='mono', weight=600)
    b += TX(x, 164, lab, 12, 'd', ls=2.2, cls='mono')

y = 210
b += TX(40, y, 'NEWS', 11.5, 'a', ls=3, cls='mono')
b += L(40, y + 16, 1160, y + 16, 'hr', 1)
for i, n in enumerate(news):
    ty = y + 52 + i * 40
    b += TX(40, ty, n['date'], 13, 'd', ls=1, cls='mono')
    b += TX(170, ty, n['tag'], 12, 'm', ls=2, cls='mono')
    b += TX(300, ty, n['text'].replace('&', '&amp;'), 17, 't')
write('assets/live.svg', svg(W, H, b, 'Live status'))
print('built', commits, repos, latest, lvl)
