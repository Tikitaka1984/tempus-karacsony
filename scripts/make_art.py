"""TEMPUS – A karácsony története: illusztrációk színezett nyomat modorában (a TEMPUS-sorozat stílusa).
Tusvonal, satírozás, vízfestékes színezés papíron. Futtatás: python3 scripts/make_art.py
A hotspotok helye a content/ fájlokban van (x, y %); az alakok ehhez igazodnak (talppont y≈760)."""
import math, os, random, re

ROOT = os.path.join(os.path.dirname(__file__), '..')
OUT = os.path.join(ROOT, 'src', 'assets')
W, H = 1600, 900
INK, INK2, PAPER = '#2e2014', '#6b4f33', '#efe4c8'
SKIN, SKIN_D = '#e9c4a0', '#c99a72'
RED, WHITE, GREEN = '#b3261e', '#f7f1e3', '#2f6b3a'

DEFS = f'''
  <radialGradient id="paper" cx="50%" cy="45%" r="80%"><stop offset="0" stop-color="#f6ecd3"/><stop offset="1" stop-color="#e2cfa6"/></radialGradient>
  <pattern id="hatch" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(38)"><line x1="0" y1="0" x2="0" y2="7" stroke="{INK}" stroke-width="1.3" opacity="0.5"/></pattern>
  <pattern id="hatchX" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(38)"><path d="M0 0 V7 M0 0 H7" stroke="{INK}" stroke-width="1.1" opacity="0.45"/></pattern>
  <pattern id="hatchF" width="1.6" height="1.6" patternUnits="userSpaceOnUse" patternTransform="rotate(40)"><line x1="0" y1="0" x2="0" y2="1.6" stroke="{INK}" stroke-width="0.32" opacity="0.55"/></pattern>
  <pattern id="hatchH" width="8" height="5" patternUnits="userSpaceOnUse"><line x1="0" y1="2.5" x2="8" y2="2.5" stroke="{INK}" stroke-width="1" opacity="0.35"/></pattern>
  <linearGradient id="sky" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#b9cbd0" stop-opacity="0.85"/><stop offset="1" stop-color="#efe4c8" stop-opacity="0"/></linearGradient>
  <linearGradient id="skyGrey" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#9aa3a6" stop-opacity="0.9"/><stop offset="1" stop-color="#d8d2c0" stop-opacity="0.2"/></linearGradient>
  <filter id="wobble" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.04" numOctaves="2" seed="3" result="t"/><feDisplacementMap in="SourceGraphic" in2="t" scale="2.4"/></filter>
  <filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.8" numOctaves="2" seed="9"/><feColorMatrix values="0 0 0 0 0.35  0 0 0 0 0.25  0 0 0 0 0.12  0 0 0 0.12 0"/></filter>
  <filter id="foxing" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.012" numOctaves="3" seed="21"/><feColorMatrix values="0 0 0 0 0.55  0 0 0 0 0.38  0 0 0 0 0.15  0 0 0 0.22 -0.06"/></filter>
'''

# ============================================================== ALAKOK (szemből, egység = magasság/100, talppont 0,0)
def head(o):
    """Fej (középpont 0,-90), arcszőrzet, haj, kalap."""
    g = []
    hair = o.get('hair', '#4a3423')
    female = o.get('female') or o.get('female_head')
    g.append(f'<path d="M-2.4 -84.5 L-2.6 -80.5 L2.6 -80.5 L2.4 -84.5Z" fill="{SKIN}" stroke="{INK}" stroke-width="0.35"/>')
    if female:
        g.append(f'<ellipse cx="0" cy="-91.5" rx="6.4" ry="7" fill="{hair}"/>')
    g.append(f'<ellipse cx="0" cy="-90" rx="5.2" ry="6.6" fill="{SKIN}" stroke="{INK}" stroke-width="0.4"/>')
    g.append(f'<path d="M2.4 -93 Q3.8 -88 1.8 -84.4" fill="none" stroke="{SKIN_D}" stroke-width="1.2" opacity="0.6"/>')
    # szem, szemöldök, orr, száj
    g.append(f'<circle cx="-2" cy="-91" r="0.55" fill="{INK}"/><circle cx="2" cy="-91" r="0.55" fill="{INK}"/>'
             f'<path d="M-3.2 -92.6 Q-2 -93.3 -0.9 -92.7 M0.9 -92.7 Q2 -93.3 3.2 -92.6" stroke="{INK}" stroke-width="0.35" fill="none"/>'
             f'<path d="M0.1 -90.6 L0.7 -88.2 L-0.3 -88" stroke="{INK}" stroke-width="0.3" fill="none"/>'
             f'<path d="M-1.2 -86.6 Q0 -86.1 1.2 -86.6" stroke="#8a3a2a" stroke-width="0.4" fill="none"/>')
    if o.get('glasses'):
        g.append(f'<circle cx="-2" cy="-91" r="1.4" fill="none" stroke="{INK}" stroke-width="0.3"/><circle cx="2" cy="-91" r="1.4" fill="none" stroke="{INK}" stroke-width="0.3"/><line x1="-0.6" y1="-91" x2="0.6" y2="-91" stroke="{INK}" stroke-width="0.3"/>')
    # haj
    if female:
        g.append(f'<path d="M-5.3 -91 C-5.6 -97 -2 -98.2 0 -98 C2 -98.2 5.6 -97 5.3 -91 C4.4 -94 2 -95.6 0 -95.3 C-2 -95.6 -4.4 -94 -5.3 -91Z" fill="{hair}"/>'
                 f'<path d="M0 -98 L0 -95.4" stroke="{SKIN_D}" stroke-width="0.3"/>')
    elif not o.get('bald'):
        g.append(f'<path d="M-5.3 -90.5 C-5.8 -97 -2 -98 0 -97.8 C3 -98 5.9 -96.5 5.3 -90.5 C4.8 -93.6 3 -95 0.5 -94.6 C-2 -95.4 -4.4 -94.2 -5.3 -90.5Z" fill="{hair}"/>')
    if o.get('sideburns'):
        g.append(f'<path d="M-5.2 -91 L-5 -86 L-3.8 -86.5 L-4 -91Z M5.2 -91 L5 -86 L3.8 -86.5 L4 -91Z" fill="{hair}"/>')
    if o.get('mustache'):
        g.append(f'<path d="M-3.6 -87.2 Q-1.8 -88.4 0 -87.6 Q1.8 -88.4 3.6 -87.2 Q4.6 -86.6 5.2 -87.6 Q4.4 -86 2.4 -86.6 Q1 -86.9 0 -86.7 Q-1 -86.9 -2.4 -86.6 Q-4.4 -86 -5.2 -87.6 Q-4.6 -86.6 -3.6 -87.2Z" fill="{hair}"/>')
    if o.get('beard'):
        g.append(f'<path d="M-5 -89 C-5 -84 -3 -81.4 0 -81 C3 -81.4 5 -84 5 -89 C4 -86.6 2.4 -86 0 -86 C-2.4 -86 -4 -86.6 -5 -89Z" fill="{hair}"/>')
    hat = o.get('hat')
    if hat == 'top':
        g.append(f'<ellipse cx="0" cy="-96.2" rx="8.6" ry="1.8" fill="#1e1712" stroke="{INK}" stroke-width="0.3"/>'
                 f'<path d="M-5.4 -96.4 L-6 -110 Q0 -111.4 6 -110 L5.4 -96.4Z" fill="#241b14" stroke="{INK}" stroke-width="0.35"/>'
                 f'<rect x="-5.5" y="-99.4" width="11" height="1.6" fill="#4a3a2a"/>')
    elif hat == 'kalpag':
        g.append(f'<path d="M-6.4 -95.4 L-5.8 -103.4 Q0 -105.6 5.8 -103.4 L6.4 -95.4 Q0 -96.8 -6.4 -95.4Z" fill="#3a2a1e" stroke="{INK}" stroke-width="0.35"/>'
                 + ''.join(f'<path d="M{-5.6+i*1.4:.1f} -96 l0.4 -6.6" stroke="#6b5440" stroke-width="0.35"/>' for i in range(9))
                 + f'<path d="M3.6 -103 C5 -108 8 -112 7 -116 C6 -112 4.4 -109 3.2 -104Z" fill="{WHITE}" stroke="{INK}" stroke-width="0.3"/>'
                 f'<circle cx="3.6" cy="-102.6" r="1.1" fill="#c8a24a" stroke="{INK}" stroke-width="0.25"/>')
    elif hat in ('shako', 'czapka'):
        col = o.get('hatcol', '#1e1712')
        top = f'<path d="M-6.6 -110.6 L0 -112.4 L6.6 -110.6 L0 -108.8Z" fill="{col}" stroke="{INK}" stroke-width="0.35"/>' if hat == 'czapka' else ''
        g.append(f'<path d="M-5.4 -96 L-6.2 -109.6 Q0 -110.8 6.2 -109.6 L5.4 -96Z" fill="{col}" stroke="{INK}" stroke-width="0.35"/>{top}'
                 f'<path d="M-5.6 -96.2 Q0 -94.4 5.6 -96.2 L6.4 -94.6 Q0 -92.6 -6.4 -94.6Z" fill="#141010"/>'
                 f'<line x1="-6" y1="-106.8" x2="6" y2="-106.8" stroke="#c8a24a" stroke-width="0.6"/>'
                 f'<circle cx="0" cy="-104" r="1.8" fill="{GREEN}"/><circle cx="0" cy="-104" r="1.2" fill="{WHITE}"/><circle cx="0" cy="-104" r="0.6" fill="{RED}"/>')
    elif hat == 'wide':
        g.append(f'<ellipse cx="0" cy="-95.8" rx="11" ry="2.2" fill="#2b2119" stroke="{INK}" stroke-width="0.3"/>'
                 f'<path d="M-5 -96 L-4.6 -102 Q0 -103.6 4.6 -102 L5 -96Z" fill="#2b2119" stroke="{INK}" stroke-width="0.3"/>'
                 f'<rect x="-4.8" y="-98.6" width="9.6" height="1.2" fill="#5a4a3a"/>')
    elif hat == 'cap':
        g.append(f'<path d="M-5.6 -95.4 Q-6 -100.8 0 -101.2 Q6 -100.8 5.6 -95.4Z" fill="{o.get("hatcol", "#3a3a44")}" stroke="{INK}" stroke-width="0.35"/>'
                 f'<path d="M-5.4 -95.6 Q0 -94.6 6.8 -95.2 L6.4 -94.2 Q0 -93.4 -5.4 -94.6Z" fill="#141010"/>')
    elif hat == 'bonnet':
        g.append(f'<path d="M-6.8 -86 C-8 -95 -5 -100.4 0 -100.6 C5 -100.4 8 -95 6.8 -86 C6 -90 5 -95 0 -95.4 C-5 -95 -6 -90 -6.8 -86Z" fill="{o.get("hatcol", "#e8dcc0")}" stroke="{INK}" stroke-width="0.35"/>'
                 f'<path d="M-5.4 -85.6 Q0 -83 5.4 -85.6" stroke="{o.get("ribbon", "#7a4a6a")}" stroke-width="0.7" fill="none"/>')
    elif hat == 'fedora':     # puha filckalap (1920–30-as évek)
        col = o.get('hatcol', '#3a342c')
        g.append(f'<ellipse cx="0" cy="-95.8" rx="9.8" ry="1.9" fill="{col}" stroke="{INK}" stroke-width="0.3"/>'
                 f'<path d="M-5.6 -96 L-5.2 -102.4 Q-2.6 -104.6 0 -102.6 Q2.6 -104.6 5.2 -102.4 L5.6 -96Z" fill="{col}" stroke="{INK}" stroke-width="0.3"/>'
                 f'<rect x="-5.5" y="-98.6" width="11" height="1.4" fill="#1a1612"/>')
    elif hat == 'cloche':     # harang alakú női kalap
        col = o.get('hatcol', '#5a3a4a')
        g.append(f'<path d="M-6.8 -88.6 C-7.6 -97 -4.6 -101.4 0 -101.6 C4.6 -101.4 7.6 -97 6.8 -88.6 Q0 -91.6 -6.8 -88.6Z" fill="{col}" stroke="{INK}" stroke-width="0.35"/>'
                 f'<path d="M-6.6 -93 Q0 -95.4 6.6 -93" stroke="{o.get("ribbon", "#2a1a22")}" stroke-width="1.1" fill="none"/>')
    elif hat == 'peaked':     # tányérsapka (tiszti)
        col = o.get('hatcol', '#5f5a3e')
        g.append(f'<path d="M-6.6 -97.2 Q0 -99.4 6.6 -97.2 L8.4 -101.6 Q0 -105 -8.4 -101.6Z" fill="{col}" stroke="{INK}" stroke-width="0.35"/>'
                 f'<path d="M-5.8 -96.6 Q0 -95 6.8 -96 L7.2 -94.8 Q0 -93.6 -5.6 -95.4Z" fill="#141010"/>'
                 f'<rect x="-6.4" y="-98.6" width="12.8" height="1.2" fill="#3a3a2a"/><circle cx="0" cy="-100.6" r="1" fill="#c8a24a"/>')
    elif hat == 'scarf':
        g.append(f'<path d="M-6.4 -86.6 C-7.4 -95 -4 -99.4 0 -99.6 C4 -99.4 7.4 -95 6.4 -86.6 C5.6 -91 4.6 -94.6 0 -95 C-4.6 -94.6 -5.6 -91 -6.4 -86.6Z" fill="{o.get("hatcol", "#2a2420")}" stroke="{INK}" stroke-width="0.35"/>'
                 f'<path d="M-5.6 -86 L-3 -80.6 L3 -80.6 L5.6 -86" fill="{o.get("hatcol", "#2a2420")}" stroke="{INK}" stroke-width="0.3"/>')
    return ''.join(g)

ARMS = {
    'down':  ('M-12 -79 C-16.6 -70 -16.8 -58 -16 -48 L-11.4 -48 C-11.4 -58 -10.6 -68 -8.4 -75Z', (-13.7, -46.6),
              'M12 -79 C16.6 -70 16.8 -58 16 -48 L11.4 -48 C11.4 -58 10.6 -68 8.4 -75Z', (13.7, -46.6)),
    'raise': ('M-12 -79 C-16.6 -70 -16.8 -58 -16 -48 L-11.4 -48 C-11.4 -58 -10.6 -68 -8.4 -75Z', (-13.7, -46.6),
              'M12 -79 C17 -86 19.4 -94 20.4 -101 L16.4 -101.6 C15.6 -95 13.6 -88 8.6 -76Z', (18.4, -103)),
    'hold':  ('M-12 -79 C-16.6 -70 -16.8 -58 -16 -48 L-11.4 -48 C-11.4 -58 -10.6 -68 -8.4 -75Z', (-13.7, -46.6),
              'M12 -79 C16.4 -71 16.4 -63 12.6 -59.4 L5 -61.6 L5.4 -65.2 L10 -64 C11 -67 10.6 -71 8.4 -75Z', (5, -63.2)),
    'point': ('M-12 -79 C-16.6 -70 -16.8 -58 -16 -48 L-11.4 -48 C-11.4 -58 -10.6 -68 -8.4 -75Z', (-13.7, -46.6),
              'M12 -79 C18 -73 24 -68 28.6 -65 L27 -61.2 C21.6 -64 16 -68.4 9 -73.6Z', (29.4, -62.6)),
}

def figure(x, base, h, o, facing=1):
    """Álló alak szemből. o: ruha- és arcbeállítások (lásd a szereplők listáját)."""
    u = h / 100.0
    g = []
    coat, trousers, kind = o.get('coat', '#3d4a5a'), o.get('trousers', '#6a6a70'), o.get('kind', 'frock')
    female = kind in ('dress', 'dress20')
    # lábak és csizma / cipő
    if kind != 'dress' and kind != 'dress20':
        g.append(f'<path d="M-6.4 -50 L-6.6 -3 L-1.2 -3 L-0.6 -50Z M0.6 -50 L1.2 -3 L6.6 -3 L6.4 -50Z" fill="{trousers}" stroke="{INK}" stroke-width="0.4"/>')
        if o.get('boots'):
            g.append(f'<path d="M-6.8 -22 L-6.9 -2.4 L-1 -2.4 L-1 -22 Q-4 -23.4 -6.8 -22Z M1 -22 L1 -2.4 L6.9 -2.4 L6.8 -22 Q4 -23.4 1 -22Z" fill="#1a1512" stroke="{INK}" stroke-width="0.4"/>')
        g.append(f'<path d="M-7.4 -3 L-7.6 0 L-0.4 0 L-0.8 -3Z M0.8 -3 L0.4 0 L7.6 0 L7.4 -3Z" fill="#1a1512" stroke="{INK}" stroke-width="0.35"/>')
        g.append(f'<path d="M3 -48 L4 -4" stroke="url(#hatchF)" stroke-width="3.4"/>')
    # törzs
    if kind == 'frock':        # szalonkabát, mellény, ing, nyakkendő
        g.append(f'<path d="M-12 -80 C-15 -72 -15 -61 -13 -52 L-15.4 -27 L-2 -27 L0 -56 L2 -27 L15.4 -27 L13 -52 C15 -61 15 -72 12 -80 Q0 -83 -12 -80Z" fill="{coat}" stroke="{INK}" stroke-width="0.45"/>'
                 f'<path d="M-4.6 -80.6 L0 -56 L4.6 -80.6 Q0 -82 -4.6 -80.6Z" fill="{o.get("vest", "#8a6a3a")}" stroke="{INK}" stroke-width="0.35"/>'
                 f'<path d="M-2.4 -81 L0 -73 L2.4 -81Z" fill="{WHITE}" stroke="{INK}" stroke-width="0.3"/>'
                 f'<path d="M-2.6 -80.4 Q0 -78.4 2.6 -80.4 L1.4 -77.4 L0 -78.6 L-1.4 -77.4Z" fill="{o.get("tie", "#1a1512")}"/>'
                 f'<path d="M-4.6 -80.6 L-7.4 -70 L-3 -66 M4.6 -80.6 L7.4 -70 L3 -66" stroke="{INK}" stroke-width="0.4" fill="none"/>'
                 + ''.join(f'<circle cx="0.9" cy="{-72+i*4}" r="0.45" fill="{INK}"/>' for i in range(4)))
        g.append(f'<path d="M3 -78 C8 -78 12 -74 13 -64 L14 -30 L6 -30 Z" fill="url(#hatchF)"/>')
    elif kind == 'atilla':     # zsinóros magyar zeke (díszmagyar / honvéd)
        braid = o.get('braid', '#c8a24a')
        g.append(f'<path d="M-12 -80 C-14.6 -72 -14 -60 -12.4 -48 L-12.6 -44 L12.6 -44 L12.4 -48 C14 -60 14.6 -72 12 -80 Q0 -83 -12 -80Z" fill="{coat}" stroke="{INK}" stroke-width="0.45"/>'
                 f'<path d="M-2.4 -81.2 Q0 -79.4 2.4 -81.2 L2.2 -83 Q0 -82 -2.2 -83Z" fill="{coat}" stroke="{INK}" stroke-width="0.3"/>'
                 + ''.join(f'<path d="M-7.4 {-76+i*4.2:.1f} Q0 {-74.8+i*4.2:.1f} 7.4 {-76+i*4.2:.1f}" stroke="{braid}" stroke-width="0.75" fill="none"/>'
                           f'<circle cx="-7.6" cy="{-76+i*4.2:.1f}" r="0.6" fill="{braid}"/><circle cx="7.6" cy="{-76+i*4.2:.1f}" r="0.6" fill="{braid}"/>' for i in range(7))
                 + f'<line x1="0" y1="-80" x2="0" y2="-44" stroke="{INK}" stroke-width="0.35"/>'
                 f'<path d="M-12.8 -47 L12.8 -47" stroke="{o.get("sash", braid)}" stroke-width="2"/>')
        g.append(f'<path d="M4 -79 C9 -78 12.4 -72 12.6 -60 L12.6 -45 L6 -45Z" fill="url(#hatchF)"/>')
        if o.get('mente'):     # vállra vetett mente prémszegéllyel
            m = o['mente']
            g.append(f'<path d="M-13 -81 C-19 -76 -20 -62 -18.4 -44 L-11 -44 C-12 -58 -11 -70 -6 -80Z" fill="{m}" stroke="{INK}" stroke-width="0.4"/>'
                     f'<path d="M-13 -81 C-16 -80 -18 -78 -19 -75 L-17 -74 C-15.4 -77 -13 -79 -10 -80Z" fill="#4a3a2a"/>'
                     f'<path d="M-18.6 -46 L-11.2 -46" stroke="#4a3a2a" stroke-width="2.4"/>'
                     f'<path d="M-6 -80 Q2 -82 9 -79" stroke="{braid}" stroke-width="0.6" fill="none"/>')
    elif kind == 'uniform':    # honvéd zubbony derékszíjjal, zsebekkel
        g.append(f'<path d="M-12 -80 C-14.6 -72 -14 -60 -12.6 -44 L12.6 -44 C14 -60 14.6 -72 12 -80 Q0 -83 -12 -80Z" fill="{coat}" stroke="{INK}" stroke-width="0.45"/>'
                 f'<path d="M-3 -81.4 L0 -77.6 L3 -81.4 L3.2 -83 Q0 -82 -3.2 -83Z" fill="{coat}" stroke="{INK}" stroke-width="0.3"/>'
                 f'<rect x="-9.6" y="-75" width="6" height="5" fill="none" stroke="{INK}" stroke-width="0.35"/><rect x="3.6" y="-75" width="6" height="5" fill="none" stroke="{INK}" stroke-width="0.35"/>'
                 f'<line x1="0" y1="-78" x2="0" y2="-44" stroke="{INK}" stroke-width="0.35"/>'
                 + ''.join(f'<circle cx="0.9" cy="{-74+i*6}" r="0.55" fill="#c8a24a"/>' for i in range(5))
                 + f'<rect x="-12.8" y="-53" width="25.6" height="2.6" fill="#4a3a26" stroke="{INK}" stroke-width="0.3"/><rect x="-1.4" y="-53.4" width="2.8" height="3.4" fill="#c8a24a"/>'
                 f'<path d="M-12.6 -44 L-13 -36 L13 -36 L12.6 -44Z" fill="{coat}" stroke="{INK}" stroke-width="0.4"/>')
        g.append(f'<path d="M4 -79 C9 -78 12.4 -72 12.6 -60 L12.6 -45 L6 -45Z" fill="url(#hatchF)"/>')
    elif kind == 'dress20':    # egyenes szabású, térd alá érő ruha (1920–30-as évek)
        g.append(f'<path d="M-2.4 -18 L-2.6 -3 L-0.6 -3 L-0.4 -18Z M0.4 -18 L0.6 -3 L2.6 -3 L2.4 -18Z" fill="#d9c0a0" stroke="{INK}" stroke-width="0.3"/>'
                 f'<path d="M-3.4 -3 L-3.6 0 L-0.2 0 L-0.4 -3Z M0.4 -3 L0.2 0 L3.6 0 L3.4 -3Z" fill="#2a1a14" stroke="{INK}" stroke-width="0.3"/>'
                 f'<path d="M-10 -80 C-12.4 -70 -12 -58 -10.6 -50 L-12.6 -18 L12.6 -18 L10.6 -50 C12 -58 12.4 -70 10 -80 Q0 -82.6 -10 -80Z" fill="{coat}" stroke="{INK}" stroke-width="0.45"/>'
                 f'<path d="M-10.8 -50 Q0 -48 10.8 -50" stroke="{o.get("belt", "#2a1a14")}" stroke-width="1.4" fill="none"/>'
                 f'<path d="M-3 -81 L0 -74 L3 -81" fill="{o.get("collar", WHITE)}" stroke="{INK}" stroke-width="0.3"/>'
                 f'<path d="M4 -78 C9 -76 11 -66 10 -52 L11.4 -20 L6 -20Z" fill="url(#hatchF)"/>')
    elif kind == 'worker':     # ing, mellény, kötény
        g.append(f'<path d="M-12 -80 C-14 -72 -13.6 -60 -12 -50 L12 -50 C13.6 -60 14 -72 12 -80 Q0 -83 -12 -80Z" fill="{o.get("shirt", "#e8e0cc")}" stroke="{INK}" stroke-width="0.45"/>'
                 f'<path d="M-8.4 -79 L-7.6 -52 L-2 -52 L-1.4 -70 L0 -76 L1.4 -70 L2 -52 L7.6 -52 L8.4 -79 Q0 -80 -8.4 -79Z" fill="{coat}" stroke="{INK}" stroke-width="0.4"/>')
        if o.get('apron'):
            g.append(f'<path d="M-9 -62 L-10.6 -18 L10.6 -18 L9 -62 Q0 -63 -9 -62Z" fill="{o["apron"]}" stroke="{INK}" stroke-width="0.4"/>'
                     f'<path d="M-4 -50 q2 3 0 7 M4 -40 q-2 4 1 7" stroke="#2a2a30" stroke-width="0.8" opacity="0.5" fill="none"/>')
        g.append(f'<path d="M3 -78 C8 -78 11.6 -72 12 -62 L12 -50 L6 -50Z" fill="url(#hatchF)"/>')
    elif kind == 'peasant':    # vászoning, mellény, bő gatya
        g.append(f'<path d="M-12 -80 C-14 -72 -13.6 -60 -12 -52 L12 -52 C13.6 -60 14 -72 12 -80 Q0 -83 -12 -80Z" fill="#efe8d6" stroke="{INK}" stroke-width="0.45"/>'
                 f'<path d="M-8 -79 L-7.6 -54 L7.6 -54 L8 -79 L3 -79 L0 -70 L-3 -79Z" fill="{coat}" stroke="{INK}" stroke-width="0.4"/>'
                 + ''.join(f'<circle cx="{-5.6 if i % 2 else 5.6}" cy="{-74+(i//2)*5}" r="0.7" fill="#c8a24a" stroke="{INK}" stroke-width="0.2"/>' for i in range(8))
                 + f'<path d="M-12 -52 L-15 -14 L-1 -14 L0 -40 L1 -14 L15 -14 L12 -52Z" fill="#efe8d6" stroke="{INK}" stroke-width="0.45"/>'
                 f'<path d="M-6 -50 L-8 -16 M6 -50 L8 -16 M-10 -48 L-13 -16 M10 -48 L13 -16" stroke="{INK2}" stroke-width="0.3" opacity="0.6"/>')
    elif kind == 'dress':      # biedermeier ruha: szűk derék, harang szoknya, vállkendő
        g.append(f'<path d="M-9 -80 C-11 -72 -10 -62 -7 -56 C-14 -44 -19 -20 -21 -1 L21 -1 C19 -20 14 -44 7 -56 C10 -62 11 -72 9 -80 Q0 -82.4 -9 -80Z" fill="{coat}" stroke="{INK}" stroke-width="0.45"/>'
                 f'<path d="M-15 -30 Q0 -26 15 -30 M-18 -14 Q0 -10 18 -14" stroke="{INK}" stroke-width="0.35" fill="none" opacity="0.7"/>'
                 f'<path d="M4 -78 C8 -76 9 -66 7 -56 C12 -44 16 -24 19 -2 L8 -2 Z" fill="url(#hatchF)"/>')
        if o.get('shawl'):
            g.append(f'<path d="M-10.6 -80 C-12 -74 -10 -66 0 -60 C10 -66 12 -74 10.6 -80 Q0 -83 -10.6 -80Z" fill="{o["shawl"]}" stroke="{INK}" stroke-width="0.4"/>'
                     f'<path d="M-8 -76 L0 -62 L8 -76" stroke="{INK}" stroke-width="0.3" fill="none" opacity="0.6"/>')
    # karok
    la, lh, ra, rh = ARMS[o.get('gesture', 'down')]
    sleeve = o.get('sleeve', '#efe8d6' if kind in ('worker', 'peasant') else coat)
    for d, (hx, hy) in ((la, lh), (ra, rh)):
        g.append(f'<path d="{d}" fill="{sleeve}" stroke="{INK}" stroke-width="0.4"/>')
        if kind == 'atilla':
            g.append(f'<path d="{d}" fill="none" stroke="{o.get("braid", "#c8a24a")}" stroke-width="0.5" stroke-dasharray="0.8 3" opacity="0.9"/>')
        g.append(f'<circle cx="{hx}" cy="{hy}" r="2.1" fill="{SKIN}" stroke="{INK}" stroke-width="0.35"/>')
    # kellékek
    prop = o.get('prop')
    if prop == 'paper':
        g.append(f'<g transform="translate(5 -63) rotate(-8)"><rect x="-4.6" y="-6" width="9" height="11.4" fill="{WHITE}" stroke="{INK}" stroke-width="0.35"/>'
                 + ''.join(f'<line x1="-3.4" y1="{-4+i*1.6:.1f}" x2="3.4" y2="{-4+i*1.6:.1f}" stroke="{INK2}" stroke-width="0.25"/>' for i in range(6)) + '</g>')
    elif prop == 'book':
        g.append(f'<g transform="translate(5 -63) rotate(-6)"><rect x="-4.6" y="-5" width="9.2" height="11" fill="#5a2a1e" stroke="{INK}" stroke-width="0.35"/><line x1="-3.6" y1="-5" x2="-3.6" y2="6" stroke="#c8a24a" stroke-width="0.4"/></g>')
    elif prop == 'musket':
        g.append(f'<line x1="18" y1="-112" x2="17" y2="-1" stroke="#5a3a1e" stroke-width="1.8"/><line x1="18" y1="-112" x2="18.2" y2="-120" stroke="#9aa0a3" stroke-width="0.7"/>'
                 f'<path d="M16.2 -26 L18.8 -26 L19.6 -4 L16.4 -4Z" fill="#6b4a2a" stroke="{INK}" stroke-width="0.3"/>')
    elif prop == 'saber':
        g.append(f'<path d="M-9 -46 C-12 -34 -12 -20 -9 -8" stroke="#8a8f92" stroke-width="1.3" fill="none"/><path d="M-9.6 -47.6 L-7.4 -45" stroke="#c8a24a" stroke-width="1.2"/>')
    elif prop == 'basket':
        g.append(f'<path d="M-19 -42 L-8 -42 L-9.4 -34 L-17.6 -34Z" fill="#a8803a" stroke="{INK}" stroke-width="0.35"/><path d="M-18 -42 Q-13.5 -51 -9 -42" stroke="#7a5a2a" stroke-width="0.6" fill="none"/>')
    elif prop == 'camera':
        g.append(f'<rect x="0" y="-68" width="11" height="7.4" rx="1.2" fill="#2a2a2e" stroke="{INK}" stroke-width="0.35"/><circle cx="5.5" cy="-64.3" r="2.6" fill="#5a6a74" stroke="{INK}" stroke-width="0.35"/><circle cx="5.5" cy="-64.3" r="1.2" fill="#9ab0bc"/><path d="M-6 -80 L2 -67 M8 -80 L8 -68" stroke="#2a2a2e" stroke-width="0.6" fill="none"/>')
    elif prop == 'map':
        g.append(f'<g transform="translate(5 -63) rotate(-8)"><rect x="-6" y="-6" width="12" height="10" fill="#f3ead2" stroke="{INK}" stroke-width="0.35"/><path d="M-6 -2 Q-2 -4 0 0 T6 -1 M-2 -6 L-1 4 M2 -6 L3 4" stroke="#3a6a8a" stroke-width="0.35" fill="none"/></g>')
    elif prop == 'hammer':
        g.append(f'<line x1="-13.7" y1="-46" x2="-13.7" y2="-34" stroke="#6b4a2a" stroke-width="1"/><rect x="-16" y="-35" width="4.6" height="2.4" fill="#5a5f62" stroke="{INK}" stroke-width="0.3"/>')
    if o.get('lanyard'):       # névkártya nyakpánton
        g.append(f'<path d="M-4 -81 L-1 -66 L1 -66 L4 -81" stroke="{o["lanyard"]}" stroke-width="0.7" fill="none"/><rect x="-2.6" y="-66.4" width="5.2" height="6.4" fill="{WHITE}" stroke="{INK}" stroke-width="0.3"/><rect x="-2.6" y="-66.4" width="5.2" height="1.6" fill="{o["lanyard"]}"/>')
    if o.get('cockade'):       # nemzeti kokárda a mellen
        g.append(f'<circle cx="-6" cy="-73" r="2" fill="{GREEN}" stroke="{INK}" stroke-width="0.2"/><circle cx="-6" cy="-73" r="1.35" fill="{WHITE}"/><circle cx="-6" cy="-73" r="0.7" fill="{RED}"/>')
    g.append(f'<g>{head(o)}</g>')
    return f'<g transform="translate({x} {base}) scale({u * facing} {u})" filter="url(#wobble)">{"".join(g)}</g>'

def tiny(x, base, h, col, hat=None, seated=False, cockade=False):
    """Háttéralak tömeghez (egyszerűsített sziluett)."""
    k = h / 100
    body = (f'<path d="M-17 -74 Q-18 -80 -9 -82 L9 -82 Q18 -80 17 -74 L15 -30 L-15 -30Z" fill="{col}" stroke="{INK}" stroke-width="0.9"/>'
            f'<path d="M-15 -30 L15 -30 L15 -22 L-15 -22Z" fill="#6b4a2a" stroke="{INK}" stroke-width="0.8"/>'
            if seated else
            f'<path d="M-15 -74 Q-16 -80 -8 -82 L8 -82 Q16 -80 15 -74 L13 -42 L8 -2 L1.5 -2 L0 -40 L-1.5 -2 L-8 -2 L-13 -42Z" fill="{col}" stroke="{INK}" stroke-width="0.9"/>')
    hd = f'<ellipse cx="0" cy="-92" rx="8" ry="9.6" fill="{SKIN}" stroke="{INK}" stroke-width="0.8"/><path d="M-8 -93 Q0 -104 8 -93 Q0 -98 -8 -93Z" fill="#4a3423"/>'
    hats = {'top': f'<rect x="-7" y="-118" width="14" height="19" fill="#241b14"/><ellipse cx="0" cy="-99" rx="11" ry="2.4" fill="#241b14"/>',
            'kalpag': f'<path d="M-8.4 -98 L-7.4 -108 Q0 -110.4 7.4 -108 L8.4 -98Z" fill="#3a2a1e"/><path d="M5 -108 C7 -114 9 -118 8 -122" stroke="{WHITE}" stroke-width="2.2"/>',
            'shako': f'<path d="M-7.4 -99 L-8.4 -114 L8.4 -114 L7.4 -99Z" fill="#1e1712"/><circle cx="0" cy="-107" r="2.4" fill="{RED}"/>',
            'wide': f'<ellipse cx="0" cy="-99" rx="14" ry="2.8" fill="#2b2119"/><rect x="-6" y="-107" width="12" height="8" fill="#2b2119"/>',
            'cap': f'<path d="M-8 -98 Q-8 -106 0 -106 Q8 -106 8 -98Z" fill="#3a3a44"/>',
            'fedora': f'<ellipse cx="0" cy="-99" rx="12" ry="2.4" fill="#3a342c"/><path d="M-7 -99 L-6.4 -107 Q0 -110 6.4 -107 L7 -99Z" fill="#3a342c"/>',
            'cloche': f'<path d="M-9 -88 C-10 -100 -5 -106 0 -106 C5 -106 10 -100 9 -88 Q0 -92 -9 -88Z" fill="#6a4a5a"/>',
            'peaked': f'<path d="M-9 -99 L-11 -105 Q0 -110 11 -105 L9 -99Z" fill="#5f5a3e"/><path d="M-8 -99 L9 -98" stroke="#141010" stroke-width="2.4"/>',
            'bonnet': f'<path d="M-9.4 -86 C-11 -99 -6 -105 0 -105 C6 -105 11 -99 9.4 -86 C8 -97 -8 -97 -9.4 -86Z" fill="#e8dcc0" stroke="{INK}" stroke-width="0.6"/>'}
    ck = f'<circle cx="-6" cy="-70" r="3" fill="{GREEN}"/><circle cx="-6" cy="-70" r="1.9" fill="{WHITE}"/><circle cx="-6" cy="-70" r="0.9" fill="{RED}"/>' if cockade else ''
    return f'<g transform="translate({x} {base}) scale({k})">{body}{ck}{hd}{hats.get(hat, "")}</g>'

# ============================================================== KERET, PAPÍR, FELIRAT
def scene(name, title, caption, body, sky='sky'):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="{title}"><title>{title}</title>'
           f'<defs>{DEFS}</defs><rect width="{W}" height="{H}" fill="url(#paper)"/>'
           f'<g>{body}</g>'
           f'<rect width="{W}" height="{H}" filter="url(#foxing)"/><rect width="{W}" height="{H}" filter="url(#grain)"/>'
           f'<path fill-rule="evenodd" fill="#efe4c8" d="M0 0 H{W} V{H} H0Z M26 26 H{W-26} V826 H26Z"/>'
           f'<rect x="26" y="26" width="{W-52}" height="800" fill="none" stroke="{INK}" stroke-width="4"/>'
           f'<rect x="16" y="16" width="{W-32}" height="820" fill="none" stroke="{INK}" stroke-width="1.2"/>'
           f'<text x="{W/2}" y="872" font-family="Georgia, \'Times New Roman\', serif" font-size="30" fill="{INK}" text-anchor="middle" letter-spacing="6">{caption}</text>'
           f'<rect width="{W}" height="{H}" filter="url(#grain)" opacity="0.6"/></svg>')
    open(os.path.join(OUT, 'scenes', name), 'w').write(svg)

def window(x, y, w, h):
    return (f'<path d="M{x} {y+h} L{x} {y+w/2} Q{x+w/2} {y-w*0.1} {x+w} {y+w/2} L{x+w} {y+h}Z" fill="#d9e2df" stroke="{INK}" stroke-width="2.4"/>'
            f'<path d="M{x+w/2} {y+w*0.12} L{x+w/2} {y+h} M{x} {y+h*0.55} L{x+w} {y+h*0.55}" stroke="{INK}" stroke-width="1.6"/>'
            f'<path d="M{x+w*0.62} {y+w*0.2} L{x+w} {y+w/2} L{x+w} {y+h} L{x+w*0.62} {y+h}Z" fill="url(#hatch)" opacity="0.5"/>')

def column(x, y0, y1, w, fill='#e6dcc4'):
    return (f'<rect x="{x-w/2}" y="{y0}" width="{w}" height="{y1-y0}" fill="{fill}" stroke="{INK}" stroke-width="2"/>'
            f'<rect x="{x-w*0.66}" y="{y0-12}" width="{w*1.32}" height="12" fill="{fill}" stroke="{INK}" stroke-width="2"/>'
            f'<rect x="{x-w*0.66}" y="{y1}" width="{w*1.32}" height="12" fill="{fill}" stroke="{INK}" stroke-width="2"/>'
            f'<rect x="{x+w*0.08}" y="{y0}" width="{w*0.42}" height="{y1-y0}" fill="url(#hatch)"/>')

def flag(x, y, h, wave=1):
    """Nemzeti zászló rúdon."""
    f = h * 0.5
    def band(c, i):
        y0 = y + i * f / 3
        return f'<path d="M{x} {y0} Q{x+f*0.4} {y0-6*wave} {x+f*0.8} {y0} T{x+f*1.6} {y0} L{x+f*1.6} {y0+f/3} Q{x+f*1.2} {y0+f/3+6*wave} {x+f*0.8} {y0+f/3} T{x} {y0+f/3}Z" fill="{c}" stroke="{INK}" stroke-width="1"/>'
    return (f'<line x1="{x}" y1="{y-10}" x2="{x}" y2="{y+h}" stroke="#5a3a1e" stroke-width="4"/>' + band(RED, 0) + band(WHITE, 1) + band(GREEN, 2))

def doc_sheet(x, y, w, h, rot=0, lines=6, title=None, col=WHITE):
    o = [f'<g transform="rotate({rot} {x+w/2} {y+h/2})"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{col}" stroke="{INK}" stroke-width="1.6"/>']
    if title:
        o.append(f'<text x="{x+w/2}" y="{y+22}" font-family="Georgia, serif" font-size="{min(18, w/len(title)*1.25):.0f}" fill="{INK}" text-anchor="middle" letter-spacing="1">{title}</text>')
    for i in range(lines):
        yy = y + (34 if title else 14) + i * (h - (44 if title else 24)) / max(1, lines)
        o.append(f'<line x1="{x+10}" y1="{yy:.0f}" x2="{x+w-10-(i%3)*8}" y2="{yy:.0f}" stroke="{INK2}" stroke-width="1.4"/>')
    o.append('</g>')
    return ''.join(o)

# ============================================================== SZEREPLŐK (ruha- és arcbeállítások)
P = {
    'titkar':     dict(kind='frock', coat='#2a2a30', vest='#4a4a52', trousers='#2a2a30', glasses=True, mustache=True, hair='#4a3a2a', gesture='hold', prop='paper'),
    'tudosito':   dict(kind='dress20', coat='#3f5f6a', collar='#efe8d6', female=True, hair='#3a2a1e', hat='cloche', hatcol='#2a3a40', gesture='hold', prop='paper'),
    'terkepesz':  dict(kind='frock', coat='#5a4a3a', vest='#8a7a5a', trousers='#6a6050', glasses=True, beard=True, hair='#7a6a5a', gesture='point'),
    'gyorsiro':   dict(kind='dress20', coat='#4a3a52', collar='#efe8d6', female=True, hair='#5a3a22', gesture='hold', prop='book'),
    'kisgazda':   dict(kind='frock', coat='#3a3a30', vest='#6b5a3a', trousers='#3a3a30', boots=True, mustache=True, hair='#4a3423', hat='fedora', gesture='down'),
    'tiszt':      dict(kind='uniform', coat='#6b6a45', trousers='#5f5d3e', boots=True, hat='peaked', mustache=True, hair='#3a2a1e', gesture='down', prop='saber'),
    'banktiszt':  dict(kind='frock', coat='#2e2e36', vest='#5a5a66', trousers='#3a3a44', glasses=True, hair='#2a2420', gesture='hold', prop='paper', tie='#6a1e1e'),
    'tanito':     dict(kind='dress20', coat='#5f6a4a', collar='#efe8d6', female=True, hair='#6b4a2a', gesture='hold', prop='book'),
    'jegyzo':     dict(kind='frock', coat='#4a3a2e', vest='#8a6a3a', trousers='#5a5048', mustache=True, sideburns=True, hair='#6b5a4a', gesture='hold', prop='paper'),
    'gazda':      dict(kind='peasant', coat='#2a2a2a', trousers='#3a3a36', boots=True, hat='wide', mustache=True, hair='#3a2a1e', gesture='down'),
    'munkanelk':  dict(kind='worker', coat='#4a4a52', shirt='#d8d0bc', trousers='#4a4a50', hat='cap', hatcol='#2e2e34', hair='#3a2a1e', gesture='down'),
    'penztaros':  dict(kind='dress20', coat='#2e3a4a', collar='#efe8d6', female=True, glasses=True, hair='#4a3a30', gesture='hold', prop='paper'),
    'ujsagiro':   dict(kind='frock', coat='#5a4a3a', vest='#8a7a5a', trousers='#5a5048', hat='fedora', hatcol='#4a3e30', hair='#3a2a1e', mustache=True, gesture='hold', prop='paper'),
    'szaksz':     dict(kind='dress20', coat='#6a2e2a', collar='#efe8d6', female=True, hair='#2a2420', hat='cloche', hatcol='#3a2a2a', gesture='raise'),
    'mernok':     dict(kind='frock', coat='#3a4048', vest='#6a7078', trousers='#3a4048', glasses=True, hair='#5a4a3a', gesture='hold', prop='book'),
    'polgar':     dict(kind='dress20', coat='#3a5a7a', collar='#efe8d6', female=True, hair='#6b4a2a', hat='cloche', hatcol='#5a3a4a', gesture='hold', prop='basket'),
    'honved':     dict(kind='uniform', coat='#6b6a45', trousers='#5f5d3e', boots=True, hat='peaked', hair='#5a3a22', gesture='point'),
    'ugyved':     dict(kind='frock', coat='#1e1e24', vest='#3a3a44', trousers='#2a2a30', glasses=True, mustache=True, hair='#8a8a86', gesture='hold', prop='book'),
    'eva':        dict(kind='frock', coat='#5a1f24', vest='#efe6d0', trousers='#2a2a30', female_head=True, hair='#8a8a8a', glasses=True, gesture='hold', prop='paper', tie='#c8a24a', lanyard='#8b1e1e'),
    'marton':     dict(kind='frock', coat='#6a6a5a', vest='#d8d0bc', trousers='#3a3a3e', hair='#5a4030', beard=True, gesture='hold', prop='paper', tie='#2f4f5f'),
    'lili':       dict(kind='dress20', coat='#1f5a3a', collar='#f3ead2', female=True, hair='#8a4a22', gesture='point', lanyard='#8b1e1e'),
    'gyula':      dict(kind='frock', coat='#4a3a2a', vest='#c8b896', trousers='#3a3228', hair='#d8d8d8', beard=True, glasses=True, gesture='down', cane=True),
    'anna':       dict(kind='frock', coat='#2f4f5f', vest='#e8e0cc', trousers='#2a3640', female_head=True, hair='#6b3a22', gesture='hold', prop='paper', tie='#2f4f5f', lanyard='#2f7a6a'),
    'reka':       dict(kind='dress20', coat='#7a4a3a', collar='#efe8d6', female=True, hair='#2a2420', gesture='down', prop='camera'),
    'bence':      dict(kind='frock', coat='#4a5a3a', vest='#d8d0bc', trousers='#3a4a5e', hair='#3a2a1e', beard=True, gesture='point', tie='#8a3a2a', lanyard='#2f7a6a'),
    'clara':      dict(kind='dress20', coat='#3a6a8a', collar='#f3ead2', female=True, hair='#c8a46a', glasses=True, gesture='hold', prop='map', belt='#c8a24a'),
    'livia':      dict(kind='dress', coat='#2e6b6b', shawl='#d9c49a', female=True, hair='#5a3a22', gesture='down'),
}

def ground(y=640, col='#c9b48a'):
    return f'<rect x="26" y="{y}" width="1548" height="{826-y}" fill="{col}"/><rect x="26" y="{y}" width="1548" height="{826-y}" fill="url(#hatchX)" opacity="0.3"/>'

def three(keys):
    return ''.join(figure(x, 762, 380, P[k]) for x, k in zip((352, 800, 1248), keys))

# ============================================================== HELYSZÍNEK
def trianon():
    b = [f'<rect x="26" y="26" width="1548" height="614" fill="#efe3cc"/>']
    # hátsó fal: rózsaszín márványoszlopok közt boltíves ablakok a parkra
    for k in range(7):
        x = 120 + k * 230
        b.append(f'<path d="M{x+30} 600 L{x+30} 200 Q{x+115} 110 {x+200} 200 L{x+200} 600Z" fill="#cfe0d6" stroke="{INK}" stroke-width="2.2"/>'
                 f'<path d="M{x+40} 600 L{x+40} 420 Q{x+70} 380 {x+100} 420 Q{x+130} 360 {x+190} 420 L{x+190} 600Z" fill="#8fae86" opacity="0.7"/>'
                 f'<path d="M{x+115} 150 L{x+115} 600 M{x+30} 360 L{x+200} 360" stroke="{INK}" stroke-width="1.6"/>')
        b.append(column(x, 150, 610, 36, '#d9a3a0'))
    b.append(column(1730 - 230, 150, 610, 36, '#d9a3a0'))
    b.append(f'<rect x="26" y="70" width="1548" height="60" fill="#e9dcc0" stroke="{INK}" stroke-width="2"/>')
    # táblázat a falon (13%, 30% → 208, 270)
    b.append(f'<rect x="150" y="215" width="120" height="120" fill="#6b4a2a" stroke="{INK}" stroke-width="2"/>' + doc_sheet(160, 225, 100, 100, 0, 6, '71,4%', '#f6efdc'))
    # hosszú tárgyalóasztal zöld posztóval
    b.append(ground(640, '#b89a72'))
    b.append(f'<rect x="460" y="500" width="760" height="40" fill="#2f5a3a" stroke="{INK}" stroke-width="2.4"/><path d="M470 540 L470 660 M1210 540 L1210 660 M840 540 L840 660" stroke="#4a3018" stroke-width="10"/>')
    b.append(''.join(f'<rect x="{x}" y="430" width="44" height="70" rx="6" fill="#7a3a2a" stroke="{INK}" stroke-width="1.6"/>' for x in (520, 640, 1100)))
    # szerződés az asztalon (63%, 50% → 1008, 450)
    b.append(doc_sheet(960, 448, 110, 70, -4, 5, 'TRAITÉ', '#f6efdc') + f'<path d="M1060 470 L1090 420" stroke="{INK}" stroke-width="3"/><circle cx="1092" cy="418" r="4" fill="{INK}"/>')
    b.append(tiny(560, 640, 120, '#2a2a30', 'top') + tiny(700, 640, 118, '#3a3040') + tiny(1150, 640, 116, '#2a2a30'))
    b.append(three(['titkar', 'tudosito', 'terkepesz']))
    scene('trianon.svg', 'A Nagy-Trianon kastély galériája 1920. június 4-én – korabeli nyomat modorában', 'VERSAILLES · NAGY-TRIANON · 1920. JÚNIUS 4.', ''.join(b))

def nemzetgyules():
    b = [f'<rect x="26" y="26" width="1548" height="614" fill="#e7d9b9"/>']
    # gótikus ablakok és díszes fa burkolat
    for k in range(6):
        x = 130 + k * 240
        b.append(f'<path d="M{x} 420 L{x} 170 Q{x+70} 70 {x+140} 170 L{x+140} 420Z" fill="#c6d4d8" stroke="{INK}" stroke-width="2.4"/>'
                 f'<path d="M{x+70} 100 L{x+70} 420 M{x} 260 L{x+140} 260" stroke="{INK}" stroke-width="1.6"/>'
                 f'<path d="M{x+40} 175 Q{x+70} 130 {x+100} 175" fill="none" stroke="{INK}" stroke-width="1.4"/>')
    b.append(f'<rect x="26" y="420" width="1548" height="60" fill="#6b4a2a" stroke="{INK}" stroke-width="2"/>'
             + ''.join(f'<rect x="{40+k*96}" y="430" width="80" height="40" fill="#5a3a1e" stroke="{INK}" stroke-width="1"/>' for k in range(16)))
    # csillár
    b.append(f'<line x1="800" y1="26" x2="800" y2="90" stroke="{INK}" stroke-width="2"/><path d="M720 110 Q800 150 880 110" fill="none" stroke="#c8a24a" stroke-width="5"/>'
             + ''.join(f'<circle cx="{720+k*32}" cy="{108+ (12 if k in (1,2,3) else 0)}" r="7" fill="#f3d36a" stroke="{INK}" stroke-width="1"/>' for k in range(6)))
    # padsorok vörös üléssel
    b.append(ground(600, '#8a5a3a'))
    for r in range(3):
        y = 500 + r * 46
        b.append(f'<path d="M60 {y} Q800 {y-60} 1540 {y} L1540 {y+30} Q800 {y-30} 60 {y+30}Z" fill="#7a2a22" stroke="{INK}" stroke-width="2"/>')
    b.append(''.join(tiny(160 + k * 140, 560 - (k % 3) * 4, 96, ['#2a2a30', '#3a3040', '#2e2e36'][k % 3], 'fedora' if k % 4 == 0 else None, seated=True) for k in range(10)))
    # törvénykötet a padon (13%, 30% → 208, 270): pulpitus
    b.append(f'<path d="M160 300 L260 300 L250 410 L170 410Z" fill="#5a3a1e" stroke="{INK}" stroke-width="2"/>'
             f'<path d="M150 300 L210 280 L270 300 L210 312Z" fill="#7a2a22" stroke="{INK}" stroke-width="2"/><path d="M180 296 L240 296" stroke="#c8a24a" stroke-width="3"/>')
    # faliújság (87%, 30% → 1392, 270)
    b.append(f'<rect x="1320" y="200" width="150" height="150" fill="#a8885a" stroke="{INK}" stroke-width="2"/>' + doc_sheet(1332, 212, 60, 76, -3, 5, None, '#f6efdc') + doc_sheet(1400, 216, 58, 70, 4, 5, '1921', '#efe3c4') + doc_sheet(1360, 286, 70, 56, 1, 3, None, '#f6efdc'))
    b.append(three(['gyorsiro', 'kisgazda', 'tiszt']))
    scene('nemzetgyules.svg', 'A nemzetgyűlés ülésterme az Országházban 1920–1921-ben – korabeli nyomat modorában', 'BUDAPEST · A NEMZETGYŰLÉS · 1920–1921', ''.join(b))

def szabadsagter():
    b = [f'<rect x="26" y="26" width="1548" height="520" fill="url(#sky)"/>']
    # a Nemzeti Bank homlokzata
    b.append(f'<rect x="300" y="160" width="1000" height="460" fill="#e6d8b8" stroke="{INK}" stroke-width="2.6"/>'
             f'<rect x="280" y="130" width="1040" height="36" fill="#d8c8a2" stroke="{INK}" stroke-width="2.4"/>'
             f'<text x="800" y="157" font-family="Georgia, serif" font-size="24" fill="{INK}" text-anchor="middle" letter-spacing="8">MAGYAR NEMZETI BANK</text>')
    for k in range(8):
        b.append(column(400 + k * 115, 200, 600, 34, '#efe3c6'))
    b.append(''.join(window(370 + k * 230, 230, 70, 120) for k in range(5)))
    b.append(f'<rect x="740" y="470" width="120" height="150" fill="#4a3424" stroke="{INK}" stroke-width="2.4"/>')
    # fák
    for x in (110, 1470):
        b.append(f'<rect x="{x-10}" y="380" width="20" height="260" fill="#5a3a1e"/><ellipse cx="{x}" cy="350" rx="90" ry="120" fill="#6f8a5a" stroke="{INK}" stroke-width="2"/><ellipse cx="{x+20}" cy="330" rx="60" ry="70" fill="url(#hatch)" opacity="0.4"/>')
    b.append(ground(620, '#cbb894'))
    # hirdetőoszlop (36%, 38% → 576, 342)
    b.append(f'<rect x="530" y="250" width="92" height="390" fill="#7a6a4a" stroke="{INK}" stroke-width="2.4"/><path d="M520 250 Q576 210 632 250Z" fill="#3a3a30" stroke="{INK}" stroke-width="2"/>'
             + doc_sheet(536, 268, 80, 96, 0, 5, 'PENGŐ', '#f6efdc') + doc_sheet(538, 378, 78, 80, 0, 4, 'VÁLASZTÁS', '#efe3c4') + doc_sheet(540, 470, 74, 70, 0, 3, None, '#f2e6c8'))
    # pad újsággal (91%, 52% → 1456, 468)
    b.append(f'<rect x="1380" y="470" width="160" height="14" fill="#6b4a2a" stroke="{INK}" stroke-width="2"/><path d="M1392 484 L1392 540 M1528 484 L1528 540" stroke="#4a3018" stroke-width="6"/>'
             f'<rect x="1380" y="420" width="160" height="12" fill="#6b4a2a" stroke="{INK}" stroke-width="2"/>' + doc_sheet(1420, 446, 70, 34, -6, 3, None, '#f6efdc'))
    b.append(tiny(180, 640, 110, '#3a3a44', 'fedora') + tiny(680, 630, 104, '#5a3a4a', 'cloche') + tiny(1010, 634, 106, '#2a2a30', 'fedora'))
    b.append(three(['banktiszt', 'tanito', 'jegyzo']))
    scene('szabadsagter.svg', 'A Szabadság tér a Nemzeti Bankkal 1927-ben – korabeli nyomat modorában', 'BUDAPEST · SZABADSÁG TÉR · 1927', ''.join(b))

def piac():
    b = [f'<rect x="26" y="26" width="1548" height="520" fill="url(#skyGrey)"/>']
    # távoli templomtorony és házak
    b.append(f'<rect x="1150" y="170" width="80" height="400" fill="#e9dcbc" stroke="{INK}" stroke-width="2.2"/><path d="M1140 172 L1190 60 L1240 172Z" fill="#7a4a2e" stroke="{INK}" stroke-width="2"/>'
             f'<circle cx="1190" cy="230" r="20" fill="#f6efdc" stroke="{INK}" stroke-width="2"/><line x1="1190" y1="60" x2="1190" y2="30" stroke="{INK}" stroke-width="3"/>')
    for x, w in ((60, 300), (380, 260), (1260, 300)):
        b.append(f'<rect x="{x}" y="360" width="{w}" height="230" fill="#efe2c2" stroke="{INK}" stroke-width="2"/><path d="M{x-14} 362 L{x+w/2} 290 L{x+w+14} 362Z" fill="#9a5a3a" stroke="{INK}" stroke-width="2"/>'
                 + ''.join(window(x + 30 + k * 90, 410, 44, 80) for k in range(int(w // 100))))
    # takarékpénztár kis épülete ajtóval (63%, 50% → 1008, 450)
    b.append(f'<rect x="900" y="330" width="230" height="290" fill="#e6d8b4" stroke="{INK}" stroke-width="2.4"/><rect x="890" y="310" width="250" height="28" fill="#d8c8a2" stroke="{INK}" stroke-width="2"/>'
             f'<text x="1015" y="331" font-family="Georgia, serif" font-size="17" fill="{INK}" text-anchor="middle" letter-spacing="3">TAKARÉKPÉNZTÁR</text>'
             f'<rect x="965" y="470" width="96" height="150" fill="#4a3424" stroke="{INK}" stroke-width="2"/>' + doc_sheet(968, 410, 84, 70, 0, 4, 'ZÁRVA', '#f6efdc'))
    b.append(ground(600, '#c2ac80'))
    # ártábla (13%, 30% → 208, 270)
    b.append(f'<path d="M160 240 L160 620 M260 240 L260 620" stroke="#5a3a1e" stroke-width="8"/><rect x="140" y="210" width="140" height="130" fill="#2e3a32" stroke="{INK}" stroke-width="3"/>'
             f'<text x="210" y="245" font-family="Georgia, serif" font-size="20" fill="#efe8d6" text-anchor="middle">BÚZA</text><text x="210" y="275" font-family="Georgia, serif" font-size="18" fill="#efe8d6" text-anchor="middle">26 → 12</text>'
             f'<text x="210" y="305" font-family="Georgia, serif" font-size="20" fill="#efe8d6" text-anchor="middle">EKE</text><text x="210" y="330" font-family="Georgia, serif" font-size="18" fill="#efe8d6" text-anchor="middle">64 → 58</text>')
    # gabonászsákok
    for k in range(7):
        x = 470 + (k % 4) * 60 + (k // 4) * 30; y = 650 - (k // 4) * 40
        b.append(f'<path d="M{x} {y} Q{x-4} {y-50} {x+20} {y-58} Q{x+44} {y-50} {x+40} {y}Z" fill="#d9c49a" stroke="{INK}" stroke-width="1.6"/>')
    b.append(tiny(1380, 640, 110, '#2a2a2a', 'wide') + tiny(1480, 646, 104, '#4a3a2a', 'wide') + tiny(680, 630, 100, '#5a4a3a', 'cap'))
    b.append(three(['gazda', 'munkanelk', 'penztaros']))
    scene('piac.svg', 'Vásártér egy alföldi mezővárosban 1932-ben – korabeli nyomat modorában', 'ALFÖLDI MEZŐVÁROS · VÁSÁRNAP · 1932', ''.join(b))

def kavehaz():
    b = [f'<rect x="26" y="26" width="1548" height="614" fill="#e2d2ae"/>']
    # tükrök, lámpák, faburkolat
    for k in range(5):
        x = 260 + k * 230
        b.append(f'<rect x="{x}" y="110" width="170" height="250" rx="10" fill="#c8d2d0" stroke="#8a6a3a" stroke-width="8"/><path d="M{x+20} 130 L{x+60} 340" stroke="#f4f4ee" stroke-width="10" opacity="0.5"/>'
                 f'<line x1="{x+85}" y1="26" x2="{x+85}" y2="70" stroke="{INK}" stroke-width="2"/><path d="M{x+60} 70 L{x+110} 70 L{x+96} 96 L{x+74} 96Z" fill="#e9c46a" stroke="{INK}" stroke-width="1.6"/>')
    b.append(f'<rect x="26" y="400" width="1548" height="240" fill="#6b4a2a"/><rect x="26" y="400" width="1548" height="12" fill="#8a6a3a"/>'
             + ''.join(f'<rect x="{40+k*96}" y="430" width="80" height="190" fill="#5a3a1e" stroke="{INK}" stroke-width="1"/>' for k in range(16)))
    b.append(ground(640, '#a88a62'))
    # márványasztalok, thonetszékek
    for x in (560, 1040):
        b.append(f'<ellipse cx="{x}" cy="600" rx="80" ry="18" fill="#efece4" stroke="{INK}" stroke-width="2"/><path d="M{x} 618 L{x} 700 M{x-30} 700 L{x+30} 700" stroke="{INK}" stroke-width="5"/>'
                 f'<path d="M{x+30} 586 q6 -16 0 -24" stroke="#ffffff" stroke-width="2" fill="none" opacity="0.6"/><rect x="{x+20}" y="584" width="18" height="16" fill="#f6efdc" stroke="{INK}" stroke-width="1"/>')
    # újságtartó (13%, 30% → 208, 270)
    b.append(f'<rect x="140" y="160" width="140" height="230" fill="#7a5a3a" stroke="{INK}" stroke-width="2"/>'
             + ''.join(f'<line x1="150" y1="{200+k*56}" x2="270" y2="{200+k*56}" stroke="#3a2a1a" stroke-width="5"/>' + doc_sheet(152, 204 + k * 56, 116, 46, 0, 3, 'NAPLÓ' if k == 1 else None, '#f6efdc') for k in range(3)))
    # újságkivágások a falon (87%, 30% → 1392, 270)
    b.append(f'<rect x="1320" y="190" width="160" height="170" fill="#b89a6a" stroke="{INK}" stroke-width="2"/>'
             + doc_sheet(1330, 200, 66, 70, -4, 4, '1932', '#f6efdc') + doc_sheet(1404, 206, 66, 66, 5, 4, '1936', '#efe3c4') + doc_sheet(1340, 280, 70, 66, 3, 4, '1938', '#f6efdc') + doc_sheet(1414, 284, 56, 62, -3, 3, None, '#efe3c4'))
    b.append(tiny(470, 640, 100, '#2a2a30', 'fedora', seated=True) + tiny(1130, 640, 100, '#5a3a4a', 'cloche', seated=True))
    b.append(three(['ujsagiro', 'szaksz', 'mernok']))
    scene('kavehaz.svg', 'Egy pesti kávéház az 1930-as években – korabeli nyomat modorában', 'BUDAPEST · KÁVÉHÁZ · 1932–1938', ''.join(b))

def kassa():
    b = [f'<rect x="26" y="26" width="1548" height="520" fill="url(#sky)"/>']
    # a Szent Erzsébet-dóm: gótikus homlokzat támpillérekkel, csúcsíves ablakok, meredek, mintás cseréptető, tornyos sisak
    c = 820
    def gwin(x, y, w, h, fill='#b8c8cc'):
        return (f'<path d="M{x} {y+h} L{x} {y+w*0.55} Q{x} {y} {x+w/2} {y-w*0.45} Q{x+w} {y} {x+w} {y+w*0.55} L{x+w} {y+h}Z" fill="{fill}" stroke="{INK}" stroke-width="2"/>'
                f'<path d="M{x+w/2} {y-w*0.3} L{x+w/2} {y+h}" stroke="{INK}" stroke-width="1.2"/>')
    b.append(f'<path d="M{c-300} 600 L{c-300} 300 L{c+300} 300 L{c+300} 600Z" fill="#e3d1aa" stroke="{INK}" stroke-width="2.6"/>'
             f'<path d="M{c-320} 302 L{c} 70 L{c+320} 302Z" fill="#8a5a3a" stroke="{INK}" stroke-width="2.4"/>')
    tiles = []
    for r in range(7):            # mázas cserepek rombuszmintája (a tető alakjára vágva)
        yy = 284 - r * 34
        tiles.append(''.join(f'<path d="M{c-320+k*44+(r%2)*22:.0f} {yy} l22 -14 l22 14 l-22 14Z" fill="{["#c8a24a", "#2f6b3a", "#9a3a2a"][(k + r) % 3]}" opacity="0.75"/>' for k in range(15)))
    b.append(f'<clipPath id="roofclip"><path d="M{c-316} 300 L{c} 74 L{c+316} 300Z"/></clipPath><g clip-path="url(#roofclip)">' + ''.join(tiles) + '</g>')
    if False:
        b.append(''.join(f'<path d="M{c-half+k*44:.0f} {yy} l22 -14 l22 14 l-22 14Z" fill="{["#c8a24a", "#2f6b3a", "#9a3a2a"][(k + r) % 3]}" opacity="0.75"/>' for k in range(int(half * 2 // 44))))
    for k in (-1, 1):             # támpillérek
        for d in (150, 290):
            x = c + k * d
            b.append(f'<path d="M{x-14} 600 L{x-14} 300 L{x} 250 L{x+14} 300 L{x+14} 600Z" fill="#d6c39a" stroke="{INK}" stroke-width="2"/><path d="M{x} 250 L{x} 225" stroke="{INK}" stroke-width="2"/>')
    b.append(gwin(c - 70, 250, 140, 160, '#a9bcc4') + f'<circle cx="{c}" cy="250" r="26" fill="#c6d4d8" stroke="{INK}" stroke-width="2"/>')
    b.append(gwin(c - 250, 360, 60, 150) + gwin(c + 190, 360, 60, 150) + gwin(c - 120, 440, 40, 90) + gwin(c + 80, 440, 40, 90))
    b.append(f'<path d="M{c-56} 600 L{c-56} 470 Q{c-56} 430 {c} 410 Q{c+56} 430 {c+56} 470 L{c+56} 600Z" fill="#4a3424" stroke="{INK}" stroke-width="2.4"/>'
             f'<path d="M{c-74} 600 L{c-74} 466 Q{c-74} 416 {c} 392 Q{c+74} 416 {c+74} 466 L{c+74} 600" fill="none" stroke="{INK}" stroke-width="2"/>')
    # északi (Zsigmond-) torony gótikus sisakkal
    tx = c - 470
    b.append(f'<rect x="{tx}" y="200" width="110" height="400" fill="#e3d1aa" stroke="{INK}" stroke-width="2.4"/>' + gwin(tx + 30, 260, 50, 90) + gwin(tx + 30, 420, 50, 90)
             + f'<path d="M{tx-6} 202 L{tx+55} 40 L{tx+116} 202Z" fill="#5a6a5a" stroke="{INK}" stroke-width="2"/><path d="M{tx+55} 40 L{tx+55} 18" stroke="{INK}" stroke-width="3"/>'
             + ''.join(f'<path d="M{tx+dx-8} 202 L{tx+dx} 168 L{tx+dx+8} 202Z" fill="#5a6a5a" stroke="{INK}" stroke-width="1.4"/>' for dx in (0, 110)))
    # városháza falán a határozat (13%, 30% → 208, 270)
    b.append(f'<rect x="40" y="200" width="250" height="420" fill="#efe2c2" stroke="{INK}" stroke-width="2"/>' + ''.join(window(70 + k * 110, 380, 50, 90) for k in range(2)) + doc_sheet(150, 215, 110, 110, 0, 6, 'BÉCS', '#f6efdc'))
    b.append(flag(1240, 220, 130) + flag(330, 330, 110, -1) + flag(1460, 260, 120))
    b.append(ground(620, '#c7b48e'))
    # tömeg virágokkal
    for k in range(14):
        x = 80 + k * 110
        b.append(tiny(x, 690 - (k % 2) * 10, 112 - (k % 3) * 6, ['#3a3040', '#5f5a3e', '#3a5a7a', '#2a2a30', '#6a4a5a'][k % 5], ['fedora', 'peaked', 'cloche', None, 'cap'][k % 5]))
        if k % 3 == 0:
            b.append(f'<circle cx="{x+14}" cy="{600-(k%2)*10}" r="7" fill="#c0392b"/><circle cx="{x+20}" cy="{594-(k%2)*10}" r="6" fill="#f3d36a"/>')
    # aktatáska a ládán (91%, 52% → 1456, 468)
    b.append(f'<rect x="1400" y="480" width="130" height="80" fill="#8a6a3a" stroke="{INK}" stroke-width="2"/><rect x="1416" y="430" width="96" height="58" rx="6" fill="#4a2a1e" stroke="{INK}" stroke-width="2"/>'
             f'<path d="M1448 430 Q1464 410 1480 430" fill="none" stroke="{INK}" stroke-width="3"/>' + doc_sheet(1430, 412, 64, 40, -8, 2, None, '#f6efdc'))
    b.append(three(['polgar', 'honved', 'ugyved']))
    scene('kassa.svg', 'Kassa főtere a Szent Erzsébet-dómmal 1938 novemberében – korabeli nyomat modorában', 'KASSA · FŐ UTCA · 1938. NOVEMBER', ''.join(b))

def iroda():
    b = [f'<rect x="26" y="26" width="1548" height="614" fill="#e8dcc0"/>']
    b.append(f'<rect x="26" y="26" width="1548" height="614" fill="url(#hatchH)" opacity="0.25"/>')
    # nagy ablak a Városház térre, benne az Országalma és a városháza sziluettje
    b.append(f'<rect x="1100" y="300" width="0" height="0"/>')
    # falitérkép középen (50%, 22% → 800, 198)
    b.append(f'<rect x="600" y="70" width="400" height="260" fill="#8a6a3a" stroke="{INK}" stroke-width="3"/><rect x="614" y="84" width="372" height="232" fill="#f1e7cc" stroke="{INK}" stroke-width="1.4"/>'
             f'<path d="M640 270 C660 200 700 150 760 140 C820 120 880 110 940 150 C965 175 960 230 930 270 C880 300 700 300 640 270Z" fill="#e3d7a8" stroke="{RED}" stroke-width="2.4"/>'
             f'<path d="M700 280 L760 150 M820 120 L860 280" stroke="#8a6a3a" stroke-width="1.2" stroke-dasharray="5 4"/>'
             f'<path d="M640 110 C720 100 820 96 990 96" stroke="#3a6a8a" stroke-width="4" fill="none"/><ellipse cx="880" cy="235" rx="18" ry="6" fill="#7aa0b4"/>'
             + ''.join(f'<path d="M{x-9} {y+6} L{x} {y-8} L{x+9} {y+6}" stroke="{INK2}" stroke-width="1.6" fill="none"/>' for x, y in ((720, 190), (740, 205), (790, 170), (845, 160), (900, 150)))
             + ''.join(f'<circle cx="{x}" cy="{y}" r="5" fill="{RED}" stroke="{INK}" stroke-width="1"/>' for x, y in ((760, 230), (690, 230), (850, 140), (915, 175))))
    # rendezvénynaptár a faliújságon (22%, 20% → 352, 180)
    b.append(f'<rect x="250" y="80" width="210" height="200" fill="#b89a6a" stroke="{INK}" stroke-width="2.4"/>'
             + doc_sheet(262, 92, 86, 84, -3, 4, 'MÁJUS', '#f6efdc') + doc_sheet(360, 96, 86, 80, 4, 4, 'JÚNIUS', '#efe3c4')
             + doc_sheet(266, 186, 88, 82, 2, 4, 'AUG.', '#efe3c4') + doc_sheet(364, 188, 84, 80, -4, 4, 'OKT.', '#f6efdc')
             + ''.join(f'<circle cx="{x}" cy="{y}" r="4" fill="{RED}"/>' for x, y in ((305, 94), (404, 98), (310, 188), (406, 190))))
    # könyvespolc (78%, 20% → 1248, 180)
    b.append(f'<rect x="1140" y="70" width="230" height="250" fill="#6b4a2a" stroke="{INK}" stroke-width="2.4"/>')
    for r in range(3):
        y = 90 + r * 78
        b.append(f'<rect x="1150" y="{y+64}" width="210" height="8" fill="#4a2e1a"/>')
        x = 1156
        for k in range(11):
            w = 14 + (k * 7 + r * 5) % 9
            col = ['#7a2a1e', '#2f4f5f', '#5a6a3a', '#8a6a3a', '#3a3a5a'][(k + r) % 5]
            b.append(f'<rect x="{x}" y="{y+8+(k%3)*3}" width="{w}" height="{56-(k%3)*3}" fill="{col}" stroke="{INK}" stroke-width="1"/>')
            x += w + 2
    # prospektusállvány balra (9%, 50% → 144, 450)
    b.append(f'<rect x="78" y="260" width="136" height="380" fill="#8a6a3a" stroke="{INK}" stroke-width="2.4"/>')
    for r in range(5):
        y = 280 + r * 70
        b.append(f'<rect x="86" y="{y+48}" width="120" height="8" fill="#5a3a1e"/>')
        for k in range(3):
            b.append(doc_sheet(90 + k * 40, y, 34, 50, (k - 1) * 3, 3, None, ['#f6efdc', '#d9e6e2', '#f0dccc'][(k + r) % 3]))
    # vitrin a régió termékeivel jobbra (92%, 48% → 1472, 432)
    b.append(f'<rect x="1400" y="250" width="150" height="390" fill="#cfdcd8" stroke="{INK}" stroke-width="2.4" opacity="0.95"/>'
             f'<path d="M1420 260 L1460 630" stroke="#ffffff" stroke-width="8" opacity="0.4"/>')
    for r in range(3):
        y = 360 + r * 100
        b.append(f'<rect x="1406" y="{y}" width="138" height="6" fill="#8a6a3a"/>')
    b.append(''.join(f'<path d="M{x} 356 L{x} 316 Q{x} 300 {x+5} 296 L{x+5} 280 L{x+11} 280 L{x+11} 296 Q{x+16} 300 {x+16} 316 L{x+16} 356Z" fill="{c}" stroke="{INK}" stroke-width="1.2"/>' for x, c in ((1418, '#c8b45a'), (1446, '#9ab06a'), (1474, '#e0c87a'), (1502, '#c8b45a')))
             + f'<ellipse cx="1450" cy="452" rx="26" ry="8" fill="#ffffff" stroke="{INK}" stroke-width="1.2"/><path d="M1426 452 Q1430 430 1450 428 Q1470 430 1474 452" fill="#ffffff" stroke="{INK}" stroke-width="1.2"/><path d="M1436 444 q6 -8 12 0 q6 -8 12 0" stroke="#2f7a6a" stroke-width="1.6" fill="none"/>'
             + f'<rect x="1488" y="420" width="44" height="34" fill="#2a4a8a" stroke="{INK}" stroke-width="1.2"/>' + ''.join(f'<circle cx="{1494+(k%4)*10}" cy="{426+(k//4)*10}" r="2.4" fill="#e8eef6"/>' for k in range(12))
             + f'<rect x="1420" y="520" width="110" height="34" fill="#efe3c4" stroke="{INK}" stroke-width="1.2"/><text x="1475" y="543" font-family="Georgia, serif" font-size="15" fill="{INK}" text-anchor="middle">BOR · PORCELÁN</text>')
    # pult
    b.append(ground(640, '#b89a72'))
    b.append(f'<rect x="250" y="500" width="1100" height="40" fill="#7a5a3a" stroke="{INK}" stroke-width="2.4"/><rect x="270" y="540" width="1060" height="100" fill="#8a6a42" stroke="{INK}" stroke-width="2"/>'
             f'<rect x="270" y="540" width="1060" height="100" fill="url(#hatch)" opacity="0.35"/>'
             f'<text x="800" y="606" font-family="Georgia, serif" font-size="34" fill="#f3ead2" text-anchor="middle" letter-spacing="6">TOURINFORM</text>')
    # mappa a pulton (36%, 52% → 576, 468)
    b.append(f'<rect x="530" y="430" width="92" height="70" fill="#2f4f5f" stroke="{INK}" stroke-width="2"/>' + doc_sheet(540, 418, 70, 60, -6, 4, None, '#f6efdc'))
    # laptop a pulton (64%, 52% → 1024, 468)
    b.append(f'<path d="M980 498 L1070 498 L1080 504 L970 504Z" fill="#3a3a40" stroke="{INK}" stroke-width="1.6"/><rect x="984" y="436" width="82" height="62" rx="3" fill="#2a2a30" stroke="{INK}" stroke-width="1.6"/><rect x="990" y="442" width="70" height="50" fill="#9ab8c4"/>'
             f'<path d="M996 482 L1012 462 L1024 474 L1036 456 L1054 482Z" fill="#5a7a5a" opacity="0.8"/>')
    b.append(three(['reka', 'bence', 'clara']))
    scene('iroda.svg', 'A székesfehérvári Tourinform-iroda: falitérkép, rendezvénynaptár, könyvespolc, prospektusállvány, termékvitrin és pult, előtte három szereplő', 'SZÉKESFEHÉRVÁR · TOURINFORM-IRODA · NAPJAINKBAN', ''.join(b))

def keret(x, y, w, h, inner, fill='#efe3c4'):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#8a6a2a" stroke="{INK}" stroke-width="2.6"/>'
            f'<rect x="{x+10}" y="{y+10}" width="{w-20}" height="{h-20}" fill="{fill}" stroke="{INK}" stroke-width="1.2"/>' + inner)

def kiallitas():
    b = [f'<rect x="26" y="26" width="1548" height="614" fill="#3a2a2a"/>']
    b.append(f'<rect x="26" y="26" width="1548" height="614" fill="url(#hatchH)" opacity="0.18"/>')
    # fényfüzér a mennyezet alatt
    b.append(f'<path d="M26 60 Q300 110 560 60 Q800 110 1040 60 Q1300 110 1574 60" stroke="#2a2a20" stroke-width="2" fill="none"/>')
    b.append(''.join(f'<circle cx="{x}" cy="{60 + 40 * abs(((x - 26) % 520) / 520 - 0.5) * -1 + 20}" r="6" fill="{["#f2d26a", "#e8584a", "#7ac08a"][k % 3]}" opacity="0.95"/>' for k, x in enumerate(range(60, 1560, 60))))
    # tabló: Róma (22%, 22%)
    b.append(keret(250, 110, 210, 180, f'<path d="M290 270 L290 170 L420 170 L420 270 M280 170 L355 130 L430 170" stroke="{INK2}" stroke-width="3" fill="none"/><path d="M310 270 L310 180 M335 270 L335 180 M375 270 L375 180 M400 270 L400 180" stroke="{INK2}" stroke-width="5"/><text x="355" y="160" font-family="Georgia, serif" font-size="16" text-anchor="middle" fill="{INK}">ROMA</text>'))
    # vándortérkép középen (50%, 22%)
    b.append(keret(610, 90, 380, 230, f'<path d="M650 280 C680 200 700 160 760 150 C800 120 860 140 900 120 C940 130 960 170 950 210 C930 250 880 290 820 280 C760 300 700 300 650 280Z" fill="#e3d7a8" stroke="{INK2}" stroke-width="1.6"/>'
                 + ''.join(f'<circle cx="{x}" cy="{y}" r="6" fill="{RED}" stroke="{INK}" stroke-width="1"/>' for x, y in ((720, 180), (790, 240), (870, 170), (930, 260), (760, 150))), '#d9e6e2'))
    # középkori tárló (78%, 22%) – kis betlehem
    b.append(keret(1140, 110, 220, 180, f'<path d="M1190 270 L1190 200 L1250 160 L1310 200 L1310 270Z" fill="#8a6a42" stroke="{INK}" stroke-width="2"/><ellipse cx="1250" cy="250" rx="22" ry="9" fill="#e8d8a0" stroke="{INK}" stroke-width="1.2"/><circle cx="1250" cy="150" r="7" fill="#f2d26a"/>', '#2a2420'))
    # karácsonyfa balra (9%, 50%) – „19. századi” vitrin mellé
    b.append(f'<path d="M144 250 L80 420 L208 420Z M144 330 L60 540 L228 540Z" fill="#2f5a3a" stroke="{INK}" stroke-width="2.4"/><rect x="132" y="540" width="24" height="40" fill="#5a3a1e" stroke="{INK}" stroke-width="2"/><path d="M144 230 l8 18 -18 -11 h20 l-18 11z" fill="#f2d26a" stroke="{INK}" stroke-width="1"/>'
             + ''.join(f'<circle cx="{x}" cy="{y}" r="7" fill="{c}" stroke="{INK}" stroke-width="1"/>' for x, y, c in ((120, 380, '#c8302a'), (170, 400, '#f2d26a'), (100, 500, '#f2d26a'), (150, 470, '#c8302a'), (195, 515, '#3a6a9a'), (140, 300, '#3a6a9a'))))
    # tárlók a pulton: 19. sz. vitrin (36%, 52%) és naptárvitrin (64%, 52%)
    b.append(ground(640, '#4a3428'))
    b.append(f'<rect x="250" y="500" width="1100" height="30" fill="#2a1e1a" stroke="{INK}" stroke-width="2"/>')
    for cx, lab in ((576, 'XIX. SZ.'), (1024, 'NAPTÁRAK')):
        b.append(f'<rect x="{cx-70}" y="420" width="140" height="80" fill="#cfdcd8" stroke="{INK}" stroke-width="2.4" opacity="0.92"/><rect x="{cx-60}" y="450" width="120" height="40" fill="#efe3c4" stroke="{INK}" stroke-width="1.2"/>'
                 f'<text x="{cx}" y="476" font-family="Georgia, serif" font-size="15" text-anchor="middle" fill="{INK}">{lab}</text><path d="M{cx-60} 430 L{cx-30} 495" stroke="#ffffff" stroke-width="6" opacity="0.5"/>')
    # ajándékhozók tablója jobbra (92%, 48%)
    b.append(keret(1400, 250, 160, 260, ''.join(f'<rect x="{1418 + (k % 2) * 66}" y="{272 + (k // 2) * 76}" width="56" height="64" fill="{c}" stroke="{INK}" stroke-width="1.2"/>' for k, c in enumerate(['#c8302a', '#2f5a3a', '#3a6a9a', '#c8a24a', '#8a4a6a', '#5a6a3a']))))
    # újságkivágás a padon (64%, 68%) – külön tárgy
    b.append(f'<rect x="980" y="590" width="90" height="40" fill="#5a3a1e" stroke="{INK}" stroke-width="2"/>' + doc_sheet(990, 560, 70, 46, -5, 4, 'NEWS', '#f6efdc'))
    b.append(three(['marton', 'lili', 'gyula']))
    scene('kiallitas.svg', 'Múzeumi kiállítóterem karácsonyi díszben: fényfüzér, római tabló, vándortérkép, középkori tárló betlehemmel, karácsonyfa, két vitrin, ajándékhozók tablója és három szereplő', 'VÁROSI MÚZEUM · „A KARÁCSONY TÖRTÉNETE” · MEGNYITÓ ELŐTT', ''.join(b))

def katalogus():
    b = [f'<rect x="26" y="26" width="1548" height="614" fill="#ddd2b8"/>']
    for k in range(3):
        x = 140 + k * 480
        b.append(f'<rect x="{x}" y="80" width="360" height="230" fill="#1f2a3a" stroke="{INK}" stroke-width="3"/><path d="M{x+180} 80 L{x+180} 310 M{x} 195 L{x+360} 195" stroke="{INK}" stroke-width="2"/>'
                 + ''.join(f'<circle cx="{x + 30 + j * 47}" cy="{110 + (j * 37) % 180}" r="2.5" fill="#ffffff"/>' for j in range(7)))
    b.append(ground(560, '#a88a62'))
    b.append(f'<path d="M180 520 L1420 520 L1500 640 L100 640Z" fill="#7a5a3a" stroke="{INK}" stroke-width="2.6"/>')
    for k in range(5):
        b.append(doc_sheet(240 + k * 230, 470 + (k % 2) * 16, 170, 120, (k - 2) * 3, 6, ['KATALÓGUS', '336', '1223', '1818', '1843'][k], '#f6efdc'))
    b.append(f'<circle cx="1330" cy="520" r="30" fill="none" stroke="{RED}" stroke-width="5"/><path d="M1350 540 L1390 580" stroke="{INK}" stroke-width="8"/>')
    scene('katalogus.svg', 'Kurátori iroda téli estén: hosszú asztalon a kiállítási katalógus kinyomtatott oldalai és nagyító', 'A KURÁTOR IRODÁJA · A KATALÓGUS VÉGSŐ ELLENŐRZÉSE', ''.join(b))

def korrektura():
    b = [f'<rect x="26" y="26" width="1548" height="614" fill="#ddd2b8"/>']
    for k in range(3):
        x = 140 + k * 480
        b.append(f'<rect x="{x}" y="80" width="360" height="230" fill="#cfd8d6" stroke="{INK}" stroke-width="3"/><path d="M{x+180} 80 L{x+180} 310 M{x} 195 L{x+360} 195" stroke="{INK}" stroke-width="2"/>')
    b.append(ground(560, '#a88a62'))
    b.append(f'<path d="M180 520 L1420 520 L1500 640 L100 640Z" fill="#7a5a3a" stroke="{INK}" stroke-width="2.6"/>')
    for k in range(5):
        b.append(doc_sheet(240 + k * 230, 470 + (k % 2) * 16, 170, 120, (k - 2) * 3, 6, ['GYŐR?', 'FEHÉRVÁR', 'HEREND', 'TATA', 'VESZPRÉM'][k] if k else 'KALAUZ', '#f6efdc'))
    b.append(f'<circle cx="1330" cy="520" r="30" fill="none" stroke="{RED}" stroke-width="5"/><path d="M1350 540 L1390 580" stroke="{INK}" stroke-width="8"/>'
             f'<rect x="140" y="430" width="70" height="40" fill="{RED}" stroke="{INK}" stroke-width="2"/><rect x="164" y="400" width="22" height="34" fill="#6b4a2a" stroke="{INK}" stroke-width="2"/>')
    scene('korrektura.svg', 'Korrektúraterem: hosszú asztalon a kalauz kinyomtatott oldalai, pecsét és nagyító', 'KORREKTÚRA · A KALAUZ VÉGSŐ ELLENŐRZÉSE', ''.join(b))

# ============================================================== PORTRÉK
def portrait(key, title):
    o = P[key]
    fig = figure(120, 668, 600, o)
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 240" role="img" aria-label="{title}"><title>{title}</title>'
           f'<defs>{DEFS}<clipPath id="pc"><rect width="240" height="240" rx="20"/></clipPath><clipPath id="ov"><ellipse cx="120" cy="124" rx="96" ry="108"/></clipPath></defs>'
           f'<g clip-path="url(#pc)"><rect width="240" height="240" fill="url(#paper)"/>'
           f'<ellipse cx="120" cy="124" rx="96" ry="108" fill="#e6d6b0"/><ellipse cx="120" cy="124" rx="96" ry="108" fill="url(#hatch)" opacity="0.35"/>'
           f'<g clip-path="url(#ov)">{fig}</g>'
           f'<ellipse cx="120" cy="124" rx="96" ry="108" fill="none" stroke="{INK}" stroke-width="3"/><ellipse cx="120" cy="124" rx="102" ry="114" fill="none" stroke="{INK}" stroke-width="1"/>'
           f'<rect width="240" height="240" filter="url(#grain)"/>'
           f'<rect x="2" y="2" width="236" height="236" rx="19" fill="none" stroke="#8a6a3a" stroke-width="3"/></g></svg>')
    open(os.path.join(OUT, 'portraits', f'{key}.svg'), 'w').write(svg)

NAMES = {'titkar': 'Fazekas Ödön', 'tudosito': 'Claire Dubois', 'terkepesz': 'Szilágyi Gerő', 'gyorsiro': 'Bodnár Klára', 'kisgazda': 'Varga Imre',
         'tiszt': 'Kelemen Ákos', 'banktiszt': 'Rosta Endre', 'tanito': 'Juhász Ilona', 'jegyzo': 'Pintér Lajos', 'gazda': 'Kis Bálint',
         'munkanelk': 'Horváth Jenő', 'penztaros': 'Szőke Margit', 'ujsagiro': 'Dénes Pál', 'szaksz': 'Major Teréz', 'mernok': 'Lukács Béla',
         'polgar': 'Nagy Ilona', 'honved': 'Takács Gyula', 'ugyved': 'Dr. Kertész Pál', 'livia': 'Livia',
         'anna': 'Kertész Anna', 'reka': 'Szabó Réka', 'bence': 'Molnár Bence', 'clara': 'Clara Hoffmann',
         'eva': 'Dr. Kovács Éva', 'marton': 'Fekete Márton', 'lili': 'Szabó Lili', 'gyula': 'Horváth Gyula'}
PORTRAITS = ['eva', 'marton', 'lili', 'gyula']

def portraits():
    for k in PORTRAITS:
        portrait(k, f'{NAMES[k]} portréja')

# A karácsonyi jelenetek és portrék 2026. 12. 10. óta a scripts/make_papercut.py-ban készülnek (papírkivágásos, animált stílus).
ALL = []
if __name__ == '__main__':
    import sys
    os.makedirs(os.path.join(OUT, 'scenes'), exist_ok=True)
    os.makedirs(os.path.join(OUT, 'portraits'), exist_ok=True)
    for w in (sys.argv[1:] or ALL):
        globals()[w]()
    print('kész')
