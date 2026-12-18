"""Generate every HyperFrames file of the HOSPITALIS film.

  python3 tools/build.py          (from the project folder)

Writes compositions/*.html, index.html and assets/stills/*.jpg.
Audio is prepared separately by tools/audio.py.
"""
import os, subprocess, json
from lib import *
from timing import SCENES, VO, TOTAL, caption_windows, film

STILLS = set()


def still(take, t):
    name = f'{take}_{t:06.2f}.jpg'
    STILLS.add((take, t, name))
    return name


def make_stills():
    os.makedirs(os.path.join(ROOT, 'assets', 'stills'), exist_ok=True)
    for take, t, name in sorted(STILLS):
        out = os.path.join(ROOT, 'assets', 'stills', name)
        if os.path.exists(out):
            continue
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{t:.3f}', '-i',
                        os.path.join(ROOT, 'assets', 'takes', take + '.mp4'), '-frames:v', '1', '-q:v', '2', out], check=True)


SC = {sid: (st, d) for sid, st, d in SCENES}


def new(sid):
    st, d = SC[sid]
    return Scene(sid, st, d)


def seg_end_media(seg, t):
    return seg['m0'] + (t - seg['start']) * seg['rate']


# ------------------------------------------------------------------ logo lockup
MK = dict(x=405, y=330, size=220)  # mark box in frame px
K = MK['size'] / 64


def lx(x):
    return MK['x'] + x * K


def ly(y):
    return MK['y'] + y * K


def ecg_to_cross(beats=((90, 1), (270, 0.8))):
    """Red ECG line entering from the left at y=448 and tracing the cross outline."""
    y = 448
    d = f'M -40 {y}'
    for bx, amp in beats:
        d += f' L {bx} {y} L {bx + 22} {y - 52 * amp:.1f} L {bx + 44} {y + 70 * amp:.1f} L {bx + 64} {y} '
    pts = [(6, 22), (22, 22), (22, 6), (42, 6), (42, 22), (58, 22), (58, 42), (42, 42), (42, 58), (22, 58), (22, 42), (6, 42), (6, (y - MK['y']) / K)]
    d += f'L {lx(6):.1f} {y} ' + ' '.join(f'L {lx(a):.1f} {ly(b):.1f}' for a, b in pts)
    return d


LOCKUP_CSS = """
.lock{position:absolute;left:0;top:0;width:1920px;height:1080px}
.lock .mk{position:absolute;left:%dpx;top:%dpx;width:%dpx;height:%dpx;overflow:visible}
.lock .wm{position:absolute;left:665px;top:352px;font-size:118px;font-weight:800;letter-spacing:-.01em;line-height:1;color:#fff}
.lock .tg{position:absolute;left:670px;top:500px;font-size:40px;font-weight:600;font-style:italic;color:#c9d6ff;letter-spacing:.005em}
.lock .tg b{color:#ff5a61;font-weight:700;font-style:normal}
.lock .glow{position:absolute;left:%dpx;top:%dpx;width:520px;height:520px;margin:-260px 0 0 -260px;border-radius:50%%;
  background:radial-gradient(closest-side,rgba(255,90,97,.55),rgba(224,36,45,.18) 45%%,rgba(224,36,45,0));opacity:0}
.lock .ring2{position:absolute;left:%dpx;top:%dpx;width:300px;height:300px;margin:-150px 0 0 -150px;border-radius:50%%;
  border:3px solid rgba(255,120,126,.9);opacity:0}
.ecg{position:absolute;left:0;top:0;width:1920px;height:1080px;overflow:visible}
""" % (MK['x'], MK['y'], MK['size'], MK['size'], MK['x'] + 110, MK['y'] + 110, MK['x'] + 110, MK['y'] + 110)


def lockup(sc, p, t_mark, t_word, t_tag, ecg_t0, ecg_dur):
    """ECG trace -> cross -> full logo -> wordmark -> tagline."""
    sc.html.append(
        f'<svg class="ecg" id="{p}-ecg" viewBox="0 0 1920 1080"><defs><filter id="{p}-gl" x="-20%" y="-50%" width="140%" height="200%">'
        f'<feGaussianBlur stdDeviation="6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>'
        f'<path id="{p}-ecgp" d="{ecg_to_cross()}" fill="none" stroke="#ff3b45" stroke-width="5" stroke-linejoin="round" stroke-linecap="butt" '
        f'pathLength="100" stroke-dasharray="100" stroke-dashoffset="100" filter="url(#{p}-gl)"/></svg>')
    sc.html.append(f'<div class="lock" id="{p}-lock"><div class="glow" id="{p}-glow"></div><div class="ring2" id="{p}-ring"></div>'
                   + LOGO_SVG.format(cls='mk', id=f'{p}-mk', orb=140, ecg=100) +
                   f'<div class="wm" id="{p}-wm">HOSPITALIS</div>'
                   f'<div class="tg" id="{p}-tg"><b>—</b> Soigner aujourd’hui, mieux demain</div></div>')
    sc.tl(f'tl.fromTo("#{p}-ecgp",{{attr:{{"stroke-dashoffset":100}}}},{{attr:{{"stroke-dashoffset":0}},duration:{f(ecg_dur)},ease:"power1.inOut"}},{f(ecg_t0)});')
    sc.tl(f'tl.fromTo("#{p}-ecg",{{opacity:1}},{{opacity:0,duration:.5,ease:"power2.out"}},{f(t_mark + .1)});')
    sc.tl(f'tl.fromTo("#{p}-mk",{{opacity:0,scale:.86,transformOrigin:"50% 50%"}},{{opacity:1,scale:1,duration:.5,ease:"back.out(1.6)"}},{f(t_mark - .05)});')
    sc.tl(f'tl.fromTo("#{p}-mk-ecg",{{attr:{{"stroke-dashoffset":100}}}},{{attr:{{"stroke-dashoffset":0}},duration:.55,ease:"power2.out"}},{f(t_mark + .05)});')
    sc.tl(f'tl.fromTo("#{p}-mk-orb",{{attr:{{"stroke-dashoffset":140}}}},{{attr:{{"stroke-dashoffset":0}},duration:.8,ease:"power2.inOut"}},{f(t_mark + .1)});')
    sc.tl(f'tl.fromTo("#{p}-glow",{{opacity:0,scale:.6}},{{opacity:1,scale:1,duration:.25,ease:"power2.out"}},{f(t_mark)});')
    sc.tl(f'tl.to("#{p}-glow",{{opacity:.0,scale:1.25,duration:1.1,ease:"power2.out"}},{f(t_mark + .25)});')
    sc.tl(f'tl.set("#{p}-ring",{{opacity:.9,scale:.6}},{f(t_mark)});')
    sc.tl(f'tl.to("#{p}-ring",{{opacity:0,scale:1.9,duration:1.0,ease:"power2.out"}},{f(t_mark + .001)});')
    sc.tl(f'tl.fromTo("#{p}-wm",{{clipPath:"inset(0% 100% 0% 0%)",x:-20}},{{clipPath:"inset(0% 0% 0% 0%)",x:0,duration:.8,ease:"expo.out"}},{f(t_word)});')
    sc.tl(f'tl.fromTo("#{p}-tg",{{opacity:0,y:18}},{{opacity:1,y:0,duration:.7,ease:"power3.out"}},{f(t_tag)});')


# ================================================================== S1 intro
def s01():
    sc = new('s01')
    p = 's01'
    # opener ECG
    y = 540
    d = (f'M -20 {y} L 470 {y} L 495 {y - 60} L 522 {y + 80} L 548 {y} L 930 {y} L 955 {y - 60} L 982 {y + 80} L 1008 {y} '
         f'L 1390 {y} L 1415 {y - 60} L 1442 {y + 80} L 1468 {y} L 1940 {y}')
    sc.html.append(f'<svg class="ecg" id="{p}-op" viewBox="0 0 1920 1080"><defs><filter id="{p}-og" x="-10%" y="-50%" width="120%" height="200%">'
                   f'<feGaussianBlur stdDeviation="7" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>'
                   f'<path id="{p}-opp" d="{d}" fill="none" stroke="#ff3b45" stroke-width="5" stroke-linejoin="round" pathLength="100" '
                   f'stroke-dasharray="100" stroke-dashoffset="100" filter="url(#{p}-og)"/></svg>')
    sc.tl(f'tl.fromTo("#{p}-opp",{{attr:{{"stroke-dashoffset":100}}}},{{attr:{{"stroke-dashoffset":0}},duration:2.2,ease:"power1.inOut"}},.5);')
    sc.tl(f'tl.fromTo("#{p}-op",{{opacity:1}},{{opacity:0,duration:.7,ease:"power2.inOut"}},2.75);')
    # title
    sc.title(3.6, 5.55, 'Dans nos hôpitaux', 'Chaque minute\ncompte.', 'l', y=360)
    # problem words
    words = [(5.6, 'Dossiers papier', 250, 220), (6.65, 'Files d’attente', 1300, 250), (7.55, 'Paiements', 330, 790), (8.5, 'Urgences', 1350, 770)]
    hub = (lx(32), ly(32))
    lines = []
    for k, (t, w, x, yy) in enumerate(words):
        i = f'{p}-pw{k}'
        red = w == 'Urgences'
        sc.html.append(f'<div class="pill{" red" if red else ""}" id="{i}" style="left:{x}px;top:{yy}px;font-size:30px"><i></i><span>{w}</span></div>')
        sc.tl(f'tl.fromTo("#{i}",{{opacity:0,y:16}},{{opacity:1,y:0,duration:.5,ease:"power3.out"}},{f(t)});')
        cx, cy = x + 140, yy + 32
        lines.append(f'<line id="{p}-cn{k}" x1="{cx}" y1="{cy}" x2="{f(hub[0])}" y2="{f(hub[1])}" stroke="rgba(140,170,255,.75)" stroke-width="2" pathLength="100" stroke-dasharray="100" stroke-dashoffset="100"/>')
        sc.tl(f'tl.fromTo("#{p}-cn{k}",{{attr:{{"stroke-dashoffset":100}}}},{{attr:{{"stroke-dashoffset":0}},duration:.9,ease:"power2.inOut"}},{f(10.15 + k * .12)});')
        sc.tl(f'tl.to("#{i}",{{opacity:0,duration:.5,ease:"power2.in"}},{f(11.35 + k * .05)});')
    sc.html.insert(0, f'<svg class="ecg" id="{p}-cns" viewBox="0 0 1920 1080">{"".join(lines)}</svg>')
    sc.tl(f'tl.to("#{p}-cns",{{opacity:0,duration:.5,ease:"power2.in"}},11.6);')
    lockup(sc, p, t_mark=12.42, t_word=12.95, t_tag=13.85, ecg_t0=10.95, ecg_dur=1.5)
    sc.tl(f'tl.to("#{p}-lock",{{opacity:0,y:-50,duration:.8,ease:"power2.in"}},16.5);')
    # laptop rises and wakes on the login page
    scr = Screen(sc, f'{p}-scr', cursor=False)
    scr.still(still('t1_login', 1.4), show=True, xid=f'{p}-login')
    scr.items.append(f'<div class="dark" id="{p}-dark"></div>')
    m = meta('t1_login')
    mv = [e for e in m['events'] if e['type'] == 'move']
    cx0, cy0 = (mv[0]['x0'], mv[0]['y0']) if mv else (720, 450)
    scr.items.append(f'<div class="cur" id="{p}-cur" style="left:{cx0}px;top:{cy0}px;opacity:0">{CURSOR_SVG}</div>')
    sc.html.append(laptop(sc, scr.markup(), p))
    rig(sc, p, [(0, 0, W(oy=1250, s=.70, ry=-8)), (18.85, 2.3, W(), 'power3.out')])
    sc.tl(f'tl.fromTo("#{p}-dark",{{opacity:1}},{{opacity:0,duration:.8,ease:"power2.inOut"}},17.95);')
    sc.tl(f'tl.fromTo("#{p}-cur",{{opacity:0}},{{opacity:1,duration:.4}},18.4);')
    sc.html.append('')
    write_scene(sc, LOCKUP_CSS)
    return sc


# ================================================================== S2 login
def s02():
    sc = new('s02')
    p = 's02'
    scr = Screen(sc, f'{p}-scr')
    scr.seg('t1_login', 1.4, 12.2, 0.0, 1.45)
    scr.seg('t1_login', 16.4, 19.2, 7.45, 1.45, xf=.35)
    scr.seg('t1_login', 22.5, 25.0, 9.38, 1.45, xf=.35)
    scr.seg('t1_login', 26.9, 33.7, 11.1, 1.35, xf=.35)
    scr.build(scene_end=sc.dur)
    sc.html.append(laptop(sc, scr.markup(), p))
    rig(sc, p, [(0, 0, W()), (1.5, 1.3, L()), (3.9, 1.2, Z(720, 450, 1.75)), (8.0, .8, Z(722, 450, 1.5)),
                (9.95, .6, Z(720, 455, 1.75)), (12.1, .9, Z(1150, 470, 1.85)), (16.0, 1.05, W())])
    sc.title(.45, 2.55, 'Accès sécurisé', 'Connexion\nsécurisée', 'l', y=370)
    sc.slabel(4.4, 7.05, 'Reconnaissance faciale', 543, 470, dx=-150, dy=-170, side='r')
    sc.slabel(8.15, 9.25, 'QR Code personnel', 515, 466, dx=-170, dy=-150, side='r')
    sc.slabel(10.1, 11.0, 'Hospitalis ID', 600, 380, dx=-180, dy=-120, side='r')
    sc.slabel(12.5, 14.9, 'Accès selon le rôle : médecin', 900, 474, dx=-90, dy=-190, side='r')
    write_scene(sc)
    return sc, scr


# ================================================================== S3 dashboard
def s03(prev_scr):
    sc = new('s03')
    p = 's03'
    last = prev_scr.segs[-1]
    m0 = seg_end_media(last, SC['s02'][1])
    scr = Screen(sc, f'{p}-scr')
    scr.seg('t1_login', m0, m0 + 14.0, 0.0, 1.0)
    scr.build(scene_end=sc.dur)
    sc.html.append(laptop(sc, scr.markup(), p))
    keys = [(0, 0, W()), (1.3, 1.1, R()), (3.4, 1.0, Z(852, 418, 1.6)), (8.6, .9, W(z=1.04)),
            (10.9, 1.0, Z(850, 250, 1.32)), (13.95, 1.0, W())]
    rig(sc, p, keys)
    sc.title(.4, 2.45, 'Vue d’ensemble', 'Tableau\nde bord', 'r', y=370)
    # animated counters above the four KPI cards (values read on the real screen)
    st = state_at(sc.keys, 4.0)
    kp = [(3.85, 320, 'patients enregistrés', 427), (4.45, 9, 'rendez-vous du jour', 712),
          (5.45, 12, 'lits disponibles', 997), (6.65, 18, 'examens en attente', 1282)]
    for k, (t, v, lab, sx) in enumerate(kp):
        ax, ay = proj(st, sx, 365)
        i = f'{p}-k{k}'
        sc.html.append(f'<div class="kpi" id="{i}" style="left:{f(ax - 150)}px;top:{f(ay - 178)}px"><div class="kn" id="{i}-n">0</div>'
                       f'<div class="kl">{lab}</div><div class="kt"></div></div>')
        sc.tl(f'tl.fromTo("#{i}",{{opacity:0,y:22}},{{opacity:1,y:0,duration:.45,ease:"power3.out"}},{f(t)});')
        sc.tl(f'(function(){{const o={{v:0}},el=document.getElementById("{i}-n");'
              f'tl.fromTo(o,{{v:0}},{{v:{v},duration:1.1,ease:"power3.out",onUpdate:function(){{el.textContent=Math.round(o.v)}}}},{f(t + .05)});}})();')
        sc.tl(f'tl.to("#{i}",{{opacity:0,duration:.3,ease:"power2.in"}},7.75);')
    sc.slabel(11.0, 13.0, 'Activité de l’hôpital', 330, 120, dx=40, dy=-120, side='l')
    sc.slabel(11.35, 13.0, 'Accès rapides', 950, 160, dx=-30, dy=-150, side='r')
    sc.slabel(11.7, 13.0, 'Activités récentes', 1270, 330, dx=-30, dy=-260, side='l')
    css = """.kpi{position:absolute;width:310px;padding:18px 22px 20px;border-radius:22px;background:rgba(12,37,102,.94);
      border:1px solid rgba(255,255,255,.16);box-shadow:0 18px 40px rgba(2,8,30,.45);text-align:left}
    .kpi .kn{font-size:60px;font-weight:800;line-height:1;letter-spacing:-.02em;font-variant-numeric:tabular-nums}
    .kpi .kl{font-size:28px;font-weight:600;color:#c9d6ff;margin-top:6px}
    .kpi .kt{position:absolute;left:146px;bottom:-14px;width:0;height:0;border-left:14px solid transparent;border-right:14px solid transparent;border-top:14px solid rgba(12,37,102,.94)}"""
    write_scene(sc, css)
    return sc


# ================================================================== S4 patient & identity
def s04():
    sc = new('s04')
    p = 's04'
    scr = Screen(sc, f'{p}-scr')
    scr.seg('t2_patient', 22.2, 30.6, 0.0, 1.1)
    scr.seg('t2_patient', 2.6, 6.4, 7.64, 1.3, xf=.4)
    scr.seg('t2_patient', 6.4, 20.0, 10.56, 1.6, xf=.3)
    scr.build(scene_end=sc.dur)
    sc.html.append(laptop(sc, scr.markup(), p))
    rig(sc, p, [(0, 0, L()), (3.75, 1.1, Z(850, 345, 1.5)), (5.8, 1.0, Z(1236, 505, 2.0)), (8.3, .8, Z(720, 450, 1.1)),
                (11.45, .9, Z(718, 450, 1.6)), (17.45, .9, Z(560, 487, 1.85))])
    sc.title(.3, 2.75, 'Patients', 'Un dossier,\nun identifiant unique', 'l', y=360)
    sc.slabel(4.0, 5.35, 'Parcours patient', 330, 372, dx=30, dy=95, side='l')
    sc.slabel(6.0, 7.45, 'Carte HOSPITALIS ID + QR', 1056, 470, dx=-60, dy=-170, side='r')
    for k, (t, w) in enumerate([(11.3, 'Visage'), (12.03, 'QR Code'), (12.94, 'Identifiant')]):
        sc.label(t, 15.4, w, 70, 430 + k * 84, 0, 0, 'l', line=False)
    sc.slabel(17.35, 18.72, 'Patient retrouvé', 362, 430, dx=-40, dy=-60, side='r')
    write_scene(sc)
    return sc, scr


# ================================================================== S5 consultation + AI
def s05(prev_scr, prev_keys):
    sc = new('s05')
    p = 's05'
    last = prev_scr.segs[-1]
    head = still(last['take'], round(seg_end_media(last, SC['s04'][1]) - 0.02, 2))
    scr = Screen(sc, f'{p}-scr')
    scr.seg('t3_consult', 0.3, 15.0, 0.0, 1.6)
    scr.seg('t3_consult', 19.6, 26.6, 9.19, 1.3, xf=.35)
    scr.seg('t3_consult', 27.6, 33.9, 14.57, 1.35, xf=.35)
    scr.build(scene_end=sc.dur)
    hid = f'{p}-head'
    extra = f'<img class="st" id="{hid}" src="assets/stills/{head}" alt="">'
    # head still must sit above the videos, below the cursor: insert before rings/cursor
    idx = next(i for i, x in enumerate(scr.items) if 'class="ring"' in x or 'class="cur"' in x)
    scr.items.insert(idx, extra)
    sc.tl(f'tl.fromTo("#{hid}",{{opacity:1}},{{opacity:0,duration:.8,ease:"power1.inOut"}},.1);')
    sc.html.append(laptop(sc, scr.markup(), p))
    k0 = prev_keys[-1][2]
    rig(sc, p, [(0, 0, k0), (1.4, 1.35, L()), (3.95, 1.0, Z(720, 450, 1.45)), (6.75, .9, Z(870, 480, 1.85)),
                (10.05, .9, Z(720, 450, 1.4)), (11.95, .8, Z(880, 545, 2.0)), (15.3, .8, Z(880, 500, 1.55)),
                (18.95, .75, Z(720, 450, 4.2), 'power2.in')])
    sc.title(.6, 2.9, 'Soins', 'Consultation\nassistée par l’IA', 'l', y=360)
    sc.slabel(7.0, 9.0, 'Synthèse préparée par l’IA', 560, 345, dx=0, dy=-150, side='l')
    sc.slabel(12.05, 14.3, 'Allergie détectée : Pénicilline', 600, 475, dx=0, dy=-150, side='l', red=True)
    sc.slabel(15.45, 17.6, 'Demandes d’examens', 560, 330, dx=0, dy=-140, side='l')
    i = f'{p}-flash'
    sc.html.append(f'<div id="{i}" style="position:absolute;inset:0;background:#0a1c4a;opacity:0"></div>')
    sc.tl(f'tl.fromTo("#{i}",{{opacity:0}},{{opacity:1,duration:.4,ease:"power2.in"}},18.55);')
    write_scene(sc)
    return sc


# ================================================================== S6 mosaic
def s06():
    sc = new('s06')
    p = 's06'
    TS = 0.40
    tw, th = 1476 * TS, 936 * TS
    cols, rows = (637, 1283), (291, 709)
    tiles = [
        dict(n='Rendez-vous', take='t4a_rdv', m0=0.6, start=6.6, pop=1.0, c=(cols[0], rows[0]), ry=6, focus=(9.0, 10.2), tag='Planning de la semaine'),
        dict(n='Lits', take='t4b_hosp', m0=3.6, start=5.94, pop=2.17, c=(cols[1], rows[0]), ry=-6, focus=(10.7, 11.8), tag='Lits en temps réel'),
        dict(n='Laboratoire', take='t4c_lab', m0=3.0, start=6.68, pop=2.65, c=(cols[0], rows[1]), ry=6, focus=(12.3, 13.4), tag='Résultat validé et publié'),
        dict(n='Pharmacie', take='t4d_pharma', m0=2.0, start=8.81, pop=3.9, c=(cols[1], rows[1]), ry=-6, focus=(13.9, 15.0), tag='Ordonnance délivrée'),
    ]
    inner = []
    hub = (960, 500)
    lines = []
    for k, T in enumerate(tiles):
        scr = Screen(sc, f'{p}-scr{k}', cur_scale=1.7)
        mlen = meta(T['take'])['dur']
        m1 = min(mlen - .02, T['m0'] + (sc.dur - T['start']))
        first = still(T['take'], T['m0'])
        lastn = still(T['take'], round(m1 - .03, 2))
        scr.still(first, True, f'{p}-f{k}')
        scr.seg(T['take'], T['m0'], m1, T['start'], 1.0)
        scr.build(scene_end=sc.dur)
        idx = next(i for i, x in enumerate(scr.items) if 'class="ring"' in x or 'class="cur"' in x)
        scr.items.insert(idx, f'<img class="st" id="{p}-e{k}" src="assets/stills/{lastn}" style="opacity:0" alt="">')
        end = T['start'] + (m1 - T['m0'])
        if end < sc.dur - .01:
            sc.tl(f'tl.set("#{p}-e{k}",{{opacity:1}},{f(end - .01)});')
        cx, cy = T['c']
        inner.append(f'<div class="tile" id="{p}-t{k}" style="left:{f(cx - 738)}px;top:{f(cy - 468)}px">'
                     f'<div class="tin" style="transform:perspective(2400px) rotateY({T["ry"]}deg) scale({TS})">'
                     f'<div class="tframe">{scr.markup()}</div></div></div>')
        sc.tl(f'tl.fromTo("#{p}-t{k}",{{opacity:0,scale:.82,y:40}},{{opacity:1,scale:1,y:0,duration:.6,ease:"power3.out"}},{f(T["pop"])});')
        # name pill (frame space)
        sc.label(T['pop'] + .15, 8.3, T['n'], cx - tw / 2 + 26, cy - th / 2 + 40, 0, 0, 'l', line=False)
        # hub lines
        ex = cx + (tw / 2 - 30) * (1 if cx < hub[0] else -1)
        ey = cy + (th / 2 - 30) * (1 if cy < hub[1] else -1)
        lines.append(f'<line x1="{f(hub[0])}" y1="{f(hub[1])}" x2="{f(ex)}" y2="{f(ey)}" class="hl" id="{p}-hl{k}"/>')
    hubsvg = (f'<svg class="hub" viewBox="0 0 1920 1080" id="{p}-hub">{"".join(lines)}</svg>'
              f'<div id="{p}-hm" class="hm">' + LOGO_SVG.format(cls='hmk', id=f'{p}-mk', orb=0, ecg=0) + '</div>')
    sc.html.append(f'<div class="cam" id="{p}-cam">{hubsvg}{"".join(inner)}</div>')
    sc.html.insert(0, '')
    # hub: lines flow while the voice says "même information, en temps réel"
    sc.tl(f'tl.fromTo("#{p}-hub",{{opacity:0}},{{opacity:1,duration:.5}},4.4);')
    sc.tl(f'tl.fromTo("#{p}-hm",{{opacity:0,scale:.6}},{{opacity:1,scale:1,duration:.5,ease:"back.out(1.6)"}},4.5);')
    sc.tl(f'tl.fromTo("#s06-hub .hl",{{attr:{{"stroke-dashoffset":0}}}},{{attr:{{"stroke-dashoffset":-240}},duration:4.2,ease:"none"}},4.4);')
    sc.tl(f'tl.to(["#{p}-hub","#{p}-hm"],{{opacity:0,duration:.4}},8.45);')
    # camera tour
    keys = [(0, 0, dict(z=1.22, x=0, y=0)), (4.2, 4.0, dict(z=1.0, x=0, y=0), 'power2.out')]
    for k, T in enumerate(tiles):
        z = 2.3
        cx, cy = T['c']
        keys.append((T['focus'][0], .62 if k else .75, dict(z=z, x=-(cx - 960) * z, y=-(cy - 540) * z)))
    keys.append((15.45, .75, dict(z=1.0, x=0, y=0)))
    prev = keys[0][2]
    sc.tl(f'tl.set("#{p}-cam",{{x:0,y:0,scale:{prev["z"]}}},0);')
    for kk in keys[1:]:
        te, d, st = kk[0], kk[1], kk[2]
        ez = kk[3] if len(kk) > 3 else 'power2.inOut'
        sc.tl(f'tl.fromTo("#{p}-cam",{{x:{f(prev["x"])},y:{f(prev["y"])},scale:{f(prev["z"])}}},'
              f'{{x:{f(st["x"])},y:{f(st["y"])},scale:{f(st["z"])},duration:{f(d)},ease:"{ez}"}},{f(te - d)});')
        prev = st
    for k, T in enumerate(tiles):
        sc.label(T['focus'][0] + .05, T['focus'][1] + .25 if k < 3 else 15.0, T['tag'], 150, 900, 0, 0, 'l', line=False)
    css = f""".tile{{position:absolute;width:1476px;height:936px}}
    .tin{{position:absolute;inset:0;transform-origin:50% 50%}}
    .tframe{{position:absolute;inset:0;border-radius:30px;background:#06080d;box-shadow:0 0 0 4px #c7ccd6,0 0 0 7px #8d94a3,0 60px 120px rgba(0,0,0,.55)}}
    .tframe .screen{{left:18px;top:18px}}
    .hub{{position:absolute;left:0;top:0;width:1920px;height:1080px;overflow:visible}}
    .hl{{stroke:rgba(255,90,97,.9);stroke-width:3;stroke-dasharray:10 14;fill:none}}
    .hm{{position:absolute;left:{hub[0] - 70}px;top:{hub[1] - 70}px;width:140px;height:140px;border-radius:50%;
      background:radial-gradient(closest-side,rgba(255,255,255,.98),rgba(255,255,255,.92) 70%,rgba(255,255,255,0));box-shadow:0 0 60px rgba(224,36,45,.45)}}
    .hm svg{{position:absolute;left:24px;top:22px;width:92px;height:92px}}"""
    write_scene(sc, css)
    return sc


# ================================================================== S7 PAY
def s07():
    sc = new('s07')
    p = 's07'
    scr = Screen(sc, f'{p}-scr')
    scr.seg('t5_pay', 0.6, 10.4, 0.0, 1.4)
    scr.seg('t5_pay', 10.4, 13.6, 7.0, 1.6)
    scr.seg('t5_pay', 13.6, 19.6, 9.0, 1.0)
    scr.build(scene_end=sc.dur)
    sc.html.append(laptop(sc, scr.markup(), p))
    rig(sc, p, [(0, 0, R()), (2.7, 1.0, Z(720, 450, 1.8)), (11.95, .85, Z(720, 450, 1.42))])
    sc.title(.35, 2.55, 'Paiement', 'HOSPITALIS\nPAY', 'r', y=360)
    sc.slabel(2.75, 4.7, 'M-Pesa · Airtel Money · Orange Money', 340, 330, dx=0, dy=-150, side='l')
    sc.slabel(7.4, 9.7, 'Validation sur le téléphone', 717, 401, dx=-40, dy=-190, side='r')
    sc.slabel(12.2, 14.3, 'Reçu électronique + QR', 420, 650, dx=-120, dy=-330, side='r')
    write_scene(sc)
    return sc


# ================================================================== S8 innovations
def s08():
    sc = new('s08')
    p = 's08'
    scr = Screen(sc, f'{p}-scr')
    scr.seg('t6a_queue', 1.0, 8.6, 0.0, 1.6)
    scr.seg('t6a_queue', 12.1, 13.5, 4.75, 1.0, xf=.35)
    scr.seg('t6b_alert', 1.0, 9.4, 6.15, 2.4, xf=.35)
    scr.seg('t6b_alert', 9.4, 11.4, 9.65, 1.0)
    scr.seg('t6c_suivi', 1.0, 8.56, 11.65, 1.8, xf=.35)
    scr.seg('t6d_report', 1.0, 7.5, 15.85, 1.88, xf=.35)
    scr.seg('t6e_offline', 1.0, 12.05, 19.31, 1.94, xf=.35)
    scr.build(scene_end=sc.dur)
    sc.html.append(laptop(sc, scr.markup(), p))
    rig(sc, p, [(0, 0, L()), (2.6, .9, Z(718, 455, 1.75)), (5.05, .55, Z(720, 450, 1.18)), (6.85, .65, Z(710, 450, 1.6)),
                (10.25, .6, Z(1040, 370, 1.7)), (12.3, .65, Z(1050, 330, 1.6)), (14.4, .6, Z(1050, 450, 1.45)),
                (16.5, .65, Z(660, 560, 1.6)), (20.0, .65, Z(1000, 160, 1.55)), (22.2, .9, Z(950, 520, 1.15)),
                (24.85, .9, W())])
    sc.title(.2, 1.95, 'Innovations', 'Au-delà\ndu dossier', 'l', y=360)
    sc.chip(2.3, 5.95, 'Smart Queue — ticket et écran d’appel')
    sc.chip(6.4, 11.45, 'Alerte d’urgence — escalade automatique')
    sc.chip(11.9, 15.65, 'Suivi à distance — valeur hors seuil')
    sc.chip(16.1, 19.1, 'Rapports — analyse prédictive')
    sc.chip(19.55, 22.2, 'Mode hors ligne')
    sc.chip(22.6, 24.7, 'Retour en ligne — synchronisation')
    write_scene(sc)
    return sc, scr


# ================================================================== S9 patient space
def s09(prev_scr):
    sc = new('s09')
    p = 's09'
    last = prev_scr.segs[-1]
    head = still(last['take'], round(seg_end_media(last, SC['s08'][1]) - .03, 2))
    scr = Screen(sc, f'{p}-scr')
    scr.seg('t7_patient', 1.6, 12.6, 0.0, 2.0)
    scr.seg('t7_patient', 12.6, 16.0, 5.5, 1.0)
    scr.seg('t7_patient', 37.55, 44.08, 8.9, 1.07, xf=.35)
    scr.build(scene_end=sc.dur)
    idx = next(i for i, x in enumerate(scr.items) if 'class="ring"' in x or 'class="cur"' in x)
    scr.items.insert(idx, f'<img class="st" id="{p}-head" src="assets/stills/{head}" alt="">')
    sc.tl(f'tl.fromTo("#{p}-head",{{opacity:1}},{{opacity:0,duration:.9,ease:"power1.inOut"}},.15);')
    sc.html.append(laptop(sc, scr.markup(), p))
    leak(sc, 0, 1.8, .5)
    rig(sc, p, [(0, 0, W()), (1.2, 1.1, R()), (3.65, .8, Z(712, 450, 1.75)), (5.75, .8, Z(720, 430, 1.24)),
                (9.75, .8, Z(720, 440, 1.3)), (13.25, .8, Z(720, 450, 1.8))])
    sc.title(.3, 2.45, 'Pour les patients', 'Espace\npatient', 'r', y=370)
    st = state_at(sc.keys, 6.0)
    for k, (t, w, sx, sy, dy) in enumerate([(5.75, 'Rendez-vous', 258, 650, -64), (6.1, 'Paiements', 437, 650, -134),
                                            (6.75, 'Résultats', 622, 650, -64), (7.55, 'Carnet de santé', 760, 40, 80)]):
        ax, ay = proj(st, sx, sy)
        sc.label(t, 8.7, w, ax, ay, 0, dy, 'l')
    sc.slabel(13.45, 14.85, 'Résumé partageable MY HEALTH', 552, 585, dx=-60, dy=-260, side='r')
    write_scene(sc)
    return sc


# ================================================================== S10 conclusion
def s10():
    sc = new('s10')
    p = 's10'
    endshot = still('t7_patient', 43.95)
    scr = Screen(sc, f'{p}-scr', cursor=False)
    scr.still(endshot, True)
    cards = [(still('t1_login', 37.0), 70, 120, 16), (still('t3_consult', 16.5), 60, 420, 18), (still('t5_pay', 18.5), 110, 720, 14),
             (still('t2_patient', 25.0), 1450, 110, -16), (still('t4b_hosp', 9.5), 1470, 410, -18), (still('t6b_alert', 12.5), 1420, 710, -14)]
    ch = []
    for k, (img, x, y, ry) in enumerate(cards):
        i = f'{p}-c{k}'
        ch.append(f'<div class="fc" id="{i}" style="left:{x}px;top:{y}px"><div class="fin" style="transform:perspective(1600px) rotateY({ry}deg)">'
                  f'<img src="assets/stills/{img}" alt=""></div></div>')
        sc.tl(f'tl.fromTo("#{i}",{{opacity:0,x:{-160 if x < 900 else 160},y:0}},{{opacity:1,x:0,y:0,duration:.9,ease:"power3.out"}},{f(1.3 + k * .18)});')
        sc.tl(f'tl.to("#{i}",{{y:{-14 if k % 2 else 14},duration:1.2,ease:"sine.inOut"}},{f(2.75 + k * .03)});')
        tx = MK['x'] + 110 - (x + 200)
        ty = MK['y'] + 110 - (y + 125)
        sc.tl(f'tl.to("#{i}",{{x:{f(tx)},y:{f(ty)},scale:.12,opacity:0,duration:.8,ease:"power2.in"}},{f(4.15 + k * .03)});')
    sc.html.append(laptop(sc, scr.markup(), p))
    sc.html.append(''.join(ch))
    rig(sc, p, [(0, 0, Z(720, 450, 1.8)), (2.4, 2.4, W(s=.56, oy=10, ry=0)),
                (5.0, .85, W(s=.10, ox=MK['x'] + 110 - 960, oy=MK['y'] + 110 - 470), 'power2.in')])
    sc.tl(f'tl.to("#{p}-cam",{{opacity:0,duration:.35,ease:"power2.in"}},4.65);')
    lockup(sc, p, t_mark=5.0, t_word=6.4, t_tag=10.8, ecg_t0=3.9, ecg_dur=1.15)
    i = f'{p}-cred'
    sc.html.append(f'<div id="{i}" class="cred">Musique : « Heart of the Nile » — Geoff Harvey (Purple Planet Music) · CC BY 4.0'
                   f'<br>Voix : ElevenLabs · Interface : prototype HOSPITALIS (données de démonstration)</div>')
    sc.tl(f'tl.fromTo("#{i}",{{opacity:0}},{{opacity:1,duration:.8}},12.0);')
    css = LOCKUP_CSS + """.fc{position:absolute;width:400px;height:250px}
    .fc .fin{position:absolute;inset:0;border-radius:14px;overflow:hidden;box-shadow:0 0 0 3px rgba(199,204,214,.9),0 30px 60px rgba(0,0,0,.5)}
    .fc img{width:400px;height:250px;display:block}
    .cred{position:absolute;left:0;width:1920px;top:840px;text-align:center;font-size:28px;line-height:1.5;font-weight:500;color:rgba(201,214,255,.78)}"""
    write_scene(sc, css)
    return sc


# ================================================================== wipes
def wipe(wid, t_mid, direction=1):
    d = 1.2
    sc = Scene(wid, t_mid - d / 2, d)
    bw = 3800
    path = f'M 400 -40 C 250 300, 150 700, 0 1120 L {bw - 400} 1120 C {bw - 250} 760, {bw - 150} 380, {bw} -40 Z'
    edge = f'M {bw} -40 C {bw - 150} 380, {bw - 250} 760, {bw - 400} 1120'
    edge2 = f'M {bw - 70} -40 C {bw - 220} 380, {bw - 320} 760, {bw - 470} 1120'
    flip = '' if direction > 0 else 'transform:scaleX(-1);'
    sc.html.append(f'<div style="position:absolute;inset:0;{flip}"><svg id="{wid}-band" viewBox="0 0 {bw} 1080" '
                   f'style="position:absolute;left:0;top:0;width:{bw}px;height:1080px;overflow:visible">'
                   f'<defs><linearGradient id="{wid}-g" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#081846"/>'
                   f'<stop offset=".85" stop-color="#0C2566"/><stop offset="1" stop-color="#12306f"/></linearGradient></defs>'
                   f'<path d="{path}" fill="url(#{wid}-g)"/>'
                   f'<path d="{edge2}" fill="none" stroke="#3a66f0" stroke-width="14"/>'
                   f'<path d="{edge}" fill="none" stroke="#E0242D" stroke-width="34" stroke-linecap="round"/></svg></div>')
    sc.tl(f'tl.fromTo("#{wid}-band",{{x:-3950}},{{x:1960,duration:{d},ease:"power2.inOut"}},0);')
    write_scene(sc)
    return sc


# ================================================================== captions
def captions():
    sc = Scene('captions', 0, TOTAL)
    caps = caption_windows()
    for k, (s, e, text) in enumerate(caps):
        i = f'cap{k}'
        nxt = caps[k + 1][0] if k + 1 < len(caps) else TOTAL
        e = min(max(e, s + 1.1), nxt - .1) if e - s < 1.1 else e
        sc.html.append(f'<div class="clip cap" id="{i}" data-start="{f(s, 3)}" data-duration="{f(e - s, 3)}"><span id="{i}-s">{text}</span></div>')
        sc.tl(f'tl.fromTo("#{i}-s",{{opacity:0}},{{opacity:1,duration:.15,ease:"none"}},{f(s, 3)});')
    css = """.cap{position:absolute;left:0;top:934px;width:1920px;text-align:center}
    .cap span{display:inline-block;max-width:1500px;padding:9px 24px 11px;border-radius:14px;background:rgba(4,10,31,.62);
      font-size:34px;line-height:1.3;font-weight:600;color:#fff;letter-spacing:.005em}"""
    write_scene(sc, css)


# ================================================================== root
def root(audio):
    hosts = []
    for z, (sid, st, d) in enumerate(SCENES):
        hosts.append(f'<div id="{sid}" data-composition-id="{sid}" data-composition-src="compositions/{sid}.html" data-start="{f(st)}" '
                     f'data-duration="{f(d)}" data-track-index="1" data-track-kind="graphics" data-width="1920" data-height="1080" style="z-index:{10 + z}"></div>')
    for wid, tm in (('wipe1', 49.0), ('wipe2', 103.0), ('wipe3', 118.0)):
        hosts.append(f'<div id="{wid}" data-composition-id="{wid}" data-composition-src="compositions/{wid}.html" data-start="{f(tm - .6)}" '
                     f'data-duration="1.2" data-track-index="2" data-track-kind="graphics" data-width="1920" data-height="1080" style="z-index:40"></div>')
    hosts.append(f'<div id="captions" data-composition-id="captions" data-composition-src="compositions/captions.html" data-start="0" '
                 f'data-duration="{f(TOTAL)}" data-track-index="3" data-track-kind="captions" data-width="1920" data-height="1080" style="z-index:50"></div>')
    # particles (seeded)
    seed = 7
    def rnd():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) & 0x7fffffff
        return seed / 0x7fffffff
    parts, pj = [], []
    for k in range(46):
        x, y, s = rnd() * 1920, rnd() * 1080, 2 + rnd() * 5
        far = s < 4
        op = .18 + rnd() * .35
        parts.append(f'<i id="pt{k}" style="left:{f(x)}px;top:{f(y)}px;width:{f(s)}px;height:{f(s)}px;opacity:{f(op * (.6 if far else 1))}"></i>')
        pj.append(f'tl.fromTo("#pt{k}",{{x:0,y:0}},{{x:{f((rnd() - .5) * 160)},y:{f(-80 - rnd() * 220)},duration:{f(TOTAL)},ease:"none"}},0);')
    aud = '\n      '.join(audio)
    doc = f"""<!doctype html>
<html lang="fr">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1920, height=1080" />
    <title>HOSPITALIS — Soigner aujourd’hui, mieux demain</title>
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1920px; height: 1080px; overflow: hidden; background: #040a1f; }}
      #root {{ position: relative; width: 1920px; height: 1080px; overflow: hidden; }}
      #bg {{ position: absolute; inset: 0; background: radial-gradient(ellipse 75% 80% at 50% 44%, #12306f 0%, #0b2056 38%, #061335 70%, #040a1f 100%); }}
      #pts {{ position: absolute; inset: 0; }}
      #pts i {{ position: absolute; display: block; border-radius: 50%; background: #9db6ff; box-shadow: 0 0 10px rgba(130,160,255,.8); }}
      #vig {{ position: absolute; inset: 0; background: radial-gradient(ellipse 85% 85% at 50% 50%, rgba(0,0,0,0) 62%, rgba(0,0,0,.42) 100%); z-index: 60; pointer-events: none; }}
      #fade {{ position: absolute; inset: 0; z-index: 90; }}
      #fade-in {{ position: absolute; inset: 0; background: #000; opacity: 0; }}
      #fadeup {{ position: absolute; inset: 0; z-index: 91; }}
      #fadeup-in {{ position: absolute; inset: 0; background: #000; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{f(TOTAL)}" data-width="1920" data-height="1080">
      <div id="bg"></div>
      <div id="pts">{''.join(parts)}</div>
      {''.join(hosts)}
      <div id="vig"></div>
      <div id="fadeup" class="clip" data-start="0" data-duration="1.4" data-track-index="7"><div id="fadeup-in"></div></div>
      <div id="fade" class="clip" data-start="{f(TOTAL - 2.4)}" data-duration="2.4" data-track-index="7"><div id="fade-in"></div></div>
      {aud}
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      {' '.join(pj)}
      tl.fromTo("#fadeup-in", {{ opacity: 1 }}, {{ opacity: 0, duration: 1.3, ease: "power1.out" }}, 0);
      tl.fromTo("#fade-in", {{ opacity: 0 }}, {{ opacity: 1, duration: 1.9, ease: "power1.inOut" }}, {f(TOTAL - 2.35)});
      tl.set({{}}, {{}}, {f(TOTAL)});
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""
    open(os.path.join(ROOT, 'index.html'), 'w').write(doc)


def main():
    a1 = s01()
    a2, scr2 = s02()
    a3 = s03(scr2)
    a4, scr4 = s04()
    a5 = s05(scr4, a4.keys)
    a6 = s06()
    a7 = s07()
    a8, scr8 = s08()
    a9 = s09(scr8)
    a10 = s10()
    for w in (('wipe1', 49.0, 1), ('wipe2', 103.0, -1), ('wipe3', 118.0, 1)):
        wipe(*w)
    captions()
    make_stills()
    clicks = sorted(t for s in (a1, a2, a3, a4, a5, a6, a7, a8, a9, a10) for t in s.clicks)
    json.dump({'clicks': [round(c, 3) for c in clicks]}, open(os.path.join(ROOT, 'tools', 'clicks.json'), 'w'))
    audio = json.load(open(os.path.join(ROOT, 'tools', 'audio_clips.json'))) if os.path.exists(os.path.join(ROOT, 'tools', 'audio_clips.json')) else []
    root(audio)
    print('scenes written;', len(clicks), 'clicks;', len(STILLS), 'stills')


if __name__ == '__main__':
    main()
