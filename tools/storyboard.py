"""Shared engine for the animated storyboards drawn in the Tick & Tea style.

A storyboard is a list of SVG scenes (720 x 380) plus one caption per scene. render() wraps them
with Back / Next / dots / "Play the story" controls. Every animated element rests in its final state,
so under prefers-reduced-motion the scenes appear as still pictures.

Used by tools/build_pipeline.py (FLASH) and tools/build_trierec.py (TrieRec).
Each storyboard sets its own id prefix (set_prefix) so two storyboards can share a page."""
import math, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_shop as S  # noqa: E402

P = "pl-"            # prefix for ids inside <defs>; change it with set_prefix() before drawing


def set_prefix(p):
    global P
    P = p


def ref(name):
    """url(#...) for a shared definition: ref("head"), ref("card"), ref("head-soft"), ref("head-amber")."""
    return f"url(#{P}{name})"


UMBER, INK, CREAM = S.UMBER, S.INK, S.CREAM
BRASS, BRASS_D, GOLD = S.BRASS, S.BRASS_D, S.GOLD
GREEN, GREEN_D, BLUE, RED = S.GREEN, S.GREEN_D, S.BLUE, S.RED
AMBER, RUST, SOFT, RULE, DEEP = "#C2652A", "#8C3B1E", "#5C4633", "#D9C6A3", "#F1E4CA"
WOOD, WOOD_D, TAGP = "#7A4E2D", "#5A3820", "#FBF0D6"
SERIF, BODY, MONO = "Fraunces, Georgia, serif", "Literata, Georgia, serif", "JetBrains Mono, monospace"

BODIES = {key: body for key, code, name, note, x, sy, hit, body in S.ITEMS}

# ---- small drawing helpers ---------------------------------------------------------------------
def T(x, y, s, size=12, fill=INK, anchor="start", family=BODY, extra=""):
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" '
            f'font-family="{family}" {extra}>{s}</text>')

def anim(x, y, inner, cls="", delay=0.0, extra_t=""):
    """Outer group positions (SVG attribute); inner group animates (CSS transform), so they never clash."""
    style = f' style="animation-delay:{delay:.2f}s"' if delay else ""
    return f'<g transform="translate({x},{y}){extra_t}"><g class="{cls}"{style}>{inner}</g></g>'

def item(key, x, y, s):
    return f'<g transform="translate({x},{y}) scale({s})">{BODIES[key]}</g>'

def chip(x, y, val, w=34, h=19, lit=False, size=11):
    fill, stroke, tc = (AMBER, RUST, CREAM) if lit else (CREAM, "#B79B73", SOFT)
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{fill}" stroke="{stroke}" stroke-width="1"/>'
            + T(x + w / 2, y + h / 2 + size * .36, val, size, tc, "middle", MONO))

def tag(x, y, w, h, title, tokens, n_show, lit_ref=None, title_size=12):
    out = [f'<g transform="translate({x},{y})">',
           f'<rect width="{w}" height="{h}" rx="7" fill="{TAGP}" stroke="#B79B73" stroke-width="1.2"/>',
           f'<circle cx="11" cy="{h/2}" r="3.5" fill="{DEEP}" stroke="#B79B73"/>',
           T(22, 17, title, title_size, UMBER, family=SERIF, extra='font-weight="600"')]
    for j in range(n_show):
        lit = lit_ref is not None and tokens[j] == lit_ref[j]
        out.append(chip(22 + j * 31, 25, tokens[j], w=28, h=17, lit=lit, size=9.5))
    out.append(T(22 + n_show * 31 + 2, 38, "…", 12, SOFT))
    out.append('</g>')
    return "".join(out)

def arrow(x1, y1, x2, y2, color=SOFT, dash="", w=2):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{w}"{d} '
            f'marker-end="url(#{P}head)"/>')

def person(coat, hat=False, glasses=False, number=None):
    """A little figure standing with its feet at (0,0), about 85 units tall."""
    out = [f'<path d="M-17 0 L-13 -46 Q0 -55 13 -46 L17 0 Z" fill="{coat}"/>',
           f'<circle cx="0" cy="-62" r="12" fill="#E8C9A0"/>']
    if hat:
        out.append(f'<ellipse cx="0" cy="-71" rx="16" ry="3.5" fill="{INK}"/><rect x="-10" y="-87" width="20" height="16" rx="6" fill="{INK}"/>')
    if glasses:
        out.append(f'<g fill="none" stroke="{INK}" stroke-width="1.4"><circle cx="-5" cy="-62" r="4"/><circle cx="5" cy="-62" r="4"/></g>')
    if number is not None:
        out.append(f'<circle cx="0" cy="-26" r="8" fill="{CREAM}"/>' + T(0, -22.5, number, 9.5, UMBER, "middle", SERIF, 'font-weight="700"'))
    return "".join(out)

def banner(act, right):
    return (f'<rect x="20" y="16" width="680" height="30" rx="6" fill="{UMBER}"/>'
            + T(36, 36, act, 12.5, "#F3D9A8", family=SERIF, extra='font-weight="700" letter-spacing="2"')
            + T(684, 35.5, right, 11.5, "#E9B98F", "end", family=BODY))

def pt(cx, cy, deg, r):
    a = math.radians(deg)
    return cx + r * math.cos(a), cy - r * math.sin(a)


ACT_NAME = ("ACT I · NAMING", "once, before the shop opens")
ACT_REC = ("ACT II · RECOMMENDING", "every time a customer walks in")
ACT_TRAIN = ("BACKSTAGE · TRAINING ONLY", "while the model is learning")

CSS = """
.pl { margin: 2rem 0 2.2rem; }
.pl-stage { display: block; width: 100%; height: auto; border-radius: 14px; box-shadow: 0 10px 28px rgba(43,33,24,.22); }
.pl-scene { opacity: 0; visibility: hidden; transition: opacity .35s ease, visibility 0s .35s; }
.pl-scene.active { opacity: 1; visibility: visible; transition: opacity .35s ease; }
/* only animated groups measure transforms from their own box; positioning transforms keep the SVG default */
.pl-feed, .pl-gear, .pl-pop, .pl-fade, .pl-flash, .pl-walk, .pl-unroll, .pl-slide, .pl-blink, .pl-drawer,
.pl-fly, .pl-into, .pl-nod, .pl-write, .pl-stamp, .pl-rise, .pl-knob { transform-box: fill-box; }

.pl-controls { display: flex; align-items: center; gap: .5rem; flex-wrap: wrap; margin: .8rem 0 .2rem; }
.pl-controls button { font: inherit; font-size: .82rem; padding: .3rem .7rem; border-radius: 6px; cursor: pointer;
  border: 1.5px solid #4A3222; background: #FBF6EC; color: #4A3222; }
.pl-controls button.pl-main { background: #4A3222; color: #FBF6EC; }
.pl-controls button:hover:not(:disabled) { border-color: #C2652A; }
.pl-controls button:disabled { opacity: .4; cursor: default; }
.pl-controls button:focus-visible { outline: 2px solid #C2652A; outline-offset: 2px; }
.pl-dots { display: flex; gap: .35rem; margin: 0 .3rem; }
.pl-controls .pl-dot { width: 13px; height: 13px; padding: 0; border-radius: 50%; border: 1.5px solid #4A3222; background: #FBF6EC; }
.pl-controls .pl-dot.on { background: #C2652A; border-color: #8C3B1E; }
.pl-play { margin-left: auto; }

.pl-cap { background: #F1E4CA; border-left: 4px solid #C2652A; border-radius: 4px; padding: .6rem .95rem .5rem; margin-top: .5rem; }
.pl-cap p { margin: 0; }
.pl-cap-head { font-family: "Fraunces", Georgia, serif; font-variant: small-caps; letter-spacing: .08em; color: #C2652A; font-size: .8rem; }
.pl-cap-title { font-family: "Fraunces", Georgia, serif; font-weight: 600; color: #4A3222; font-size: 1.08rem; margin: .05rem 0 .25rem !important; }
.pl-cap-text { font-size: .93rem; line-height: 1.55; }
.pl.js .pl-cap { display: none; }
.pl.js .pl-cap.active { display: block; }

/* the animations run only while a scene has .pl-on; every element rests in its final state */
.pl-on .pl-feed { animation: pl-feed 1.2s ease-in .8s forwards; }
.pl-on .pl-gear { animation: pl-spin 1.4s linear both; transform-origin: 50% 50%; }
.pl-on .pl-gear-rev { animation-name: pl-spin-rev; }
.pl-on .pl-pop { animation: pl-pop .5s cubic-bezier(.3,1.5,.5,1) both; transform-origin: 50% 50%; }
.pl-on .pl-from-base { transform-origin: 0% 100%; }
.pl-on .pl-fade { animation: pl-fade .6s ease both; }
.pl-on .pl-flash { animation: pl-flash .5s ease both; }
.pl-flash { opacity: .35; }
.pl-on .pl-walk { animation: pl-walk 1s ease-out both; }
.pl-on .pl-unroll { animation: pl-unroll .8s ease-out both; transform-origin: 50% 0%; }
.pl-on .pl-slide { animation: pl-slide .6s ease-out both; }
.pl-blink { animation: pl-blink 1.1s steps(2) infinite; }
.pl-on .pl-drawer { animation: pl-drawer .9s ease-in-out both; }
.pl-on .pl-fly { animation: pl-fly .6s ease-out both; }
.pl-on .pl-into { animation: pl-into 1s ease-in both; }
.pl-into { opacity: 0; }
.pl-on .pl-nod { animation: pl-nod .5s ease-in-out 4 alternate; transform-origin: 50% 100%; }
.pl-on .pl-write { animation: pl-write .5s ease-out both; }
.pl-on .pl-stamp { animation: pl-stamp .45s cubic-bezier(.2,1.6,.5,1) both; transform-origin: 50% 50%; }
.pl-on .pl-rise { animation: pl-rise 1.1s cubic-bezier(.3,1.2,.5,1) both; transform-origin: 50% 100%; }
.pl-on .pl-pull { animation: pl-pull 1.8s cubic-bezier(.3,1.25,.5,1) both; }
.pl-on .pl-knob { animation: pl-knob 1.4s cubic-bezier(.3,1.3,.5,1) both; }

@keyframes pl-feed { 0% { transform: none; opacity: 1 } 75% { opacity: 1 } 100% { transform: translate(180px,-22px) scale(.2); opacity: 0 } }
@keyframes pl-spin { from { transform: rotate(0) } to { transform: rotate(360deg) } }
@keyframes pl-spin-rev { from { transform: rotate(0) } to { transform: rotate(-360deg) } }
@keyframes pl-pop { from { transform: scale(.3); opacity: 0 } to { transform: none; opacity: 1 } }
@keyframes pl-fade { from { opacity: 0 } to { opacity: 1 } }
@keyframes pl-flash { 0% { opacity: 0 } 25% { opacity: 1 } 100% { opacity: .35 } }
@keyframes pl-walk { from { transform: translateX(-90px); opacity: 0 } to { transform: none; opacity: 1 } }
@keyframes pl-unroll { from { transform: scaleY(0) } to { transform: none } }
@keyframes pl-slide { from { transform: translateY(24px); opacity: 0 } to { transform: none; opacity: 1 } }
@keyframes pl-blink { 50% { opacity: .25 } }
@keyframes pl-drawer { 0%, 100% { transform: none } 45%, 60% { transform: translateX(34px) } }
@keyframes pl-fly { from { transform: translateX(-90px) scale(.6); opacity: 0 } to { transform: none; opacity: 1 } }
@keyframes pl-into { 0% { transform: none; opacity: 1 } 100% { transform: translateX(240px) scale(.3); opacity: 0 } }
@keyframes pl-nod { from { transform: rotate(-3deg) } to { transform: rotate(3deg) } }
@keyframes pl-write { from { transform: translateX(-10px); opacity: 0 } to { transform: none; opacity: 1 } }
@keyframes pl-stamp { from { transform: scale(2.4); opacity: 0 } to { transform: none; opacity: 1 } }
@keyframes pl-rise { from { transform: scaleY(0) } to { transform: none } }
@keyframes pl-pull { from { transform: rotate(40deg) } to { transform: none } }
@keyframes pl-knob { 0% { transform: translateX(-90px) } 45% { transform: translateX(140px) } 100% { transform: none } }

@media (prefers-reduced-motion: reduce) {
  .pl-stage * { animation: none !important; }
  .pl-into { opacity: 1; }
  .pl-scene { transition: none; }
}
@media (max-width: 640px) { .pl-play { margin-left: 0; } }
"""

JS = """
(function () {
  var root = document.getElementById('__ID__');
  if (!root) return;
  root.classList.add('js');
  var scenes = root.querySelectorAll('.pl-scene'), caps = root.querySelectorAll('.pl-cap'),
      dots = root.querySelectorAll('.pl-dot'), prev = root.querySelector('.pl-prev'),
      next = root.querySelector('.pl-next'), play = root.querySelector('.pl-play');
  var n = scenes.length, cur = 0, timer = null, HOLD = 9000;

  function show(i) {
    cur = Math.max(0, Math.min(n - 1, i));
    scenes.forEach(function (s, k) {
      var on = k === cur;
      s.classList.toggle('active', on);
      s.setAttribute('aria-hidden', on ? 'false' : 'true');
      s.classList.remove('pl-on');
    });
    void root.getBoundingClientRect();                // restart the scene's animations
    scenes[cur].classList.add('pl-on');
    caps.forEach(function (c, k) { c.classList.toggle('active', k === cur); });
    dots.forEach(function (d, k) { d.classList.toggle('on', k === cur); d.setAttribute('aria-current', k === cur ? 'step' : 'false'); });
    prev.disabled = cur === 0;
    next.disabled = cur === n - 1;
  }
  function stop() { clearInterval(timer); timer = null; play.textContent = '\\u25B6 Play the story'; }
  function start() {
    if (cur === n - 1) show(0);
    play.textContent = '\\u275A\\u275A Pause';
    timer = setInterval(function () { if (cur < n - 1) show(cur + 1); if (cur === n - 1) stop(); }, HOLD);
  }
  prev.addEventListener('click', function () { stop(); show(cur - 1); });
  next.addEventListener('click', function () { stop(); show(cur + 1); });
  dots.forEach(function (d) { d.addEventListener('click', function () { stop(); show(+d.dataset.go); }); });
  play.addEventListener('click', function () { timer ? stop() : start(); });
  root.addEventListener('keydown', function (e) {
    if (e.key === 'ArrowRight') { stop(); show(cur + 1); }
    if (e.key === 'ArrowLeft')  { stop(); show(cur - 1); }
  });
  show(0);
})();
"""



def render(scenes, caps, out, fig_id, aria, generator, extra_css="", unit="step"):
    """scenes: list of SVG strings. caps: list of (act, title, html text). Writes a Quarto partial."""
    defs = f'''<defs>
  <pattern id="{P}paper" width="26" height="26" patternUnits="userSpaceOnUse"><rect width="26" height="26" fill="#F1E4CA"/><rect width="9" height="26" fill="#ECDCBF"/></pattern>
  <linearGradient id="{P}card" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="{AMBER}"/><stop offset=".35" stop-color="{BLUE}"/><stop offset=".7" stop-color="{GREEN}"/><stop offset="1" stop-color="{GOLD}"/></linearGradient>
  <marker id="{P}head" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10z" fill="{UMBER}"/></marker>
  <marker id="{P}head-soft" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 L10 5 L0 10z" fill="{SOFT}"/></marker>
  <marker id="{P}head-amber" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 L10 5 L0 10z" fill="{AMBER}"/></marker>
</defs>'''
    svg_scenes = "".join(f'<g class="pl-scene" data-step="{i}" aria-hidden="{"false" if i == 0 else "true"}">{sc}</g>'
                         for i, sc in enumerate(scenes))
    svg = (f'<svg class="pl-stage" viewBox="0 0 720 380" xmlns="http://www.w3.org/2000/svg" role="img" '
           f'aria-label="{aria}">{defs}'
           f'<rect width="720" height="380" rx="14" fill="#3A2618"/><rect x="10" y="8" width="700" height="364" rx="9" fill="url(#{P}paper)"/>'
           f'{svg_scenes}</svg>')
    n = len(caps)
    cap_html = "".join(
        f'<div class="pl-cap" data-step="{i}"><p class="pl-cap-head">{act} · {unit} {i+1} of {n}</p>'
        f'<p class="pl-cap-title">{title}</p><p class="pl-cap-text">{text}</p></div>'
        for i, (act, title, text) in enumerate(caps))
    dots = "".join(f'<button type="button" class="pl-dot" data-go="{i}" aria-label="{unit.capitalize()} {i+1}: {t}"></button>'
                   for i, (a, t, x) in enumerate(caps))
    html = f'''```{{=html}}
<figure class="pl" id="{fig_id}">
<style>{CSS}{extra_css}</style>
{svg}
<div class="pl-controls">
  <button type="button" class="pl-prev">&#9664; Back</button>
  <div class="pl-dots">{dots}</div>
  <button type="button" class="pl-next pl-main">Next &#9654;</button>
  <button type="button" class="pl-play">&#9654; Play the story</button>
</div>
<div class="pl-caps" aria-live="polite">{cap_html}</div>
<script>{JS.replace("__ID__", fig_id)}</script>
</figure>
```
'''
    partial = os.path.basename(out)
    with open(out, "w") as f:
        f.write(f"<!-- Generated by tools/{generator}. Include in a post with: {{{{{{< include /_partials/{partial} >}}}}}} -->\n\n" + html)
    print("wrote", out, len(html), "chars")
