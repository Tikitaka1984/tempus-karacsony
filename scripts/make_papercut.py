"""TEMPUS – A karácsony története: papírkivágásos, rajzfilmes (cartoon explainer) jelenetképek animációval.
Futtatás: python3 scripts/make_papercut.py  → src/assets/scenes/{kiallitas,katalogus}.svg és portraits/*.svg
A kattintható pontok helye a content/ fájlokban van (x, y %); a tárgyak ehhez igazodnak (1600×900, talppont y≈770).
Szűrőt (filter) szándékosan nem használunk: animált SVG-nél minden képkockán újraszámolódna, ami telefonon akadást okoz.
Az árnyékokat eltolt, sötét másolatok adják (papírkivágás-hatás). A mozgások az SVG-be ágyazott CSS-ben vannak;
a mozdulatlan (.still.svg) változat ebből a <style id="anim"> blokk és a SMIL-elemek elhagyásával készül (make_still)."""
import math, os, re

ROOT = os.path.join(os.path.dirname(__file__), '..')
OUT = os.path.join(ROOT, 'src', 'assets')
W, H = 1600, 900
INK = '#2b1610'
SH = '#1a0b08'          # árnyék
CREAM, GOLD, GOLD2 = '#f6ead0', '#e0b24a', '#b8862c'
RED, RED2 = '#c8343a', '#9c2430'
GREEN, GREEN2, GREEN3 = '#2f7a4c', '#256240', '#3f9560'
SKIN, SKIN2 = '#f2c7a2', '#e0a982'

# ---------------------------------------------------------------- alapelemek
def a(**kw):
    return ' '.join(f'{k.rstrip("_").replace("_", "-")}="{v}"' for k, v in kw.items() if v is not None)

def el(tag, fill, sh=5, op=0.32, cls=None, style=None, **kw):
    """Papírforma: eltolt árnyékmásolat + a színes forma."""
    s = ''
    if sh:
        kw2 = dict(kw)
        tr = kw2.pop('transform', '')
        s += f'<{tag} {a(**kw2)} fill="{SH}" opacity="{op}" transform="translate({sh*0.5:.1f},{sh}) {tr}"/>'
    s += f'<{tag} {a(**kw)} fill="{fill}"{f" class={chr(34)}{cls}{chr(34)}" if cls else ""}{f" style={chr(34)}{style}{chr(34)}" if style else ""}/>'
    return s

def P(d, fill, sh=5, op=0.32, **kw): return el('path', fill, sh, op, d=d, **kw)
def R(x, y, w, h, fill, rx=0, sh=5, op=0.32, **kw): return el('rect', fill, sh, op, x=x, y=y, width=w, height=h, rx=rx or None, **kw)
def C(cx, cy, r, fill, sh=4, op=0.32, **kw): return el('circle', fill, sh, op, cx=cx, cy=cy, r=r, **kw)
def E(cx, cy, rx, ry, fill, sh=4, op=0.32, **kw): return el('ellipse', fill, sh, op, cx=cx, cy=cy, rx=rx, ry=ry, **kw)
def G(inner, cls=None, style=None, transform=None):
    return f'<g{f" class={chr(34)}{cls}{chr(34)}" if cls else ""}{f" style={chr(34)}{style}{chr(34)}" if style else ""}{f" transform={chr(34)}{transform}{chr(34)}" if transform else ""}>{inner}</g>'
def T(x, y, txt, size=16, fill=INK, anchor='middle', weight='bold', family="Georgia, 'Times New Roman', serif", ls=None):
    return f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}"{f" letter-spacing={chr(34)}{ls}{chr(34)}" if ls else ""}>{txt}</text>'
def delay(sec): return f'animation-delay:{sec:.2f}s'

def scallop_tri(cx, top, base, hw, fill, n=None):
    """Fodros szélű fenyőszint (papírkivágás)."""
    n = n or max(4, int(hw / 22))
    pts = [f'M{cx} {top}', f'L{cx + hw} {base}']
    step = 2 * hw / n
    for i in range(n):
        x1 = cx + hw - (i + 1) * step
        pts.append(f'Q{x1 + step / 2} {base + 16} {x1} {base}')
    pts.append('Z')
    return P(' '.join(pts), fill, sh=6, op=0.4)

def star(cx, cy, r1, r2, n=5, rot=-90):
    pts = []
    for i in range(2 * n):
        r = r1 if i % 2 == 0 else r2
        ang = math.radians(rot + i * 180 / n)
        pts.append(f'{cx + r * math.cos(ang):.1f} {cy + r * math.sin(ang):.1f}')
    return 'M' + ' L'.join(pts) + 'Z'

def snowflake(cx, cy, r, fill=CREAM):
    arms = ''
    for k in range(6):
        ang = k * 60
        arms += (f'<g transform="rotate({ang} {cx} {cy})"><rect x="{cx - 2.2}" y="{cy - r}" width="4.4" height="{r}" rx="2"/>'
                 f'<path d="M{cx} {cy - r * 0.62} l{-r * 0.26} {-r * 0.2} M{cx} {cy - r * 0.62} l{r * 0.26} {-r * 0.2}" stroke="{fill}" stroke-width="4" stroke-linecap="round" fill="none"/></g>')
    return f'<g fill="{fill}">{arms}<circle cx="{cx}" cy="{cy}" r="{r * 0.2}"/></g>'

# ---------------------------------------------------------------- animációk (CSS az SVG-ben)
ANIM_CSS = '''
.tw { transform-box: fill-box; animation: tw 1.8s ease-in-out infinite; }
@keyframes tw { 0%,100% { opacity: 1 } 50% { opacity: .28 } }
.swing { transform-box: fill-box; transform-origin: 50% 0%; animation: swing 3.2s ease-in-out infinite; }
@keyframes swing { 0%,100% { transform: rotate(-9deg) } 50% { transform: rotate(9deg) } }
.spin { transform-box: fill-box; transform-origin: 50% 50%; animation: spin 24s linear infinite; }
.spinr { transform-box: fill-box; transform-origin: 50% 50%; animation: spin 40s linear infinite reverse; }
@keyframes spin { to { transform: rotate(360deg) } }
.pulse { transform-box: fill-box; transform-origin: 50% 50%; animation: pulse 2.4s ease-in-out infinite; }
@keyframes pulse { 0%,100% { transform: scale(1) } 50% { transform: scale(1.16) } }
.ring { transform-box: fill-box; transform-origin: 50% 50%; animation: ring 2.4s ease-out infinite; }
@keyframes ring { 0% { transform: scale(.4); opacity: .9 } 100% { transform: scale(2.4); opacity: 0 } }
.flame { transform-box: fill-box; transform-origin: 50% 100%; animation: flame .5s ease-in-out infinite alternate; }
@keyframes flame { 0% { transform: scale(1, 1) rotate(-4deg) } 100% { transform: scale(.82, 1.18) rotate(5deg) } }
.dash { transform-box: fill-box; stroke-dasharray: 10 9; animation: dash 1.6s linear infinite; }
@keyframes dash { to { stroke-dashoffset: -38 } }
.breath { transform-box: fill-box; transform-origin: 50% 100%; animation: breath 3.6s ease-in-out infinite; }
@keyframes breath { 0%,100% { transform: scaleY(1) } 50% { transform: scaleY(1.018) } }
.blink { transform-box: fill-box; transform-origin: 50% 50%; animation: blink 4.6s infinite; }
@keyframes blink { 0%,92%,100% { transform: scaleY(1) } 95% { transform: scaleY(.08) } }
.nod { transform-box: fill-box; transform-origin: 50% 95%; animation: nod 5s ease-in-out infinite; }
@keyframes nod { 0%,100% { transform: rotate(0) } 30% { transform: rotate(-5deg) } 60% { transform: rotate(4deg) } }
.tilt { transform-box: fill-box; transform-origin: 50% 95%; animation: tilt 6s ease-in-out infinite; }
@keyframes tilt { 0%,100% { transform: rotate(3deg) } 50% { transform: rotate(-4deg) } }
.wave { transform-box: fill-box; transform-origin: 8% 92%; animation: wave 1.6s ease-in-out infinite; }
@keyframes wave { 0%,100% { transform: rotate(0) } 50% { transform: rotate(-16deg) } }
.flutter { transform-box: fill-box; transform-origin: 0% 100%; animation: flutter 1.4s ease-in-out infinite; }
@keyframes flutter { 0%,100% { transform: skewX(0) rotate(0) } 50% { transform: skewX(-7deg) rotate(-3deg) } }
.bob { transform-box: fill-box; animation: bob 2.6s ease-in-out infinite; }
@keyframes bob { 0%,100% { transform: translateY(0) } 50% { transform: translateY(-6px) } }
.flip { transform-box: fill-box; transform-origin: 50% 0%; animation: flip 3s ease-in infinite; }
@keyframes flip { 0%,55% { transform: scaleY(1); opacity: 1 } 80% { transform: scaleY(-.15); opacity: .9 } 81%,100% { transform: scaleY(-.15); opacity: 0 } }
.pony { transform-box: fill-box; transform-origin: 10% 10%; animation: pony 2.2s ease-in-out infinite; }
@keyframes pony { 0%,100% { transform: rotate(-6deg) } 50% { transform: rotate(10deg) } }
.walk { transform-box: fill-box; animation: walk 30s linear infinite; }
@keyframes walk { 0% { transform: translateX(-260px) } 100% { transform: translateX(1900px) } }
.legA { transform-box: fill-box; transform-origin: 50% 0%; animation: leg .5s ease-in-out infinite alternate; }
.legB { transform-box: fill-box; transform-origin: 50% 0%; animation: leg .5s ease-in-out infinite alternate-reverse; }
@keyframes leg { 0% { transform: rotate(-22deg) } 100% { transform: rotate(22deg) } }
.tail { transform-box: fill-box; transform-origin: 0% 100%; animation: tail 1.2s ease-in-out infinite alternate; }
@keyframes tail { 0% { transform: rotate(-12deg) } 100% { transform: rotate(14deg) } }
.snowfall { transform-box: fill-box; animation: snowfall 7s linear infinite; }
@keyframes snowfall { 0% { transform: translateY(-260px) } 100% { transform: translateY(260px) } }
.steam { transform-box: fill-box; animation: steam 2.8s ease-out infinite; }
@keyframes steam { 0% { transform: translateY(0); opacity: 0 } 30% { opacity: .75 } 100% { transform: translateY(-46px); opacity: 0 } }
.pend { transform-box: fill-box; transform-origin: 50% 0%; animation: pend 2s ease-in-out infinite; }
@keyframes pend { 0%,100% { transform: rotate(-14deg) } 50% { transform: rotate(14deg) } }
.glide { transform-box: fill-box; animation: glide 9s ease-in-out infinite; }
@keyframes glide { 0%,100% { transform: translate(0, 0) rotate(0) } 25% { transform: translate(-260px, -12px) rotate(-6deg) } 50% { transform: translate(-560px, 6px) rotate(3deg) } 75% { transform: translate(-300px, -4px) rotate(-3deg) } }
.glow { transform-box: fill-box; animation: glow 3s ease-in-out infinite; }
@keyframes glow { 0%,100% { opacity: .55 } 50% { opacity: .9 } }
.sleep { transform-box: fill-box; transform-origin: 50% 100%; animation: sleep 3.4s ease-in-out infinite; }
@keyframes sleep { 0%,100% { transform: scale(1, 1) } 50% { transform: scale(1.03, 1.08) } }
.zz { transform-box: fill-box; animation: zz 3.4s ease-out infinite; }
@keyframes zz { 0% { transform: translate(0, 0); opacity: 0 } 30% { opacity: 1 } 100% { transform: translate(22px, -40px); opacity: 0 } }
@media (prefers-reduced-motion: reduce) { * { animation: none !important } }
'''

DEFS = f'''
<pattern id="fiber" width="90" height="90" patternUnits="userSpaceOnUse">
  <path d="M8 14 l14 3 M40 60 l12 -4 M70 22 l10 6 M18 74 l9 -5 M60 84 l14 2 M82 50 l-6 9 M30 36 l7 7" stroke="#ffffff" stroke-width="1.2" opacity=".09" stroke-linecap="round"/>
  <path d="M52 10 l-8 6 M12 44 l10 2 M74 70 l-10 -3 M36 88 l6 -7" stroke="#000000" stroke-width="1.2" opacity=".08" stroke-linecap="round"/>
</pattern>
<radialGradient id="warm" cx="50%" cy="40%" r="70%"><stop offset="0" stop-color="#ffd88a" stop-opacity=".28"/><stop offset="1" stop-color="#ffd88a" stop-opacity="0"/></radialGradient>
<radialGradient id="halo" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#fff2b0" stop-opacity=".95"/><stop offset="1" stop-color="#fff2b0" stop-opacity="0"/></radialGradient>
<linearGradient id="night" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#0f1838"/><stop offset="1" stop-color="#2c3f73"/></linearGradient>
<linearGradient id="cone" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#ffe7a0" stop-opacity=".55"/><stop offset="1" stop-color="#ffe7a0" stop-opacity="0"/></linearGradient>
'''

def scene_svg(title, caption, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="{title}"><title>{title}</title>'
            f'<defs>{DEFS}</defs><style id="anim">{ANIM_CSS}</style>'
            f'{body}'
            f'<rect width="{W}" height="832" fill="url(#fiber)"/>'
            # felirati szalag: papírcsík cakkos piros szegéllyel
            f'<rect x="0" y="832" width="{W}" height="68" fill="{CREAM}"/>'
            f'<path d="M0 832 ' + ' '.join(f'L{x + 10} 846 L{x + 20} 832' for x in range(0, W, 20)) + f' V{832 - 2} H0Z" fill="{RED}"/>'
            f'<rect width="{W}" height="{H}" fill="none" stroke="{INK}" stroke-width="10"/>'
            f'<text x="{W/2}" y="884" font-family="Georgia, \'Times New Roman\', serif" font-size="30" fill="{INK}" text-anchor="middle" letter-spacing="6">{caption}</text>'
            '</svg>')

def make_still(svg):
    """Mozdulatlan változat: a mozgások elhagyása."""
    svg = re.sub(r'<style id="anim">.*?</style>', '', svg, flags=re.S)
    svg = re.sub(r'<animate\w*[^>]*/>', '', svg)
    return svg

def save(path, svg):
    open(path, 'w', encoding='utf-8').write(svg)
    if path.endswith('.svg') and '/scenes/' in path.replace(os.sep, '/'):
        open(path[:-4] + '.still.svg', 'w', encoding='utf-8').write(make_still(svg))

# ---------------------------------------------------------------- rajzfilmes szereplők
CAST = {
    'marton': dict(hair='#3a2418', beard='#3a2418', coat='#4f6f8f', apron='#8a5a32', shirt='#f1e6d2', trousers='#3b3b46', shoes='#2a1a12', glasses=False, hat=None),
    'lili':   dict(hair='#b4532a', dress='#2f7a4c', shirt=None, trousers=None, shoes='#7a2430', lanyard=RED, pony=True),
    'gyula':  dict(hair='#e9e4dc', bald=True, mustache='#e9e4dc', coat='#7a6a3e', shirt='#f1e6d2', tie=RED, trousers='#55503e', shoes='#2a1a12', glasses=True, cane=True),
    'eva':    dict(hair='#a7a3a0', bob=True, coat=RED2, shirt='#f6ead0', glasses=True, pearls=True),
    'klara':  dict(hair='#2a1a14', bob=True, coat='#2f5a8a', shirt='#f6ead0', trousers='#2b2f3e', shoes='#3a1a12', scarf=RED, clip=True),
    'anna':   dict(hair='#c98a3a', bun=True, coat='#8a3a2a', shirt='#f6ead0', apron='#f4ece0', trousers='#4a3a2e', shoes='#2a1a12', heart=True),
    'bence':  dict(hair='#5a3a22', beanie=GREEN, beard='#5a3a22', coat='#6a5a2e', shirt='#f1e6d2', trousers='#3b3b46', shoes='#2a1a12', glasses=True, scarf=GOLD, book=True),
}

def face(o, s=1.0):
    """Fej (középpont 0,0, sugár 48·s): haj, arc, szemek (pislogás), száj."""
    r = 48 * s
    g = []
    hair = o.get('hair', '#3a2418')
    if o.get('bob'):
        g.append(P(f'M{-r*1.12:.1f} {r*0.55:.1f} Q{-r*1.25:.1f} {-r*1.2:.1f} 0 {-r*1.12:.1f} Q{r*1.25:.1f} {-r*1.2:.1f} {r*1.12:.1f} {r*0.55:.1f} Z', hair, sh=3))
    if o.get('bun'):
        g.append(C(0, -r * 1.12, r * 0.38, hair, sh=3))
    if o.get('pony'):
        g.append(G(P(f'M{r*0.6:.1f} {-r*0.7:.1f} Q{r*1.9:.1f} {-r*0.5:.1f} {r*1.5:.1f} {r*0.9:.1f} Q{r*1.2:.1f} {r*0.2:.1f} {r*0.5:.1f} {-r*0.3:.1f}Z', hair, sh=3), 'pony'))
    g.append(C(-r * 0.98, r * 0.08, r * 0.2, SKIN2, sh=0) + C(r * 0.98, r * 0.08, r * 0.2, SKIN2, sh=0))
    g.append(C(0, 0, r, SKIN, sh=4))
    if o.get('bald'):
        g.append(P(f'M{-r*0.98:.1f} {r*0.05:.1f} Q{-r*1.08:.1f} {-r*0.45:.1f} {-r*0.72:.1f} {-r*0.6:.1f} Q{-r*0.86:.1f} {-r*0.2:.1f} {-r*0.8:.1f} {r*0.12:.1f}Z', hair, sh=0))
        g.append(P(f'M{r*0.98:.1f} {r*0.05:.1f} Q{r*1.08:.1f} {-r*0.45:.1f} {r*0.72:.1f} {-r*0.6:.1f} Q{r*0.86:.1f} {-r*0.2:.1f} {r*0.8:.1f} {r*0.12:.1f}Z', hair, sh=0))
    elif o.get('bob'):
        g.append(P(f'M{-r:.1f} {-r*0.05:.1f} Q{-r*0.9:.1f} {-r*1.1:.1f} {r*0.1:.1f} {-r*1.02:.1f} Q{r*0.95:.1f} {-r*0.95:.1f} {r:.1f} {-r*0.05:.1f} Q{r*0.3:.1f} {-r*0.55:.1f} {-r*0.2:.1f} {-r*0.42:.1f} Q{-r*0.6:.1f} {-r*0.3:.1f} {-r:.1f} {-r*0.05:.1f}Z', hair, sh=0))
    else:
        g.append(P(f'M{-r*1.02:.1f} {-r*0.05:.1f} Q{-r*1.05:.1f} {-r*1.15:.1f} 0 {-r*1.08:.1f} Q{r*1.05:.1f} {-r*1.15:.1f} {r*1.02:.1f} {-r*0.05:.1f} Q{r*0.75:.1f} {-r*0.62:.1f} {r*0.1:.1f} {-r*0.6:.1f} Q{-r*0.45:.1f} {-r*0.4:.1f} {-r*1.02:.1f} {-r*0.05:.1f}Z', hair, sh=0))
    # arcpír, szemöldök, szemek
    g.append(C(-r * 0.55, r * 0.32, r * 0.16, '#f0a0a0', sh=0, op=0) .replace('fill="#f0a0a0"', 'fill="#f0a0a0" opacity=".6"'))
    g.append(C(r * 0.55, r * 0.32, r * 0.16, '#f0a0a0', sh=0).replace('fill="#f0a0a0"', 'fill="#f0a0a0" opacity=".6"'))
    brow = o.get('mustache') or o.get('beard') or o.get('hair')
    g.append(f'<path d="M{-r*0.52:.1f} {-r*0.3:.1f} q{r*0.18:.1f} {-r*0.12:.1f} {r*0.34:.1f} 0 M{r*0.18:.1f} {-r*0.3:.1f} q{r*0.18:.1f} {-r*0.12:.1f} {r*0.34:.1f} 0" stroke="{brow if brow != "#e9e4dc" else "#bdb6ab"}" stroke-width="{4*s:.1f}" stroke-linecap="round" fill="none"/>')
    eyes = (f'<ellipse cx="{-r*0.34:.1f}" cy="{-r*0.05:.1f}" rx="{r*0.1:.1f}" ry="{r*0.14:.1f}" fill="{INK}"/>'
            f'<ellipse cx="{r*0.34:.1f}" cy="{-r*0.05:.1f}" rx="{r*0.1:.1f}" ry="{r*0.14:.1f}" fill="{INK}"/>'
            f'<circle cx="{-r*0.31:.1f}" cy="{-r*0.1:.1f}" r="{r*0.035:.1f}" fill="#fff"/><circle cx="{r*0.37:.1f}" cy="{-r*0.1:.1f}" r="{r*0.035:.1f}" fill="#fff"/>')
    g.append(G(eyes, 'blink'))
    if o.get('glasses'):
        g.append(f'<g fill="#ffffff" fill-opacity=".18" stroke="{INK}" stroke-width="{3*s:.1f}"><circle cx="{-r*0.34:.1f}" cy="{-r*0.05:.1f}" r="{r*0.24:.1f}"/><circle cx="{r*0.34:.1f}" cy="{-r*0.05:.1f}" r="{r*0.24:.1f}"/><path d="M{-r*0.1:.1f} {-r*0.07:.1f} h{r*0.2:.1f}" fill="none"/></g>')
    # orr, száj, bajusz, szakáll
    g.append(f'<path d="M{-r*0.03:.1f} {r*0.08:.1f} q{r*0.12:.1f} {r*0.14:.1f} 0 {r*0.2:.1f}" stroke="{SKIN2}" stroke-width="{4*s:.1f}" fill="none" stroke-linecap="round"/>')
    if o.get('beard'):
        g.append(P(f'M{-r*0.86:.1f} {r*0.2:.1f} Q{-r*0.7:.1f} {r*1.25:.1f} 0 {r*1.2:.1f} Q{r*0.7:.1f} {r*1.25:.1f} {r*0.86:.1f} {r*0.2:.1f} Q{r*0.5:.1f} {r*0.62:.1f} 0 {r*0.62:.1f} Q{-r*0.5:.1f} {r*0.62:.1f} {-r*0.86:.1f} {r*0.2:.1f}Z', o['beard'], sh=0))
        g.append(f'<path d="M{-r*0.2:.1f} {r*0.5:.1f} q{r*0.2:.1f} {r*0.14:.1f} {r*0.4:.1f} 0" stroke="{INK}" stroke-width="{3.4*s:.1f}" fill="#b23a3a" stroke-linecap="round"/>')
    else:
        g.append(f'<path d="M{-r*0.26:.1f} {r*0.42:.1f} q{r*0.26:.1f} {r*0.26:.1f} {r*0.52:.1f} 0" stroke="{INK}" stroke-width="{3.6*s:.1f}" fill="#b23a3a" stroke-linecap="round"/>')
    if o.get('beanie'):
        g.append(P(f'M{-r*1.04:.1f} {-r*0.18:.1f} Q{-r*1.0:.1f} {-r*1.32:.1f} 0 {-r*1.3:.1f} Q{r*1.0:.1f} {-r*1.32:.1f} {r*1.04:.1f} {-r*0.18:.1f}Z', o['beanie'], sh=3))
        g.append(R(-r * 1.08, -r * 0.4, r * 2.16, r * 0.3, GREEN2, rx=r * 0.12, sh=0) + C(0, -r * 1.36, r * 0.2, CREAM, sh=2))
    if o.get('mustache'):
        g.append(P(f'M0 {r*0.3:.1f} Q{-r*0.3:.1f} {r*0.18:.1f} {-r*0.5:.1f} {r*0.44:.1f} Q{-r*0.2:.1f} {r*0.4:.1f} 0 {r*0.36:.1f} Q{r*0.2:.1f} {r*0.4:.1f} {r*0.5:.1f} {r*0.44:.1f} Q{r*0.3:.1f} {r*0.18:.1f} 0 {r*0.3:.1f}Z', o['mustache'], sh=0))
    return ''.join(g)

def toon(key, x, base, extra=''):
    """Álló rajzfilmfigura (talppont x, base); magasság ≈ 310."""
    o = CAST[key]
    g = [E(0, 0, 66, 11, SH, sh=0).replace(f'fill="{SH}"', f'fill="{SH}" opacity=".35"')]
    # lábak, cipők
    if o.get('dress'):
        g.append(R(-22, -92, 16, 86, SKIN, rx=8, sh=3) + R(6, -92, 16, 86, SKIN, rx=8, sh=3))
    else:
        g.append(R(-30, -100, 26, 96, o['trousers'], rx=10, sh=3) + R(4, -100, 26, 96, o['trousers'], rx=10, sh=3))
    g.append(E(-20, -4, 22, 10, o['shoes'], sh=2) + E(20, -4, 22, 10, o['shoes'], sh=2))
    up = []
    if o.get('dress'):
        up.append(P('M-44 -222 Q0 -238 44 -222 L70 -86 Q0 -70 -70 -86Z', o['dress'], sh=5))
        up.append(P('M-44 -222 Q0 -238 44 -222 L48 -200 Q0 -212 -48 -200Z', GREEN2, sh=0))
        up.append(f'<path d="M-62 -100 Q0 -86 62 -100" stroke="{GOLD}" stroke-width="4" fill="none"/>')
    else:
        up.append(P('M-52 -222 Q0 -240 52 -222 L58 -96 Q0 -86 -58 -96Z', o['coat'], sh=5))
        up.append(P('M-16 -226 L0 -200 L16 -226Z', o.get('shirt', CREAM), sh=0))
        if o.get('apron'):
            up.append(P('M-36 -196 L36 -196 L44 -92 L-44 -92Z', o['apron'], sh=3))
            up.append(R(-18, -170, 36, 22, '#a26c3c', rx=4, sh=0))
        if o.get('tie'):
            up.append(P('M-6 -204 L6 -204 L9 -156 L0 -144 L-9 -156Z', o['tie'], sh=0))
    if o.get('lanyard'):
        up.append(f'<path d="M-24 -222 L0 -168 L24 -222" stroke="{o["lanyard"]}" stroke-width="5" fill="none"/>' + R(-16, -170, 32, 24, CREAM, rx=4, sh=2) + R(-10, -164, 20, 5, RED, sh=0))
    if o.get('pearls'):
        up.append(''.join(f'<circle cx="{-24 + i * 8}" cy="{-212 + abs(i - 3) ** 1.6 * -1.4}" r="3.4" fill="#fff8ec" stroke="#cbbfa8" stroke-width=".8"/>' for i in range(7)))
    up.append(R(-11, -246, 22, 26, SKIN2, rx=6, sh=0))
    if o.get('scarf'):
        up.append(R(-30, -236, 60, 22, o['scarf'], rx=10, sh=3) + R(10, -222, 18, 58, o['scarf'], rx=6, sh=3) + ''.join(f'<path d="M{12 + i * 5} -166 v10" stroke="{o["scarf"]}" stroke-width="3"/>' for i in range(3)))
    arm = o.get('dress') and o['dress'] or o.get('coat')
    # karok
    left = P('M-50 -214 Q-74 -180 -70 -128', 'none', sh=0).replace('fill="none"', f'fill="none" stroke="{arm}" stroke-width="24" stroke-linecap="round"') + C(-70, -122, 13, SKIN, sh=2)
    if key == 'lili':
        right = G(P('M48 -214 Q84 -238 108 -284', 'none', sh=0).replace('fill="none"', f'fill="none" stroke="{arm}" stroke-width="22" stroke-linecap="round"') + C(112, -292, 13, SKIN, sh=2)
                  + P('M118 -300 l10 -16', 'none', sh=0).replace('fill="none"', f'fill="none" stroke="{SKIN}" stroke-width="8" stroke-linecap="round"'), 'wave')
    else:
        right = P('M50 -214 Q74 -180 70 -128', 'none', sh=0).replace('fill="none"', f'fill="none" stroke="{arm}" stroke-width="24" stroke-linecap="round"') + C(70, -122, 13, SKIN, sh=2)
    if key == 'marton':
        right += G(R(52, -178, 54, 70, CREAM, rx=4, sh=4, transform='rotate(8 79 -143)') + ''.join(f'<path d="M{62} {-160 + i * 11} h{34 - (i % 2) * 10}" stroke="#7a6a5a" stroke-width="3" transform="rotate(8 79 -143)"/>' for i in range(5)), 'flutter')
    if o.get('clip'):
        right += G(R(52, -184, 50, 66, '#8a5a34', rx=5, sh=4) + R(58, -176, 38, 52, CREAM, rx=2, sh=0) + R(68, -190, 18, 10, '#b0b0b8', rx=3, sh=0)
                   + ''.join(f'<path d="M64 {-166 + i * 10} h{26 - (i % 2) * 8}" stroke="#7a6a5a" stroke-width="3"/>' for i in range(4)), 'flutter')
    if o.get('heart'):
        right += G(f'<path d="M86 -150 V-128" stroke="{RED}" stroke-width="3"/>' + P('M86 -96 C60 -112 62 -134 78 -134 C84 -134 86 -128 86 -126 C86 -128 88 -134 94 -134 C110 -134 112 -112 86 -96Z', '#a8642c', sh=3)
                   + f'<path d="M74 -122 q12 10 24 0" stroke="#fff3e0" stroke-width="3" fill="none"/>', 'swing')
    if o.get('book'):
        left += G(R(-104, -168, 46, 58, '#7a2430', rx=4, sh=4) + R(-98, -162, 34, 46, '#f4e7c8', rx=2, sh=0)
                  + ''.join(f'<path d="M-94 {-152 + i * 9} h{24 - (i % 2) * 8}" stroke="#7a6a5a" stroke-width="2.4"/>' for i in range(4)), 'flutter')
    if o.get('cane'):
        left = f'<path d="M-78 -126 L-86 -2 M-78 -126 q-18 -10 -24 6" stroke="#5a3a1e" stroke-width="7" fill="none" stroke-linecap="round"/>' + left
    up.append(left + right)
    head = G(face(o), {'gyula': 'nod', 'lili': 'tilt', 'bence': 'nod'}.get(key, 'tilt'), style=delay(-1.3 if key in ('marton', 'anna') else 0))
    up.append(G(head, transform='translate(0,-292)'))
    g.append(G(''.join(up), 'breath', style=delay({'marton': 0, 'lili': -1.1, 'gyula': -2.2, 'klara': -0.6, 'anna': -1.7, 'bence': -2.8}.get(key, 0))))
    g.append(extra)
    return G(''.join(g), transform=f'translate({x},{base})')

def cat(walking=True):
    """Papírkivágás-macska; sétál (walking) vagy alszik."""
    body = '#3a3a48'
    if walking:
        legs = ''.join(G(R(dx, 0, 9, 22, body, rx=4, sh=0), 'legA' if i % 2 == 0 else 'legB') for i, dx in enumerate((-30, -14, 14, 28)))
        tail = G(P('M-42 -8 Q-80 -20 -74 -56', 'none', sh=0).replace('fill="none"', f'fill="none" stroke="{body}" stroke-width="9" stroke-linecap="round"'), 'tail')
        g = (tail + G(legs, transform='translate(0,-6)') + E(0, -14, 46, 20, body, sh=3)
             + C(46, -34, 18, body, sh=3) + P('M34 -48 l4 -16 l10 12Z M50 -50 l8 -14 l4 16Z', body, sh=0)
             + C(52, -36, 3, '#e8d36a', sh=0) + C(60, -36, 3, '#e8d36a', sh=0) + P('M54 -28 l3 3 l3 -3Z', '#e7a0a0', sh=0)
             + f'<path d="M-6 -30 q12 6 24 0" stroke="{RED}" stroke-width="5" fill="none"/>' + C(6, -25, 4, GOLD, sh=0))
        return g
    return (G(E(0, -18, 56, 24, body, sh=4) + C(-46, -22, 18, body, sh=0) + P('M-58 -36 l2 -14 l10 10Z M-44 -38 l6 -12 l4 14Z', body, sh=0)
              + f'<path d="M-54 -22 q4 3 8 0 M-44 -22 q4 3 8 0" stroke="#e8d36a" stroke-width="2.4" fill="none"/>'
              + P('M50 -10 Q86 -4 70 -40', 'none', sh=0).replace('fill="none"', f'fill="none" stroke="{body}" stroke-width="10" stroke-linecap="round"'), 'sleep')
            + G(T(-30, -56, 'z', 18, CREAM) + T(-18, -70, 'z', 13, CREAM), 'zz'))

# ---------------------------------------------------------------- 1. jelenet: kiállítóterem
def frame(x, y, w, h, inner, mat=CREAM):
    return (R(x, y, w, h, GOLD2, rx=10, sh=8, op=0.45) + R(x + 6, y + 6, w - 12, h - 12, GOLD, rx=7, sh=0)
            + R(x + 14, y + 14, w - 28, h - 28, mat, rx=4, sh=3) + inner)

def kiallitas():
    b = []
    # fal: bordó, papírcsíkos tapéta
    b.append(R(0, 0, W, 660, '#6a2534', sh=0))
    b.append(''.join(R(x, 0, 40, 660, '#73293a', sh=0) for x in range(20, W, 80)))
    b.append(P('M0 470 H1600 V660 H0Z', '#4f1b28', sh=0) + R(0, 462, W, 14, GOLD2, sh=4))
    b.append(''.join(R(x, 500, 150, 120, '#5a2030', rx=10, sh=0) for x in range(30, W, 190)))
    b.append(R(0, 0, W, 660, 'url(#warm)', sh=0))
    # mennyezeti zászlófüzér
    b.append(P('M0 0 H1600 V18 H0Z', '#3f1520', sh=0))
    b.append(''.join(P(f'M{x} 16 L{x + 40} 16 L{x + 20} 52Z', [RED, GREEN, GOLD][i % 3], sh=4) for i, x in enumerate(range(0, W, 44))))
    # fényfüzér
    pts = [(x, 82 + 22 * math.sin(x / 130)) for x in range(-10, W + 20, 10)]
    b.append(f'<path d="M{" L".join(f"{x:.0f} {y:.1f}" for x, y in pts)}" stroke="#20120c" stroke-width="2.4" fill="none"/>')
    for i, x in enumerate(range(30, W, 52)):
        y = 82 + 22 * math.sin(x / 130)
        col = ['#ffd75a', '#ff6b5a', '#7fe0a0', '#7ac6ff'][i % 4]
        b.append(f'<g class="tw" style="{delay(-(i * 0.37) % 1.8)}"><circle cx="{x}" cy="{y + 12:.1f}" r="15" fill="url(#halo)"/><ellipse cx="{x}" cy="{y + 12:.1f}" rx="6" ry="9" fill="{col}"/></g><rect x="{x - 4}" y="{y:.1f}" width="8" height="6" fill="#40302a"/>')
    # függő papír hópelyhek
    for i, (x, y, r) in enumerate(((535, 175, 30), (1065, 160, 34), (1500, 170, 26), (330, 330, 0))):
        if not r: continue
        b.append(f'<path d="M{x} 18 V{y - r}" stroke="{CREAM}" stroke-width="2" opacity=".7"/>')
        b.append(G(G(snowflake(x + 3, y + 5, r, SH), style='opacity:.35') + snowflake(x, y, r), 'spin', style=delay(-i * 5)))
    # 1) római tabló (22%, 20%)
    sun = (C(300, 148, 34, 'url(#halo)', sh=0, cls='glow') + G(''.join(f'<rect x="298.5" y="118" width="3" height="16" fill="{GOLD}" transform="rotate({k * 30} 300 148)"/>' for k in range(12)), 'spin')
           + C(300, 148, 15, GOLD, sh=0))
    rom = (R(264, 124, 182, 152, '#9cc7d9', sh=0) + sun
           + P('M280 186 L355 150 L430 186Z', CREAM, sh=4) + R(284, 186, 142, 12, '#e7dcc4', sh=3)
           + ''.join(R(x, 198, 14, 56, '#efe5d0', rx=3, sh=3) for x in (292, 318, 344, 370, 396))
           + R(278, 254, 154, 14, '#d9ccb0', sh=3) + T(355, 182, 'ROMA', 13, RED2))
    b.append(frame(250, 110, 210, 180, rom, '#9cc7d9'))
    # 2) vándortérkép (50%, 22%)
    land = ('M640 280 C650 230 668 200 700 186 C720 150 760 140 790 150 C820 120 870 118 900 132 C930 120 960 150 960 180 '
            'C975 210 958 250 930 262 C900 290 860 298 820 286 C780 304 720 300 690 290 C670 296 646 296 640 280Z')
    dots = ((720, 180), (760, 150), (790, 240), (870, 170), (930, 260))
    path = 'M930 260 Q880 210 870 170 Q820 190 790 240 Q760 200 760 150 Q740 160 720 180'
    mapi = (R(624, 104, 352, 202, '#8fc3d8', sh=0)
            + ''.join(f'<path d="M{630 + k * 60} {120 + (k % 3) * 60} q10 -6 20 0 q10 6 20 0" stroke="#ffffff" stroke-width="2.4" fill="none" opacity=".6"/>' for k in range(6))
            + P(land, '#f1e3b0', sh=5) + P('M700 220 C720 210 740 230 760 222 C770 240 750 262 728 258Z', '#b9d39a', sh=0)
            + f'<path d="{path}" stroke="{RED2}" stroke-width="3.4" fill="none" class="dash"/>'
            + ''.join(f'<circle cx="{x}" cy="{y}" r="9" fill="none" stroke="{RED}" stroke-width="3" class="ring" style="{delay(-k * 0.5)}"/>' + C(x, y, 7, RED, sh=2) for k, (x, y) in enumerate(dots))
            + f'<g><path d="{star(0, 0, 11, 5)}" fill="{GOLD}" stroke="{INK}" stroke-width="1.4"/><animateMotion dur="9s" repeatCount="indefinite" path="{path}" rotate="0"/></g>')
    b.append(frame(610, 90, 380, 230, mapi, '#8fc3d8'))
    # 3) középkori tárló: betlehem (78%, 20%)
    tarlo = (R(1154, 124, 192, 152, '#1c2448', sh=0)
             + ''.join(f'<circle cx="{1170 + (k * 37) % 170}" cy="{136 + (k * 23) % 60}" r="2" fill="#fff" class="tw" style="{delay(-k * 0.3)}"/>' for k in range(9))
             + G(C(1250, 146, 30, 'url(#halo)', sh=0) + P(star(1250, 146, 17, 7), GOLD, sh=0), 'pulse')
             + G(''.join(f'<rect x="1249" y="{120}" width="2.4" height="16" fill="{GOLD}" opacity=".8" transform="rotate({k * 45} 1250 146)"/>' for k in range(8)), 'spinr')
             + P('M1180 272 L1180 214 L1250 176 L1320 214 L1320 272Z', '#8a5a34', sh=5) + P('M1170 218 L1250 172 L1330 218 L1330 206 L1250 160 L1170 206Z', '#5a3420', sh=4)
             + R(1196, 222, 108, 50, '#3a2214', sh=0) + C(1250, 250, 26, 'url(#halo)', sh=0, cls='glow')
             + P('M1226 262 L1274 262 L1266 248 L1234 248Z', '#c48a44', sh=2) + E(1250, 246, 14, 7, CREAM, sh=0)
             + E(1212, 254, 14, 12, '#8a6a52', sh=2) + P('M1200 246 l-6 -10 l10 4Z', '#8a6a52', sh=0)
             + E(1290, 252, 12, 12, '#a0a0a8', sh=2) + P('M1296 240 l4 -16 l4 16Z M1286 240 l2 -16 l6 15Z', '#a0a0a8', sh=0)
             + P('M1160 128 L1186 128 L1164 272 L1154 272Z', '#ffffff', sh=0).replace('fill="#ffffff"', 'fill="#ffffff" opacity=".12"'))
    b.append(frame(1140, 110, 220, 180, tarlo, '#1c2448'))
    # 4) ajándékhozók tablója (92%, 42%)
    tiles = [
        (RED, P(star(1446, 296, 15, 6), GOLD, sh=0) + C(1446, 312, 6, CREAM, sh=0)),                                                   # Jézuska: angyalka-csillag
        (GREEN, f'<path d="M1494 318 L1528 278" stroke="#7a4a22" stroke-width="5"/>' + P('M1488 314 l14 -4 l-6 16 l-14 4Z', GOLD, sh=0)),  # Befana: seprű
        ('#3a6aa0', ''.join(P(f'M{x} 384 l4 -12 l4 8 l4 -8 l4 8 l4 -8 l4 12Z', GOLD, sh=0) for x in (1424, 1436, 1450))),               # királyok: korona
        (GOLD2, P('M1500 392 L1512 356 L1524 392Z', RED, sh=0) + R(1504, 366, 16, 3, GOLD, sh=0)),                                         # Sinterklaas: püspöksüveg
        ('#7a4a7a', snowflake(1446, 448, 16)),                                                                                                # Ded Moroz: hópehely
        ('#4a6a3a', P('M1492 464 Q1510 428 1532 440 L1524 464Z', RED, sh=0) + C(1534, 440, 5, CREAM, sh=0) + R(1488, 462, 40, 8, CREAM, rx=4, sh=0)),  # Santa: sapka
    ]
    tab = ''
    for k, (col, icon) in enumerate(tiles):
        x, y = 1418 + (k % 2) * 66, 272 + (k // 2) * 76
        tab += G(R(x, y, 56, 64, col, rx=6, sh=4) + icon, 'bob', style=delay(-k * 0.45))
    b.append(frame(1400, 250, 160, 260, tab, '#f0e2c0'))
    # 5) kiállítási pult drapériával
    b.append(R(250, 500, 1100, 18, '#7a4a28', rx=4, sh=6))
    b.append(P('M262 518 H1338 V594 ' + ' '.join(f'Q{x - 22} 618 {x - 44} 594' for x in range(1338, 262, -44)) + ' Z', RED2, sh=6))
    b.append(f'<path d="M262 524 H1338" stroke="{GOLD}" stroke-width="4"/>')
    # 6) vitrinek a pulton
    for cx, lab in ((576, 'XIX. SZ.'), (1024, 'NAPTÁRAK')):
        b.append(R(cx - 86, 488, 172, 14, '#4a2a18', rx=3, sh=4))
        b.append(R(cx - 80, 400, 160, 90, '#bfe0ea', rx=4, sh=6).replace('fill="#bfe0ea"', 'fill="#bfe0ea" opacity=".55"', 1))
        b.append(R(cx - 60, 532, 120, 30, CREAM, rx=4, sh=3) + T(cx, 553, lab, 15, INK))
    # XIX. század: adventi koszorú lobogó gyertyákkal, kotta, képeslap
    cx = 576
    b.append(P(f'M{cx + 22} 486 L{cx + 30} 420 L{cx + 72} 426 L{cx + 64} 490Z', CREAM, sh=3) + ''.join(f'<path d="M{cx + 34} {436 + i * 10} h30" stroke="#7a6a5a" stroke-width="1.6"/>' for i in range(5))
             + ''.join(C(cx + 40 + i * 8, 438 + (i % 3) * 10, 3, INK, sh=0) for i in range(3)))
    b.append(R(cx - 74, 420, 40, 30, '#f4e7c8', rx=2, sh=2, transform=f'rotate(-8 {cx - 54} 435)') + R(cx - 70, 424, 32, 14, '#c86a4a', sh=0, transform=f'rotate(-8 {cx - 54} 435)'))
    b.append(E(cx - 18, 478, 40, 11, GREEN2, sh=3) + E(cx - 18, 474, 34, 8, GREEN3, sh=0) + ''.join(C(cx - 46 + k * 18, 476 + (k % 2) * 3, 3.4, RED, sh=0) for k in range(4)))
    for k, (dx, hgt) in enumerate(((-44, 28), (-26, 34), (-8, 30), (10, 24))):
        x0 = cx + dx
        b.append(R(x0 - 4, 472 - hgt, 8, hgt, ['#7a3a8a', '#7a3a8a', '#e07aa0', '#7a3a8a'][k], rx=2, sh=0))
        b.append(f'<g class="flame" style="{delay(-k * 0.13)}"><ellipse cx="{x0}" cy="{466 - hgt}" rx="5" ry="9" fill="#ffd45a"/><ellipse cx="{x0}" cy="{469 - hgt}" rx="2.4" ry="4" fill="#fff6c8"/></g>')
    # naptárak: letépős naptár lapozással és forgó naptárkerék (Julián/Gergely)
    cx = 1024
    b.append(R(cx - 66, 412, 64, 74, CREAM, rx=4, sh=4) + R(cx - 66, 412, 64, 18, RED, rx=4, sh=0) + T(cx - 34, 426, 'XII', 12, CREAM) + T(cx - 34, 470, '25', 30, INK))
    b.append(G(R(cx - 66, 430, 64, 56, '#fbf3e0', rx=2, sh=0) + T(cx - 34, 470, '24', 30, '#6a5a4a'), 'flip'))
    wheel_c = (cx + 40, 446)
    b.append(C(*wheel_c, 36, '#e7d6aa', sh=4))
    b.append(G(C(*wheel_c, 33, '#e7d6aa', sh=0) + ''.join(f'<rect x="{wheel_c[0] - 1}" y="{wheel_c[1] - 33}" width="2" height="7" fill="{INK}" transform="rotate({k * 30} {wheel_c[0]} {wheel_c[1]})"/>' for k in range(12)), 'spin'))
    b.append(G(C(*wheel_c, 20, '#c8a24a', sh=0) + ''.join(f'<rect x="{wheel_c[0] - 1}" y="{wheel_c[1] - 20}" width="2" height="6" fill="{RED2}" transform="rotate({k * 30 + 15} {wheel_c[0]} {wheel_c[1]})"/>' for k in range(12)), 'spinr'))
    b.append(C(*wheel_c, 5, RED, sh=0))
    # 7) karácsonyfa (9%, 45%)
    b.append(P('M108 606 L180 606 L172 650 L116 650Z', RED, sh=6) + R(104, 600, 80, 12, GOLD2, rx=3, sh=0))
    b.append(R(134, 576, 20, 32, '#6a3e1e', sh=0))
    b.append(scallop_tri(144, 386, 586, 126, GREEN2) + scallop_tri(144, 300, 476, 100, GREEN) + scallop_tri(144, 226, 366, 72, GREEN3))
    for y0, hw in ((350, 54), (452, 82), (562, 112)):
        b.append(f'<path d="M{144 - hw} {y0 - 30} Q144 {y0 + 10} {144 + hw} {y0 - 42}" stroke="{GOLD}" stroke-width="5" fill="none" stroke-dasharray="2 7" stroke-linecap="round"/>')
    for k, (x, y, col) in enumerate(((118, 318, RED), (170, 346, '#3a7ad0'), (96, 430, GOLD), (150, 412, RED), (198, 448, '#3a7ad0'), (74, 548, RED), (124, 520, GOLD), (176, 540, '#9a4ad0'), (220, 566, GOLD))):
        b.append(G(f'<path d="M{x} {y - 16} V{y - 8}" stroke="{GOLD2}" stroke-width="2"/>' + C(x, y, 10, col, sh=3) + C(x - 3, y - 3, 3, '#ffffff', sh=0).replace('fill="#ffffff"', 'fill="#ffffff" opacity=".7"'), 'swing', style=delay(-k * 0.4)))
    for k, (x, y) in enumerate(((132, 280), (158, 300), (110, 380), (178, 392), (90, 498), (140, 470), (200, 506), (60, 580), (230, 586))):
        b.append(C(x, y, 4.5, ['#fff3a0', '#ff8a7a', '#9af0c0'][k % 3], sh=0, cls='tw', style=delay(-k * 0.29)))
    b.append(C(144, 222, 36, 'url(#halo)', sh=0, cls='glow') + G(P(star(144, 222, 22, 9), GOLD, sh=4), 'pulse'))
    b.append(R(30, 612, 54, 38, '#3a7ad0', rx=3, sh=5) + R(52, 612, 10, 38, GOLD, sh=0) + R(188, 618, 46, 32, '#8a4ad0', rx=3, sh=5) + R(206, 618, 8, 32, CREAM, sh=0)
             + P('M57 612 q-12 -14 -2 -14 q6 0 5 14 q-1 -14 5 -14 q10 0 -2 14Z', GOLD, sh=0))
    # 8) padló és szőnyeg
    b.append(R(0, 650, W, 182, '#8a5530', sh=0))
    b.append(''.join(R(0, y, W, 4, '#6e4224', sh=0) for y in (690, 738, 792)))
    b.append(''.join(R(x + (j % 2) * 120, y0, 4, 46, '#6e4224', sh=0) for j, y0 in enumerate((650, 694, 742, 796)) for x in range(80, W, 240)))
    b.append(E(800, 772, 640, 52, '#235c3a', sh=6) + E(800, 772, 612, 42, '#2f7a4c', sh=0) + E(800, 772, 612, 42, 'none', sh=0).replace('fill="none"', f'fill="none" stroke="{GOLD}" stroke-width="3" stroke-dasharray="14 10"'))
    # 9) pad és újságkivágás (64%, 67%)
    b.append(R(962, 616, 124, 14, '#6a3e1e', rx=4, sh=6) + R(972, 630, 10, 30, '#55301a', sh=3) + R(1066, 630, 10, 30, '#55301a', sh=3))
    b.append(G(R(988, 586, 74, 32, '#f6efdc', rx=2, sh=3, transform='rotate(-6 1025 602)') + T(1025, 600, 'NEWS', 11, INK).replace('<text', '<text transform="rotate(-6 1025 602)"')
               + ''.join(f'<path d="M{996} {604 + i * 5} h{56 - i * 6}" stroke="#8a7a6a" stroke-width="2" transform="rotate(-6 1025 602)"/>' for i in range(2)), 'flutter'))
    # 10) szereplők: Márton (22%), Lili (50%), Gyula (78%)
    b.append(toon('marton', 352, 770) + toon('lili', 800, 770) + toon('gyula', 1248, 770))
    # 11) sétáló macska elöl
    b.append(G(G(cat(True), transform='translate(0,818)'), 'walk'))
    return scene_svg('Papírkivágásos, rajzfilmes múzeumi kiállítóterem karácsonyi díszben: fényfüzér, római tabló, vándortérkép, középkori tárló betlehemmel, karácsonyfa, két vitrin, ajándékhozók tablója, pad újságkivágással, három szereplő és egy sétáló macska',
                     'VÁROSI MÚZEUM · „A KARÁCSONY TÖRTÉNETE” · MEGNYITÓ ELŐTT', ''.join(b))

# ---------------------------------------------------------------- 2. jelenet: kurátori iroda
def katalogus():
    b = [R(0, 0, W, 660, '#22344d', sh=0)]
    b.append(''.join(R(x, 0, 36, 660, '#26394f', sh=0) for x in range(30, W, 90)))
    b.append(R(0, 0, W, 660, 'url(#warm)', sh=0))
    # három ablak éjszakai égbolttal, holddal, hóeséssel és háztetőkkel
    for k in range(3):
        x = 140 + k * 480
        cid = f'win{k}'
        inner = [R(x, 80, 360, 230, 'url(#night)', sh=0)]
        if k == 1:
            inner.append(C(x + 250, 140, 34, '#fff3c4', sh=0) + C(x + 264, 130, 30, '#2a3a6a', sh=0).replace('fill="#2a3a6a"', 'fill="#1b2850"') + C(x + 250, 140, 60, 'url(#halo)', sh=0, cls='glow'))
        inner.append(''.join(f'<circle cx="{x + 20 + (j * 53) % 330}" cy="{96 + (j * 29) % 90}" r="2" fill="#fff" class="tw" style="{delay(-j * 0.27)}"/>' for j in range(10)))
        roofs = f'M{x} 310 V{262} L{x + 40} 236 L{x + 80} 262 V250 H{x + 130} V228 L{x + 170} 206 L{x + 210} 228 V258 H{x + 260} V240 L{x + 300} 220 L{x + 360} 246 V310Z'
        inner.append(P(roofs, '#141c33', sh=0) + ''.join(R(x + dx, 270 + (dx % 3) * 6, 12, 14, '#ffd76a', sh=0, cls='tw', style=delay(-dx / 40)) for dx in (20, 96, 150, 186, 236, 320)))
        flakes = ''.join(f'<circle cx="{x + 14 + (j * 41) % 340}" cy="{40 + (j * 67) % 240}" r="{2 + j % 3}" fill="#fff" opacity=".9"/>' for j in range(22))
        inner.append(G(flakes, 'snowfall', style=delay(-k * 2.3)) + G(flakes, 'snowfall', style=delay(-k * 2.3 - 3.5)))
        b.append(f'<clipPath id="{cid}"><rect x="{x}" y="80" width="360" height="230"/></clipPath>')
        b.append(R(x - 14, 66, 388, 258, '#5a3a22', rx=6, sh=8, op=.45))
        b.append(f'<g clip-path="url(#{cid})">{"".join(inner)}</g>')
        b.append(R(x + 176, 80, 8, 230, '#5a3a22', sh=0) + R(x, 191, 360, 8, '#5a3a22', sh=0))
        b.append(P(f'M{x - 24} 54 Q{x + 10} 190 {x - 10} 336 L{x - 40} 336 L{x - 40} 54Z', RED2, sh=6) + P(f'M{x + 384} 54 Q{x + 350} 190 {x + 370} 336 L{x + 400} 336 L{x + 400} 54Z', RED2, sh=6))
    b.append(R(0, 40, W, 16, '#7a4a28', rx=4, sh=5))
    # falióra lengő ingával
    b.append(R(752, 340, 96, 150, '#6a3e1e', rx=10, sh=6) + C(800, 384, 34, CREAM, sh=0) + C(800, 384, 34, 'none', sh=0).replace('fill="none"', f'fill="none" stroke="{GOLD2}" stroke-width="4"')
             + f'<path d="M800 384 V362 M800 384 L816 392" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>' + C(800, 384, 4, RED, sh=0)
             + R(770, 422, 60, 62, '#3e2412', rx=6, sh=0) + G(f'<path d="M800 424 V470" stroke="{GOLD2}" stroke-width="3"/>' + C(800, 472, 10, GOLD, sh=0), 'pend'))
    # padló, szőnyeg
    b.append(R(0, 650, W, 182, '#6e4a2e', sh=0) + ''.join(R(0, y, W, 4, '#573a22', sh=0) for y in (700, 760)))
    b.append(E(380, 790, 300, 34, RED2, sh=5) + E(380, 790, 280, 26, RED, sh=0))
    # íróasztal
    b.append(P('M150 520 L1450 520 L1520 600 L80 600Z', '#8a5a34', sh=8, op=.45) + R(80, 600, 1440, 20, '#6a3e1e', sh=4) + R(120, 620, 40, 140, '#5a3420', sh=5) + R(1440, 620, 40, 140, '#5a3420', sh=5))
    # asztali lámpa fénykúppal
    b.append(P('M150 520 L310 520 L250 300 L210 300Z', 'url(#cone)', sh=0, cls='glow'))
    b.append(R(196, 506, 70, 14, '#3a4a5a', rx=6, sh=4) + f'<path d="M230 508 L214 370 L246 314" stroke="#3a4a5a" stroke-width="8" fill="none" stroke-linecap="round"/>' + P('M226 290 L286 314 L256 340 L206 320Z', '#2f7a4c', sh=4))
    # katalóguslapok
    for k, lab in enumerate(['KATALÓGUS', '336', '1223', '1818', '1843']):
        x, y, rot = 330 + k * 200, 528 + (k % 2) * 12, (k - 2) * 3
        b.append(R(x - 80, y - 54, 160, 100, '#f8f0dc', rx=3, sh=5, transform=f'rotate({rot} {x} {y})'))
        b.append(f'<g transform="rotate({rot} {x} {y})">' + T(x, y - 28, lab, 16 if k else 13, RED2) + ''.join(f'<path d="M{x - 58} {y - 12 + i * 12} h{116 - (i % 2) * 30}" stroke="#9a8a7a" stroke-width="3"/>' for i in range(4)) + '</g>')
    # sikló nagyító
    b.append(G(C(1180, 520, 38, 'none', sh=6).replace('fill="none"', f'fill="#ffffff" fill-opacity=".22" stroke="{GOLD2}" stroke-width="9"') + f'<path d="M1208 548 L1250 590" stroke="#4a2a16" stroke-width="16" stroke-linecap="round"/>', 'glide'))
    # bögre gőzzel, kis fenyő
    b.append(R(1380, 470, 48, 56, CREAM, rx=6, sh=5) + R(1380, 486, 48, 10, RED, sh=0) + f'<path d="M1428 484 q22 4 0 28" stroke="{CREAM}" stroke-width="8" fill="none"/>')
    b.append(''.join(G(f'<path d="M{1394 + i * 10} 462 q-10 -16 0 -30" stroke="#ffffff" stroke-width="5" fill="none" stroke-linecap="round" opacity=".8"/>', 'steam', style=delay(-i * 0.9)) for i in range(3)))
    b.append(scallop_tri(1530, 560, 660, 52, GREEN2, 4) + scallop_tri(1530, 500, 600, 40, GREEN, 3) + P(star(1530, 496, 14, 6), GOLD, sh=3, cls='pulse')
             + ''.join(C(1530 + dx, y, 4, ['#fff3a0', '#ff8a7a'][i % 2], sh=0, cls='tw', style=delay(-i * 0.4)) for i, (dx, y) in enumerate(((-16, 590), (14, 580), (-30, 640), (24, 632), (0, 612)))))
    # alvó macska a szőnyegen
    b.append(G(cat(False), transform='translate(380,794)'))
    return scene_svg('Papírkivágásos, rajzfilmes kurátori iroda téli éjszakán: hóesés az ablakokban, hold, lengő ingájú óra, íróasztalon a katalógus öt kinyomtatott lapja, nagyító, gőzölgő bögre, lámpa és alvó macska',
                     'A KURÁTOR IRODÁJA · A KATALÓGUS VÉGSŐ ELLENŐRZÉSE', ''.join(b))

# ---------------------------------------------------------------- 3. jelenet: adventi vásár
def hut(x, w, roof, wall, top=250, base=640):
    """Faház-stand: falapok, cakkos tető, pult."""
    g = R(x, top + 40, w, base - top - 40, wall, rx=4, sh=8, op=.45)
    g += ''.join(f'<path d="M{x + k} {top + 44} V{base}" stroke="#00000022" stroke-width="3"/>' for k in range(18, w, 22))
    g += P(f'M{x - 26} {top + 52} L{x + w / 2} {top - 26} L{x + w + 26} {top + 52}Z', roof, sh=6, op=.45)
    g += P(f'M{x - 26} {top + 52} ' + ' '.join(f'L{x - 26 + (k + 0.5) * (w + 52) / 8:.0f} {top + 70} L{x - 26 + (k + 1) * (w + 52) / 8:.0f} {top + 52}' for k in range(8)) + 'Z', CREAM, sh=0)
    g += P(f'M{x - 18} {top + 50} L{x + w / 2} {top - 16}', 'none', sh=0).replace('fill="none"', f'fill="none" stroke="{CREAM}" stroke-width="7" stroke-linecap="round"')
    g += P(f'M{x + w / 2} {top - 16} L{x + w + 18} {top + 50}', 'none', sh=0).replace('fill="none"', f'fill="none" stroke="{CREAM}" stroke-width="7" stroke-linecap="round"')
    g += R(x - 10, base - 120, w + 20, 18, '#6a3e1e', rx=4, sh=5)
    return g

def bulbs(x0, x1, y0, sag=16, n=None, phase=0):
    n = n or int((x1 - x0) / 34)
    out = f'<path d="M{x0} {y0} Q{(x0 + x1) / 2} {y0 + sag * 2} {x1} {y0}" stroke="#20120c" stroke-width="2" fill="none"/>'
    for i in range(1, n):
        t = i / n
        x = x0 + (x1 - x0) * t
        y = y0 + sag * 4 * t * (1 - t) + 6
        col = ['#ffd75a', '#ff6b5a', '#7fe0a0', '#7ac6ff'][(i + phase) % 4]
        out += f'<g class="tw" style="{delay(-((i + phase) * 0.37) % 1.8)}"><circle cx="{x:.0f}" cy="{y:.0f}" r="11" fill="url(#halo)"/><ellipse cx="{x:.0f}" cy="{y:.0f}" rx="4.5" ry="7" fill="{col}"/></g>'
    return out

def vasar():
    b = [R(0, 0, W, 660, 'url(#night)', sh=0)]
    b.append(''.join(f'<circle cx="{(k * 137) % W}" cy="{20 + (k * 53) % 200}" r="{1.6 + k % 2}" fill="#fff" class="tw" style="{delay(-k * 0.23)}"/>' for k in range(26)))
    b.append(C(1380, 92, 40, '#fff3c4', sh=0) + C(1396, 80, 36, '#0f1838', sh=0) + C(1380, 92, 80, 'url(#halo)', sh=0, cls='glow'))
    # háztetők és a múzeum homlokzata
    roofs = 'M0 470 V330 L60 290 L120 330 V300 H210 V270 L270 230 L330 270 V320 H400 V290 L450 260 L500 290 V340 H1100 V290 L1150 256 L1200 290 V320 H1280 V262 L1340 224 L1400 262 V300 H1490 V276 L1545 244 L1600 276 V470Z'
    b.append(P(roofs, '#141c33', sh=0) + ''.join(R(x, y, 14, 18, '#ffd76a', sh=0, cls='tw', style=delay(-x / 97)) for x, y in ((40, 360), (90, 350), (240, 300), (300, 320), (440, 330), (1140, 330), (1180, 350), (1320, 300), (1370, 330), (1520, 320), (1560, 340))))
    b.append(P('M470 470 V250 L800 150 L1130 250 V470Z', '#3a2a4a', sh=0) + P('M500 250 L800 168 L1100 250Z', '#4a3658', sh=0)
             + ''.join(R(x, 262, 26, 200, '#56406a', rx=4, sh=0) for x in range(520, 1090, 70)))
    # a téren
    b.append(R(0, 600, W, 232, '#cfd8e6', sh=0) + ''.join(R(0, y, W, 3, '#b8c3d6', sh=0) for y in (640, 690, 750, 810)))
    b.append(''.join(R(x + (j % 2) * 60, y0, 3, 46, '#b8c3d6', sh=0) for j, y0 in enumerate((642, 692, 752)) for x in range(40, W, 120)))
    # középen nagy karácsonyfa és betlehem
    b.append(R(788, 560, 24, 60, '#5a3420', sh=4))
    b.append(scallop_tri(800, 420, 600, 150, GREEN2, 7) + scallop_tri(800, 330, 500, 118, GREEN, 6) + scallop_tri(800, 248, 400, 86, GREEN3, 5))
    for k, (x, y) in enumerate(((760, 330), (840, 360), (730, 440), (800, 420), (870, 450), (700, 540), (780, 520), (850, 540), (910, 560), (760, 580))):
        b.append(C(x, y, 5, ['#fff3a0', '#ff8a7a', '#9af0c0'][k % 3], sh=0, cls='tw', style=delay(-k * 0.31)))
    b.append(C(800, 244, 40, 'url(#halo)', sh=0, cls='glow') + G(P(star(800, 244, 24, 10), GOLD, sh=4), 'pulse'))
    # fénykapu a plakáttal (50%, 13%)
    b.append(P('M600 640 V230 Q800 20 1000 230 V640', 'none', sh=0).replace('fill="none"', f'fill="none" stroke="#3a2414" stroke-width="26"'))
    b.append(bulbs(600, 800, 232, -70, 9) + bulbs(800, 1000, 232, -70, 9, 2))
    europe = ('M690 170 C700 140 730 120 760 126 C780 100 820 96 850 108 C880 98 910 118 912 140 C930 160 916 182 890 186 '
              'C860 200 830 196 800 190 C770 204 730 200 712 190 C694 194 684 186 690 170Z')
    poster = (R(672, 84, 256, 122, '#8fc3d8', sh=0) + P(europe, '#f1e3b0', sh=4)
              + ''.join(f'<circle cx="{x}" cy="{y}" r="8" fill="none" stroke="{RED}" stroke-width="3" class="ring" style="{delay(-k * 0.5)}"/>' + C(x, y, 6, RED, sh=2)
                        for k, (x, y) in enumerate(((760, 140), (830, 118), (800, 176), (720, 172), (870, 160)))))
    b.append(frame(656, 68, 288, 154, poster, '#8fc3d8'))
    b.append(R(700, 34, 200, 34, RED2, rx=6, sh=4) + T(800, 58, 'ADVENTI VÁSÁR', 18, CREAM, ls=3))
    # krónika-tábla (8,5%, 40%)
    b.append(R(128, 400, 16, 240, '#5a3420', sh=5))
    b.append(R(52, 290, 168, 140, '#8a5a34', rx=8, sh=7, op=.45) + R(62, 300, 148, 120, '#a87444', rx=5, sh=0) + T(136, 324, 'KRÓNIKA', 17, CREAM, ls=2))
    b.append(''.join(T(136, 350 + i * 22, yr, 16, '#3a2414') for i, yr in enumerate(('1310 · 1434', '1570 · 1678', '1908 · 2011'))))
    b.append(G(snowflake(64, 296, 14), 'spin'))
    # néprajzi sátor (29%, 36%)
    b.append(hut(360, 210, RED2, '#7a4a2a', top=250))
    b.append(R(380, 330, 170, 120, CREAM, rx=4, sh=3) + T(465, 352, 'NÉPRAJZ', 15, RED2, ls=2))
    b.append(f'<path d="M400 430 Q412 392 430 370" stroke="#5a3420" stroke-width="4" fill="none"/>' + ''.join(C(x, y, 6, '#f6c8d8', sh=0, cls='pulse', style=delay(-k * 0.4)) for k, (x, y) in enumerate(((418, 392), (428, 376), (408, 410)))))
    b.append(R(458, 390, 34, 8, '#8a5a34', sh=2) + R(460, 398, 6, 34, '#8a5a34', sh=0) + R(484, 398, 6, 34, '#8a5a34', sh=0))
    b.append(P(star(522, 392, 18, 8), GOLD, sh=3, cls='pulse') + R(519, 410, 6, 26, '#5a3420', sh=0))
    # sütöde stand (71%, 36%)
    b.append(hut(1030, 212, GREEN2, '#6a3e22', top=250))
    for k, x in enumerate(range(1056, 1230, 34)):
        b.append(G(f'<path d="M{x} 322 V338" stroke="{RED}" stroke-width="2"/>' + P(f'M{x} 366 C{x - 18} 354 {x - 16} 338 {x - 6} 338 C{x - 2} 338 {x} 342 {x} 344 C{x} 342 {x + 2} 338 {x + 6} 338 C{x + 16} 338 {x + 18} 354 {x} 366Z', '#a8642c', sh=2)
                   + f'<path d="M{x - 8} 350 q8 7 16 0" stroke="#fff3e0" stroke-width="2.4" fill="none"/>', 'swing', style=delay(-k * 0.5)))
    b.append(''.join(E(x, 512, 30, 13, '#e8c48a', sh=3) + E(x, 508, 26, 6, '#fff8ec', sh=0) for x in (1080, 1150)))
    b.append(R(1196, 488, 30, 34, RED, rx=5, sh=3) + ''.join(G(f'<path d="M{1204 + i * 8} 484 q-7 -12 0 -24" stroke="#ffffff" stroke-width="4" fill="none" stroke-linecap="round" opacity=".8"/>', 'steam', style=delay(-i * 0.9)) for i in range(2)))
    b.append(R(1070, 420, 140, 34, CREAM, rx=4, sh=3) + T(1140, 444, 'SÜTÖDE', 16, GREEN2, ls=2))
    # testvérvárosok sátra (91,5%, 40%)
    b.append(hut(1380, 196, '#2f5a8a', '#7a5a3a', top=280))
    flags = [('#3a6aa0', P('M0 0 h40 v26 h-40Z', '#3a6aa0', sh=0) + R(10, 0, 7, 26, '#f2c94c', sh=0) + R(0, 10, 40, 7, '#f2c94c', sh=0)),
             ('#f2c94c', R(0, 0, 40, 26, '#f2c94c', sh=0) + ''.join(R(0, 3 + i * 6, 40, 3, '#c8343a', sh=0) for i in range(4))),
             ('', R(0, 0, 14, 26, '#2f8a4a', sh=0) + R(13, 0, 14, 26, '#f6f2e8', sh=0) + R(26, 0, 14, 26, '#c8343a', sh=0)),
             ('', R(0, 0, 40, 9, '#1a1a1a', sh=0) + R(0, 9, 40, 9, '#c8343a', sh=0) + R(0, 18, 40, 8, '#f2c94c', sh=0))]
    for k, (_, fl) in enumerate(flags):
        x = 1394 + k * 44
        b.append(f'<path d="M{x} 370 V420" stroke="#4a2a16" stroke-width="3"/>' + G(G(fl, transform=f'translate({x},370)'), 'flutter', style=delay(-k * 0.35)))
    b.append(R(1394, 446, 168, 34, CREAM, rx=4, sh=3) + T(1478, 469, 'TESTVÉRVÁROSOK', 13, '#2f5a8a', ls=1))
    # szereplők: Klára (20,5%), Anna (50%), Bence (79,5%)
    b.append(toon('klara', 328, 770) + toon('anna', 800, 770) + toon('bence', 1272, 770))
    # hóesés az egész képen
    flakes = ''.join(f'<circle cx="{(j * 97) % W}" cy="{(j * 61) % 620}" r="{2 + j % 3}" fill="#fff" opacity=".85"/>' for j in range(46))
    b.append(G(flakes, 'snowfall') + G(flakes, 'snowfall', style=delay(-3.5)))
    return scene_svg('Papírkivágásos, rajzfilmes adventi vásár a múzeum előtti téren: éjszakai égbolt, fénykapu Európa-térképes plakáttal, krónikatábla, néprajzi sátor, sütöde mézeskalács-szívekkel, testvérvárosok sátra zászlókkal, nagy karácsonyfa, hóesés és három szereplő',
                     'A MÚZEUM ELŐTTI TÉR · ADVENTI VÁSÁR', ''.join(b))

# ---------------------------------------------------------------- portrék
NAMES = {'eva': 'Dr. Kovács Éva', 'marton': 'Fekete Márton', 'lili': 'Szabó Lili', 'gyula': 'Horváth Gyula',
         'klara': 'Molnár Klára', 'anna': 'Kiss Anna', 'bence': 'Tóth Bence'}
BG = {'eva': '#6a2534', 'marton': '#2f5a7a', 'lili': '#2f6a4c', 'gyula': '#7a5a2a', 'klara': '#1f3a62', 'anna': '#7a3a24', 'bence': '#3a5a2a'}

def portrait(key):
    o = CAST[key]
    coat = o.get('dress') or o.get('coat')
    body = (P('M-92 130 Q-88 40 -40 28 L40 28 Q88 40 92 130Z', coat, sh=4) + P('M-18 26 L0 56 L18 26Z', o.get('shirt') or CREAM, sh=0)
            + R(-12, 4, 24, 28, SKIN2, rx=6, sh=0))
    if o.get('apron'): body += P('M-42 60 L42 60 L48 130 L-48 130Z', o['apron'], sh=3)
    if o.get('tie'): body += P('M-6 32 L6 32 L9 80 L0 92 L-9 80Z', o['tie'], sh=0)
    if o.get('lanyard'): body += f'<path d="M-28 30 L0 90 L28 30" stroke="{RED}" stroke-width="5" fill="none"/>' + R(-16, 86, 32, 22, CREAM, rx=4, sh=2)
    if o.get('scarf'): body += R(-34, 18, 68, 22, o['scarf'], rx=10, sh=3) + R(8, 30, 18, 50, o['scarf'], rx=6, sh=3)
    if o.get('pearls'): body += ''.join(f'<circle cx="{-26 + i * 8.6}" cy="{36 + (3 - abs(i - 3)) * 2.4}" r="3.6" fill="#fff8ec" stroke="#cbbfa8" stroke-width=".8"/>' for i in range(7))
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 240" role="img" aria-label="{NAMES[key]} portréja"><title>{NAMES[key]} portréja</title>'
           f'<defs>{DEFS}<clipPath id="pc"><rect width="240" height="240" rx="24"/></clipPath></defs><style id="anim">{ANIM_CSS}</style>'
           f'<g clip-path="url(#pc)"><rect width="240" height="240" fill="{BG[key]}"/>'
           + ''.join(f'<circle cx="{(k * 53) % 240}" cy="{(k * 37) % 120 + 10}" r="{2 + k % 2}" fill="#fff" opacity=".35"/>' for k in range(10))
           + C(120, 132, 92, CREAM, sh=6, op=.4)
           + G(body + G(face(o, 1.18), transform='translate(0,-56)'), transform='translate(120,150)')
           + '<rect width="240" height="240" fill="url(#fiber)"/></g>'
           + f'<rect x="3" y="3" width="234" height="234" rx="22" fill="none" stroke="{GOLD}" stroke-width="6"/></svg>')
    open(os.path.join(OUT, 'portraits', f'{key}.svg'), 'w', encoding='utf-8').write(make_still(svg))  # a portrék mozdulatlanok

if __name__ == '__main__':
    os.makedirs(os.path.join(OUT, 'scenes'), exist_ok=True)
    # Ha a jelenethez generált háttérkép tartozik (<név>-bg.webp), a réteget a make_photo_overlay.py készíti; ilyenkor itt kimarad.
    for name, fn in (('kiallitas', kiallitas), ('katalogus', katalogus), ('vasar', vasar)):
        if os.path.exists(os.path.join(OUT, 'scenes', f'{name}-bg.webp')):
            continue
        save(os.path.join(OUT, 'scenes', f'{name}.svg'), fn())
    for k in CAST:
        portrait(k)
    print('kész')
