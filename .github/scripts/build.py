# Builds the dynamic profile panels (RPG card + live board) from the GitHub API.
# Runs in GitHub Actions; falls back to safe defaults if the API is unavailable.
import json, os, sys, math, datetime, urllib.request, urllib.parse
sys.path.insert(0, os.path.dirname(__file__))
from common import *

USER = 'ivaylozhivkov88'
TOKEN = os.environ.get('GITHUB_TOKEN', '')


def api(path):
    req = urllib.request.Request('https://api.github.com' + path, headers={
        'Accept': 'application/vnd.github+json', 'User-Agent': 'profile-build',
        **({'Authorization': f'Bearer {TOKEN}'} if TOKEN else {})})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


commits, repos, latest = 3019, 12, ('n/a', '')
try:
    commits = api(f'/search/commits?q=author:{USER}&per_page=1')['total_count']
except Exception as e:
    print('commits fallback', e)
try:
    rl = api(f'/users/{USER}/repos?per_page=100&sort=pushed')
    repos = len(rl)
    for r in rl:
        if r['name'] != USER:
            latest = (r['name'], r['pushed_at'][:10]); break
except Exception as e:
    print('repos fallback', e)

now = datetime.datetime.now(datetime.timezone.utc)
stamp = now.strftime('%Y-%m-%d %H:%M UTC')

# ---- level system: LVL = floor(sqrt(commits / 10)) ; XP bar = progress to next level
lvl = int(math.sqrt(commits / 10))
lo, hi = lvl * lvl * 10, (lvl + 1) * (lvl + 1) * 10
pct = (commits - lo) / (hi - lo)
titles = [(0, 'APPRENTICE'), (5, 'ADVENTURER'), (10, 'CODE KNIGHT'), (15, 'ANDROID WIZARD'), (25, 'ARCHMAGE')]
title = [t for m, t in titles if lvl >= m][-1]

# ---------------- RPG card ----------------
w, h = 1200, 330
b = grid(w, h) + stars(w, h, 20, 5, 110) + frame(w, h)
# avatar
KN = ["...rr...", "..pppp..", ".pwwwwp.", "..pkkp..", ".pppppp.", "pp.pp.pp", "..p..p..", ".pp..pp."]
b += R(40, 40, 170, 170, 'pn', 'g', 3)
b += f'<g transform="translate(66,66)" style="animation:hop 1.2s steps(2) infinite">{sprite(KN, CMAP, 14)}</g>'
b += TX(125, 238, f'LVL {lvl}', 34, 'y', 'middle', 2)
b += TX(125, 262, title, 13, 'g', 'middle', 2)
# name + xp
b += TX(250, 66, 'PLAYER ONE: IVAYLO ZHIVKOV', 26, 't', ls=2)
b += TX(250, 96, f'CLASS: INDEPENDENT ANDROID DEVELOPER', 15, 'd', ls=2)
b += TX(250, 138, 'XP', 16, 'y', ls=2) + R(290, 122, 620, 22, 'bg', 'y', 2)
segs = 31
for i in range(segs):
    if i / segs < pct:
        b += R(293 + i * 20, 125, 17, 16, 'y', ex=f'style="animation:glow 2.4s ease-in-out infinite {i*.07:.2f}s"')
b += TX(290, 168, f'{commits:,} COMMITS  /  NEXT LEVEL AT {hi:,}', 13, 'y', ls=2)
st = [('APPS LIVE', '6', 'g'), ('DOWNLOADS', '1,300+', 'c'), ('SHOWCASES', '9', 'm')]
for i, (lab, v, k) in enumerate(st):
    x = 250 + i * 232
    b += R(x, 184, 214, 58, 'bg', k, 2) + TX(x + 14, 217, v, 26, k) + TX(x + 14, 234, lab, 11, 'd', ls=2)
b += TX(250, 268, 'INVENTORY', 12, 'd', ls=3)
inv = [('K', 'KOTLIN', 'g'), ('C', 'COMPOSE', 'c'), ('F', 'FIREBASE', 'y'), ('H', 'HILT', 'm'), ('R', 'ROOM', 'g'), ('B', 'BILLING', 'c'), ('A', 'ADMOB', 'y')]
for i, (ch, lab, k) in enumerate(inv):
    x = 250 + i * 100
    b += R(x, 276, 30, 30, 'pn', k, 2) + TX(x + 15, 298, ch, 18, k, 'middle') + TX(x + 36, 296, lab, 10, 't', ls=1)
b += TX(1166, 66, 'ACHIEVEMENTS', 12, 'd', 'end', 3)
ach = [('1,000+ DOWNLOADS', 1, 'g'), ('AD MEDIATION LIVE', 1, 'c'), ('13-LANGUAGE APP', 1, 'm'), ('SUBSCRIPTIONS LIVE', 1, 'y'),
       ('10,000 DOWNLOADS', 0, 'd'), ('FEATURED ON PLAY', 0, 'd')]
for i, (lab, on, k) in enumerate(ach):
    y = 80 + i * 40
    if on:
        b += R(966, y, 200, 32, 'pn', k, 2) + R(966, y, 6, 32, k) + TX(982, y + 21, lab, 12, 't', ls=1) + TX(1150, y + 21, '&#9733;', 14, k, 'end')
    else:
        b += R(966, y, 200, 32, 'bg', 'd', 2, op=.55) + TX(982, y + 21, lab, 12, 'd', ls=1) + TX(1150, y + 21, 'LOCKED', 9, 'd', 'end', 1)
open('assets/rpg.svg', 'w', encoding='utf-8').write(svg(w, h, b, f'Player card, level {lvl}'))

# ---------------- LIVE board ----------------
news = []
try:
    news = json.load(open('news.json', encoding='utf-8'))[:3]
except Exception:
    pass
w = 1200
h = 220 + len(news) * 40
b = grid(w, h) + frame(w, h)
tiles = [('TOTAL COMMITS', f'{commits:,}', 'g'), ('PUBLIC REPOS', str(repos), 'c'), ('LAST SHIPPED', latest[0].upper()[:22], 'm'), ('PUSHED', latest[1] or 'n/a', 'y')]
for i, (lab, v, k) in enumerate(tiles):
    x = 34 + i * 288
    b += R(x, 34, 268, 84, 'pn', k, 2) + R(x, 34, 6, 84, k) + TX(x + 22, 78, v, 26 if len(v) < 14 else 19, k) + TX(x + 22, 104, lab, 12, 'd', ls=2)
b += R(34, 140, 12, 12, 'g', ex='style="animation:blink 1.2s steps(1) infinite"') + TX(56, 151, f'UPDATED {stamp} BY GITHUB ACTIONS', 13, 'd', ls=2)
b += TX(34, 186, 'NEWS', 15, 'y', ls=3) + R(100, 177, w - 134, 3, 'ln', op=.5)
for i, n in enumerate(news):
    y = 214 + i * 40
    b += TX(34, y, n['date'], 14, 'd') + TX(150, y, n['tag'], 14, n.get('color', 'c'), ls=2) + TX(270, y, n['text'].replace('&', '&amp;'), 16, 't')
open('assets/live.svg', 'w', encoding='utf-8').write(svg(w, h, b, 'Live status'))
print('built', commits, repos, latest, lvl)
