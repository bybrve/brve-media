"""Licence-free background music, synthesised from scratch (no samples, no third-party audio).
Soft lo-fi bed: electric-piano chords + sub bass + gentle kick/shaker. Output: 44.1 kHz stereo WAV.
Usage: make_bed(path, seconds, bpm=92, key=0, seed=1)"""
import wave
import numpy as np

SR = 44100
# chord progressions as semitone offsets from C4 (MIDI 60)
PROGS = {
    'warm': [[0, 4, 7, 11], [-3, 0, 4, 7], [-7, -3, 0, 4], [-5, -1, 2, 5]],      # Cmaj7 Am7 Fmaj7 G7
    'bright': [[-7, -3, 0, 4], [-5, -1, 2, 7], [-3, 0, 4, 7], [-8, -5, -1, 4]],  # Fmaj7 G Am7 Em7
}


def hz(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def ep(freq, dur):
    t = np.arange(int(dur * SR)) / SR
    env = np.exp(-t * 2.2) * (1 - np.exp(-t * 120))
    sig = (np.sin(2 * np.pi * freq * t) + .35 * np.sin(2 * np.pi * 2 * freq * t) * np.exp(-t * 4)
           + .12 * np.sin(2 * np.pi * 3 * freq * t) * np.exp(-t * 7))
    trem = 1 + .06 * np.sin(2 * np.pi * 4.5 * t)
    return sig * env * trem


def kick(dur=.35):
    t = np.arange(int(dur * SR)) / SR
    f = 50 + 70 * np.exp(-t * 30)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9)


def shaker(rng, dur=.08):
    n = int(dur * SR); t = np.arange(n) / SR
    x = rng.standard_normal(n)
    x = np.diff(x, prepend=0)  # crude high-pass
    return x * np.exp(-t * 60) * (1 - np.exp(-t * 800))


def lowpass(x, cutoff):
    a = np.exp(-2 * np.pi * cutoff / SR)
    y = np.empty_like(x); acc = 0.0
    for i in range(len(x)):
        acc = (1 - a) * x[i] + a * acc; y[i] = acc
    return y


def make_bed(path, seconds, bpm=92, key=0, prog='warm', seed=1):
    rng = np.random.default_rng(seed)
    n = int(seconds * SR) + SR
    L = np.zeros(n); R = np.zeros(n)
    beat = 60 / bpm; bar = 4 * beat
    chords = PROGS[prog]

    def add(sig, start, gl=1.0, gr=1.0):
        s = int(start * SR)
        if s < 0:
            sig = sig[-s:]; s = 0
        e = min(n, s + len(sig))
        if s >= n:
            return
        L[s:e] += sig[:e - s] * gl; R[s:e] += sig[:e - s] * gr

    nb = int(np.ceil(seconds / bar)) + 1
    for b in range(nb):
        ch = chords[b % len(chords)]
        t0 = b * bar
        for hit, (off, vel) in enumerate([(0, 1.0), (1.5, .55), (2.5, .7), (3.5, .45)]):
            for j, m in enumerate(ch):
                pan = .35 + .3 * (j / 3)
                add(ep(hz(60 + key + m), bar) * .09 * vel, t0 + off * beat + j * .012, 1 - pan + .3, pan + .3)
        # bass: root on 1 and the 'and' of 3
        root = hz(36 + key + (ch[0] % 12))
        for off in (0, 2.5):
            tt = np.arange(int(beat * 1.4 * SR)) / SR
            add(np.sin(2 * np.pi * root * tt) * np.exp(-tt * 2.5) * (1 - np.exp(-tt * 200)) * .22, t0 + off * beat)
        for k in range(4):
            if k in (0, 2):
                add(kick() * .32, t0 + k * beat)
            for h in range(2):
                v = .05 if h == 0 else .08
                add(shaker(rng) * v, t0 + (k + h * .5) * beat + rng.uniform(-.004, .004), .8, 1.0)
    L = lowpass(L, 5200); R = lowpass(R, 5200)
    out = np.stack([L, R], 1)[:int(seconds * SR)]
    fi, fo = int(.25 * SR), int(1.2 * SR)
    out[:fi] *= np.linspace(0, 1, fi)[:, None]
    out[-fo:] *= np.linspace(1, 0, fo)[:, None]
    out = out / (np.abs(out).max() + 1e-9) * 0.5  # peak about -6 dBFS
    pcm = (out * 32767).astype('<i2')
    with wave.open(str(path), 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
    return path
