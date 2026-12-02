# Shared helpers: themed (dark/light) pixel-terminal SVG kit
import random

DARK = dict(bg="#0A0F2A", pn="#0F1638", ln="#2A46FF", g="#39FF88", c="#22E6FF",
            m="#FF3EA5", y="#FFD23F", t="#DCE4FF", d="#7F8BC0")
LIGHT = dict(bg="#EAF0FF", pn="#FFFFFF", ln="#4A63FF", g="#079A48", c="#0A84A6",
             m="#D01C80", y="#B07A00", t="#101A45", d="#4F5B8C")


def css():
    base = ''.join(f'.f{k}{{fill:{v}}}.s{k}{{stroke:{v}}}' for k, v in DARK.items())
    lt = ''.join(f'.f{k}{{fill:{v}}}.s{k}{{stroke:{v}}}' for k, v in LIGHT.items())
    return ("<style>.t{font-family:'Courier New',Consolas,'Liberation Mono',monospace;font-weight:700}"
            + base + ".day{display:none}"
            "@media (prefers-color-scheme: light){" + lt + ".day{display:inline}.night{display:none}}"
            "@keyframes walk{from{transform:translateX(-80px)}to{transform:translateX(1260px)}}"
            "@keyframes hop{50%{transform:translateY(-6px)}}"
            "@keyframes blink{50%{opacity:0}}"
            "@keyframes glow{50%{opacity:.5}}"
            "@keyframes tw{0%,100%{opacity:.15}50%{opacity:1}}"
            "@keyframes rain{from{transform:translateY(-30px)}to{transform:translateY(460px)}}"
            "@keyframes cloud{from{transform:translateX(-200px)}to{transform:translateX(1400px)}}"
            "@keyframes float{50%{transform:translateY(-8px)}}"
            "@keyframes spin{to{transform:rotate(360deg)}}"
            "@keyframes drive{from{transform:translateX(-60px)}to{transform:translateX(460px)}}"
            "</style>")


def R(x, y, w, h, f=None, s=None, sw=2, op=None, ex=''):
    a = f' class="{"f"+f if f else ""}{" " if f and s else ""}{"s"+s if s else ""}"'
    if not f:
        a += ' fill="none"'
    if s:
        a += f' stroke-width="{sw}"'
    if op is not None:
        a += f' opacity="{op}"'
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}"{a} {ex}/>'


def TX(x, y, txt, size=18, f='t', anchor='start', ls=0, ex=''):
    return (f'<text x="{x}" y="{y}" class="t f{f}" font-size="{size}" text-anchor="{anchor}" '
            f'letter-spacing="{ls}" {ex}>{txt}</text>')


def grid(w, h, op=0.12):
    s = ''.join(f'<path d="M{x} 0V{h}"/>' for x in range(0, w, 40))
    s += ''.join(f'<path d="M0 {y}H{w}"/>' for y in range(0, h, 40))
    return f'<g class="sln" fill="none" stroke-opacity="{op}">{s}</g>'


def frame(w, h, k='ln'):
    return (R(6, 6, w - 12, h - 12, None, k, 4) + R(14, 14, w - 28, h - 28, None, 'ln', 2, 0.35))


def sprite(rows, cmap, px=6):
    out = []
    for y, r in enumerate(rows):
        for x, ch in enumerate(r):
            if ch == '.':
                continue
            c = cmap[ch]
            fill = f'class="f{c}"' if c in DARK else f'fill="{c}"'
            out.append(f'<rect x="{x*px}" y="{y*px}" width="{px}" height="{px}" {fill}/>')
    return ''.join(out)


SLIME = ["........", "..bbbb..", ".bbbbbb.", "bwkbbwkb", "bbbbbbbb", "bbbbbbbb", ".bbbbbb.", "........"]
ROBOT = ["..a..a..", ".gggggg.", "gcggggcg", "gggggggg", ".gaaaag.", "..gggg..", ".g.gg.g.", "gg....gg"]
KNIGHT = ["...rr...", "..pppp..", ".pwwwwp.", "..pkkp..", ".pppppp.", "pp.pp.pp", "..p..p..", ".pp..pp."]
BLOB = ["........", "...mm...", "..mmmm..", ".mmmmmm.", "mmkmmkmm", "mmmmmmmm", ".m.mm.m.", "m......m"]
CMAP = {'b': 'c', 'w': '#FFFFFF', 'k': 'bg', 'a': 'd', 'g': '#9AA6D8', 'c': 'g', 'r': 'm', 'p': '#8B6CF5', 'm': 'm'}


def walker(sp, delay, dur, y=0, px=6):
    return (f'<g transform="translate(0,{y})"><g style="animation:walk {dur}s linear infinite {delay}s">'
            f'<g style="animation:hop .7s steps(2) infinite">{sprite(sp, CMAP, px)}</g></g></g>')


def svg(w, h, body, label):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" '
            f'viewBox="0 0 {w} {h}" role="img" aria-label="{label}"><defs>{css()}</defs>'
            f'{R(0,0,w,h,"bg")}{body}</svg>')


def stars(w, h, n, seed, maxy=None):
    rnd = random.Random(seed)
    out = []
    for i in range(n):
        x = rnd.randrange(20, w - 20)
        y = rnd.randrange(20, maxy or h - 20)
        sz = rnd.choice([2, 2, 3, 4])
        out.append(f'<rect x="{x}" y="{y}" width="{sz}" height="{sz}" class="ft" '
                   f'style="animation:tw {rnd.uniform(2,5):.1f}s ease-in-out infinite {rnd.uniform(0,4):.1f}s"/>')
    return ''.join(out)


def rain(w, n, seed, h=420):
    rnd = random.Random(seed)
    out = []
    for i in range(n):
        x = rnd.randrange(10, w - 10)
        d = rnd.uniform(1.1, 2.2)
        out.append(f'<rect x="{x}" y="0" width="2" height="12" class="fc" opacity=".28" '
                   f'style="animation:rain {d:.2f}s linear infinite {rnd.uniform(0,2.5):.2f}s"/>')
    return ''.join(out)


def cloud(y, scale, dur, delay):
    px = 10 * scale
    blocks = [(2, 1, 4, 1), (1, 2, 6, 1), (0, 3, 8, 1)]
    rects = ''.join(f'<rect x="{bx*px}" y="{by*px}" width="{bw*px}" height="{bh*px}"/>' for bx, by, bw, bh in blocks)
    return (f'<g transform="translate(0,{y})"><g style="animation:cloud {dur}s linear infinite {delay}s">'
            f'<g class="fpn" opacity=".85">{rects}</g></g></g>')


def section(label, color, tag, tagcolor, w=1200, h=56):
    tw = len(tag) * 11 + 30
    lx1 = 50 + len(label) * 18
    body = (R(6, 20, 16, 16, color) + TX(36, 35, label, 22, 't', ls=4)
            + f'<line x1="{lx1}" y1="30" x2="{w-tw-30}" y2="30" class="sd" stroke-width="3" stroke-dasharray="2 8"/>'
            + R(w - tw - 6, 12, tw, 32, None, tagcolor, 2) + TX(w - tw + 9, 34, tag, 16, tagcolor, ls=2))
    return svg(w, h, body, label)
