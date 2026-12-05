import os
W,H,R=216,54,27
PER=round(2*(W+H)-(8*R-2*3.14159*R),1)

def btn(label, solid):
    fill = "#7FA8FF" if solid else "#0C111B"
    txt  = "#08101F" if solid else "#ECF0F8"
    rail = "rgba(255,255,255,.42)" if solid else "#232C3F"
    core = "#FFFFFF" if solid else "#EAF1FF"
    glow = "#FFFFFF" if solid else "#7FA8FF"
    arrow= "#08101F" if solid else "#7FA8FF"
    anim = f'<animate attributeName="stroke-dashoffset" from="0" to="-{PER}" dur="5.5s" repeatCount="indefinite"/>'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{label}">
<style>
.t{{font-family:'Segoe UI',Roboto,system-ui,Arial,sans-serif;font-weight:600;font-size:13px;letter-spacing:2.1px}}
</style>
<defs><filter id="b" x="-20%" y="-60%" width="140%" height="220%"><feGaussianBlur stdDeviation="3"/></filter></defs>
<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="{R-1}" fill="{fill}"/>
<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="{R-1}" fill="none" stroke="{rail}" stroke-width="1.4"/>
<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="{R-1}" fill="none" stroke="{glow}" stroke-width="8" stroke-linecap="round" opacity=".33" filter="url(#b)" stroke-dasharray="28 {PER}" stroke-dashoffset="0">{anim}</rect>
<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="{R-1}" fill="none" stroke="{core}" stroke-width="2.2" stroke-linecap="round" stroke-dasharray="28 {PER}" stroke-dashoffset="0">{anim}</rect>
<text x="24" y="33" class="t" fill="{txt}">{label}</text>
<path d="M{W-36} 27 l7 -7 M{W-29} 20 l0 8 M{W-29} 20 l-8 0" fill="none" stroke="{arrow}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
'''
for name,label,solid in [("card","PROFILE CARD",True),("github","GITHUB",False),("studio","STUDIO SITE",False),("email","EMAIL",False)]:
    open(f"assets/buttons/{name}.svg","w",encoding="utf-8",newline="\n").write(btn(label,solid))
print("ok")
