"""Fényhatás- és felirat-réteg a generált (Gemini / Nano Banana) jelenetképek fölé.
A háttérkép (src/assets/scenes/<jelenet>-bg.webp) egyszer kerül a játékba; e fölé kerül ez az átlátszó SVG-réteg:
pislákoló égők, gyertyaláng, ragyogó csillagok, hóesés az ablakokban, gőz, valamint az alsó felirati szalag.
A fényforrások helyét a scripts/data/photo_spots.json adja (a képről automatikusan kikeresve, 1600×900 koordinátákban).
Futtatás: python3 scripts/make_photo_overlay.py  → src/assets/scenes/{kiallitas,katalogus}.svg (+ .still.svg)
Utána a nyelvi változatokhoz: content_en.py, content_de.py, content_it.py."""
import json, os
from make_papercut import ANIM_CSS, CREAM, INK, RED, W, H, delay, make_still

ROOT = os.path.join(os.path.dirname(__file__), '..')
SPOTS = json.load(open(os.path.join(ROOT, 'scripts', 'data', 'photo_spots.json'), encoding='utf-8'))

EXTRA_CSS = '''
.rise { transform-box: fill-box; animation: rise 9s linear infinite; }
@keyframes rise { 0% { transform: translateY(40px); opacity: 0 } 15% { opacity: .9 } 85% { opacity: .7 } 100% { transform: translateY(-260px); opacity: 0 } }
.softpulse { transform-box: fill-box; transform-origin: 50% 50%; animation: softpulse 3.4s ease-in-out infinite; }
@keyframes softpulse { 0%,100% { transform: scale(.9); opacity: .55 } 50% { transform: scale(1.15); opacity: 1 } }
.drift { transform-box: fill-box; animation: drift 7s linear infinite; }
@keyframes drift { 0% { transform: translate(0, -420px) } 100% { transform: translate(18px, 420px) } }
.wisp { transform-box: fill-box; animation: wisp 3.6s ease-out infinite; }
@keyframes wisp { 0% { transform: translate(0, 0) scale(.8); opacity: 0 } 25% { opacity: .55 } 100% { transform: translate(-10px, -80px) scale(1.4); opacity: 0 } }
'''

DEFS = '''
<radialGradient id="bulb" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#fff6cf" stop-opacity=".95"/><stop offset=".35" stop-color="#ffd77a" stop-opacity=".55"/><stop offset="1" stop-color="#ffb84a" stop-opacity="0"/></radialGradient>
<radialGradient id="flamegl" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#fff3c0" stop-opacity=".9"/><stop offset="1" stop-color="#ff9a3a" stop-opacity="0"/></radialGradient>
<radialGradient id="cool" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#f4f8ff" stop-opacity=".75"/><stop offset="1" stop-color="#bcd2ff" stop-opacity="0"/></radialGradient>
<radialGradient id="lampgl" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#fff1b8" stop-opacity=".45"/><stop offset="1" stop-color="#ffd27a" stop-opacity="0"/></radialGradient>
'''

def caption_band(text):
    zig = ' '.join(f'L{x + 10} 846 L{x + 20} 832' for x in range(0, W, 20))
    return (f'<rect x="0" y="832" width="{W}" height="68" fill="{CREAM}"/>'
            f'<path d="M0 832 {zig} V830 H0Z" fill="{RED}"/>'
            f'<rect width="{W}" height="{H}" fill="none" stroke="{INK}" stroke-width="10"/>'
            f'<text x="{W/2}" y="884" font-family="Georgia, \'Times New Roman\', serif" font-size="30" fill="{INK}" text-anchor="middle" letter-spacing="6">{text}</text>')

def overlay(title, caption, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="{title}"><title>{title}</title>'
            f'<defs>{DEFS}</defs><style id="anim">{ANIM_CSS}{EXTRA_CSS}</style>{body}{caption_band(caption)}</svg>')

def bulbs(points, r, period_shift=0.37):
    return ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#bulb)" class="tw" style="{delay(-((i * period_shift) % 1.8))}"/>' for i, (x, y) in enumerate(points))

def glow(x, y, r, grad='bulb', cls='softpulse', d=0):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#{grad})" class="{cls}" style="{delay(d)}"/>'

def kiallitas():
    b = [bulbs(SPOTS['top'], 13), bulbs(SPOTS['tree'], 10, 0.53)]
    # gyertyalángok a XIX. századi vitrinben
    b.append(''.join(f'<ellipse cx="{x}" cy="{y}" rx="9" ry="14" fill="url(#flamegl)" class="flame" style="{delay(-i * 0.17)}"/>' for i, (x, y) in enumerate(SPOTS['cand'])))
    # csillagok és a római napkorong
    b.append(glow(177, 251, 46, d=0) + glow(1155, 261, 40, d=-1.1) + glow(500, 261, 50, d=-2.0))
    # lassan felszálló aranyszikrák a teremben
    for i, (x, y) in enumerate(((260, 560), (420, 640), (640, 520), (760, 700), (980, 600), (1100, 520), (1320, 640), (1460, 560), (180, 700), (880, 470))):
        b.append(f'<circle cx="{x}" cy="{y}" r="{2.4 + (i % 3) * 0.8}" fill="#ffe7a0" class="rise" style="{delay(-i * 0.9)}"/>')
    return overlay('Karácsonyi díszbe öltöztetett múzeumi kiállítóterem: fényfüzér, római tabló, vándortérkép, középkori tárló betlehemmel, karácsonyfa, két vitrin, ajándékhozók tablója, pad újsággal és három szereplő',
                   'VÁROSI MÚZEUM · „A KARÁCSONY TÖRTÉNETE” · MEGNYITÓ ELŐTT', ''.join(b))

def katalogus():
    b = []
    # hóesés a három ablakban (az üvegfelületre vágva)
    for k, (x0, x1) in enumerate(((211, 401), (699, 901), (1196, 1391))):
        flakes = ''.join(f'<circle cx="{x0 + 8 + (j * 37) % (x1 - x0 - 16)}" cy="{140 + (j * 53) % 370}" r="{1.6 + (j % 3) * 0.9}" fill="#ffffff" opacity=".85"/>' for j in range(26))
        b.append(f'<clipPath id="w{k}"><rect x="{x0}" y="150" width="{x1 - x0}" height="366"/></clipPath>'
                 f'<g clip-path="url(#w{k})"><g class="drift" style="{delay(-k * 2.1)}">{flakes}</g><g class="drift" style="{delay(-k * 2.1 - 3.5)}">{flakes}</g></g>')
    b.append(glow(842, 180, 70, 'cool', d=0))                       # hold
    b.append(glow(552, 500, 130, 'lampgl', 'glow', d=0))              # lámpafény az asztalon
    b.append(''.join(f'<ellipse cx="{1034 + i * 6}" cy="{540}" rx="9" ry="16" fill="#ffffff" opacity=".5" class="wisp" style="{delay(-i * 1.2)}"/>' for i in range(3)))  # gőz
    b.append(bulbs(SPOTS['ktree'], 9, 0.47) + glow(1466, 317, 34, d=-0.8))  # fenyő
    return overlay('A kurátor irodája téli éjszakán: hóesés az ablakokban, hold, falióra, íróasztalon a katalógus lapjai, nagyító, zöld lámpa, gőzölgő bögre, kis karácsonyfa és alvó macska',
                   'A KURÁTOR IRODÁJA · A KATALÓGUS VÉGSŐ ELLENŐRZÉSE', ''.join(b))

def vasar():
    Y = lambda y: round((y - 44) * 0.972)  # a háttérkép felső 44 px-e levágva, 832 px magasra igazítva
    b = [bulbs(SPOTS['vasar'], 11, 0.41)]
    b.append(glow(150, Y(195), 40, 'lampgl', d=0) + glow(665, Y(440), 26, 'lampgl', d=-0.7) + glow(955, Y(440), 26, 'lampgl', d=-1.4) + glow(1170, Y(415), 30, 'lampgl', d=-2.1))
    b.append(glow(800, Y(268), 34, d=-0.4))  # a karácsonyfa csúcsdísze
    b.append(''.join(f'<ellipse cx="{x}" cy="{Y(y)}" rx="7" ry="12" fill="url(#flamegl)" class="flame" style="{delay(-i * 0.21)}"/>' for i, (x, y) in enumerate(((1388, 528), (1413, 516), (1437, 536)))))
    flakes = ''.join(f'<circle cx="{(j * 97) % 1600}" cy="{(j * 61) % 840}" r="{1.5 + (j % 3) * 0.9}" fill="#ffffff" opacity=".8"/>' for j in range(70))
    b.append(f'<g class="drift">{flakes}</g><g class="drift" style="{delay(-3.5)}">{flakes}</g>')
    return overlay('Havas adventi vásár a múzeum előtti téren: fénykapu Európa-térképpel, krónikatábla, néprajzi sátor, sütöde, testvérvárosok sátra zászlókkal, karácsonyfa és három szereplő',
                   'ADVENTI VÁSÁR · A MÚZEUM ELŐTTI TÉREN', ''.join(b))

if __name__ == '__main__':
    for name, fn in (('kiallitas', kiallitas), ('katalogus', katalogus), ('vasar', vasar)):
        svg = fn()
        base = os.path.join(ROOT, 'src', 'assets', 'scenes', name)
        open(base + '.svg', 'w', encoding='utf-8').write(svg)
        open(base + '.still.svg', 'w', encoding='utf-8').write(make_still(svg))
    print('kész')
