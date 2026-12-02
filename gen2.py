# Static profile assets: header, pixel city, phone mockups, section dividers
import sys, os, io, base64, random
sys.path.insert(0, '.github/scripts')
from common import *
from PIL import Image

SHOTS = os.environ.get('SHOTS', '../shots2')
os.makedirs('assets', exist_ok=True)
W = lambda fn, s: open(fn, 'w', encoding='utf-8').write(s)

# ---------------- header ----------------
HW, HH = 1200, 430
lines = ["$ 6 apps live on Google Play", "$ 3,000+ commits and counting", "$ Kotlin . Compose . Firebase"]
CYC = 15.0
ty_css, ty_body = '', ''
for i, txt in enumerate(lines):
    n = len(txt); wpx = int(n * 17.6) + 6
    s = i * 5 / CYC * 100; a = s + 1.6 / CYC * 100; b = s + 4.4 / CYC * 100; c = s + 4.9 / CYC * 100
    kf = f'0%,{s:.2f}%{{width:0}}{a:.2f}%,{b:.2f}%{{width:{wpx}px}}{c:.2f}%,100%{{width:0}}'
    kfc = f'0%,{s:.2f}%{{transform:translateX(0)}}{a:.2f}%,{b:.2f}%{{transform:translateX({wpx}px)}}{c:.2f}%,100%{{transform:translateX(0)}}'
    ty_css += f'@keyframes tyw{i}{{{kf}}}@keyframes tyc{i}{{{kfc}}}'
    ty_body += (f'<clipPath id="cp{i}"><rect x="56" y="160" height="44" width="0" style="animation:tyw{i} {CYC}s steps({n}) infinite"/></clipPath>'
                f'<text x="56" y="190" class="t fc" font-size="26" letter-spacing="2" clip-path="url(#cp{i})">{txt}</text>'
                f'<rect x="56" y="166" width="12" height="28" class="fg" style="animation:tyc{i} {CYC}s steps({n}) infinite,blink .9s steps(1) infinite"/>')

stat = [(56, 'g', '6', 'APPS ON GOOGLE PLAY'), (332, 'c', '1,300+', 'TOTAL DOWNLOADS'),
        (608, 'm', '9', 'PROJECT SHOWCASES'), (884, 'y', 'BG | EN', 'TWO LANGUAGES')]
stats = ''.join(R(x, 236, 262, 76, 'pn', k, 2) + R(x, 236, 6, 76, k) + TX(x + 22, 276, v, 34, k) + TX(x + 22, 299, lab, 13, 'd', ls=2)
                for x, k, v, lab in stat)
sun = ('<g class="day"><g transform="translate(1090,74)"><g style="animation:spin 24s linear infinite">'
       + ''.join(f'<rect x="-3" y="-44" width="6" height="14" class="fy" transform="rotate({a})"/>' for a in range(0, 360, 45))
       + '</g><circle r="22" class="fy"/></g></g>')
moon = ('<g class="night"><circle cx="1090" cy="74" r="26" class="fc" opacity=".95"/>'
        '<circle cx="1102" cy="66" r="22" class="fbg"/></g>')
body = (grid(HW, HH) + f'<g class="night">{stars(HW,HH,46,7,230)}</g>' + sun + moon
        + cloud(60, 3, 70, 0) + cloud(130, 2, 95, 30) + rain(HW, 38, 3, HH)
        + frame(HW, HH)
        + TX(56, 70, '&gt; HELLO, WORLD. I AM', 20, 'd', ls=4)
        + TX(56, 142, 'IVAYLO ZHIVKOV<tspan class="fg" style="animation:blink 1s steps(1) infinite">_</tspan>', 76, 'g', ls=3, ex='style="animation:glow 3s ease-in-out infinite"')
        + ty_body + stats
        + f'<g transform="translate(0,332)">{walker(SLIME,0,16)}{walker(ROBOT,4,16)}{walker(KNIGHT,8,16)}{walker(BLOB,12,16)}</g>'
        + R(14, 384, HW - 28, 3, 'ln', op=0.5)
        + TX(56, 414, 'THEME FOLLOWS YOUR SYSTEM: DARK = NIGHT SKY, LIGHT = SUNNY DAY', 13, 'd', ls=2))
hs = svg(HW, HH, body, 'Ivaylo Zhivkov - Android developer').replace('</style>', ty_css + '</style>', 1)
W('assets/header.svg', hs)

# ---------------- sections ----------------
W('assets/sec-city.svg', section('CITY', 'g', 'PICK A BUILDING', 'c'))
W('assets/sec-phones.svg', section('SCREENS', 'm', 'REAL APP SCREENS', 'y'))
W('assets/sec-rpg.svg', section('PLAYER', 'y', 'LEVEL UP', 'g'))
W('assets/sec-live.svg', section('LIVE', 'c', 'AUTO-UPDATED', 'm'))
W('assets/sec-stack.svg', section('STACK', 'c', 'WHAT I BUILD WITH', 'y'))
W('assets/sec-contact.svg', section('CONTACT', 'y', 'SAY HELLO', 'g'))


# ---------------- city ----------------
def wins(x, y, cols, rows, sz, gap, k, seed, lit=0.7):
    rnd = random.Random(seed); out = []
    for r in range(rows):
        for c in range(cols):
            wx, wy = x + c * (sz + gap), y + r * (sz + gap + 4)
            if rnd.random() < lit:
                an = f'style="animation:glow {rnd.uniform(2,6):.1f}s ease-in-out infinite {rnd.uniform(0,3):.1f}s"' if rnd.random() < .4 else ''
                out.append(R(wx, wy, sz, sz + 4, 'y', ex=an))
            else:
                out.append(R(wx, wy, sz, sz + 4, 'bg', k, 1))
    return ''.join(out)


def poly(pts, f=None, s=None, sw=2):
    p = ' '.join(f'{x},{y}' for x, y in pts)
    cl = (f'f{f}' if f else '') + (' ' if f and s else '') + (f's{s}' if s else '')
    return f'<polygon points="{p}" class="{cl}" stroke-width="{sw}"' + ('' if f else ' fill="none"') + '/>'


def b_shop(k):
    o = R(130, 124, 140, 90, 'pn', k, 3)
    for i in range(7):
        o += R(120 + i * 23, 106, 23, 24, k if i % 2 == 0 else 't', op=.9 if i % 2 == 0 else .75)
    o += R(188, 168, 24, 46, 'bg', k, 2) + wins(144, 140, 1, 1, 26, 0, k, 1, 1) + wins(228, 140, 1, 1, 26, 0, k, 2, 1)
    o += TX(200, 100, '&#9733; FRESH PRICES', 13, k, 'middle', 2)
    return o


def b_bank(k):
    o = poly([(108, 140), (200, 92), (292, 140)], 'pn', k, 3) + R(116, 140, 168, 74, 'pn', k, 3)
    for i in range(5):
        o += R(128 + i * 32, 146, 12, 62, k, op=.8)
    o += R(104, 206, 192, 8, k) + TX(200, 130, '$', 26, 'y', 'middle', ex='style="animation:glow 2s ease-in-out infinite"')
    return o


def b_temple(k):
    o = R(160, 100, 80, 114, 'pn', k, 3) + poly([(150, 100), (200, 56), (250, 100)], 'pn', k, 3)
    o += poly([(200, 112), (212, 134), (200, 156), (188, 134)], 'y') + R(186, 176, 28, 38, 'bg', k, 2)
    o += R(168, 168, 8, 8, 'y') + R(224, 168, 8, 8, 'y') + R(196, 66, 8, 8, 'y', ex='style="animation:glow 2s infinite"')
    o += '<g class="night"><circle cx="86" cy="62" r="18" class="fy"/><circle cx="94" cy="57" r="15" class="fbg"/></g>'
    return o


def b_house(k):
    o = R(138, 150, 124, 64, 'pn', k, 3) + poly([(126, 152), (200, 102), (274, 152)], 'pn', k, 3) + R(232, 108, 14, 28, 'pn', k, 2)
    o += wins(152, 166, 2, 1, 22, 14, k, 5, 1) + R(214, 172, 30, 42, 'bg', k, 2)
    o += '<circle cx="322" cy="62" r="28" class="fc" opacity=".9"/><circle cx="334" cy="54" r="24" class="fbg"/>'
    for i, (zx, zy, zs) in enumerate([(262, 96, 14), (280, 78, 18), (300, 56, 22)]):
        o += TX(zx, zy, 'z', zs, k, ex=f'style="animation:tw 3s ease-in-out infinite {i*.6}s"')
    return o


def b_tower(k):
    o = R(158, 74, 84, 140, 'pn', k, 3) + R(196, 40, 8, 34, k) + R(190, 34, 20, 8, 'y', ex='style="animation:blink 1.2s steps(1) infinite"')
    o += wins(170, 90, 3, 6, 14, 8, k, 9, .75)
    for i, (sx, sy) in enumerate([(120, 90), (270, 110), (110, 160), (285, 160)]):
        o += poly([(sx, sy - 10), (sx + 7, sy), (sx, sy + 10), (sx - 7, sy)], 'y').replace('/>', f' style="animation:tw 2s ease-in-out infinite {i*.5}s"/>')
    return o


def b_road(k):
    o = R(4, 190, 392, 24, 'd', op=.25) + ''.join(R(14 + i * 40, 201, 22, 3, 't', op=.7) for i in range(10))
    o += R(108, 92, 8, 98, k) + R(284, 92, 8, 98, k) + R(100, 82, 200, 30, 'pn', k, 3)
    o += '<circle cx="168" cy="97" r="13" class="fbg sm" stroke-width="3"/>' + TX(168, 102, '90', 13, 't', 'middle')
    o += TX(232, 102, 'AVG', 13, k, 'middle', 1) + R(194, 112, 12, 8, 'c') + R(194, 120, 12, 3, 'bg')
    o += '<g style="animation:drive 4.5s linear infinite"><g transform="translate(0,176)">' + R(0, 6, 40, 11, 'm') + R(9, -1, 22, 8, 'm') + R(11, 1, 18, 5, 'c') + R(5, 15, 8, 6, 'bg', 'ln', 1) + R(27, 15, 8, 6, 'bg', 'ln', 1) + '</g></g>'
    return o


def b_studio(k):
    o = R(96, 120, 208, 94, 'pn', k, 3) + R(110, 134, 180, 58, 'bg', k, 2)
    for i, (w_, c_) in enumerate([(70, 'c'), (110, 'm'), (50, 'g'), (90, 'y')]):
        o += R(120, 142 + i * 12, w_, 6, c_, ex=f'style="animation:glow {2+i*.7:.1f}s ease-in-out infinite"')
    o += R(188, 192, 24, 22, 'bg', k, 2) + R(250, 100, 4, 20, k) + poly([(240, 100), (264, 100), (252, 84)], None, k)
    return o


def b_pyramid(k):
    o = poly([(200, 56), (318, 214), (82, 214)], 'pn', k, 3)
    for y in (96, 134, 172):
        hw = (y - 56) / 158 * 118
        o += f'<path d="M{200-hw:.0f} {y}H{200+hw:.0f}" class="s{k}" stroke-width="2" opacity=".55"/>'
    o += poly([(200, 172), (214, 214), (186, 214)], 'bg') + '<circle cx="340" cy="52" r="20" class="fy" style="animation:glow 3s ease-in-out infinite"/>'
    return o


def b_library(k):
    o = R(104, 130, 192, 84, 'pn', k, 3) + R(98, 120, 204, 12, k)
    for i in range(4):
        o += R(122 + i * 42, 146, 22, 40, 'y', op=.85) + R(122 + i * 42, 146, 22, 6, 'bg', op=.3)
    o += R(188, 176, 24, 38, 'bg', k, 2) + R(198, 70, 4, 50, k)
    o += R(202, 70, 34, 18, 'm', ex='style="animation:glow 2s ease-in-out infinite"')
    return o


CITY = [('isa-shopping-assistant', 'ISA', 'g', b_shop), ('cryptodept-terminal', 'CRYPTODEPT', 'c', b_bank),
        ('tarot-of-the-day', 'TAROT OF THE DAY', 'm', b_temple), ('sonirra-sleep-sounds', 'SONIRRA', 'c', b_house),
        ('cleanx-max', 'CLEANX MAX', 'y', b_tower), ('bg-toll-speed', 'BG TOLL SPEED', 'g', b_road),
        ('iz-studio-website', 'IZ STUDIO', 'm', b_studio), ('neferas-fortune', "NEFERA'S FORTUNE", 'y', b_pyramid),
        ('vidin-fund-website', 'VIDIN FUND SITE', 'g', b_library)]
for i, (repo, name, k, fn) in enumerate(CITY, 1):
    name = name.replace("'", '&#39;')
    b = (f'<g class="night">{stars(400,200,16,i*11,170)}</g><g class="day">{cloud(20,2,40+i*3,-i*4)}</g>'
         + fn(k) + R(4, 214, 392, 52, 'pn') + R(4, 214, 392, 3, k)
         + R(34, 160, 4, 54, 'd') + R(30, 154, 12, 8, 'y', ex='style="animation:glow 2.5s ease-in-out infinite"')
         + R(362, 180, 4, 34, 'd') + R(358, 174, 12, 8, 'y', ex='style="animation:glow 3s ease-in-out infinite"')
         + R(4, 4, 392, 262, None, k, 3)
         + TX(20, 244, f'#{i:02d}', 14, 'd', ls=2) + TX(200, 244, name, 19, k, 'middle', 2)
         + TX(380, 244, '&gt;', 18, k, 'end', ex='style="animation:blink 1.4s steps(1) infinite"')
         + TX(200, 260, 'ENTER BUILDING', 10, 'd', 'middle', 3))
    W(f'assets/city-{i}.svg', svg(400, 270, b, name))

# ---------------- phones ----------------
PH = [('isa-shopping-assistant', 'isa-shopping-assistant_catalog.png', 'ISA', 'CATALOG', 'g'),
      ('isa-shopping-assistant', 'isa-shopping-assistant_offers.png', 'ISA', 'OFFERS', 'g'),
      ('cryptodept-terminal', 'cryptodept-terminal_tools-hub.png', 'CRYPTODEPT', 'TOOLS HUB', 'c'),
      ('tarot-of-the-day', 'tarot-of-the-day_languages.png', 'TAROT', 'LANGUAGES', 'm'),
      ('cleanx-max', 'cleanx-max_leaderboards.png', 'CLEANX', 'LEADERBOARDS', 'y'),
      ('cleanx-max', 'cleanx-max_welcome.png', 'CLEANX', 'WELCOME', 'y')]
for i, (repo, fn, t1, t2, k) in enumerate(PH, 1):
    im = Image.open(f'{SHOTS}/{fn}').convert('RGB').resize((234, 520), Image.LANCZOS)
    buf = io.BytesIO(); im.save(buf, 'JPEG', quality=72, optimize=True)
    b64 = base64.b64encode(buf.getvalue()).decode()
    b = (f'<g style="animation:float {3+i*.3:.1f}s ease-in-out infinite {i*.4:.1f}s">'
         + R(10, 14, 180, 398, 'pn', k, 4) + R(78, 20, 44, 6, 'd')
         + f'<image x="22" y="36" width="156" height="347" href="data:image/jpeg;base64,{b64}" preserveAspectRatio="xMidYMid slice"/>'
         + R(22, 36, 156, 347, None, 'ln', 1) + R(84, 394, 32, 6, 'd') + '</g>'
         + TX(100, 446, t1, 15, k, 'middle', 2) + TX(100, 466, t2, 12, 'd', 'middle', 2))
    W(f'assets/phone-{i}.svg', svg(200, 480, b, f'{t1} {t2}'))
print('gen2 ok')
