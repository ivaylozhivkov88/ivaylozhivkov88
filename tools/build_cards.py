# Builds the ten project cards: one art thumbnail (original card artwork,
# recompressed) + a strictly disciplined caption strip under it.
# Run from the repository root:  python tools/build_cards.py
import base64
import io
import os
import sys

from PIL import Image

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '.github', 'scripts'))
from common import R, TX, L, svg, write, css  # noqa: E402

PROJECTS = [
    ('01', 'ISA', 'Grocery prices from six chains, side by side.',
     'KOTLIN · COMPOSE · FIREBASE', 'isa-shopping-assistant'),
    ('02', 'CryptoDept Terminal', 'A council of AI agents that reads the market.',
     'KOTLIN · COMPOSE · SQLCIPHER', 'cryptodept-terminal'),
    ('03', 'Tarot of the Day', 'One card a day, in thirteen languages.',
     'KOTLIN · COMPOSE · FIREBASE', 'tarot-of-the-day'),
    ('04', 'Sonirra', 'A sleep-sounds mixer that sounds like a place.',
     'KOTLIN · MEDIA3 · BILLING', 'sonirra-sleep-sounds'),
    ('05', 'CleanX MAX', 'A phone cleaner that turned into a game.',
     'KOTLIN · COMPOSE · WORKMANAGER', 'cleanx-max'),
    ('06', 'BG Toll Speed', 'Average-speed sections, measured on the phone.',
     'KOTLIN · GPS · FIRESTORE', 'bg-toll-speed'),
    ('07', 'IZ Studio', 'The site that presents all of the above.',
     'ASTRO · TAILWIND · HOSTING', 'iz-studio-website'),
    ('08', "Nefera's Fortune", 'An Egyptian slot game in the browser.',
     'HTML5 · JAVASCRIPT · 1024 WAYS', 'neferas-fortune'),
    ('09', 'Vidin Fund', 'A site a volunteer team edits themselves.',
     'HTML · CSS · GIT-BASED CMS', 'vidin-fund-website'),
    ('10', 'Thornvael', 'A dark-fantasy squad RPG that installs as an app.',
     'TYPESCRIPT · PIXIJS · PWA', 'thornvael'),
]

W, AW, AH = 560, 560, 373          # card width, art box (3:2)
PH = 142                            # caption strip
H = AH + PH
PAGES_IMG = os.path.join('..', 'ghpages', 'profile', 'img')


def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def art_data(path):
    im = Image.open(path).convert('RGB')
    im = im.resize((480, 320), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, 'JPEG', quality=74, optimize=True, progressive=True)
    data = buf.getvalue()
    return data


def build():
    os.makedirs('assets/cards', exist_ok=True)
    if os.path.isdir(os.path.join('..', 'ghpages', 'profile')):
        os.makedirs(PAGES_IMG, exist_ok=True)
    total = 0
    for i, (n, name, tag, chips, repo) in enumerate(PROJECTS, start=1):
        src = f'design/art/card-{i}.jpg'
        data = art_data(src)
        if os.path.isdir(PAGES_IMG):
            with open(os.path.join(PAGES_IMG, f'{n}.jpg'), 'wb') as f:
                f.write(data)
        b64 = base64.b64encode(data).decode('ascii')

        b = (f'<defs>'
             f'<clipPath id="c{n}"><rect x="0" y="0" width="{W}" height="{H}" rx="10"/></clipPath>'
             f'<clipPath id="art{n}"><rect x="0" y="0" width="{AW}" height="{AH}"/></clipPath>'
             f'<linearGradient id="fade{n}" x1="0" y1="0" x2="0" y2="1">'
             f'<stop offset="0" stop-color="#070A11" stop-opacity="0"/>'
             f'<stop offset="1" stop-color="#070A11" stop-opacity=".55"/></linearGradient>'
             f'</defs>')
        b += f'<g clip-path="url(#c{n})">'
        b += R(0, 0, W, H, 'pn')
        b += (f'<g clip-path="url(#art{n})">'
              f'<image x="0" y="0" width="{AW}" height="{AH}" preserveAspectRatio="xMidYMid slice" '
              f'href="data:image/jpeg;base64,{b64}"/>')
        b += f'<rect x="0" y="{AH - 90}" width="{AW}" height="90" fill="url(#fade{n})"/></g>'
        # hairline between art and caption, with one shimmer pass on load
        b += L(0, AH, W, AH, 'ln', 1)
        b += (f'<rect x="0" y="{AH}" width="{W}" height="2" fill="url(#sheen)"/>' if False else '')
        b += (f'<g clip-path="url(#c{n})"><rect x="-160" y="{AH - 1}" width="150" height="2" '
              f'class="fa" opacity=".85" style="animation:shimmer 1.6s ease-out .35s both"/></g>')
        # caption strip
        b += R(0, AH + 2, W, PH - 2, 'pn')
        b += TX(24, AH + 66, n, 34, 'a', cls='mono', weight=600)
        b += TX(24, AH + 92, '/ 10', 11, 'd', ls=2.6, cls='mono')
        b += L(78, AH + 34, 78, AH + 110, 'hr', 1)
        b += TX(100, AH + 56, esc(name), 27, 't', ls=-0.3, weight=600)
        b += TX(100, AH + 83, esc(tag), 16, 'm')
        b += TX(100, AH + 118, chips, 11.5, 'd', ls=1.6, cls='mono')
        b += TX(W - 24, AH + 118, 'OPEN &#8599;', 11.5, 'a', 'end', 1.8, cls='mono')
        b += '</g>'

        out = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
               f'viewBox="0 0 {W} {H}" role="img" aria-label="{esc(name)} — {esc(tag)}">'
               f'<defs>{css()}</defs>')
        out += b + '</svg>'
        out = out.replace('<defs>', '<defs><linearGradient id="shimmerG" x1="0" y1="0" x2="1" y2="0">'
                                    '<stop offset="0" stop-color="#7FA8FF" stop-opacity="0"/>'
                                    '<stop offset=".5" stop-color="#BFD3FF" stop-opacity="1"/>'
                                    '<stop offset="1" stop-color="#7FA8FF" stop-opacity="0"/>'
                                    '</linearGradient>', 1)
        out = out.replace('class="fa" opacity=".85"', 'fill="url(#shimmerG)" opacity=".9"')
        write(f'assets/cards/{n}.svg', out)
        total += len(out.encode('utf-8'))
        print(f'{n}  art {len(data)/1024:5.1f} KB   card {len(out)/1024:5.1f} KB   {name}')
    print(f'cards total {total/1024:.0f} KB')


build()
