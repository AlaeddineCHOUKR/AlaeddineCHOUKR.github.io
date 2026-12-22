"""Builds _partials/pipeline.qmd: FLASH's whole pipeline as an animated storyboard in eight scenes,
drawn in the Tick & Tea style. The drawing helpers and the player live in tools/storyboard.py.
Run from the project root:  python3 tools/build_pipeline.py"""
import math, os, random, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from storyboard import *  # noqa: E402,F401,F403
import storyboard as SB  # noqa: E402

OUT = sys.argv[1] if len(sys.argv) > 1 else "_partials/pipeline.qmd"
SB.set_prefix("pl-")
ACT1, ACT2, TRAIN = ACT_NAME, ACT_REC, ACT_TRAIN

# ---- consistent names for the story ------------------------------------------------------------
rng = random.Random(11)
WATCH = [rng.randint(1, 256) for _ in range(32)]
def sibling(n_shared, positions_first=()):
    keep = set(positions_first) | set(rng.sample(range(32), n_shared))
    return [WATCH[j] if j in keep else rng.randint(1, 256) for j in range(32)]
WRIST = sibling(7, positions_first=(0, 2))
ALARM = sibling(4, positions_first=(1,))
ALT = [rng.randint(1, 256) for _ in range(32)]          # each witness's second guess

scenes = []

# ---- 1. Read the label ---------------------------------------------------------------------------
s = [banner(*ACT1)]
s.append(f'<rect x="30" y="300" width="150" height="10" rx="2" fill="{WOOD}"/>')
s.append(item("watch", 100, 300, .95))
LABEL = (f'<rect width="150" height="78" rx="8" fill="{TAGP}" stroke="#B79B73" stroke-width="1.2"/>'
         + T(14, 24, "Brass pocket watch", 12.5, UMBER, family=SERIF, extra='font-weight="600"')
         + T(14, 45, "keyless, engraved,", 11.5, SOFT) + T(14, 63, "on a silver chain", 11.5, SOFT))
s.append(f'<g transform="translate(150,150)"><line x1="-6" y1="39" x2="-38" y2="56" stroke="{BRASS_D}" stroke-width="1.5"/>{LABEL}</g>')
s.append(anim(150, 150, LABEL, "pl-feed"))
# the reading machine
m = [f'<rect x="0" y="30" width="150" height="130" rx="10" fill="{BRASS}" stroke="{BRASS_D}" stroke-width="3"/>',
     f'<rect x="45" y="22" width="60" height="10" rx="2" fill="{INK}"/>',
     f'<circle cx="75" cy="92" r="36" fill="{CREAM}" stroke="{BRASS_D}" stroke-width="3"/>']
for cx, cy, r, n, cls in ((62, 88, 17, 10, "pl-gear"), (92, 104, 11, 8, "pl-gear pl-gear-rev")):
    teeth = "".join(f'<line x1="{cx + (r-2)*math.cos(2*math.pi*k/n):.1f}" y1="{cy + (r-2)*math.sin(2*math.pi*k/n):.1f}" '
                    f'x2="{cx + (r+4)*math.cos(2*math.pi*k/n):.1f}" y2="{cy + (r+4)*math.sin(2*math.pi*k/n):.1f}" '
                    f'stroke="{BRASS_D}" stroke-width="4"/>' for k in range(n))
    m.append(f'<g class="{cls}" style="animation-delay:1.7s">{teeth}<circle cx="{cx}" cy="{cy}" r="{r}" fill="{GOLD}" '
             f'stroke="{BRASS_D}" stroke-width="2"/><circle cx="{cx}" cy="{cy}" r="3" fill="{BRASS_D}"/></g>')
m.append(f'<rect x="22" y="136" width="106" height="18" rx="3" fill="{UMBER}"/>'
         + T(75, 149, "LANGUAGE MODEL", 9.5, "#F3D9A8", "middle", SERIF, 'font-weight="700" letter-spacing="1"'))
m.append(f'<rect x="150" y="86" width="34" height="13" fill="{BRASS_D}"/>')
s.append(f'<g transform="translate(330,140)">{"".join(m)}</g>')
s.append(f'<circle cx="600" cy="225" r="72" fill="{CREAM}" stroke="{RULE}" stroke-width="1.5"/>')
ax, ay = pt(600, 225, 72, 60)
s.append(anim(0, 0, f'<line x1="600" y1="225" x2="{ax:.1f}" y2="{ay:.1f}" stroke="{UMBER}" stroke-width="3.5" '
                    f'marker-end="url(#pl-head)"/><circle cx="600" cy="225" r="3.5" fill="{UMBER}"/>', "pl-pop pl-from-base", 3.1))
s.append(anim(0, 0, T(600, 322, "an arrow made of 3,072 numbers", 12, INK, "middle")
                    + T(600, 340, "(it points towards the meaning)", 11, SOFT, "middle"), "pl-fade", 3.5))
scenes.append("".join(s))

# ---- 2. Ask random questions ---------------------------------------------------------------------
s = [banner(*ACT1)]
C2 = (150, 215)
s.append(f'<circle cx="{C2[0]}" cy="{C2[1]}" r="95" fill="{CREAM}" stroke="{RULE}" stroke-width="1.5"/>')
bits = [((WATCH[0] - 1) >> k) & 1 for k in range(8)]
lr = random.Random(3)
for k, b in enumerate(bits):
    # pick a random line whose positive side agrees with the bit the watch should get
    while True:
        phi = lr.uniform(0, 360)
        if (math.cos(math.radians(75 - phi)) > 0) == bool(b):
            break
    x1, y1 = pt(*C2, phi + 90, 104); x2, y2 = pt(*C2, phi - 90, 104)
    s.append(f'<line class="pl-flash" style="animation-delay:{.3 + k*.32:.2f}s" x1="{x1:.1f}" y1="{y1:.1f}" '
             f'x2="{x2:.1f}" y2="{y2:.1f}" stroke="{UMBER}" stroke-width="1.6"/>')
ax, ay = pt(*C2, 75, 82)
s.append(f'<line x1="{C2[0]}" y1="{C2[1]}" x2="{ax:.1f}" y2="{ay:.1f}" stroke="{UMBER}" stroke-width="3.5" marker-end="url(#pl-head)"/>'
         f'<circle cx="{C2[0]}" cy="{C2[1]}" r="3.5" fill="{UMBER}"/>')
s.append(T(150, 334, "the pocket watch's arrow", 11.5, SOFT, "middle"))
s.append(T(290, 92, "8 random lines → 8 yes-or-no answers", 12, INK))
for k, b in enumerate(bits):
    s.append(anim(290 + k * 26, 104,
                  f'<rect width="22" height="22" rx="3" fill="{AMBER if b else CREAM}" stroke="{RUST if b else UMBER}" stroke-width="1.3"/>'
                  + T(11, 15.5, b, 12, CREAM if b else UMBER, "middle", MONO), "pl-pop", .45 + k * .32))
s.append(anim(0, 0, T(504, 121, "=", 18, UMBER, "middle") + chip(520, 101, WATCH[0], w=46, h=26, lit=True, size=14)
                    + T(586, 112, "one token", 11.5, SOFT) + T(586, 127, "(1 to 256)", 11, SOFT), "pl-pop", 3.0))
s.append(f'<g transform="translate(290,160)"><rect width="400" height="160" rx="8" fill="{TAGP}" stroke="#B79B73" stroke-width="1.2"/>'
         f'<circle cx="13" cy="80" r="4" fill="{DEEP}" stroke="#B79B73"/>'
         + T(28, 24, "Pocket watch · its full name: 32 tokens", 13, UMBER, family=SERIF, extra='font-weight="600"'))
for j, v in enumerate(WATCH):
    r_, c_ = divmod(j, 8)
    s.append(anim(28 + c_ * 45, 38 + r_ * 28, chip(0, 0, v, w=40, h=20, lit=(j == 0), size=10.5), "pl-pop", 3.4 + j * .05))
s.append('</g>')
s.append(anim(0, 0, T(490, 345, "The whole shop: named in 0.06 s. Trained: nothing.", 12, RUST, "middle",
                      extra=''), "pl-fade", 5.2))
scenes.append("".join(s))

# ---- 3. A customer walks in ----------------------------------------------------------------------
s = [banner(*ACT2)]
s.append(anim(80, 330, f'<g transform="scale(1.9)">{person("#5A3820", hat=True)}</g>'
              f'<rect x="-20" y="-96" width="40" height="11" fill="{RED}"/>', "pl-walk"))
rc = [f'<rect width="170" height="225" rx="3" fill="#FFFDF6" stroke="{RULE}" stroke-width="1.5"/>',
      T(85, 28, "TICK &amp; TEA", 14, UMBER, "middle", SERIF, 'font-weight="700" letter-spacing="2"'),
      T(85, 44, "receipt", 10.5, SOFT, "middle"),
      f'<line x1="14" y1="56" x2="156" y2="56" stroke="{RULE}" stroke-dasharray="4 3"/>',
      T(16, 86, "1.", 13, SOFT) + T(36, 86, "Alarm clock", 13, INK),
      T(16, 118, "2.", 13, SOFT) + T(36, 118, "Wristwatch", 13, INK),
      T(16, 160, "3.", 13, SOFT),
      '<g class="pl-blink">' + T(36, 162, "?", 22, AMBER, family=SERIF, extra='font-weight="700"') + '</g>',
      f'<line x1="14" y1="190" x2="156" y2="190" stroke="{RULE}" stroke-dasharray="4 3"/>',
      T(85, 210, "what will he want next?", 10.5, SOFT, "middle")]
s.append(anim(165, 85, "".join(rc), "pl-unroll", .5))
for k, (key, name, toks, x) in enumerate((("alarm", "Alarm clock", ALARM, 445), ("wristwatch", "Wristwatch", WRIST, 610))):
    s.append(anim(0, 0, f'<rect x="{x-62}" y="214" width="124" height="8" rx="2" fill="{WOOD}"/>' + item(key, x, 214, .8)
                  + tag(x - 82, 238, 164, 50, name, toks, 4), "pl-slide", 1.3 + k * .5))
s.append(anim(0, 0, T(530, 322, "The model never sees the words.", 12.5, INK, "middle")
              + T(530, 340, "It only sees the name tags.", 12.5, RUST, "middle"), "pl-fade", 2.6))
scenes.append("".join(s))

# ---- 4. From name tag to item card ---------------------------------------------------------------
s = [banner(*ACT2)]
s.append(T(40, 82, "the wristwatch's name", 12, SOFT))
STK = [AMBER, BLUE, GREEN, GOLD]
for i in range(4):
    y = 104 + i * 50
    s.append(chip(46, y, WRIST[i], w=52, h=28, size=13))
    s.append(anim(0, 0, arrow(104, y + 14, 186, y + 14, SOFT, "4 3", 1.6), "pl-fade", .3 + i * .3))
s.append(T(72, 318, "⋮", 18, SOFT, "middle") + T(72, 340, "32 tokens", 11.5, SOFT, "middle"))
s.append(T(275, 80, "the sticker cabinet", 13, UMBER, "middle", SERIF, 'font-weight="600"'))
s.append(f'<rect x="190" y="90" width="170" height="250" rx="6" fill="{WOOD}" stroke="{WOOD_D}" stroke-width="3"/>')
for i in range(4):
    dr = (f'<rect width="146" height="36" rx="3" fill="#9A6A42" stroke="{WOOD_D}" stroke-width="1.5"/>'
          + T(10, 23, f"position {i+1}", 10.5, CREAM) + T(10, 33, "256 stickers", 8.5, "#E9D2B0")
          + f'<rect x="112" y="14" width="22" height="7" rx="3" fill="{BRASS}"/>')
    s.append(anim(202, 99 + i * 50, dr, "pl-drawer", .5 + i * .3))
s.append(T(275, 318, "⋮ 32 drawers", 11.5, "#E9D2B0", "middle"))
for i in range(4):
    s.append(anim(418, 102 + i * 50, f'<rect width="34" height="30" rx="5" fill="{STK[i]}" stroke="{INK}" stroke-opacity=".35" stroke-width="1.2"/>'
                  f'<path d="M6 8 h16 M6 15 h22 M6 22 h12" stroke="{CREAM}" stroke-opacity=".7" stroke-width="2"/>', "pl-fly", .75 + i * .3))
s.append(T(435, 318, "⋮", 18, SOFT, "middle"))
s.append(anim(0, 0, arrow(462, 215, 538, 215, UMBER, "", 2.2) + T(500, 202, "glue +", 11, SOFT, "middle")
              + T(500, 236, "press", 11, SOFT, "middle"), "pl-fade", 2.2))
s.append(anim(550, 135, f'<rect width="140" height="150" rx="12" fill="url(#pl-card)" stroke="{UMBER}" stroke-width="2.5"/>'
              f'<rect x="20" y="58" width="100" height="34" rx="6" fill="{CREAM}" fill-opacity=".92"/>'
              + T(70, 80, "item card", 14, UMBER, "middle", SERIF, 'font-weight="700"'), "pl-pop", 2.6))
s.append(anim(0, 0, T(620, 306, "one card for the wristwatch", 11.5, INK, "middle")
              + T(620, 323, "(the paper calls it z)", 11, SOFT, "middle"), "pl-fade", 3.1))
scenes.append("".join(s))

# ---- 5. The reader takes notes -------------------------------------------------------------------
s = [banner(*ACT2)]
for k, (lab, c1, c2) in enumerate((("1 · alarm clock", RED, GOLD), ("2 · wristwatch", AMBER, BLUE))):
    y = 105 + k * 110
    card = (f'<rect width="86" height="86" rx="9" fill="url(#pl-card)" stroke="{UMBER}" stroke-width="2"/>'
            f'<rect x="8" y="34" width="70" height="20" rx="4" fill="{CREAM}" fill-opacity=".92"/>'
            + T(43, 48, "card", 11, UMBER, "middle", SERIF, 'font-weight="700"'))
    s.append(f'<g transform="translate(40,{y})">{card}</g>')
    s.append(anim(40, y, card, "pl-into", .6 + k * .7))
    s.append(T(83, y + 104, lab, 11, SOFT, "middle"))
s.append(anim(0, 0, arrow(140, 210, 262, 210, SOFT, "5 4", 1.8) + T(200, 198, "in order", 10.5, SOFT, "middle"), "pl-fade", .3))
clerk = [f'<g class="pl-nod" style="animation-delay:1s"><g transform="translate(95,150) scale(1.5)">{person(GREEN_D, glasses=True)}</g></g>',
         f'<rect x="0" y="140" width="190" height="16" rx="2" fill="{WOOD}"/>',
         f'<rect x="10" y="156" width="170" height="62" fill="{WOOD_D}"/>',
         f'<rect x="40" y="172" width="110" height="20" rx="3" fill="{BRASS}"/>',
         T(95, 186, "THE READER", 10.5, UMBER, "middle", SERIF, 'font-weight="700" letter-spacing="1.5"'),
         f'<path d="M120 140 l26 -30" stroke="{INK}" stroke-width="2"/><path d="M146 110 q8 -10 14 -22 q-12 6 -18 18z" fill="{CREAM}" stroke="{INK}"/>',
         f'<rect x="30" y="128" width="60" height="12" rx="1" fill="{CREAM}" stroke="{RULE}"/>']
s.append(f'<g transform="translate(270,90)">{"".join(clerk)}</g>')
s.append(T(365, 330, "a small Transformer", 11.5, SOFT, "middle"))
s.append(anim(0, 0, arrow(466, 200, 512, 200, SOFT, "", 2), "pl-fade", 1.8))
note = [f'<rect width="170" height="160" rx="4" fill="#FFFDF6" stroke="{RULE}" stroke-width="1.5"/>',
        T(14, 26, "Customer's taste", 13, UMBER, family=SERIF, extra='font-weight="600"'),
        f'<line x1="14" y1="36" x2="156" y2="36" stroke="{RULE}"/>']
for k, line in enumerate(("likes things that tick", "small, brass, a gift?", "tea: not today")):
    note.append(anim(14, 62 + k * 26, T(0, 0, line, 12.5, INK), "pl-write", 2.1 + k * .5))
s.append(f'<g transform="translate(520,105) rotate(2)">{"".join(note)}</g>')
s.append(anim(0, 0, T(605, 300, "one note about the customer", 11.5, INK, "middle")
              + T(605, 317, "(the paper calls it h)", 11, SOFT, "middle"), "pl-fade", 3.6))
scenes.append("".join(s))

# ---- 6. Thirty-two witnesses, all at once ----------------------------------------------------------
s = [banner(*ACT2)]
s.append(f'<g transform="translate(30,200) rotate(-3)"><rect width="88" height="80" rx="3" fill="#FFFDF6" stroke="{RULE}" stroke-width="1.5"/>'
         + T(10, 20, "taste", 11.5, UMBER, family=SERIF, extra='font-weight="600"')
         + "".join(f'<path d="M10 {34+k*12} q10 -4 20 0 t20 0 t20 0" fill="none" stroke="{SOFT}" stroke-width="1.3"/>' for k in range(4))
         + '</g>')
s.append(T(74, 300, "the note", 11, SOFT, "middle"))
coats = [UMBER, GREEN_D, BLUE, RUST]
for k in range(8):
    x = 180 + k * 62
    s.append(anim(0, 0, f'<path d="M122 230 Q{(122 + x)/2:.0f} {300 if k % 2 else 170} {x} 262" fill="none" stroke="{RULE}" '
                        f'stroke-width="1.4" stroke-dasharray="3 3"/>', "pl-fade", .3))
    s.append(f'<g transform="translate({x},335)">{person(coats[k % 4], number=k + 1)}</g>')
    bub = (f'<rect x="-27" y="0" width="54" height="40" rx="9" fill="{CREAM}" stroke="{UMBER}" stroke-width="1.5"/>'
           f'<path d="M-6 40 L0 50 L6 40" fill="{CREAM}" stroke="{UMBER}" stroke-width="1.5"/><path d="M-5 39 h10" stroke="{CREAM}" stroke-width="3"/>'
           + T(0, 18, f"{WATCH[k]}?", 13, RUST, "middle", MONO, 'font-weight="700"')
           + T(0, 32, f"or {ALT[k]}", 9.5, SOFT, "middle"))
    s.append(anim(x, 185, bub, "pl-pop", 1.3))
s.append(T(690, 300, "… 32", 13, SOFT, "end", SERIF, 'font-weight="600"'))
s.append(anim(420, 112, f'<g transform="rotate(-6)"><rect x="-92" y="-22" width="184" height="40" rx="5" fill="none" stroke="{RUST}" stroke-width="3"/>'
              + T(0, 6, "ALL AT ONCE", 20, RUST, "middle", SERIF, 'font-weight="800" letter-spacing="3"') + '</g>', "pl-stamp", 2.0))
s.append(T(420, 160, "each witness guesses one position of the next item's name", 11.5, SOFT, "middle"))
scenes.append("".join(s))

# ---- 7. The line-up ------------------------------------------------------------------------------
s = [banner(*ACT2)]
s.append(f'<rect x="30" y="58" width="660" height="252" rx="6" fill="#ECDDBF"/>')
s.append("".join(f'<line x1="30" y1="{y}" x2="690" y2="{y}" stroke="#D3BE96" stroke-width="1"/>' for y in range(86, 300, 24)))
s.append(T(360, 78, "THE LINE-UP · every item in the shop steps forward", 11.5, UMBER, "middle", SERIF, 'font-weight="600" letter-spacing="1"'))
LINE = [("watch", "pocket watch", 27), ("wristwatch", "wristwatch", 19), ("alarm", "alarm clock", 15), ("hourglass", "hourglass", 12),
        ("teapot", "teapot", 3), ("teacup", "teacup", 2), ("tin", "tea tin", 2), ("sugar", "sugar bowl", 1)]
for k, (key, name, votes) in enumerate(LINE):
    x = 75 + k * 81
    h = votes * 4.2
    s.append(anim(x - 12, 212 - h, f'<rect width="24" height="{h:.1f}" rx="3" fill="{AMBER if k == 0 else "#B08A68"}"/>',
                  "pl-rise", .5 + k * .1))
    s.append(anim(0, 0, T(x, 206 - h, votes, 12, RUST if k == 0 else SOFT, "middle", SERIF, 'font-weight="700"'), "pl-fade", 1.8))
    s.append(item(key, x, 292, .52))
    s.append(f'<rect x="{x-36}" y="296" width="72" height="17" rx="3" fill="{TAGP}" stroke="#B79B73"/>'
             + T(x, 308.5, name, 9.5, UMBER, "middle"))
s.append(T(360, 336, "bars: how strongly the 32 witnesses recognise each item's tokens", 11.5, SOFT, "middle"))
s.append(anim(530, 128, f'<g transform="rotate(-6)"><rect x="-128" y="-24" width="256" height="44" rx="5" fill="{CREAM}" fill-opacity=".85" '
              f'stroke="{RUST}" stroke-width="3"/>' + T(0, -3, "RECOMMENDED", 16, RUST, "middle", SERIF, 'font-weight="800" letter-spacing="3"')
              + T(0, 13, "the pocket watch, by 8 votes", 11, RUST, "middle") + '</g>', "pl-stamp", 2.4))
scenes.append("".join(s))

# ---- 8. The elastic band (training) --------------------------------------------------------------
s = [banner(*TRAIN)]
C8 = (180, 205)
s.append(f'<circle cx="{C8[0]}" cy="{C8[1]}" r="112" fill="{CREAM}" stroke="{RULE}" stroke-width="1.5"/>')
dx, dy = pt(*C8, 78, 98)
s.append(f'<line x1="{C8[0]}" y1="{C8[1]}" x2="{dx:.1f}" y2="{dy:.1f}" stroke="{SOFT}" stroke-width="3" stroke-dasharray="7 5" marker-end="url(#pl-head-soft)"/>')
cx_, cy_ = pt(*C8, 62, 98)
# zig-zag band between the two tips (where the card arrow ends up)
zz, n = [], 7
for i in range(n + 1):
    t = i / n
    px, py = cx_ + (dx - cx_) * t, cy_ + (dy - cy_) * t
    off = 0 if i in (0, n) else (5 if i % 2 else -5)
    zz.append(f"{px + off:.1f},{py + off * .3:.1f}")
s.append(anim(0, 0, f'<polyline points="{" ".join(zz)}" fill="none" stroke="{RED}" stroke-width="2.2"/>', "pl-fade", .3))
s.append(f'<g class="pl-pull" style="animation-delay:.8s"><line x1="{C8[0]}" y1="{C8[1]}" x2="{cx_:.1f}" y2="{cy_:.1f}" stroke="{AMBER}" '
         f'stroke-width="4" marker-end="url(#pl-head-amber)"/></g>')
s.append(f'<circle cx="{C8[0]}" cy="{C8[1]}" r="4" fill="{UMBER}"/>')
s.append(T(dx - 6, dy - 14, "the description's arrow", 11, SOFT, "end"))
s.append(T(cx_ + 12, cy_ + 2, "the item card", 11.5, RUST, extra='font-weight="600"'))
s.append(T(180, 345, "an elastic band pulls the card back towards its meaning", 11.5, SOFT, "middle"))
s.append(T(530, 84, "How hard to pull?", 13, UMBER, "middle", SERIF, 'font-weight="600"'))
s.append(f'<line x1="400" y1="120" x2="660" y2="120" stroke="{UMBER}" stroke-width="3" stroke-linecap="round"/>')
for x, top, bot, hot in ((410, "0", "no band", False), (500, "0.1 – 0.2", "just right", True), (640, "0.5 +", "too tight", False)):
    s.append(f'<line x1="{x}" y1="112" x2="{x}" y2="128" stroke="{UMBER}" stroke-width="2"/>'
             + T(x, 147, top, 11.5, RUST if hot else INK, "middle", extra='font-weight="700"' if hot else "")
             + T(x, 163, bot, 10.5, RUST if hot else SOFT, "middle"))
s.append(anim(500, 120, f'<circle r="10" fill="{AMBER}" stroke="{RUST}" stroke-width="2"/>', "pl-knob", .6))
s.append(T(530, 205, "Tie the same band onto other models (Recall@10, Beauty):", 11, SOFT, "middle"))
for k, (name, gain) in enumerate((("FLASH", 7.5), ("TIGER", 9.6), ("SASRec", 13.1))):
    x = 440 + k * 90
    h = gain * 6
    s.append(anim(x - 18, 320 - h, f'<rect width="36" height="{h:.1f}" rx="3" fill="{AMBER if k == 0 else "#B08A68"}"/>', "pl-rise", 1.6 + k * .2))
    s.append(anim(0, 0, T(x, 314 - h, f"+{gain}%", 12, RUST if k == 0 else SOFT, "middle", SERIF, 'font-weight="700"'), "pl-fade", 2.6))
    s.append(T(x, 338, name, 11.5, INK, "middle"))
s.append(f'<line x1="410" y1="320" x2="650" y2="320" stroke="{UMBER}" stroke-width="1.5"/>')
scenes.append("".join(s))

# ---- captions ------------------------------------------------------------------------------------
CAPS = [
    ("Act I", "Read the label",
     "A language model reads each item's description and returns an arrow: 3,072 numbers that point "
     "towards what the item means. Similar things, similar directions. This is the only clever "
     "part of Act I, and FLASH borrows it off the shelf, frozen."),
    ("Act I", "Ask random questions",
     "You have already done this one by hand. Random lines, one yes-or-no answer each; eight answers spell a "
     "token, 32 tokens spell a name. The whole shop is named in 0.06 seconds on a CPU, before anything has "
     "been trained."),
    ("Act II", "A customer walks in",
     "Our customer bought an alarm clock, then a wristwatch. What next? The recommender never reads the words "
     "&ldquo;alarm clock&rdquo;. All it gets is two name tags full of numbers."),
    ("Act II", "From name tag to item card",
     "A token number means nothing on its own, so the model keeps a cabinet: one drawer per position, 256 "
     "stickers per drawer. Each token fetches its sticker, and the 32 stickers are glued together and pressed "
     "into one <b>item card</b>. The stickers are what the model learns about names. (The paper calls the card "
     "z.)"),
    ("Act II", "The reader takes notes",
     "A small Transformer reads the item cards in the order they were bought and writes one note about the "
     "customer's taste. (The paper calls the note h.) Nothing new yet: this is how most sequential "
     "recommenders read a history."),
    ("Act II", "Thirty-two witnesses, all at once",
     "Here FLASH parts ways with TIGER. Thirty-two witnesses read the note, and each guesses one position of "
     "the next item's name. They all answer at the same time. A tree name has to be read shelf first; a "
     "fingerprint has no first token, so nobody waits for anybody. In training, each witness is graded on its "
     "own position only."),
    ("Act II", "The line-up",
     "Every item in the shop steps forward. Each witness says how strongly it recognises the item's token at "
     "its position, and the scores add up. The pocket watch wins. No beam search, and no invented names: only "
     "real items stand in a line-up. (Strictly, the witnesses give confidences that are added on a log scale; "
     "votes are the cartoon version.)"),
    ("Backstage", "The elastic band",
     "Hashing kept the rough direction and lost the fine print. So during training, every item card is tied "
     "to its original description arrow by an elastic band that pulls it back towards its meaning. Pull "
     "gently: 0.1 to 0.2 helps, 0.5 and above starts fighting the recommendations. And the band is not "
     "FLASH-specific: tie it onto TIGER or SASRec and they improve too."),
]

render(scenes, CAPS, OUT, "pl", "FLASH, step by step, as a story in the Tick and Tea shop", "build_pipeline.py",
       extra_css="\n#pl .pl-pull { transform-box: view-box; transform-origin: 180px 205px; }\n")
