"""Builds _partials/shop.qmd: the illustrated Tick & Tea shop with hover/tap animations
and a linked prefix tree. Run once; the output is plain HTML/SVG/CSS/JS inside a Quarto raw block."""
import math, sys

OUT = sys.argv[1] if len(sys.argv) > 1 else "_partials/shop.qmd"  # run from the project root

BRASS, BRASS_D, BRASS_L = "#C08A2E", "#7A5520", "#E2B85C"
CREAM, UMBER, INK = "#FBF6EC", "#4A3222", "#2B2118"
CHINA, BLUE = "#F7F2E6", "#3F5C7A"
GREEN, GREEN_D, GOLD = "#2F5A46", "#1F3D2F", "#D9A441"
RED = "#9B2C2C"
LEATHER, LEATHER_D = "#6B4423", "#4A2E18"

def ticks(cx, cy, r1, r2, n, w, color):
    out = []
    for k in range(n):
        a = 2 * math.pi * k / n
        x1, y1 = cx + r1 * math.sin(a), cy - r1 * math.cos(a)
        x2, y2 = cx + r2 * math.sin(a), cy - r2 * math.cos(a)
        out.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color}" stroke-width="{w}"/>')
    return "".join(out)

def hand(cls, cx, cy, length, dx, dy, width):
    # invisible circle centred on the pivot makes the group's bounding box centre = pivot
    return (f'<g class="{cls}"><circle cx="{cx}" cy="{cy}" r="{length}" fill="none"/>'
            f'<line x1="{cx}" y1="{cy}" x2="{cx+dx}" y2="{cy+dy}" stroke="{INK}" stroke-width="{width}" stroke-linecap="round"/></g>')

def steam(points, cls="emp-steam"):
    paths = "".join(
        f'<path class="emp-wisp" style="animation-delay:{i*0.6:.1f}s" d="M{x} {y} c-6 -7 6 -13 0 -22 c-5 -6 4 -11 1 -17" '
        f'fill="none" stroke="#B8A88A" stroke-width="2.6" stroke-linecap="round"/>'
        for i, (x, y) in enumerate(points))
    return f'<g class="{cls}">{paths}</g>'

ITEMS = [
    # key, code, name, note, x, shelf_y, hit (x,y,w,h), svg
    ("watch", "1,1", "Pocket watch",
     "Our main character. Everything on the tick shelf shares its first token.", 130, 250,
     (-62, -132, 116, 132),
     f'''<ellipse cx="-34" cy="-3" rx="24" ry="5" fill="{UMBER}"/>
<rect x="-37" y="-118" width="6" height="115" rx="2" fill="#5A3820"/>
<path d="M-34 -116 H0 V-110" fill="none" stroke="#5A3820" stroke-width="5" stroke-linecap="round"/>
<g class="emp-swing">
  <line x1="0" y1="-110" x2="0" y2="-82" stroke="{BRASS_D}" stroke-width="2" stroke-dasharray="3 2"/>
  <circle cx="0" cy="-80" r="5" fill="none" stroke="{BRASS}" stroke-width="3"/>
  <rect x="-4" y="-78" width="8" height="5" rx="1" fill="{BRASS_D}"/>
  <circle cx="0" cy="-46" r="28" fill="{BRASS}" stroke="{BRASS_D}" stroke-width="3"/>
  <circle cx="0" cy="-46" r="22" fill="{CREAM}" stroke="{BRASS_D}" stroke-width="1"/>
  {ticks(0, -46, 18, 21, 12, 1.4, UMBER)}
  {hand("emp-hand-h", 0, -46, 11, 7, -8, 2.4)}
  {hand("emp-hand-m", 0, -46, 17, 0, -16, 1.6)}
  <circle cx="0" cy="-46" r="2" fill="{INK}"/>
</g>'''),
    ("wristwatch", "1,2", "Wristwatch",
     "The watch's closest sibling: same shelf, same job. It shares the first token.", 290, 250,
     (-40, -122, 80, 122),
     f'''<ellipse cx="0" cy="-5" rx="34" ry="6" fill="#7A4E2D"/>
<g class="emp-wobble">
  <rect x="-13" y="-114" width="26" height="44" rx="6" fill="{LEATHER}" stroke="{LEATHER_D}" stroke-width="1.5"/>
  <rect x="-15" y="-118" width="30" height="9" rx="2" fill="none" stroke="{BRASS_D}" stroke-width="2.5"/>
  <line x1="0" y1="-118" x2="0" y2="-108" stroke="{BRASS_D}" stroke-width="2"/>
  <rect x="-13" y="-42" width="26" height="34" rx="6" fill="{LEATHER}" stroke="{LEATHER_D}" stroke-width="1.5"/>
  <g fill="{LEATHER_D}"><circle cx="0" cy="-30" r="1.8"/><circle cx="0" cy="-21" r="1.8"/></g>
  <rect x="24" y="-61" width="7" height="9" rx="2" fill="{BRASS_D}"/>
  <circle cx="0" cy="-56" r="26" fill="{BRASS}" stroke="{BRASS_D}" stroke-width="3"/>
  <circle cx="0" cy="-56" r="20" fill="{CREAM}" stroke="{BRASS_D}" stroke-width="1"/>
  {ticks(0, -56, 16, 19, 12, 1.2, UMBER)}
  {hand("emp-hand-h", 0, -56, 10, 6, -7, 2.2)}
  {hand("emp-hand-m", 0, -56, 15, 0, -14, 1.5)}
  <circle cx="0" cy="-56" r="1.8" fill="{INK}"/>
</g>'''),
    ("alarm", "1,3", "Alarm clock",
     "Another thing that ticks, so it lives on the watch's branch of the tree.", 450, 250,
     (-50, -124, 100, 124),
     f'''<g class="emp-shake">
  <line x1="-20" y1="-22" x2="-30" y2="-2" stroke="{UMBER}" stroke-width="5" stroke-linecap="round"/>
  <line x1="20" y1="-22" x2="30" y2="-2" stroke="{UMBER}" stroke-width="5" stroke-linecap="round"/>
  <circle cx="-24" cy="-90" r="14" fill="{BRASS}" stroke="{BRASS_D}" stroke-width="2.5"/>
  <circle cx="24" cy="-90" r="14" fill="{BRASS}" stroke="{BRASS_D}" stroke-width="2.5"/>
  <g class="emp-hammer"><line x1="0" y1="-86" x2="0" y2="-104" stroke="{BRASS_D}" stroke-width="3"/>
    <circle cx="0" cy="-106" r="4.5" fill="{BRASS_D}"/></g>
  <circle cx="0" cy="-52" r="36" fill="{RED}" stroke="#6E1F1F" stroke-width="3"/>
  <circle cx="0" cy="-52" r="28" fill="{CREAM}" stroke="#6E1F1F" stroke-width="1"/>
  {ticks(0, -52, 22, 26, 12, 1.4, UMBER)}
  {hand("emp-hand-h", 0, -52, 13, 9, -9, 2.6)}
  {hand("emp-hand-m", 0, -52, 21, 0, -20, 1.8)}
  <circle cx="0" cy="-52" r="2.2" fill="{INK}"/>
</g>
<g class="emp-ringmarks" fill="none" stroke="{RED}" stroke-width="2.5" stroke-linecap="round">
  <path d="M-46 -104 q-8 6 -6 16 M-54 -112 q-12 10 -9 26"/>
  <path d="M46 -104 q8 6 6 16 M54 -112 q12 10 9 26"/>
</g>'''),
    ("hourglass", "1,4", "Hourglass",
     "A timepiece that never ticks. People buy it to time their tea. Keep an eye on it.", 610, 250,
     (-36, -118, 72, 118),
     f'''<rect x="-30" y="-114" width="60" height="9" rx="3" fill="#7A4E2D"/>
<rect x="-30" y="-9" width="60" height="9" rx="3" fill="#7A4E2D"/>
<rect x="-27" y="-106" width="5" height="98" fill="#5A3820"/>
<rect x="22" y="-106" width="5" height="98" fill="#5A3820"/>
<path class="emp-sand-top" d="M-15 -90 H15 C12 -76 4 -66 0 -61 C-4 -66 -12 -76 -15 -90 Z" fill="{GOLD}"/>
<line class="emp-sand-stream" x1="0" y1="-60" x2="0" y2="-14" stroke="{GOLD}" stroke-width="2" stroke-dasharray="3 3"/>
<path class="emp-sand-bot" d="M-18 -10 C-12 -22 -4 -28 0 -28 C4 -28 12 -22 18 -10 Z" fill="{GOLD}"/>
<path d="M-19 -105 C-19 -78 -4 -66 -3 -57 C-4 -48 -19 -36 -19 -9 H19 C19 -36 4 -48 3 -57 C4 -66 19 -78 19 -105 Z"
  fill="#DCE8EA" fill-opacity=".35" stroke="#8FA6AD" stroke-width="2"/>
<path d="M-13 -98 C-13 -84 -8 -76 -5 -71" fill="none" stroke="#FFFFFF" stroke-width="2.5" stroke-linecap="round" opacity=".7"/>'''),
    ("teapot", "2,1", "Teapot",
     "Far away in the tree: it shares no token with the watch.", 130, 410,
     (-66, -108, 142, 108),
     f'''<g class="emp-pot">
  <path d="M-36 -54 C-62 -56 -62 -22 -34 -26" fill="none" stroke="{BLUE}" stroke-width="5" stroke-linecap="round"/>
  <path d="M34 -42 C52 -48 54 -62 66 -70 L71 -65 C61 -56 57 -38 36 -26 Z" fill="{CHINA}" stroke="{BLUE}" stroke-width="2"/>
  <rect x="-20" y="-9" width="40" height="9" rx="3" fill="{CHINA}" stroke="{BLUE}" stroke-width="2"/>
  <ellipse cx="0" cy="-38" rx="38" ry="32" fill="{CHINA}" stroke="{BLUE}" stroke-width="2.5"/>
  <path d="M-35 -44 Q0 -32 35 -44" fill="none" stroke="{BLUE}" stroke-width="2"/>
  <g fill="{BLUE}"><circle cx="-18" cy="-28" r="3"/><circle cx="0" cy="-24" r="3.4"/><circle cx="18" cy="-28" r="3"/></g>
  <ellipse cx="0" cy="-68" rx="20" ry="5" fill="{CHINA}" stroke="{BLUE}" stroke-width="2"/>
  <circle cx="0" cy="-77" r="5" fill="{BLUE}"/>
  {steam([(70, -74), (62, -78)])}
</g>'''),
    ("teacup", "2,2", "Teacup",
     "On the tea branch, right next to the teapot.", 290, 410,
     (-48, -96, 100, 96),
     f'''<ellipse cx="0" cy="-5" rx="44" ry="7" fill="{CHINA}" stroke="{BLUE}" stroke-width="2"/>
<g class="emp-cup">
  <path d="M27 -42 C45 -44 43 -20 21 -22" fill="none" stroke="{BLUE}" stroke-width="4"/>
  <path d="M-28 -50 L28 -50 C26 -24 16 -11 0 -11 C-16 -11 -26 -24 -28 -50 Z" fill="{CHINA}" stroke="{BLUE}" stroke-width="2.5"/>
  <ellipse cx="0" cy="-50" rx="28" ry="5" fill="#8A5A2B" stroke="{BLUE}" stroke-width="2"/>
  <g fill="{BLUE}" opacity=".75"><circle cx="-10" cy="-32" r="3"/><circle cx="0" cy="-27" r="3"/><circle cx="10" cy="-32" r="3"/></g>
  {steam([(-8, -58), (8, -60)])}
</g>'''),
    ("tin", "2,3", "Tea tin",
     "Shares the first token with the teapot and the teacup; nothing in common with the watch.", 450, 410,
     (-42, -112, 84, 112),
     f'''<g fill="#4B2E1A"><ellipse cx="-10" cy="-86" rx="6" ry="3"/><ellipse cx="4" cy="-87" rx="7" ry="3"/><ellipse cx="15" cy="-85" rx="5" ry="2.5"/></g>
<rect x="-30" y="-84" width="60" height="84" rx="3" fill="{GREEN}" stroke="{GREEN_D}" stroke-width="2"/>
<rect x="-30" y="-14" width="60" height="5" fill="{GOLD}"/>
<rect x="-30" y="-78" width="60" height="4" fill="{GOLD}"/>
<rect x="-22" y="-64" width="44" height="38" rx="3" fill="#F3E3B5" stroke="{GOLD}" stroke-width="1.5"/>
<text x="0" y="-42" text-anchor="middle" font-family="Fraunces, Georgia, serif" font-size="14" font-weight="700" fill="{GREEN}">TEA</text>
<text x="0" y="-31" text-anchor="middle" font-family="Fraunces, Georgia, serif" font-size="7" letter-spacing="1.5" fill="{GREEN}">LEAF</text>
<g class="emp-lid"><rect x="-33" y="-95" width="66" height="12" rx="3" fill="#234A39" stroke="{GREEN_D}" stroke-width="2"/>
  <rect x="-8" y="-99" width="16" height="5" rx="2" fill="{GOLD}"/></g>'''),
    ("sugar", "2,4", "Sugar bowl",
     "The last seat on the tea shelf. It shares no token with the watch.", 610, 410,
     (-48, -100, 96, 100),
     f'''<ellipse cx="0" cy="-50" rx="33" ry="7" fill="#E9DFC8" stroke="{BLUE}" stroke-width="2"/>
'''
     + "".join(
         f'<g class="emp-sweet" style="animation-delay:{i * 0.12:.2f}s"><rect x="{x}" y="{y}" width="13" height="13" rx="2" '
         f'fill="#FFFFFF" stroke="#B8A88A" stroke-width="1.2"/></g>'
         for i, (x, y) in enumerate([(-20, -62), (-6, -65), (8, -61)]))
     + f'''
<rect x="-16" y="-9" width="32" height="9" rx="3" fill="{CHINA}" stroke="{BLUE}" stroke-width="2"/>
<path d="M-33 -44 C-46 -45 -46 -26 -30 -28" fill="none" stroke="{BLUE}" stroke-width="4"/>
<path d="M33 -44 C46 -45 46 -26 30 -28" fill="none" stroke="{BLUE}" stroke-width="4"/>
<path d="M-34 -50 C-34 -20 -20 -9 0 -9 C20 -9 34 -20 34 -50 C20 -46 -20 -46 -34 -50 Z" fill="{CHINA}" stroke="{BLUE}" stroke-width="2.5"/>
<g fill="{BLUE}"><circle cx="-16" cy="-30" r="3"/><circle cx="0" cy="-26" r="3.4"/><circle cx="16" cy="-30" r="3"/></g>
<g class="emp-lid">
  <path d="M-30 -52 C-26 -72 26 -72 30 -52 Z" fill="{CHINA}" stroke="{BLUE}" stroke-width="2.5"/>
  <ellipse cx="0" cy="-52" rx="32" ry="5" fill="{CHINA}" stroke="{BLUE}" stroke-width="2"/>
  <circle cx="0" cy="-73" r="5" fill="{BLUE}"/>
</g>'''),
]

def shelf(y, label):
    return f'''<rect x="28" y="{y}" width="664" height="14" fill="#7A4E2D"/>
<rect x="28" y="{y+14}" width="664" height="6" fill="#5A3820"/>
<path d="M60 {y+20} l0 22 l22 -22z M660 {y+20} l0 22 l-22 -22z" fill="#5A3820"/>
<g><circle cx="52" cy="{y-34}" r="17" fill="{BRASS}" stroke="{BRASS_D}" stroke-width="2.5"/>
<text x="52" y="{y-28}" text-anchor="middle" font-family="Fraunces, Georgia, serif" font-size="18" font-weight="700" fill="{UMBER}">{label}</text></g>'''

def tag(x, y, code):
    a, b = code.split(",")
    return (f'<line x1="{x}" y1="{y+14}" x2="{x}" y2="{y+20}" stroke="#5A3820" stroke-width="1"/>'
            f'<rect x="{x-21}" y="{y+19}" width="42" height="17" rx="3" fill="#FBF0D6" stroke="#B79B73" stroke-width="1"/>'
            f'<text x="{x}" y="{y+31.5}" text-anchor="middle" font-family="Literata, Georgia, serif" font-size="11.5" fill="{UMBER}">({a},{b})</text>')

def lamp(x, side):
    arm = f'M{-81 if side < 0 else 81} -8 h{70 if side < 0 else -70} v10'
    return f'''<g transform="translate({x},52)">
<circle class="emp-glow" cx="0" cy="18" r="30" fill="url(#emp-glow)"/>
<path d="{arm}" fill="none" stroke="{UMBER}" stroke-width="4"/>
<polygon points="-12,2 12,2 8,-5 -8,-5" fill="{UMBER}"/>
<polygon points="-10,2 10,2 14,34 -14,34" fill="#FBE7B5" stroke="{UMBER}" stroke-width="2"/>
<ellipse class="emp-flame" cx="0" cy="21" rx="4" ry="8" fill="#F2B33D"/>
<rect x="-16" y="34" width="32" height="5" rx="1" fill="{UMBER}"/></g>'''

items_svg = []
for key, code, name, note, x, sy, hit, body in ITEMS:
    hx, hy, hw, hh = hit
    items_svg.append(
        f'<g class="emp-item" data-code="{code}" data-name="{name}" data-note="{note}" '
        f'tabindex="0" role="button" aria-label="{name}, name ({code.replace(",", ", ")})">'
        f'<g transform="translate({x},{sy})"><rect class="emp-hit" x="{hx}" y="{hy}" width="{hw}" height="{hh}" fill="#000" fill-opacity="0"/>'
        f'{body}</g></g>')
    items_svg.append(tag(x, sy, code))

shop_svg = f'''<svg class="emp-shop" viewBox="0 0 720 470" xmlns="http://www.w3.org/2000/svg" role="group" aria-label="Tick and Tea, a small shop with eight items on two shelves">
<defs>
  <pattern id="emp-paper" width="26" height="26" patternUnits="userSpaceOnUse"><rect width="26" height="26" fill="#F1E4CA"/><rect width="9" height="26" fill="#ECDcBF"/></pattern>
  <radialGradient id="emp-glow"><stop offset="0" stop-color="#F2B33D" stop-opacity=".55"/><stop offset="1" stop-color="#F2B33D" stop-opacity="0"/></radialGradient>
</defs>
<rect width="720" height="470" rx="14" fill="#3A2618"/>
<rect x="14" y="14" width="692" height="442" rx="8" fill="url(#emp-paper)"/>
{lamp(95, -1)}{lamp(625, 1)}
<rect x="150" y="28" width="420" height="64" rx="6" fill="{UMBER}" stroke="#C2652A" stroke-width="3"/>
<rect x="157" y="35" width="406" height="50" rx="3" fill="none" stroke="#E9B98F" stroke-width="1"/>
<text x="360" y="64" text-anchor="middle" font-family="Fraunces, Georgia, serif" font-size="25" font-weight="700" letter-spacing="3" fill="#F3D9A8">TICK &amp; TEA</text>
<text x="360" y="80" text-anchor="middle" font-family="Fraunces, Georgia, serif" font-size="10.5" letter-spacing="1.5" fill="#E9B98F">THINGS THAT TICK · THINGS FOR TEA</text>
{shelf(250, "1")}{shelf(410, "2")}
{"".join(items_svg)}
</svg>'''

# ---- prefix tree -------------------------------------------------------------
LEAF_X = {"1,1": 60, "1,2": 140, "1,3": 220, "1,4": 300, "2,1": 420, "2,2": 500, "2,3": 580, "2,4": 660}
SHORT = {"1,1": "watch", "1,2": "wristwatch", "1,3": "alarm", "1,4": "hourglass",
         "2,1": "teapot", "2,2": "teacup", "2,3": "tea tin", "2,4": "sugar"}
NODE_X = {"1": 180, "2": 540}
tree = [f'<path class="emp-edge" data-branch="{b}" d="M360 30 L{NODE_X[b]} 96"/>' for b in "12"]
for code, lx in LEAF_X.items():
    tree.append(f'<path class="emp-edge" data-code="{code}" d="M{NODE_X[code[0]]} 112 L{lx} 172"/>')
tree.append(f'<circle cx="360" cy="28" r="20" fill="{UMBER}"/><text x="360" y="32" text-anchor="middle" font-size="11" fill="{CREAM}">root</text>')
for b, word in (("1", "tick"), ("2", "tea")):
    tree.append(f'<g class="emp-node" data-branch="{b}"><rect x="{NODE_X[b]-62}" y="88" width="124" height="30" rx="8"/>'
                f'<text x="{NODE_X[b]}" y="108" text-anchor="middle" font-size="13.5">{b} · {word}</text></g>')
for code, lx in LEAF_X.items():
    a, b = code.split(",")
    tree.append(f'<g class="emp-leaf" data-code="{code}"><circle cx="{lx}" cy="178" r="8"/>'
                f'<text x="{lx}" y="206" text-anchor="middle" font-size="13">{SHORT[code]}</text>'
                f'<text x="{lx}" y="222" text-anchor="middle" font-size="12">({a},{b})</text></g>')
tree_svg = (f'<svg class="emp-tree" viewBox="0 0 720 232" xmlns="http://www.w3.org/2000/svg" '
            f'font-family="Literata, Georgia, serif" aria-label="The shop as a prefix tree">{"".join(tree)}</svg>')

CSS = """
.emp { margin: 2rem 0 2.2rem; }
.emp svg { display: block; width: 100%; height: auto; }
.emp-shop { border-radius: 14px; box-shadow: 0 10px 28px rgba(43,33,24,.22); }
.emp-item { cursor: pointer; outline: none; }
.emp-item:focus-visible .emp-hit { stroke: #C2652A; stroke-width: 2; stroke-dasharray: 4 3; stroke-opacity: 1; }
.emp-shop g, .emp-shop path, .emp-shop polygon { transform-box: fill-box; }

/* gas lamps: always flicker softly */
.emp-glow { animation: emp-flicker 3.2s ease-in-out infinite; }
.emp-flame { transform-origin: 50% 100%; animation: emp-flame 1.6s ease-in-out infinite; }

/* resting state of moving parts */
.emp-swing { transform-origin: 50% 0%; }
.emp-shake, .emp-cup { transform-origin: 50% 100%; }
.emp-pot { transform-origin: 15% 100%; }
.emp-hand-h, .emp-hand-m { transform-origin: 50% 50%; }
.emp-wobble { transform-origin: 50% 100%; }
.emp-hammer { transform-origin: 50% 100%; }
.emp-ringmarks { opacity: 0; transition: opacity .2s; }
.emp-sand-top, .emp-sand-bot { transform-origin: 50% 100%; }
.emp-sand-bot { transform: scaleY(.45); }
.emp-sand-stream { opacity: 0; }
.emp-lid { transform-origin: 0% 100%; transition: transform .45s cubic-bezier(.3,1.5,.5,1); }
.emp-wisp { opacity: 0; }

/* active: hovered with a mouse, tapped, or focused */
.emp-item.on .emp-swing { animation: emp-swing 1.5s ease-in-out infinite alternate; }
.emp-item.on .emp-hand-m { animation: emp-spin 2s linear infinite; }
.emp-item.on .emp-hand-h { animation: emp-spin 24s linear infinite; }
.emp-item.on .emp-shake { animation: emp-ring .45s ease-in-out infinite; }
.emp-item.on .emp-wobble { animation: emp-tick 1s steps(1) infinite; }
.emp-item.on .emp-hammer { animation: emp-hammer .12s linear infinite alternate; }
.emp-item.on .emp-ringmarks { opacity: 1; animation: emp-flicker .5s linear infinite; }
.emp-item.on .emp-sand-top { animation: emp-drain 3.2s linear forwards; }
.emp-item.on .emp-sand-bot { animation: emp-fill 3.2s linear forwards; }
.emp-item.on .emp-sand-stream { opacity: 1; animation: emp-pour-sand .4s linear 8; }
.emp-item.on .emp-pot { animation: emp-pour 2.4s ease-in-out infinite; }
.emp-item.on .emp-wisp { animation: emp-steam 1.8s ease-out infinite; }
.emp-item.on .emp-lid { transform: translate(-4px, -16px) rotate(-16deg); }
.emp-item.on .emp-cup { animation: emp-rattle .3s linear infinite; }
.emp-item.on .emp-sweet { animation: emp-hop .5s ease-in-out infinite alternate; }

@keyframes emp-flicker { 0%,100% { opacity: .85 } 40% { opacity: 1 } 55% { opacity: .7 } 70% { opacity: .95 } }
@keyframes emp-flame { 0%,100% { transform: scale(1, 1) } 50% { transform: scale(.9, 1.12) } }
@keyframes emp-swing { from { transform: rotate(-10deg) } to { transform: rotate(10deg) } }
@keyframes emp-spin { to { transform: rotate(360deg) } }
@keyframes emp-ring { 0%,100% { transform: rotate(0) } 25% { transform: rotate(-3deg) } 75% { transform: rotate(3deg) } }
@keyframes emp-tick { 0% { transform: rotate(-1.5deg) } 50% { transform: rotate(1.5deg) } }
@keyframes emp-hammer { from { transform: rotate(-22deg) } to { transform: rotate(22deg) } }
@keyframes emp-drain { from { transform: scaleY(1) } to { transform: scaleY(.25) } }
@keyframes emp-fill { from { transform: scaleY(.45) } to { transform: scaleY(1.2) } }
@keyframes emp-pour-sand { to { stroke-dashoffset: -6 } }
@keyframes emp-pour { 0%,100% { transform: rotate(0) } 45%,60% { transform: rotate(13deg) } }
@keyframes emp-steam { 0% { opacity: 0; transform: translateY(4px) } 35% { opacity: .85 } 100% { opacity: 0; transform: translateY(-16px) } }
@keyframes emp-rattle { 0%,100% { transform: rotate(0) } 25% { transform: rotate(-2.5deg) } 75% { transform: rotate(2.5deg) } }
@keyframes emp-hop { from { transform: translateY(0) } to { transform: translateY(-6px) } }

/* caption under the shop */
.emp-caption { margin: .9rem 0 .2rem; padding: .55rem .9rem; min-height: 3.2em;
  background: #F1E4CA; border-left: 4px solid #C2652A; border-radius: 4px; font-size: .95rem; }
.emp-caption b { font-family: "Fraunces", Georgia, serif; color: #4A3222; }
.emp-caption .emp-code { font-family: "Fraunces", Georgia, serif; color: #8C3B1E; white-space: nowrap; }
.emp-hint { display: block; font-size: .8rem; font-style: normal; color: #5C4633; margin-top: .15rem; }

/* tree */
.emp-tree { margin-top: .6rem; }
.emp-edge { fill: none; stroke: #B79B73; stroke-width: 2; transition: stroke .25s, stroke-width .25s; }
.emp-edge.lit { stroke: #C2652A; stroke-width: 4.5; }
.emp-node rect { fill: #F1E4CA; stroke: #4A3222; stroke-width: 2; transition: fill .25s; }
.emp-node text { fill: #2B2118; }
.emp-node.lit rect { fill: #F6D9BD; stroke: #C2652A; }
.emp-leaf circle { fill: #4A3222; transition: fill .25s, r .25s; }
.emp-leaf text { fill: #2B2118; }
.emp-leaf.lit circle { fill: #C2652A; r: 10px; }
.emp-leaf.lit text { fill: #8C3B1E; font-weight: 700; }

@media (prefers-reduced-motion: reduce) {
  .emp *, .emp *::before { animation: none !important; transition: none !important; }
}
"""

JS = """
(function () {
  document.querySelectorAll('.emp').forEach(function (root) {
    var items = root.querySelectorAll('.emp-item');
    var cap = root.querySelector('.emp-caption');
    var hint = cap.querySelector('.emp-hint').outerHTML;
    var hero = root.dataset.hero || '1,1';

    function light(code) {
      var branch = code.split(',')[0];
      root.querySelectorAll('.emp-edge, .emp-node, .emp-leaf').forEach(function (el) {
        var on = el.dataset.code ? el.dataset.code === code : el.dataset.branch === branch;
        el.classList.toggle('lit', on);
      });
    }
    function select(item) {
      var code = item.dataset.code;
      var name = document.createElement('b'); name.textContent = item.dataset.name;
      var c = document.createElement('span'); c.className = 'emp-code'; c.textContent = '(' + code.replace(',', ', ') + ')';
      cap.innerHTML = '';
      cap.appendChild(name);
      cap.appendChild(document.createTextNode(' · name '));
      cap.appendChild(c);
      cap.appendChild(document.createTextNode('. ' + item.dataset.note));
      cap.insertAdjacentHTML('beforeend', hint);
      light(code);
    }
    function stopAll(except) {
      items.forEach(function (i) { if (i !== except) i.classList.remove('on'); });
    }
    function play(item) {
      stopAll(item);
      item.classList.remove('on');
      void item.getBoundingClientRect();      // restart one-shot animations
      item.classList.add('on');
      select(item);
    }

    items.forEach(function (item) {
      item.addEventListener('pointerenter', function (e) { if (e.pointerType === 'mouse') play(item); });
      item.addEventListener('pointerleave', function (e) { if (e.pointerType === 'mouse') item.classList.remove('on'); });
      item.addEventListener('click', function (e) {
        e.stopPropagation();
        if (item.classList.contains('on') && e.pointerType !== 'mouse') item.classList.remove('on'); else play(item);
      });
      item.addEventListener('keydown', function (e) {
        if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); play(item); }
      });
      item.addEventListener('focus', function () { select(item); });
      item.addEventListener('blur', function () { item.classList.remove('on'); });
    });
    document.addEventListener('click', function (e) { if (!root.contains(e.target)) stopAll(null); });

    var first = root.querySelector('.emp-item[data-code="' + hero + '"]');
    if (first) select(first);
  });
})();
"""

html = f'''```{{=html}}
<figure class="emp" data-hero="1,1">
<style>{CSS}</style>
{shop_svg}
<p class="emp-caption" aria-live="polite"><span class="emp-hint">Hover over an item, or tap it on a phone, to read its name.</span></p>
{tree_svg}
<figcaption>Tick &amp; Tea and its prefix tree. Each item's name is a path: first token = shelf, second token = place on the shelf.</figcaption>
<script>{JS}</script>
</figure>
```
'''
# ---- standalone preview picture (landing-page card) ----------------------------
# The same shop as a self-contained SVG file, with a few items always animated (pocket watch, teapot,
# teacup, hourglass) and the lamps flickering. It is shown on the post's card in the listing.
PREVIEW = "posts/part-1-whats-in-a-name/tick-and-tea.svg"
PREVIEW_ON = ("1,1", "2,1", "2,2", "1,4")
preview_css = CSS.split("/* caption under the shop */")[0].replace(".emp *", "*").replace(".emp-item.on", ".emp-item.on")
preview_svg = shop_svg.replace('<svg class="emp-shop"', '<svg class="emp-shop" width="720" height="470"', 1)
for code in PREVIEW_ON:
    preview_svg = preview_svg.replace(f'<g class="emp-item" data-code="{code}"', f'<g class="emp-item on" data-code="{code}"', 1)
preview_svg = preview_svg.replace("</defs>", "</defs><style>" + preview_css
                                  + "@media (prefers-reduced-motion: reduce) { * { animation: none !important; } }</style>", 1)

if __name__ == "__main__":   # importable: tools/build_pipeline.py reuses ITEMS and the drawing helpers
    with open(OUT, "w") as f:
        f.write("<!-- Generated by tools/build_shop.py. Include in a post with: {{{< include /_partials/shop.qmd >}}} -->\n\n" + html)
    print("wrote", OUT, len(html), "chars")
    with open(PREVIEW, "w") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n' + preview_svg)
    print("wrote", PREVIEW, len(preview_svg), "chars")
