"""Shared building blocks for the HOSPITALIS film generator.

Coordinates:
  screen space  = the app window, 1440 x 900 CSS px (what was recorded)
  frame space   = the 1920 x 1080 video frame
The laptop screen centre sits at (SCX, SCY) in the wide shot, scaled by S0.
"""
import json, math, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
META = {}


def meta(take):
    if take not in META:
        META[take] = json.load(open(os.path.join(ROOT, 'tools', 'meta', take + '.json')))
    return META[take]


SCX, SCY = 960, 470
S0 = 0.7778
C = (960, 540)


def W(**kw):
    s = dict(z=1.0, fx=720.0, fy=450.0, a=0.0, ox=0.0, oy=0.0, s=S0, ry=0.0, rx=0.0)
    s.update(kw)
    return s


def L(**kw):  # laptop to the right, turned toward a title on the left
    return W(ox=330, oy=36, s=0.62, ry=-15, **kw)


def R(**kw):  # laptop to the left, title on the right
    return W(ox=-330, oy=36, s=0.62, ry=15, **kw)


def Z(fx, fy, z, **kw):
    return W(z=z, fx=fx, fy=fy, a=1.0, **kw)


def cam_xy(st):
    """2D camera translate for a rig state."""
    Fx = SCX + st['ox'] + (st['fx'] - 720) * st['s']
    Fy = SCY + st['oy'] + (st['fy'] - 450) * st['s']
    k = 1 - st['z'] - st['a']
    return (Fx - C[0]) * k, (Fy - C[1]) * k


def proj(st, sx, sy):
    """screen point -> frame point (valid when ry = rx = 0)."""
    Px = SCX + st['ox'] + (sx - 720) * st['s']
    Py = SCY + st['oy'] + (sy - 450) * st['s']
    Tx, Ty = cam_xy(st)
    return C[0] + Tx + (Px - C[0]) * st['z'], C[1] + Ty + (Py - C[1]) * st['z']


def ease_io(p, power=3):
    p = min(1, max(0, p))
    if p < 0.5:
        return 0.5 * (2 * p) ** power
    return 1 - 0.5 * (2 * (1 - p)) ** power


def state_at(keys, t):
    """keys: [(t_end, dur, state, ease)] with keys[0] the initial state (dur 0)."""
    cur = keys[0][2]
    for (te, d, st, ez) in keys[1:]:
        if t >= te:
            cur = st
            continue
        if t <= te - d:
            return cur
        p = ease_io((t - (te - d)) / d)
        return {k: cur[k] + (st[k] - cur[k]) * p for k in cur}
    return cur


def f(x, n=2):
    s = f"{x:.{n}f}".rstrip('0').rstrip('.')
    return s if s not in ('-0', '') else '0'


# ---------------------------------------------------------------- shared CSS
FONT_CSS = """
@font-face{font-family:'Plus Jakarta Sans';src:url('assets/fonts/PlusJakartaSans.woff2') format('woff2');font-weight:200 800;font-style:normal}
@font-face{font-family:'Plus Jakarta Sans';src:url('assets/fonts/PlusJakartaSans-Italic.woff2') format('woff2');font-weight:200 800;font-style:italic}
"""

COMMON_CSS = FONT_CSS + """
#root{position:absolute;inset:0;overflow:hidden;font-family:'Plus Jakarta Sans',sans-serif;color:#fff}
.cam{position:absolute;inset:0;transform-origin:960px 540px}
.persp{position:absolute;inset:0;perspective:2600px;perspective-origin:960px 300px;transform-style:preserve-3d}
.halo{position:absolute;left:160px;top:-130px;width:1600px;height:1200px;border-radius:50%;
  background:radial-gradient(closest-side,rgba(31,79,224,.30),rgba(31,79,224,.10) 55%,rgba(31,79,224,0) 100%)}
.floor{position:absolute;left:260px;top:780px;width:1400px;height:260px;border-radius:50%;
  background:radial-gradient(closest-side,rgba(150,175,255,.16),rgba(150,175,255,0))}
.lap{position:absolute;left:240px;top:20px;width:1440px;height:900px;transform-style:preserve-3d;transform-origin:50% 50%}
.deck{position:absolute;left:-150px;top:923px;width:1740px;height:720px;transform-origin:50% 0;transform:rotateX(90deg);
  border-radius:0 0 46px 46px;background:linear-gradient(180deg,#868d9b 0%,#b8bec9 18%,#d3d7df 60%,#e2e5ea 100%);
  box-shadow:0 0 140px 40px rgba(0,0,0,.55)}
.deck .kb{position:absolute;left:200px;top:70px;width:1340px;height:430px;border-radius:20px;background:#262a33;
  box-shadow:inset 0 0 0 2px #1a1d24}
.deck .kb i{position:absolute;inset:14px;border-radius:12px;
  background:repeating-linear-gradient(90deg,#3a3f4a 0 84px,#262a33 84px 92px),#3a3f4a;opacity:.55}
.deck .tp{position:absolute;left:610px;top:525px;width:520px;height:170px;border-radius:18px;background:rgba(0,0,0,.07);
  box-shadow:inset 0 0 0 2px rgba(0,0,0,.10)}
.hinge{position:absolute;left:-12px;top:916px;width:1464px;height:16px;border-radius:0 0 8px 8px;background:linear-gradient(#3a3f4a,#11141a)}
.lid{position:absolute;left:-24px;top:-30px;width:1488px;height:953px;border-radius:34px;background:#06080d;
  box-shadow:0 0 0 3px #c7ccd6,0 0 0 5px #8d94a3,0 30px 90px rgba(0,0,0,.5)}
.lid .cam-dot{position:absolute;left:739px;top:10px;width:10px;height:10px;border-radius:50%;background:#1b2130;box-shadow:inset 0 0 0 2px #2b3346}
.screen{position:absolute;left:24px;top:30px;width:1440px;height:900px;overflow:hidden;background:#000;border-radius:4px}
.screen img.st,.screen video{position:absolute;left:0;top:0;width:1440px;height:900px;object-fit:cover}
.screen .vw{position:absolute;inset:0}
.screen .glare{position:absolute;inset:0;background:linear-gradient(112deg,rgba(255,255,255,.075) 0%,rgba(255,255,255,.02) 34%,rgba(255,255,255,0) 46%)}
.screen .dark{position:absolute;inset:0;background:#000}
.cur{position:absolute;left:0;top:0;width:40px;height:50px}
.cur svg{position:absolute;left:-3px;top:-2px;width:40px;height:50px;overflow:visible;filter:drop-shadow(0 4px 6px rgba(0,0,0,.35))}
.ring{position:absolute;width:96px;height:96px;margin:-48px 0 0 -48px;border-radius:50%;border:5px solid #1F4FE0;
  box-shadow:0 0 0 3px rgba(255,255,255,.55),0 0 24px rgba(31,79,224,.55);opacity:0}
.ttl{position:absolute;width:760px;z-index:20}
.ttl .kick{overflow:hidden;font-size:28px;font-weight:600;letter-spacing:.14em;color:rgba(201,214,255,.85);text-transform:uppercase}
.ttl .kick span,.ttl .tline span{display:inline-block}
.ttl .tline{overflow:hidden;margin-top:10px;font-size:72px;line-height:1.06;font-weight:800;letter-spacing:-.02em;padding-bottom:6px}
.ttl .bar{width:120px;height:7px;border-radius:4px;background:#E0242D;margin-top:22px;transform-origin:0 50%}
.lbl{position:absolute;left:0;top:0;width:1920px;height:1080px;pointer-events:none;z-index:20}
.lbl svg{position:absolute;left:0;top:0;width:1920px;height:1080px;overflow:visible}
.pill{position:absolute;display:flex;align-items:center;gap:14px;white-space:nowrap;padding:14px 24px 14px 18px;border-radius:999px;
  background:rgba(12,37,102,.93);border:1px solid rgba(255,255,255,.16);font-size:28px;font-weight:600;color:#fff;
  box-shadow:0 14px 36px rgba(2,8,30,.45)}
.pill i{display:block;width:14px;height:14px;border-radius:50%;background:#1F4FE0;box-shadow:0 0 0 3px rgba(255,255,255,.9)}
.pill.red i{background:#E0242D}
.chip{position:absolute;left:150px;top:112px}
.leak{position:absolute;inset:0;mix-blend-mode:screen;opacity:0}
.leak b{position:absolute;border-radius:50%;display:block}
"""

CURSOR_SVG = ('<svg viewBox="0 0 40 50"><path d="M3 2 L3 38 L12.5 29.5 L19 45 L25.5 42.2 L19.2 27.2 L32 27 Z" '
              'fill="#ffffff" stroke="#0C2566" stroke-width="2.4" stroke-linejoin="round"/></svg>')

LOGO_SVG = ('<svg viewBox="0 0 64 64" class="{cls}" id="{id}"><defs><linearGradient id="{id}-r" x1="0" y1="0" x2="1" y2="1">'
            '<stop offset="0" stop-color="#ff4d55"/><stop offset="1" stop-color="#c8141e"/></linearGradient>'
            '<linearGradient id="{id}-b" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#3a66f0"/>'
            '<stop offset="1" stop-color="#7f9cff"/></linearGradient></defs>'
            '<ellipse id="{id}-orb" cx="32" cy="35" rx="29" ry="11" fill="none" stroke="url(#{id}-b)" stroke-width="3" '
            'transform="rotate(-14 32 35)" opacity="0.95" stroke-dasharray="140" stroke-dashoffset="{orb}"/>'
            '<path id="{id}-x" d="M24 6h16a2 2 0 0 1 2 2v14h14a2 2 0 0 1 2 2v16a2 2 0 0 1-2 2H42v14a2 2 0 0 1-2 2H24a2 2 0 0 1-2-2V42H8'
            'a2 2 0 0 1-2-2V24a2 2 0 0 1 2-2h14V8a2 2 0 0 1 2-2z" fill="url(#{id}-r)" stroke="white" stroke-width="2"/>'
            '<path id="{id}-ecg" d="M9 32h11l3.5-7 5 14 4.5-11 2.5 4H55" fill="none" stroke="white" stroke-width="3" '
            'stroke-linecap="round" stroke-linejoin="round" pathLength="100" stroke-dasharray="100" stroke-dashoffset="{ecg}"/></svg>')


class Scene:
    """Accumulates markup and GSAP calls for one sub-composition."""

    def __init__(self, sid, start, dur):
        self.id, self.start, self.dur = sid, start, dur
        self.html, self.js, self.css = [], [], []
        self.clicks = []  # absolute film times
        self.n = 0
        self.keys = None

    def uid(self, k):
        self.n += 1
        return f"{self.id}-{k}{self.n}"

    def tl(self, s):
        self.js.append(s)

    # ------------------------------------------------------------ titles
    def title(self, t_in, t_out, kicker, text, side='l', y=380, bar=True):
        i = self.uid('t')
        x = 150 if side == 'l' else 1150
        lines = text.split('\n')
        tl_html = ''.join(f'<div class="tline"><span id="{i}-l{k}">{ln}</span></div>' for k, ln in enumerate(lines))
        self.html.append(f'<div class="ttl" id="{i}" style="left:{x}px;top:{y}px"><div class="kick"><span id="{i}-k">{kicker}</span></div>'
                         f'{tl_html}' + (f'<div class="bar" id="{i}-bar"></div>' if bar else '') + '</div>')
        self.tl(f'tl.fromTo("#{i}-k",{{yPercent:110,opacity:0}},{{yPercent:0,opacity:1,duration:.6,ease:"expo.out"}},{f(t_in)});')
        for k in range(len(lines)):
            self.tl(f'tl.fromTo("#{i}-l{k}",{{yPercent:105,opacity:0}},{{yPercent:0,opacity:1,duration:.7,ease:"expo.out"}},{f(t_in + .08 + .07 * k)});')
        if bar:
            self.tl(f'tl.fromTo("#{i}-bar",{{scaleX:0}},{{scaleX:1,duration:.6,ease:"expo.out"}},{f(t_in + .25)});')
        self.tl(f'tl.fromTo("#{i}",{{opacity:1,y:0}},{{opacity:0,y:-14,duration:.32,ease:"power3.in"}},{f(t_out)});')

    # ------------------------------------------------------------ labels
    def label(self, t_in, t_out, text, ax, ay, dx=0, dy=-90, side='l', red=False, line=True):
        """Pill at anchor (+dx,+dy) in frame px. side: which edge of the pill touches the line end."""
        i = self.uid('l')
        px, py = ax + dx, ay + dy
        if side == 'l':
            pos = f'left:{f(px)}px;top:{f(py - 31)}px'
        elif side == 'r':
            pos = f'right:{f(1920 - px)}px;top:{f(py - 31)}px'
        else:  # centred above/below
            pos = f'left:{f(px)}px;top:{f(py - 31)}px;transform:translateX(-50%)'
        svg = ''
        if line:
            ln = math.hypot(dx, dy)
            svg = (f'<svg><line id="{i}-ln" x1="{f(ax)}" y1="{f(ay)}" x2="{f(px)}" y2="{f(py)}" stroke="rgba(255,255,255,.85)" '
                   f'stroke-width="2.5" stroke-dasharray="{f(ln)}" stroke-dashoffset="{f(ln)}"/>'
                   f'<circle id="{i}-dot" cx="{f(ax)}" cy="{f(ay)}" r="9" fill="#1F4FE0" stroke="#fff" stroke-width="3.5"/></svg>')
        inner = f'<div class="pill{" red" if red else ""}" id="{i}-p" style="{pos}"><i></i><span>{text}</span></div>'
        if side == 'c':  # translateX on pill conflicts with GSAP scale: wrap
            inner = (f'<div style="{pos.replace("transform:translateX(-50%)", "")};position:absolute;width:0;height:0">'
                     f'<div style="position:absolute;left:0;top:0;transform:translateX(-50%)">'
                     f'<div class="pill{" red" if red else ""}" id="{i}-p" style="position:relative"><i></i><span>{text}</span></div></div></div>')
        self.html.append(f'<div class="lbl" id="{i}">{svg}{inner}</div>')
        if line:
            self.tl(f'tl.fromTo("#{i}-dot",{{scale:0,transformOrigin:"50% 50%"}},{{scale:1,duration:.3,ease:"back.out(2)"}},{f(t_in)});')
            self.tl(f'tl.fromTo("#{i}-ln",{{attr:{{"stroke-dashoffset":{f(math.hypot(dx, dy))}}}}},{{attr:{{"stroke-dashoffset":0}},duration:.3,ease:"power2.out"}},{f(t_in + .08)});')
        self.tl(f'tl.fromTo("#{i}-p",{{opacity:0,scale:.85}},{{opacity:1,scale:1,duration:.38,ease:"back.out(1.4)"}},{f(t_in + (.22 if line else 0))});')
        self.tl(f'tl.fromTo("#{i}",{{opacity:1}},{{opacity:0,duration:.28,ease:"power2.in"}},{f(t_out)});')

    def slabel(self, t_in, t_out, text, sx, sy, dx=0, dy=-90, side='l', red=False):
        """Label anchored to a screen point, using the rig state at t_in + 0.1."""
        st = state_at(self.keys, t_in + 0.1)
        ax, ay = proj(st, sx, sy)
        self.label(t_in, t_out, text, ax, ay, dx, dy, side, red)

    def chip(self, t_in, t_out, text, x=150, y=112):
        self.label(t_in, t_out, text, x, y, 0, 0, 'l', False, line=False)


class Screen:
    """The app window: videos of takes + cursor + click rings, in screen space."""

    def __init__(self, sc, pid, cursor=True, cur_scale=1.0):
        self.sc, self.pid = sc, pid
        self.items = []  # markup inside .screen
        self.segs = []
        self.cursor = cursor
        self.cur_scale = cur_scale

    def still(self, src, show=True, xid=None):
        i = xid or self.sc.uid('st')
        self.items.append(f'<img class="st" id="{i}" src="assets/stills/{src}" style="opacity:{1 if show else 0}" alt="">')
        return i

    def seg(self, take, m0, m1, start, rate=1.0, xf=0.0):
        self.segs.append(dict(take=take, m0=m0, m1=m1, start=start, rate=rate, xf=xf))

    def end_at(self):
        s = self.segs[-1]
        return s['start'] + (s['m1'] - s['m0']) / s['rate']

    def build(self, scene_end=None):
        sc = self.sc
        segs = self.segs
        # a segment followed by a cross-fade must keep playing under the next one
        for k, s in enumerate(segs[:-1]):
            nxt = segs[k + 1]
            if nxt['xf'] > 0:
                need = s['m0'] + (nxt['start'] + nxt['xf'] + 0.03 - s['start']) * s['rate']
                s['m1'] = max(s['m1'], min(need, meta(s['take'])['dur'] - 0.02))
        for k, s in enumerate(segs):
            dur_nat = (s['m1'] - s['m0']) / s['rate']
            end = s['start'] + dur_nat
            if k + 1 < len(segs):
                nxt = segs[k + 1]
                end = min(end, nxt['start'] + max(nxt['xf'], 0) + 0.02) if nxt['xf'] > 0 else min(end, nxt['start'] + 0.02)
            if scene_end is not None:
                end = min(end, scene_end)
            mlen = meta(s['take'])['dur']
            assert s['m0'] + (end - s['start']) * s['rate'] <= mlen + 0.05, (s, mlen)
            vid = sc.uid('v')
            self.items.append(f'<div class="vw" id="{vid}-w"><video id="{vid}" class="clip" src="assets/takes/{s["take"]}.mp4" '
                              f'data-start="{f(s["start"], 3)}" data-duration="{f(end - s["start"], 3)}" data-media-start="{f(s["m0"], 3)}" '
                              f'data-playback-rate="{f(s["rate"], 3)}" muted playsinline></video></div>')
            if s['xf'] > 0:
                sc.tl(f'tl.fromTo("#{vid}-w",{{opacity:0}},{{opacity:1,duration:{f(s["xf"])},ease:"power1.inOut"}},{f(s["start"])});')
        if self.cursor and segs:
            self._cursor()

    def _cursor(self):
        sc = self.sc
        cid = f'{self.pid}-cur'
        js = []
        pos = None
        rings = []
        for k, s in enumerate(self.segs):
            ev = meta(s['take'])['events']
            moves = [e for e in ev if e['type'] == 'move']
            m0, m1, st, r = s['m0'], s['m1'], s['start'], s['rate']
            # cursor position at m0
            p = (720.0, 450.0)
            if moves:
                p = (moves[0]['x0'], moves[0]['y0'])
            partial = None
            for e in moves:
                if e['t'] + e['dur'] <= m0:
                    p = (e['x1'], e['y1'])
                elif e['t'] < m0:
                    q = ease_io((m0 - e['t']) / e['dur'])
                    p = (e['x0'] + (e['x1'] - e['x0']) * q, e['y0'] + (e['y1'] - e['y0']) * q)
                    partial = e
            if pos is None:
                js.append(f'tl.set("#{cid}",{{x:{f(p[0])},y:{f(p[1])}}},0);')
                js.append(f'tl.set("#{cid}-in",{{scale:1}},0);')
            elif abs(pos[0] - p[0]) > 1 or abs(pos[1] - p[1]) > 1:
                d = max(s['xf'], 0.35)
                js.append(f'tl.fromTo("#{cid}",{{x:{f(pos[0])},y:{f(pos[1])}}},{{x:{f(p[0])},y:{f(p[1])},duration:{f(d)},ease:"power2.inOut"}},{f(max(0, st - d * .5))});')
            pos = p
            if partial:
                rem = (partial['t'] + partial['dur'] - m0) / r
                js.append(f'tl.fromTo("#{cid}",{{x:{f(p[0])},y:{f(p[1])}}},{{x:{f(partial["x1"])},y:{f(partial["y1"])},duration:{f(rem)},ease:"power2.out"}},{f(st)});')
                pos = (partial['x1'], partial['y1'])
            for e in ev:
                if not (m0 <= e['t'] < m1):
                    continue
                tt = st + (e['t'] - m0) / r
                if e['type'] == 'move':
                    d = e['dur'] / r
                    if (e['t'] + e['dur']) > m1:
                        d = (m1 - e['t']) / r
                    js.append(f'tl.fromTo("#{cid}",{{x:{f(e["x0"])},y:{f(e["y0"])}}},{{x:{f(e["x1"])},y:{f(e["y1"])},duration:{f(e["dur"] / r, 3)},ease:"power2.inOut"}},{f(tt, 3)});')
                    pos = (e['x1'], e['y1'])
                elif e['type'] == 'click':
                    rid = sc.uid('rg')
                    rings.append(f'<div class="ring" id="{rid}" style="left:{f(e["x"])}px;top:{f(e["y"])}px"></div>')
                    js.append(f'tl.set("#{rid}",{{scale:.25,opacity:.95}},{f(tt, 3)});')
                    js.append(f'tl.to("#{rid}",{{scale:1,opacity:0,duration:.5,ease:"power2.out"}},{f(tt + .001, 3)});')
                    js.append(f'tl.fromTo("#{cid}-in",{{scale:1}},{{scale:.8,duration:.08,ease:"power2.out",yoyo:true,repeat:1}},{f(tt - .04, 3)});')
                    sc.clicks.append(sc.start + tt)
        js = trim_cursor(js, cid)
        sz = self.cur_scale
        self.items.extend(rings)
        self.items.append(f'<div class="cur" id="{cid}"><div id="{cid}-in" style="transform-origin:0 0;width:40px;height:50px">'
                          f'<div style="transform:scale({f(sz)});transform-origin:0 0">{CURSOR_SVG}</div></div></div>')
        sc.js.extend(js)

    def markup(self, extra=''):
        return (f'<div class="screen" id="{self.pid}">' + ''.join(self.items) + extra +
                '<div class="glare"></div></div>')


import re as _re


def trim_cursor(js, cid):
    """Shorten x/y tweens of the cursor so that none overlaps the next one."""
    pat = _re.compile(r'^tl\.fromTo\("#' + _re.escape(cid) + r'",(\{x:[^}]*\}),(\{x:[^}]*?,duration:)([\d.]+)(,ease:"[^"]+"\}),([\d.]+)\);$')
    tw = []
    for k, line in enumerate(js):
        m = pat.match(line)
        if m:
            tw.append((float(m.group(5)), k, m))
    tw.sort()
    for (st, k, m), nxt in zip(tw, tw[1:]):
        d = float(m.group(3))
        if st + d > nxt[0] - 0.005:
            d = max(0.04, nxt[0] - st - 0.01)
            js[k] = f'tl.fromTo("#{cid}",{m.group(1)},{m.group(2)}{d:.3f}{m.group(4)},{m.group(5)});'
    return js


def laptop(sc, screen_markup, pid):
    return (f'<div class="cam" id="{pid}-cam"><div class="halo" id="{pid}-halo"></div><div class="floor" id="{pid}-floor"></div>'
            f'<div class="persp"><div class="lap" id="{pid}-lap">'
            '<div class="deck"><div class="kb"><i></i></div><div class="tp"></div></div><div class="hinge"></div>'
            f'<div class="lid"><div class="cam-dot"></div>{screen_markup}</div>'
            '</div></div></div>')


def rig(sc, pid, keys):
    """keys: [(t_end, dur, state[, ease])]; first entry is the initial state."""
    keys = [(k[0], k[1], k[2], k[3] if len(k) > 3 else 'power2.inOut') for k in keys]
    sc.keys = keys

    def lap_v(st):
        return f'x:{f(st["ox"])},y:{f(st["oy"])},rotationY:{f(st["ry"])},rotationX:{f(st["rx"])},scale:{f(st["s"], 4)}'

    def cam_v(st):
        tx, ty = cam_xy(st)
        return f'x:{f(tx)},y:{f(ty)},scale:{f(st["z"], 4)}'

    def deco_v(st):
        return f'x:{f(st["ox"])},y:{f(st["oy"])}'

    st0 = keys[0][2]
    sc.tl(f'tl.set("#{pid}-lap",{{{lap_v(st0)},transformPerspective:0}},0);')
    sc.tl(f'tl.set("#{pid}-cam",{{{cam_v(st0)}}},0);')
    sc.tl(f'tl.set(["#{pid}-halo","#{pid}-floor"],{{{deco_v(st0)}}},0);')
    prev = st0
    for (te, d, st, ez) in keys[1:]:
        t0 = te - d
        sc.tl(f'tl.fromTo("#{pid}-lap",{{{lap_v(prev)}}},{{{lap_v(st)},duration:{f(d)},ease:"{ez}"}},{f(t0)});')
        sc.tl(f'tl.fromTo("#{pid}-cam",{{{cam_v(prev)}}},{{{cam_v(st)},duration:{f(d)},ease:"{ez}"}},{f(t0)});')
        if prev['ox'] != st['ox'] or prev['oy'] != st['oy']:
            sc.tl(f'tl.fromTo(["#{pid}-halo","#{pid}-floor"],{{{deco_v(prev)}}},{{{deco_v(st)},duration:{f(d)},ease:"{ez}"}},{f(t0)});')
        prev = st
    return keys


def leak(sc, t, dur=1.6, strength=.55):
    i = sc.uid('lk')
    sc.html.append(f'<div class="leak" id="{i}">'
                   f'<b id="{i}-a" style="left:-300px;top:-200px;width:1100px;height:900px;background:radial-gradient(closest-side,rgba(255,150,90,.85),rgba(255,120,60,0))"></b>'
                   f'<b id="{i}-b" style="left:900px;top:300px;width:1300px;height:1000px;background:radial-gradient(closest-side,rgba(224,36,45,.55),rgba(224,36,45,0))"></b>'
                   f'<b id="{i}-c" style="left:400px;top:-300px;width:1200px;height:900px;background:radial-gradient(closest-side,rgba(120,160,255,.6),rgba(120,160,255,0))"></b></div>')
    sc.tl(f'tl.fromTo("#{i}",{{opacity:0}},{{opacity:{strength},duration:{f(dur * .45)},ease:"sine.inOut"}},{f(t)});')
    sc.tl(f'tl.to("#{i}",{{opacity:0,duration:{f(dur * .55)},ease:"sine.inOut"}},{f(t + dur * .45)});')
    sc.tl(f'tl.fromTo("#{i}-a",{{x:-200}},{{x:500,duration:{f(dur)},ease:"none"}},{f(t)});')
    sc.tl(f'tl.fromTo("#{i}-b",{{x:200}},{{x:-400,duration:{f(dur)},ease:"none"}},{f(t)});')
    sc.tl(f'tl.fromTo("#{i}-c",{{y:-100}},{{y:200,duration:{f(dur)},ease:"none"}},{f(t)});')


def write_scene(sc, extra_css=''):
    body = '\n'.join(sc.html)
    js = '\n  '.join(sc.js)
    doc = f"""<template>
<style>
{COMMON_CSS}
{extra_css}
</style>
<div id="root" data-composition-id="{sc.id}" data-width="1920" data-height="1080" data-layout-allow-overflow data-layout-allow-overlap>
{body}
</div>
<script>
(function(){{
  window.__timelines = window.__timelines || {{}};
  const tl = gsap.timeline({{ paused: true }});
  {js}
  tl.set({{}}, {{}}, {f(sc.dur)});
  window.__timelines["{sc.id}"] = tl;
}})();
</script>
</template>
"""
    open(os.path.join(ROOT, 'compositions', sc.id + '.html'), 'w').write(doc)
