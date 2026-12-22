"""Builds _partials/trierec-pipeline.qmd: TrieRec's whole pipeline as an animated storyboard in seven
episodes, drawn in the Tick & Tea style. The drawing helpers and the player live in tools/storyboard.py.
Run from the project root:  python3 tools/build_trierec.py

The bonus values drawn here are illustrative (TrieRec learns its own); their pattern follows the paper's
case study: the deeper two tokens' meeting point, the bigger the bonus; strangers are pushed apart."""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from storyboard import *  # noqa: E402,F401,F403
import storyboard as SB  # noqa: E402

OUT = sys.argv[1] if len(sys.argv) > 1 else "_partials/trierec-pipeline.qmd"
SB.set_prefix("tr-")
LILAC, SKY = "#7A4E8C", "#9DB3C8"

PRO = ("BEFORE TRIEREC · THE NAMES", "made by the tokenizer, as in TIGER")
ACT1 = ("READING THE HISTORY", "every time a customer comes in")
ACT2 = ("WRITING THE NEXT NAME", "one token at a time")
BACK = ("THE COST", "what TrieRec adds to the model")

ITEMS = {"watch": ("pocket watch", "1,1"), "wristwatch": ("wristwatch", "1,2"), "alarm": ("alarm clock", "1,3"),
         "hourglass": ("hourglass", "1,4"), "teapot": ("teapot", "2,1"), "teacup": ("teacup", "2,2"),
         "tin": ("tea tin", "2,3"), "sugar": ("sugar bowl", "2,4")}
ORDER = list(ITEMS)

# the customer's history, flattened: (token shown, tree node, owner)
HIST = [("1", "1", "alarm"), ("3", "1,3", "alarm"), ("2", "2", "teacup"),
        ("2", "2,2", "teacup"), ("1", "1", "wristwatch"), ("2", "1,2", "wristwatch")]
BONUS = {(0, 1, 1): -.3, (0, 1, 2): -.45, (0, 2, 1): -.45, (0, 2, 2): -.6,
         (1, 0, 0): 1.0, (1, 0, 1): 1.3, (1, 1, 0): 1.3, (1, 1, 1): .7, (2, 0, 0): 1.6}


def relation(a, b):
    pa, pb = a.split(","), b.split(",")
    k = 0
    while k < min(len(pa), len(pb)) and pa[k] == pb[k]:
        k += 1
    return k, len(pa) - k, len(pb) - k


def mix(c1, c2, t):
    a = [int(c1[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(c2[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(x + (y - x) * t):02X}" for x, y in zip(a, b))


def bonus_color(v):
    return mix(CREAM, AMBER, min(1, v / 1.6)) if v >= 0 else mix(CREAM, "#5F7F9E", min(1, -v / .6))


def node(x, y, label, kind="leaf", lit=None):
    """A tree node: kind root / shelf / leaf. lit: None, 'a' (amber) or 'g' (ghost)."""
    fill, stroke, tc = (CREAM, UMBER, INK)
    if lit == "a":
        fill, stroke, tc = AMBER, RUST, CREAM
    dash = ' stroke-dasharray="4 3"' if lit == "g" else ""
    if kind == "root":
        return f'<circle cx="{x}" cy="{y}" r="16" fill="{fill}" stroke="{stroke}" stroke-width="2"/>' + T(x, y + 3.5, "root", 9.5, tc, "middle")
    if kind == "shelf":
        return (f'<rect x="{x-44}" y="{y-13}" width="88" height="26" rx="8" fill="{fill}" stroke="{stroke}" stroke-width="2"/>'
                + T(x, y + 4.5, label, 12, tc, "middle", SERIF, 'font-weight="600"'))
    return (f'<circle cx="{x}" cy="{y}" r="10" fill="{fill}" stroke="{stroke if lit != "g" else SOFT}" stroke-width="2"{dash}/>'
            + T(x, y + 3.8, label, 10.5, tc if lit != "g" else SOFT, "middle", MONO))


def edge(x1, y1, x2, y2, color="#B79B73", w=2, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{w}"{d}/>'


def badge(x, y, key, ring, r=17, s=.22):
    """A round 'family photo' of an item, framed in a coloured ring."""
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{TAGP}" stroke="{ring}" stroke-width="3"/>'
            f'<g transform="translate({x},{y + r * .62}) scale({s})">{SB.BODIES[key]}</g>')


def big_chip(x, y, val, w=40, h=32, fill=CREAM, stroke="#B79B73", tc=UMBER, size=16):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="{fill}" stroke="{stroke}" stroke-width="2"/>'
            + T(x + w / 2, y + h / 2 + size * .36, val, size, tc, "middle", MONO, 'font-weight="700"'))


scenes = []

# ---- 1. The family tree is already drawn ---------------------------------------------------------
s = [banner(*PRO)]
RX, RY, SY, LY = 360, 80, 136, 192
SHX = {"1": 180, "2": 540}
LEAFX = {"1": [75, 145, 215, 285], "2": [435, 505, 575, 645]}
s.append(anim(0, 0, edge(RX, RY + 16, SHX["1"], SY - 13) + edge(RX, RY + 16, SHX["2"], SY - 13), "pl-fade", .3))
s.append(node(RX, RY, "", "root"))
for sh, lab in (("1", "1 · tick"), ("2", "2 · tea")):
    s.append(anim(0, 0, node(SHX[sh], SY, lab, "shelf"), "pl-fade", .4))
    s.append(anim(0, 0, "".join(edge(SHX[sh], SY + 13, x, LY - 10) for x in LEAFX[sh]), "pl-fade", .8))
for k, key in enumerate(ORDER):
    name, code = ITEMS[key]
    sh, seat = code.split(",")
    x = LEAFX[sh][int(seat) - 1]
    s.append(anim(0, 0, node(x, LY, seat), "pl-fade", .9))
    s.append(anim(0, 0, edge(x, LY + 10, x, 222, RULE, 1.5, "3 3") + item(key, x, 278, .42)
                  + T(x, 297, f"({code})", 10.5, RUST, "middle", MONO) + T(x, 311, name, 10, SOFT, "middle"),
                  "pl-slide", 1.1 + k * .09))
s.append(anim(0, 0, T(360, 342, "Each name is a path in this tree. TrieRec does not change the names:", 12.5, INK, "middle")
              + T(360, 360, "it changes how the model reads them.", 12.5, RUST, "middle"), "pl-fade", 2.2))
scenes.append("".join(s))

# ---- 2. The history becomes one line ---------------------------------------------------------------
s = [banner(*ACT1)]
for k, key in enumerate(("alarm", "teacup", "wristwatch")):
    name, code = ITEMS[key]
    x = 170 + k * 190
    a, b = code.split(",")
    s.append(anim(0, 0, item(key, x, 128, .55) + chip(x - 31, 136, a, 28, 20, size=11) + chip(x + 3, 136, b, 28, 20, size=11)
                  + T(x, 172, f"{k + 1}. {name}", 11.5, SOFT, "middle"), "pl-slide", .3 + k * .25))
s.append(anim(0, 0, arrow(360, 182, 360, 212, SOFT, w=2) + T(372, 201, "the model receives all tokens in one line", 11, SOFT),
              "pl-fade", 1.2))
for k, (tok, nd, owner) in enumerate(HIST):
    x = 168 + k * 66
    lit = k in (3, 5)
    s.append(anim(0, 0, T(x + 22, 230, f"place {k + 1}", 9.5, SOFT, "middle")
                  + big_chip(x, 236, tok, 44, 36, fill=AMBER if lit else CREAM, stroke=RUST if lit else "#B79B73",
                             tc=CREAM if lit else UMBER, size=17), "pl-slide", 1.5 + k * .15))
s.append(anim(0, 0, f'<path d="M{168 + 3 * 66 + 22} 274 Q{168 + 4 * 66 + 22} 306 {168 + 5 * 66 + 22} 274" fill="none" stroke="{AMBER}" '
              f'stroke-width="2.5" stroke-dasharray="5 4"/>'
              + T(168 + 4 * 66 + 22, 312, "same number, same meaning?", 12, RUST, "middle", SERIF, 'font-weight="600"'),
              "pl-fade", 2.7))
s.append(anim(0, 0, T(360, 345, "The model sees six numbers and their positions in the line.", 12.5, INK, "middle")
              + T(360, 362, "It does not see which shelf each token belongs to.", 12.5, SOFT, "middle"),
              "pl-fade", 3.2))
scenes.append("".join(s))

# ---- 3. A family photo on every token (TAE) ----------------------------------------------------------
s = [banner(*ACT1)]
s.append(T(360, 72, "FIX 1 · tell each token where it belongs", 12, UMBER, "middle", SERIF, 'font-weight="700" letter-spacing="1.5"'))
# the teacup and its two tokens
s.append(item("teacup", 70, 140, .5) + chip(42, 150, "2", 26, 20, size=11) + chip(74, 150, "2", 26, 20, size=11)
         + T(70, 186, "the teacup", 10.5, SOFT, "middle"))
s.append(anim(0, 0, arrow(108, 160, 150, 160) + T(129, 150, "join", 10, SOFT, "middle")
              + f'<rect x="156" y="146" width="74" height="28" rx="5" fill="{TAGP}" stroke="{UMBER}" stroke-width="1.5"/>'
              + T(193, 165, "2 ┃ 2", 13, UMBER, "middle", MONO, 'font-weight="700"')
              + T(193, 190, "the whole name", 10, SOFT, "middle"), "pl-write", .4))
gear = (f'<g fill="{BRASS}" stroke="{BRASS_D}" stroke-width="1.5"><circle r="15"/>'
        + "".join(f'<rect x="-3.5" y="-21" width="7" height="9" rx="1.5" transform="rotate({a})"/>' for a in range(0, 360, 45))
        + f'</g><circle r="5" fill="{UMBER}"/>')
s.append(anim(0, 0, arrow(234, 160, 262, 160)
              + f'<rect x="266" y="116" width="96" height="88" rx="10" fill="{UMBER}"/>'
              + f'<rect x="272" y="122" width="84" height="76" rx="7" fill="#5A3E2B"/>'
              + T(314, 226, "small network", 11, UMBER, "middle", SERIF, 'font-weight="600"'), "pl-fade", .9))
s.append(f'<g transform="translate(300,152)"><g class="pl-gear" style="animation-delay:1.0s">{gear}</g></g>')
s.append(f'<g transform="translate(330,172) scale(.7)"><g class="pl-gear pl-gear-rev" style="animation-delay:1.0s">{gear}</g></g>')
for k, (lab, ring, y) in enumerate((("level 1", AMBER, 120), ("level 2", GREEN, 188))):
    s.append(anim(0, 0, arrow(364, 160, 404, y + 2) + f'<rect x="408" y="{y - 14}" width="84" height="30" rx="15" fill="{CREAM}" stroke="{ring}" stroke-width="2.5"/>'
                  + T(450, y + 5, lab, 11, UMBER, "middle", SERIF, 'font-weight="600"') + arrow(494, y + 1, 520, y + 1),
                  "pl-fade", 1.6 + k * .3))
    s.append(anim(0, 0, badge(544, y + 1, "teacup", ring), "pl-pop", 2.0 + k * .3))
    s.append(anim(0, 0, T(574, y + 7, "+", 18, UMBER, "middle", SERIF, 'font-weight="700"')
                  + big_chip(588, y - 14, "2", 34, 30, size=15)
                  + f'<g transform="translate(624,{y - 12}) scale(.55)">{badge(0, 0, "teacup", ring)}</g>', "pl-fade", 2.6 + k * .3))
s.append(T(690, 230, "one projection per level of the tree", 10, SOFT, "end"))
# before / after
s.append(f'<line x1="40" y1="248" x2="680" y2="248" stroke="{RULE}" stroke-width="1.5" stroke-dasharray="5 4"/>')
s.append(T(185, 270, "BEFORE", 11, SOFT, "middle", SERIF, 'font-weight="700" letter-spacing="2"')
         + big_chip(118, 282, "2", 38, 32) + T(185, 304, "=", 20, UMBER, "middle", SERIF) + big_chip(214, 282, "2", 38, 32)
         + T(137, 330, "teacup's", 10, SOFT, "middle") + T(233, 330, "wristwatch's", 10, SOFT, "middle")
         + T(185, 352, "the model cannot tell them apart", 11.5, SOFT, "middle"))
s.append(anim(0, 0, T(520, 270, "AFTER", 11, RUST, "middle", SERIF, 'font-weight="700" letter-spacing="2"')
              + big_chip(436, 282, "2", 38, 32) + f'<g transform="translate(478,284) scale(.62)">{badge(0, 0, "teacup", GREEN)}</g>'
              + T(520, 304, "≠", 20, RUST, "middle", SERIF)
              + big_chip(548, 282, "2", 38, 32) + f'<g transform="translate(590,284) scale(.62)">{badge(0, 0, "wristwatch", GREEN, s=.19)}</g>'
              + T(455, 330, "teacup's", 10, SOFT, "middle") + T(567, 330, "wristwatch's", 10, SOFT, "middle")
              + T(520, 352, "same number, different extra information", 11.5, RUST, "middle"), "pl-slide", 3.4))
scenes.append("".join(s))

# ---- 4. The family chart on the wall (TRE) -----------------------------------------------------------
s = [banner(*ACT1)]
s.append(T(360, 72, "FIX 2 · tell each pair how they are related", 12, UMBER, "middle", SERIF, 'font-weight="700" letter-spacing="1.5"'))
GX, GY, C = 150, 108, 33
for k, (tok, nd, owner) in enumerate(HIST):
    s.append(T(GX + k * C + C / 2, GY - 7, tok, 12, UMBER, "middle", MONO, 'font-weight="700"'))
    s.append(T(GX - 8, GY + k * C + C / 2 + 4, f'{ITEMS[owner][0].split()[-1]} · {tok}', 10.5, SOFT, "end"))
for k, owner in enumerate(("alarm", "teacup", "wristwatch")):
    s.append(f'<line x1="{GX + k * 2 * C + 4}" y1="{GY + 6 * C + 8}" x2="{GX + (k + 1) * 2 * C - 4}" y2="{GY + 6 * C + 8}" stroke="{SOFT}" stroke-width="1.5"/>'
             + T(GX + (k * 2 + 1) * C, GY + 6 * C + 22, ITEMS[owner][0].split()[-1], 10, SOFT, "middle"))
for r, (_, nr, _) in enumerate(HIST):
    for c, (_, nc, _) in enumerate(HIST):
        v = BONUS[relation(nr, nc)]
        s.append(anim(GX + c * C + C / 2, GY + r * C + C / 2,
                      f'<rect x="{-C / 2 + 1.5}" y="{-C / 2 + 1.5}" width="{C - 3}" height="{C - 3}" rx="4" fill="{bonus_color(v)}" stroke="#C9B48F" stroke-width=".8"/>',
                      "pl-pop", .5 + (r + c) * .07))
# ledger of relations
LX, LY0 = 400, 96
led = [f'<rect x="{LX}" y="{LY0}" width="290" height="212" rx="8" fill="{TAGP}" stroke="#B79B73" stroke-width="1.5"/>',
       T(LX + 145, LY0 + 22, "THE BONUS TABLE", 12, UMBER, "middle", SERIF, 'font-weight="700" letter-spacing="2"'),
       T(LX + 145, LY0 + 38, "meeting depth · steps up · steps up", 10, SOFT, "middle")]
ROWS = [((2, 0, 0), "the very same seat"), ((1, 0, 1), "a shelf and a seat on it"), ((1, 0, 0), "the same shelf, twice"),
        ((1, 1, 1), "two seats on one shelf"), ((0, 1, 1), "different shelves"), ((0, 2, 2), "seats on different shelves")]
for k, (rel, meaning) in enumerate(ROWS):
    y = LY0 + 62 + k * 25
    v = BONUS[rel]
    led.append(f'<rect x="{LX + 14}" y="{y - 13}" width="18" height="18" rx="3" fill="{bonus_color(v)}" stroke="#C9B48F"/>'
               + T(LX + 42, y + 1, f"({rel[0]}, {rel[1]}, {rel[2]})", 11, RUST, family=MONO, extra='font-weight="700"')
               + T(LX + 128, y + 1, meaning, 11, INK))
s.append(anim(0, 0, "".join(led), "pl-slide", 1.6))
s.append(anim(0, 0, T(360, 346, "Orange: more attention. Blue: less attention. The table is learned during training", 12, INK, "middle")
              + T(360, 363, "and depends only on the tree, not on the numbers written on the tokens.", 12, SOFT, "middle"),
              "pl-fade", 2.4))
scenes.append("".join(s))

# ---- 5. Listening with the chart (attention) ---------------------------------------------------------
s = [banner(*ACT1)]
s.append(T(360, 72, "How much should the wristwatch's 2 look at each token?", 13.5, UMBER, "middle", SERIF, 'font-weight="700"'))
PLAIN = [1.2, 1.0, 1.4, 6.5, 5.0]     # fooled by the lookalike and by the next-door token
CHART = [6.0, 3.2, .9, .9, 6.5]        # listens to its own family
for p, (x0, title, w, note, ncol) in enumerate(((40, "WITHOUT TRIEREC", PLAIN, "looks most at the other 2 and its neighbour", SOFT),
                                               (380, "WITH TRIEREC", CHART, "looks most at tokens from its own shelf", RUST))):
    s.append(f'<rect x="{x0}" y="86" width="300" height="242" rx="8" fill="{TAGP}" stroke="#B79B73" stroke-width="1.2"/>'
             + T(x0 + 150, 106, title, 11, UMBER if p else SOFT, "middle", SERIF, 'font-weight="700" letter-spacing="1.5"'))
    xs = [x0 + 16 + k * 46 for k in range(6)]
    lx = xs[5] + 17
    for k in range(5):
        cx = xs[k] + 17
        h = 40 + (5 - k) * 22
        rel = relation(HIST[5][1], HIST[k][1])
        col = (AMBER if BONUS[rel] > 0 else "#5F7F9E") if p else SOFT
        arc = f'<path d="M{lx} 246 Q{(lx + cx) / 2} {246 - h} {cx} 246" fill="none" stroke="{col}" stroke-width="{w[k]}" stroke-linecap="round" opacity=".9"/>'
        s.append(anim(0, 0, arc, "pl-fade", .6 + p * 1.6 + k * .15))
        if p:
            sign = "+" if BONUS[rel] > 0 else "−"
            s.append(anim(0, 0, f'<circle cx="{(lx + cx) / 2}" cy="{246 - h / 2 - 1}" r="8" fill="{CREAM}" stroke="{col}" stroke-width="1.5"/>'
                          + T((lx + cx) / 2, 246 - h / 2 + 3.5, sign, 12, col, "middle", SERIF, 'font-weight="700"'), "pl-pop", 2.8 + k * .12))
    for k, (tok, nd, owner) in enumerate(HIST):
        me = k == 5
        s.append(big_chip(xs[k], 248, tok, 34, 30, fill=AMBER if me else CREAM, stroke=RUST if me else "#B79B73",
                          tc=CREAM if me else UMBER, size=14))
    for k, owner in enumerate(("alarm", "teacup", "wristwatch")):
        s.append(T((xs[2 * k] + xs[2 * k + 1] + 34) / 2, 294, ITEMS[owner][0].split()[-1], 10, SOFT, "middle"))
    s.append(anim(0, 0, T(x0 + 150, 316, note, 11.5, ncol, "middle"), "pl-fade", 1.4 + p * 2))
s.append(anim(0, 0, f'<rect x="110" y="338" width="500" height="28" rx="14" fill="{UMBER}"/>'
              + T(360, 357, "score  =  similarity  +  bonus for being close in line  +  tree bonus", 12.5, "#F3D9A8", "middle", SERIF, 'font-weight="600"'),
              "pl-slide", 3.6))
scenes.append("".join(s))

# ---- 6. Walking down the tree (decoding) --------------------------------------------------------------
s = [banner(*ACT2)]
RX, RY, SY, LY = 240, 78, 140, 204
SHX = {"1": 120, "2": 360}
LEAFX = {"1": [45, 95, 145, 195], "2": [285, 335, 385, 435]}
SCORE1 = {"1": ".8", "2": ".2"}
SCORE2 = {"watch": ".55", "wristwatch": ".10", "alarm": ".15", "hourglass": ".20"}
s.append(edge(RX, RY + 16, SHX["1"], SY - 13) + edge(RX, RY + 16, SHX["2"], SY - 13))
s.append(anim(0, 0, edge(RX, RY + 16, SHX["1"], SY - 13, AMBER, 5), "pl-fade", 1.2))
s.append(node(RX, RY, "", "root"))
for sh, lab in (("1", "1 · tick"), ("2", "2 · tea")):
    s.append(node(SHX[sh], SY, lab, "shelf"))
    s.append("".join(edge(SHX[sh], SY + 13, x, LY - 10) for x in LEAFX[sh]))
    s.append(anim(0, 0, f'<rect x="{SHX[sh] + 30}" y="{SY - 34}" width="30" height="17" rx="8" fill="{CREAM}" stroke="{AMBER if sh == "1" else "#B79B73"}"/>'
                  + T(SHX[sh] + 45, SY - 21.5, SCORE1[sh], 10.5, RUST if sh == "1" else SOFT, "middle", SERIF, 'font-weight="700"'), "pl-pop", .6))
s.append(anim(0, 0, node(SHX["1"], SY, "1 · tick", "shelf", "a"), "pl-fade", 1.2))
s.append(anim(0, 0, edge(SHX["1"], SY + 13, LEAFX["1"][0], LY - 10, AMBER, 5), "pl-fade", 2.6))
for key in ORDER:
    name, code = ITEMS[key]
    sh, seat = code.split(",")
    x = LEAFX[sh][int(seat) - 1]
    s.append(node(x, LY, seat) + item(key, x, 292, .3) + T(x, 307, name.split()[-1], 9, SOFT, "middle"))
    if key in SCORE2:
        s.append(anim(0, 0, T(x, LY + 26, SCORE2[key], 10, RUST if key == "watch" else SOFT, "middle", SERIF, 'font-weight="700"'), "pl-pop", 2.0))
s.append(anim(0, 0, node(LEAFX["1"][0], LY, "1", lit="a"), "pl-fade", 2.6))
# a road that does not exist
s.append(anim(0, 0, edge(SHX["1"], SY + 13, 232, LY - 10, SOFT, 1.5, "4 3") + node(240, LY, "5", lit="g")
              + f'<path d="M232 {LY - 8} l16 16 M248 {LY - 8} l-16 16" stroke="{RED}" stroke-width="2.5"/>'
              + T(240, LY + 30, "no item (1,5):", 9.5, RED, "middle")
              + T(240, LY + 42, "not allowed", 9.5, RED, "middle"), "pl-fade", 2.2))
# the name being written
NX = 500
s.append(f'<rect x="{NX - 20}" y="70" width="220" height="150" rx="8" fill="{TAGP}" stroke="#B79B73" stroke-width="1.5"/>'
         + T(NX + 90, 92, "THE NEXT NAME", 11.5, UMBER, "middle", SERIF, 'font-weight="700" letter-spacing="2"'))
s.append(anim(0, 0, T(NX, 128, "token 1:", 11.5, SOFT) + big_chip(NX + 62, 108, "1", 34, 30, AMBER, RUST, CREAM, 15)
              + T(NX + 106, 128, "tick shelf", 11.5, INK), "pl-write", 1.2))
s.append(anim(0, 0, T(NX, 176, "token 2:", 11.5, SOFT) + big_chip(NX + 62, 156, "1", 34, 30, AMBER, RUST, CREAM, 15)
              + T(NX + 106, 176, "first seat", 11.5, INK), "pl-write", 2.6))
s.append(anim(0, 0, T(NX + 90, 206, "Fix 2 is used here as well", 9.5, SOFT, "middle"),
              "pl-fade", 3.0))
s.append(anim(590, 276, f'<g transform="rotate(-5)"><rect x="-118" y="-24" width="236" height="46" rx="5" fill="{CREAM}" fill-opacity=".9" '
              f'stroke="{RUST}" stroke-width="3"/>' + T(0, -3, "RECOMMENDED", 16, RUST, "middle", SERIF, 'font-weight="800" letter-spacing="3"')
              + T(0, 14, "(1,1): the pocket watch", 11, RUST, "middle") + '</g>', "pl-stamp", 3.4))
s.append(anim(0, 0, T(360, 338, "At each step the model can only pick a branch that exists, so the result is always a real item.", 12.5, INK, "middle")
              + T(360, 356, "In the paper, the 10 best partial names are kept at each step (beam search with width 10).", 11.5, SOFT, "middle",
                  extra=''), "pl-fade", 3.8))
scenes.append("".join(s))

# ---- 7. The price tag ---------------------------------------------------------------------------
s = [banner(*BACK)]
s.append(T(60, 90, "Time spent training (answering looks the same)", 12, UMBER, family=SERIF, extra='font-weight="600"'))
for k, (lab, w, col) in enumerate((("the backbone alone", 400, "#B08A68"), ("the backbone + TrieRec", 436, AMBER))):
    y = 108 + k * 44
    s.append(T(60, y + 21, lab, 11.5, INK))
    s.append(anim(230, y, f'<rect width="{w}" height="28" rx="4" fill="{col}"/>', "tr-grow", .4 + k * .4))
s.append(anim(0, 0, f'<path d="M630 152 L666 152 L666 188 L630 188" fill="none" stroke="{RUST}" stroke-width="2"/>'
              + T(674, 175, "< 10%", 12, RUST, family=SERIF, extra='font-weight="700"'), "pl-fade", 1.4))
PARTS = [("small network", "applied to each item's name", gear),
         ("projections", "one per level of the tree", f'<circle r="15" fill="{CREAM}" stroke="{AMBER}" stroke-width="3"/><circle r="7" fill="none" stroke="{GREEN}" stroke-width="3"/>'),
         ("bonus table", "one small learned table",
          "".join(f'<rect x="{-15 + i * 10}" y="{-15 + j * 10}" width="9" height="9" fill="{bonus_color([1.6, .7, -.5][(i + j) % 3])}"/>'
                  for i in range(3) for j in range(3)))]
s.append(T(60, 232, "What it adds to the model", 12, UMBER, family=SERIF, extra='font-weight="600"'))
for k, (name, what, icon) in enumerate(PARTS):
    x = 120 + k * 210
    s.append(anim(x, 272, f'<g>{icon}</g>' + T(28, -2, name, 12, UMBER, family=SERIF, extra='font-weight="700"')
                  + T(28, 14, what, 10.5, SOFT), "pl-slide", 1.8 + k * .3))
s.append(anim(0, 0, T(360, 336, "No new hyperparameter to tune, and it works on top of TIGER, CoST or LETTER.", 12, INK, "middle")
              + T(360, 354, "Limitation, as the authors say: it can only be as good as the tree made by the tokenizer.", 12, RUST, "middle",
                  extra=''), "pl-fade", 2.9))
scenes.append("".join(s))

# ---- captions --------------------------------------------------------------------------------------
P_, A1, A2, B_ = "Before TrieRec", "Reading", "Writing", "Cost"
CAPS = [
    (P_, "The names come first",
     "TrieRec starts once the names already exist. A tokenizer (the same kind TIGER uses) has given every item a name, "
     "and the names form a tree: the first token is the shelf, the second is the place on the shelf. In the paper the "
     "names have four tokens, but the idea is the same. TrieRec never changes these names, only the way the model reads them."),
    (A1, "The history becomes one line",
     "A customer bought an alarm clock, a teacup and a wristwatch. The model receives their names as one line of six "
     "tokens. For each token it knows two things: its number and its position in the line. It does not know which shelf "
     "a token belongs to, so the teacup's 2 and the wristwatch's 2 look exactly the same."),
    (A1, "Fix 1: where each token belongs",
     "For each item, TrieRec takes the whole name (for the teacup, 2 and 2) and passes it through a small neural network, "
     "then through one projection per level of the tree. This gives one extra vector per token, which is added to it. "
     "Now the teacup's 2 and the wristwatch's 2 are different vectors. The paper calls this <b>TAE</b>."),
    (A1, "Fix 2: how two tokens are related",
     "For every pair of tokens, TrieRec looks at where their paths meet in the tree, and how many steps each token needs "
     "to get there. These three numbers point to one entry in a small table of bonuses, learned during training. "
     "The paper calls this <b>TRE</b>."),
    (A1, "The bonus goes into attention",
     "When the model processes the wristwatch's 2, it decides how much to look at each other token. Without TrieRec, the "
     "score depends on how similar the tokens are and how close they are in the line, so the teacup's 2 gets a lot of "
     "attention. TrieRec adds the tree bonus: tokens from the tick shelf now get more attention, the tea tokens less."),
    (A2, "Writing the next name",
     "To recommend, the model writes the next name one token at a time, and it can only follow branches that exist in "
     "the tree. First the shelf (tick), then the place on that shelf (1). The result is (1,1), the pocket watch. "
     "Fix 2 is also used here, between the tokens written so far."),
    (B_, "What it costs",
     "Three small additions: a small network, one projection per level, and one table of bonuses. Less than 10% extra "
     "time for training and for answering, and no new hyperparameter. The limitation, which the authors point out "
     "themselves: the tree is fixed before training, so if the tokenizer grouped items badly, TrieRec builds on those mistakes."),
]

GROW = """
#trp .tr-grow { transform-box: fill-box; transform-origin: 0% 50%; }
#trp .pl-on .tr-grow { animation: tr-grow 1s cubic-bezier(.3,1.1,.5,1) both; }
@keyframes tr-grow { from { transform: scaleX(0) } to { transform: none } }
@media (prefers-reduced-motion: reduce) { #trp .tr-grow { animation: none !important; } }
"""
render(scenes, CAPS, OUT, "trp", "TrieRec, step by step, as a story in the Tick and Tea shop", "build_trierec.py",
       extra_css=GROW, unit="episode")
