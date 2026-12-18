import cairosvg, os
W,H=600,900
FONT="Noto Serif CJK JP, Noto Sans CJK JP"
VERM="#C0341D"; GOLD="#D9A441"; INDIGO="#2B2A6B"; PAPER="#FFFDF6"
def svg(body): return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{body}</svg>'
def save(name, body):
    cairosvg.svg2png(bytestring=svg(body).encode(), write_to=f"out/{name}.png")
def vtext(chars, x, y0, size, fill, gap=1.08, weight=900):
    return "".join(f'<text x="{x}" y="{y0+i*size*gap}" font-family="{FONT}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="middle">{c}</text>' for i,c in enumerate(chars))
# ---- omikuji tube, centred at (300,500), body 250 wide x 440 tall, hexagonal prism
def stick(x, y, h, angle=0, tip_down=False):
    tip = f'<rect x="{x-11}" y="{y+h-60 if tip_down else y}" width="22" height="60" rx="5" fill="{VERM}"/>'
    return f'<g transform="rotate({angle} {x} {y+h/2})"><rect x="{x-11}" y="{y}" width="22" height="{h}" rx="5" fill="#E8C27A"/><rect x="{x+3}" y="{y}" width="8" height="{h}" rx="4" fill="#D2A75C"/>{tip}</g>'
def tube(sticks=True):
    cx, top, bot = 300, 300, 740
    l, r = cx-125, cx+125
    b = ''
    if sticks:
        b += stick(cx-18, top-120, 200, -7) + stick(cx+20, top-150, 220, 5) + stick(cx+2, top-95, 180, 0)
    # body: three faces
    b += f'<path d="M{l} {top} L{l+62} {top+34} L{l+62} {bot+34} L{l} {bot} Z" fill="#B5763A"/>'
    b += f'<path d="M{l+62} {top+34} L{r-62} {top+34} L{r-62} {bot+34} L{l+62} {bot+34} Z" fill="#D29A56"/>'
    b += f'<path d="M{r-62} {top+34} L{r} {top} L{r} {bot} L{r-62} {bot+34} Z" fill="#A0652E"/>'
    # top hexagon
    b += f'<path d="M{l} {top} L{l+62} {top-34} L{r-62} {top-34} L{r} {top} L{r-62} {top+34} L{l+62} {top+34} Z" fill="#E7B877"/>'
    b += f'<ellipse cx="{cx}" cy="{top}" rx="34" ry="15" fill="#5A3414"/>'
    # red bands
    for y in (top+70, bot-60):
        b += f'<path d="M{l} {y-34} L{l+62} {y} L{r-62} {y} L{r} {y-34} L{r} {y-4} L{r-62} {y+30} L{l+62} {y+30} L{l} {y-4} Z" fill="{VERM}"/>'
        b += f'<path d="M{r-62} {y} L{r} {y-34} L{r} {y-4} L{r-62} {y+30} Z" fill="#96260F"/><path d="M{l} {y-34} L{l+62} {y} L{l+62} {y+30} L{l} {y-4} Z" fill="#AB2D15"/>'
    # label
    b += f'<rect x="{cx-44}" y="{top+140}" width="88" height="230" rx="6" fill="{PAPER}"/><rect x="{cx-44}" y="{top+140}" width="88" height="230" rx="6" fill="none" stroke="{VERM}" stroke-width="5"/>'
    b += vtext("御神籤", cx, top+205, 58, "#2A1F1A", 1.12)
    return b
def swoosh(side):
    x = 80 if side<0 else 520; s = -1 if side<0 else 1
    return "".join(f'<path d="M{x} {330+i*110} q{s*40} 40 0 80" fill="none" stroke="{GOLD}" stroke-width="12" stroke-linecap="round"/>' for i in range(3))
save("o0", tube())
save("o1", f'<g transform="rotate(-16 300 560)">{tube()}</g>{swoosh(1)}')
save("o2", f'<g transform="rotate(16 300 560)">{tube()}</g>{swoosh(-1)}')
save("o3", f'<g transform="rotate(180 300 450) translate(0 -130)">{tube(False)}</g>{swoosh(1)}{swoosh(-1)}')
save("o4", f'<g transform="rotate(180 300 450) translate(0 -130)">{tube(False)}</g><g transform="translate(300 0) scale(1.7 1) translate(-300 0)">{stick(300, 560, 300, 0, True)}</g>')
# ---- fortune slips
def slip(rank, sub):
    b = f'<rect x="150" y="70" width="300" height="760" rx="10" fill="#D8CDB4"/><rect x="142" y="60" width="300" height="760" rx="10" fill="{PAPER}"/>'
    b += f'<rect x="142" y="60" width="300" height="96" rx="10" fill="{VERM}"/><rect x="142" y="110" width="300" height="46" fill="{VERM}"/>'
    b += f'<text x="292" y="128" font-family="{FONT}" font-size="50" font-weight="900" fill="{PAPER}" text-anchor="middle">御神籤</text>'
    b += vtext(rank, 292, 330, 170, VERM, 1.12)
    b += f'<rect x="182" y="560" width="220" height="5" fill="#2A1F1A"/>'
    b += f'<text x="292" y="640" font-family="{FONT}" font-size="46" font-weight="700" fill="#2A1F1A" text-anchor="middle">{sub}</text>'
    b += f'<circle cx="292" cy="735" r="44" fill="none" stroke="{VERM}" stroke-width="8"/><text x="292" y="754" font-family="{FONT}" font-size="50" font-weight="900" fill="{VERM}" text-anchor="middle">吉</text>'
    return b
for i,(rk,sub) in enumerate([("大吉","万事顺遂"),("中吉","好事将近"),("小吉","平安是福")]): save(f"slip{i}", slip(rk, sub))
# ---- gacha card
import math
def star(cx, cy, R, r, n=4, fill=GOLD, rot=0):
    pts=[]
    for k in range(n*2):
        a = math.pi*k/n + math.radians(rot) - math.pi/2; rad = R if k%2==0 else r
        pts.append(f"{cx+rad*math.cos(a):.1f},{cy+rad*math.sin(a):.1f}")
    return f'<polygon points="{" ".join(pts)}" fill="{fill}"/>'
def card_back(color=INDIGO, trim=GOLD):
    b = f'<rect x="120" y="150" width="360" height="600" rx="34" fill="{color}"/>'
    b += f'<rect x="144" y="174" width="312" height="552" rx="20" fill="none" stroke="{trim}" stroke-width="8"/><rect x="164" y="194" width="272" height="512" rx="10" fill="none" stroke="{trim}" stroke-width="3"/>'
    b += f'<circle cx="300" cy="450" r="96" fill="none" stroke="{trim}" stroke-width="6"/>' + star(300,450,120,34,4,trim) + star(300,450,74,26,4,trim,45)
    b += f'<circle cx="300" cy="450" r="20" fill="{color}"/>'
    for (x,y) in ((200,236),(400,236),(200,664),(400,664)): b += star(x,y,24,8,4,trim)
    return b
def sparkles(seed):
    pts = [(70,210,34),(530,300,26),(90,640,24),(520,700,36),(300,90,22)] if seed else [(530,180,34),(70,330,26),(510,610,24),(80,740,36),(300,830,22)]
    return "".join(star(x,y,R,R/3.2,4,GOLD) for x,y,R in pts)
def rays(color):
    b=''
    for k in range(12):
        a=math.radians(k*30+8); a2=math.radians(k*30+22)
        b+=f'<polygon points="300,450 {300+520*math.cos(a):.0f},{450+520*math.sin(a):.0f} {300+520*math.cos(a2):.0f},{450+520*math.sin(a2):.0f}" fill="{color}" opacity="0.55"/>'
    return b
RC=["#E0A72E","#8A55D6","#3C82D6"]; RD=["#8A5A00","#4A2496","#1C4E96"]
save("g0", card_back())
save("g1", f'<g transform="rotate(-9 300 450)">{card_back()}</g>{sparkles(0)}')
save("g2", f'<g transform="rotate(9 300 450)">{card_back()}</g>{sparkles(1)}')
for i in range(3):
    save(f"glow{i}", rays(RC[i]) + f'<g transform="translate(300 450) scale(1.06) translate(-300 -450)">{card_back(RC[i], "#FFFFFF")}</g>')
    save(f"edge{i}", rays(RC[i]) + f'<rect x="282" y="150" width="36" height="600" rx="14" fill="{RC[i]}"/><rect x="294" y="150" width="12" height="600" fill="#FFFFFF" opacity="0.7"/>')
    word=["SSR","SR","R"][i]; n=3-i
    b = rays(RC[i]) + f'<rect x="120" y="150" width="360" height="600" rx="34" fill="{RC[i]}"/><rect x="142" y="172" width="316" height="556" rx="20" fill="{PAPER}"/>'
    b += "".join(star(300+(k-(n-1)/2)*84, 290, 40, 16, 5, RC[i]) for k in range(n))
    b += f'<text x="300" y="520" font-family="Noto Sans CJK JP" font-size="{150 if i==0 else 170}" font-weight="900" fill="{RD[i]}" text-anchor="middle">{word}</text>'
    b += f'<rect x="190" y="580" width="220" height="8" rx="4" fill="{RC[i]}"/><text x="300" y="660" font-family="{FONT}" font-size="50" font-weight="900" fill="{RD[i]}" text-anchor="middle">{["超稀有","稀有","普通"][i]}</text>'
    save(f"face{i}", b)
