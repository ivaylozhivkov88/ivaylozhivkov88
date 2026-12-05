# Shared SVG kit for the profile assets.
# One design language: ink base, hairline rules, a single ice accent,
# green only for live status, warm only for the signature.
DARK = dict(bg="#070A11", pn="#0C111B", ln="#232C3F", hr="#1A2130",
            t="#ECF0F8", m="#8B94A9", d="#5B6478",
            a="#7FA8FF", g="#4FE0A1", w="#E7C49B")
LIGHT = dict(bg="#F7F8FB", pn="#FFFFFF", ln="#D5DBE7", hr="#E4E8F0",
             t="#0D1424", m="#5A6478", d="#8891A3",
             a="#3B63D8", g="#0B8A5C", w="#9A6A28")

SANS = "Inter,'Segoe UI',system-ui,-apple-system,Helvetica,Arial,sans-serif"
MONO = "ui-monospace,'SF Mono',SFMono-Regular,Consolas,'Liberation Mono',monospace"


def css():
    def block(p):
        return ''.join(f'.f{k}{{fill:{v}}}.s{k}{{stroke:{v}}}' for k, v in p.items())
    return ("<style>"
            f".sans{{font-family:{SANS}}}.mono{{font-family:{MONO}}}"
            + block(DARK)
            + "@media (prefers-color-scheme: light){" + block(LIGHT) + "}"
            "@keyframes draw{from{stroke-dasharray:0 1200}to{stroke-dasharray:1200 0}}"
            "@keyframes caret{0%,49%{opacity:1}50%,100%{opacity:0}}"
            "@keyframes pulse{0%,100%{opacity:.35}50%{opacity:1}}"
            "@keyframes grow{from{transform:scaleX(0)}to{transform:scaleX(1)}}"
            "@keyframes sweep{0%{transform:translateX(-260px)}55%,100%{transform:translateX(1260px)}}"
            "@media (prefers-reduced-motion: reduce){*{animation:none!important}}"
            "</style>")


def R(x, y, w, h, f=None, s=None, sw=1, op=None, ex='', rx=0):
    cls = (f'f{f}' if f else '') + (f' s{s}' if s else '')
    a = f' class="{cls}"' if cls else ''
    if not f:
        a += ' fill="none"'
    if s:
        a += f' stroke-width="{sw}"'
    if op is not None:
        a += f' opacity="{op}"'
    if rx:
        a += f' rx="{rx}"'
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}"{a} {ex}/>'


def TX(x, y, txt, size=18, f='t', anchor='start', ls=0, ex='', cls='sans', weight=None):
    w = f' font-weight="{weight}"' if weight else ''
    return (f'<text x="{x}" y="{y}" class="{cls} f{f}" font-size="{size}"{w} '
            f'text-anchor="{anchor}" letter-spacing="{ls}" {ex}>{txt}</text>')


def L(x1, y1, x2, y2, s='hr', sw=1, op=None, ex='', dash=None):
    o = f' opacity="{op}"' if op is not None else ''
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" class="s{s}" '
            f'stroke-width="{sw}"{o}{d} {ex}/>')


def svg(w, h, body, label):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
            f'width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{label}">'
            f'<defs>{css()}</defs>{R(0, 0, w, h, "bg")}{body}</svg>')


def write(path, content):
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(content)


def section(label, index, note, w=1200, h=44):
    """Divider: accent tick, mono label, hairline, right-aligned note."""
    body = (R(0, 9, 5, 24, 'a')
            + TX(20, 29, label, 16, 't', ls=5, cls='mono', weight=600)
            + TX(20 + len(label) * 11.5 + 26, 29, index, 11, 'd', ls=3, cls='mono')
            + L(24, 36.5, w - 24, 36.5, 'hr', 1)
            + TX(w - 24, 29, note, 10.5, 'd', 'end', 2.5, cls='mono'))
    return svg(w, h, body, label)


# ---- pixel avatar: one small, quiet nod to the game work ----
KNIGHT = ["...rr...", "..pppp..", ".pwwwwp.", "..pkkp..", ".pppppp.", "pp.pp.pp", "..p..p..", ".pp..pp."]
CMAP = {'r': 'a', 'p': '#39456B', 'w': '#C9D3EA', 'k': 'bg'}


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
