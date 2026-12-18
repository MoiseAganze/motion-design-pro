"""Prepare the film's audio: voice segments, the separate voice track, the ducked music bed and the SFX bed.

  python3 tools/audio.py <music_ext.wav>

Writes assets/audio/vo/*.wav, assets/audio/music_mix.flac, assets/audio/sfx_bed.flac,
deliverables/hospitalis_voix_off.wav and tools/audio_clips.json (the <audio> tags for index.html).
"""
import json, os, re, subprocess, sys
import numpy as np
import soundfile as sf
from timing import VO, TOTAL

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SR = 48000
N = int(round(TOTAL * SR))
SFX = os.path.join(ROOT, '..', '.claude', 'skills', 'media-use', 'audio', 'assets', 'sfx')


def load(path, mono=False):
    out = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-f', 'f32le', '-ac', '1' if mono else '2', '-ar', str(SR), '-'],
                         capture_output=True, check=True).stdout
    a = np.frombuffer(out, dtype=np.float32)
    return a.copy() if mono else a.reshape(-1, 2).copy()


def lufs(path):
    r = subprocess.run(['ffmpeg', '-v', 'info', '-i', path, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    i = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1])
    tp = float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', r)[-1])
    return i, tp


def db(x):
    return 10 ** (x / 20)


def place(buf, clip, t, gain=1.0):
    i = int(round(t * SR))
    if i < 0:
        clip, i = clip[-i:], 0
    n = min(len(clip), len(buf) - i)
    if n > 0:
        buf[i:i + n] += clip[:n] * gain


def fades(x, fi=0.01, fo=0.03):
    x = x.copy()
    a, b = int(fi * SR), int(fo * SR)
    x[:a] *= np.linspace(0, 1, a)[:, None] if x.ndim == 2 else np.linspace(0, 1, a)
    x[-b:] *= np.linspace(1, 0, b)[:, None] if x.ndim == 2 else np.linspace(1, 0, b)
    return x


def main(music_path):
    os.makedirs(os.path.join(ROOT, 'assets', 'audio', 'vo'), exist_ok=True)
    os.makedirs(os.path.join(ROOT, 'deliverables'), exist_ok=True)
    take = os.path.join(ROOT, 'assets', 'audio', 'takeA.mp3')
    ti, _ = lufs(take)
    vgain = db(-16.0 - ti)
    voice = load(take)
    clips = []
    vtrack = np.zeros((N, 2), np.float32)
    regions = []
    for k, (name, a, b, off) in enumerate(VO):
        s = max(0.0, a - 0.07)
        e = b + 0.35
        if k + 1 < len(VO):
            e = min(e, VO[k + 1][1] - 0.04)
        seg = fades(voice[int(s * SR):int(e * SR)] * vgain)
        sf.write(os.path.join(ROOT, 'assets', 'audio', 'vo', f'{name}.flac'), seg, SR, subtype='PCM_24', format=None)
        t = s + off
        place(vtrack, seg, t)
        regions.append((a + off, b + off))
        clips.append(f'<audio id="{name}" class="clip" src="assets/audio/vo/{name}.flac" data-start="{t:.3f}" '
                     f'data-duration="{len(seg) / SR:.3f}" data-track-index="4" data-volume="1"></audio>')
    sf.write(os.path.join(ROOT, 'deliverables', 'hospitalis_voix_off.wav'), vtrack, SR, subtype='PCM_24', format=None)

    # ---------------------------------------------------------------- music bed with baked envelope
    m = load(music_path)
    tmp = os.path.join(ROOT, 'tools', '_m.wav')
    sf.write(tmp, m, SR)
    mi, _ = lufs(tmp)
    os.remove(tmp)
    m = m * db(-16.0 - mi)
    if len(m) < N:
        m = np.vstack([m, np.zeros((N - len(m), 2), np.float32)])
    m = m[:N]
    t = np.arange(N) / SR
    UNDER, BREATH, INTRO_UNDER = -17.0, -9.0, -13.0
    target = np.full(N, BREATH)
    for (a, b) in regions:
        lvl = INTRO_UNDER if b < 18 else UNDER
        target[(t >= a - 0.3) & (t <= b + 0.45)] = np.minimum(target[(t >= a - 0.3) & (t <= b + 0.45)], lvl)
    # short gaps between phrases stay low
    for (a1, b1), (a2, b2) in zip(regions, regions[1:]):
        if a2 - b1 < 3.2:
            lvl = INTRO_UNDER if b2 < 18 else UNDER
            target[(t > b1) & (t < a2)] = lvl
    target[t < regions[0][0] - 0.3] = 0.0
    target[(t > 17.2) & (t < 19.9)] = -6.0  # the laptop rises
    end_v = regions[-1][1]
    target[t > end_v + 0.3] = 0.0
    # smooth (one-pole both ways, ~0.3 s)
    alpha = 1 - np.exp(-1 / (0.28 * SR))
    sm = np.empty(N)
    acc = target[0]
    for i in range(N):
        acc += alpha * (target[i] - acc)
        sm[i] = acc
    acc = sm[-1]
    for i in range(N - 1, -1, -1):
        acc += alpha * (sm[i] - acc)
        sm[i] = acc
    g = 10 ** (sm / 20)
    g *= np.clip(t / 1.4, 0, 1) ** 1.5  # fade-in
    fo0 = TOTAL - 2.3
    g *= np.where(t > fo0, np.clip(1 - (t - fo0) / 2.1, 0, 1) ** 1.6, 1)  # fade to black
    mm = (m * g[:, None]).astype(np.float32)
    sf.write(os.path.join(ROOT, 'assets', 'audio', 'music_mix.flac'), mm, SR, subtype='PCM_24', format=None)
    clips.append(f'<audio id="music" class="clip" src="assets/audio/music_mix.flac" data-start="0" data-duration="{TOTAL:.3f}" '
                 f'data-track-index="5" data-volume="1"></audio>')

    # ---------------------------------------------------------------- SFX bed
    sfx = np.zeros((N, 2), np.float32)

    def S(name):
        x = load(os.path.join(SFX, name))
        return x / (np.abs(x).max() + 1e-9)

    clicks = json.load(open(os.path.join(ROOT, 'tools', 'clicks.json')))['clicks']
    ck = S('click-soft.mp3')
    for c in clicks:
        place(sfx, ck, c - 0.005, db(-27))
    wh = S('whoosh.mp3')
    for tm in (49.0, 103.0, 118.0):
        pk = np.argmax(np.abs(wh).sum(1)) / SR
        place(sfx, wh, tm - pk, db(-15))
    whc = S('whoosh-cinematic.mp3')
    place(sfx, whc, 86.15 - np.argmax(np.abs(whc).sum(1)) / SR + 0.45, db(-17))
    whs = S('whoosh-short.mp3')
    place(sfx, whs, 142.85, db(-22))
    imp = S('impact-bass-1.mp3')
    place(sfx, imp, 12.42 - 0.01, db(-14))
    place(sfx, S('impact-bass-2.mp3'), 158.0 + 5.0 - 0.01, db(-13))
    ris = S('riser.mp3')
    rl = len(ris) / SR
    seg = ris[:int(min(rl, 2.6) * SR)]
    seg = fades(seg, 0.8, 0.05)
    place(sfx, seg, 163.0 - len(seg) / SR, db(-20))
    sf.write(os.path.join(ROOT, 'assets', 'audio', 'sfx_bed.flac'), sfx, SR, subtype='PCM_24', format=None)
    clips.append(f'<audio id="sfx" class="clip" src="assets/audio/sfx_bed.flac" data-start="0" data-duration="{TOTAL:.3f}" '
                 f'data-track-index="6" data-volume="1"></audio>')

    # reference mix for loudness check
    mix = vtrack + mm + sfx
    ref = os.path.join(ROOT, 'tools', '_mix.wav')
    sf.write(ref, mix, SR, subtype='PCM_24', format=None)
    print('voice take LUFS', ti, '| mix', lufs(ref), '| peak', float(np.abs(mix).max()))
    os.remove(ref)
    json.dump(clips, open(os.path.join(ROOT, 'tools', 'audio_clips.json'), 'w'), indent=1)


if __name__ == '__main__':
    main(sys.argv[1])
