# Builds every static SVG in assets/ from one design kit.
# Run from the repository root:  python tools/build_static.py
# (assets/rpg.svg and assets/live.svg are built separately by .github/scripts/build.py)
#
# Type sizes assume the assets are read at ~860 px wide (GitHub's README column),
# so the smallest mono label stays above ~11 px on screen.
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '.github', 'scripts'))
from common import R, TX, L, svg, section, write  # noqa: E402

W = 1200
PROJECTS = [
    ('01', 'ISA', 'Grocery prices from six chains, side by side.',
     'KOTLIN · COMPOSE · FIREBASE · PYTHON', 'isa-shopping-assistant'),
    ('02', 'CryptoDept Terminal', 'A council of AI agents that reads the market and votes.',
     'KOTLIN · COMPOSE · ROOM / SQLCIPHER', 'cryptodept-terminal'),
    ('03', 'Tarot of the Day', 'One card a day, in thirteen languages.',
     'KOTLIN · COMPOSE · FIREBASE', 'tarot-of-the-day'),
    ('04', 'Sonirra', 'A sleep-sounds mixer that sounds like a place.',
     'KOTLIN · MEDIA3 · PLAY BILLING', 'sonirra-sleep-sounds'),
    ('05', 'CleanX MAX', 'A phone cleaner that turned into a game.',
     'KOTLIN · COMPOSE · WORKMANAGER', 'cleanx-max'),
    ('06', 'BG Toll Speed', 'Average-speed sections, measured on the phone.',
     'KOTLIN · FOREGROUND GPS · FIRESTORE', 'bg-toll-speed'),
    ('07', 'IZ Studio', 'The site that presents all of the above.',
     'ASTRO · TAILWIND · FIREBASE HOSTING', 'iz-studio-website'),
    ('08', "Nefera's Fortune", 'An Egyptian slot game in the browser.',
     'HTML5 · JAVASCRIPT · 1024 WAYS', 'neferas-fortune'),
    ('09', 'Vidin Fund', 'A bilingual site a team of volunteers edits themselves.',
     'HTML · CSS · GIT-BASED CMS', 'vidin-fund-website'),
    ('10', 'Thornvael', 'A dark-fantasy squad RPG that installs as an app.',
     'TYPESCRIPT · PIXIJS · PWA', 'thornvael'),
]


def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


# ---------------------------------------------------------------- header
def header():
    h = 300
    stat = [('6', 'APPS ON PLAY'), ('4,500+', 'DOWNLOADS'), ('2019', 'BUILDING SINCE')]
    b = R(0, 0, W, h, 'bg')

    # left: identity
    b += TX(56, 66, 'ANDROID DEVELOPER', 13, 'd', ls=5, cls='mono')
    b += TX(54, 146, 'Ivaylo Zhivkov', 66, 't', ls=-1.2, weight=600)
    b += TX(56, 196, 'I build Android apps that do one job well —', 23, 'm')
    b += TX(56, 223, 'from the app and its backend to the store listing.', 23, 'm')

    # accent rule that draws itself once, then carries a slow light wave
    b += L(56, 250, 700, 250, 'hr', 1)
    b += L(56, 250, 196, 250, 'a', 2, ex='style="animation:draw 1.1s ease-out both"')
    b += ('<defs><linearGradient id="hw" x1="0" y1="0" x2="1" y2="0">'
          '<stop offset="0" stop-color="#7FA8FF" stop-opacity="0"/>'
          '<stop offset=".5" stop-color="#D6E3FF" stop-opacity="1"/>'
          '<stop offset="1" stop-color="#7FA8FF" stop-opacity="0"/>'
          '</linearGradient>'
          '<clipPath id="hc"><rect x="56" y="246" width="644" height="8"/></clipPath></defs>')
    b += ('<g clip-path="url(#hc)"><rect x="-160" y="249" width="150" height="3" '
          'fill="url(#hw)" opacity=".85" style="animation:sweep 7s ease-in-out 2s infinite"/></g>')
    # caret at the end of the tagline
    b += ('<rect x="556" y="206" width="2.5" height="21" class="fa" '
          'style="animation:caret 1.1s steps(1) infinite"/>')

    # stats, hairline-separated words
    x = 56
    for i, (v, lab) in enumerate(stat):
        if i:
            b += TX(x, 284, '/', 15, 'd', ls=1, cls='mono')
            x += 24
        b += TX(x, 284, v, 17, 't', cls='mono', weight=600)
        x += len(v) * 10.5 + 8
        b += TX(x, 284, lab, 12.5, 'd', ls=2.4, cls='mono')
        x += len(lab) * 8.2 + 26

    # right: a small status card, viewfinder corners, one green dot
    px, py, pw, ph = 748, 56, 396, 188
    b += R(px, py, pw, ph, 'pn', 'hr', 1, rx=10)
    for cx, cy, dx, dy in ((px + 12, py + 12, 1, 1), (px + pw - 12, py + 12, -1, 1),
                           (px + 12, py + ph - 12, 1, -1), (px + pw - 12, py + ph - 12, -1, -1)):
        b += L(cx, cy, cx + 10 * dx, cy, 'ln', 1)
        b += L(cx, cy, cx, cy + 10 * dy, 'ln', 1)

    b += TX(px + 24, py + 34, 'STATUS', 12, 'd', ls=3.5, cls='mono')
    b += TX(px + pw - 26, py + 34, 'OPEN TO WORK', 12.5, 'g', 'end', 2.5, cls='mono')
    b += R(px + pw - 34, py + 26, 5, 5, 'g', ex='style="animation:pulse 2.6s ease-in-out infinite"', rx=3)

    rows = [('SHIPPING', '6 apps on Google Play'),
            ('BUILDING', 'Act I of Thornvael'),
            ('BASED', 'Sofia, Bulgaria')]
    for i, (k, v) in enumerate(rows):
        y = py + 74 + i * 38
        b += L(px + 24, y - 20, px + pw - 24, y - 20, 'hr', 1)
        b += TX(px + 24, y, k, 11.5, 'd', ls=2.5, cls='mono')
        b += TX(px + 118, y, esc(v), 16, 't')

    write('assets/header.svg', svg(W, h, b, 'Ivaylo Zhivkov — Android developer'))


# ---------------------------------------------------------------- project cards
# Project cards are built by tools/build_cards.py (art thumbnails + caption strip).


# ---------------------------------------------------------------- stack
def stack():
    rows = [('ANDROID', 'Kotlin · Jetpack Compose · Hilt · Room · Media3 · WorkManager'),
            ('BACKEND', 'Firebase (Firestore, Auth, Cloud Functions) · Python data pipelines'),
            ('WEB', 'Astro · Tailwind · static hosting · strict security headers'),
            ('QUALITY', 'Written audits · lint and unit tests · tested security rules · no secrets')]
    h = 46 + len(rows) * 62 - 16
    b = R(0, 0, W, h, 'pn', 'hr', 1, rx=10)
    for i, (k, v) in enumerate(rows):
        y = 46 + i * 62
        if i:
            b += L(24, y - 40, W - 24, y - 40, 'hr', 1)
        b += TX(28, y, k, 13, 'a', ls=2.5, cls='mono', weight=600)
        b += TX(190, y, esc(v), 21, 't')
    write('assets/stack.svg', svg(W, h, b, 'Stack'))


# ---------------------------------------------------------------- contact
def contact():
    h = 190
    b = R(0, 0, W, h, 'pn', 'hr', 1, rx=10)
    b += TX(40, 74, 'Let us build the next one.', 40, 't', ls=-0.5, weight=600)
    b += TX(40, 110, 'Freelance and contract work. I answer within a day.', 20, 'm')
    b += TX(40, 158, 'ivaylozhivkov88@gmail.com', 15, 'a', ls=1.2, cls='mono')
    b += TX(W - 40, 74, 'izstudio.web.app  &#8599;', 19, 't', 'end', 1.5, cls='mono')
    b += TX(W - 40, 110, 'github.com/ivaylozhivkov88', 15, 'm', 'end', 1, cls='mono')
    b += TX(W - 40, 158, 'SOFIA, BULGARIA', 13, 'w', 'end', 2.5, cls='mono')
    write('assets/contact.svg', svg(W, h, b, 'Contact'))


header()
stack()
contact()

write('assets/sec-projects.svg', section('PROJECTS', '01', 'TEN SHOWCASES'))
write('assets/sec-screens.svg', section('SCREENS', '02', 'ON DEVICE'))
write('assets/sec-live.svg', section('LIVE', '03', 'AUTO-BUILT EVERY 6 HOURS'))
write('assets/sec-stack.svg', section('STACK', '04', 'WHAT I BUILD WITH'))
write('assets/sec-contact.svg', section('CONTACT', '05', 'SAY HELLO'))
print('static assets ok')
