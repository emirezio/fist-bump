"""Copper in the Snow — an original miniature in F minor.
Run with Python 3 and NumPy to render the stereo master, copper.wav.
"""
import wave
import numpy as np

RATE = 44100
mix = np.zeros((RATE * 36, 2))
rng = np.random.default_rng(335)


def play(start, midi, length, level, pan, pluck=False):
    t = np.arange(int((length + .28) * RATE)) / RATE
    hz = 440 * 2 ** ((midi - 69) / 12)
    phase = 2 * np.pi * hz * t
    if pluck:
        voice = sum(np.sin(phase * h) / h for h in range(1, 6))
        env = (1 - np.exp(-t * 500)) * np.exp(-t * 6)
    else:
        phase += .085 * np.sin(34 * t) * np.minimum(t * 5, 1)
        voice = sum(np.sin(phase * h) / h**1.3 for h in range(1, 10))
        env = (1 - np.exp(-t * 35)) * np.exp(-np.maximum(0, t-length)*19)
    i = round((start + rng.uniform(0, .009)) * RATE)
    mix[i:i + len(t)] += (voice * env * level)[:, None] * np.sqrt([1-pan, pan])


# I. Short bow strokes gather over a low F.
for bar, chord in enumerate([(41, 53, 60, 68), (41, 55, 61, 70),
                             (41, 56, 60, 72), (36, 55, 64, 73)]):
    for step in range(8):
        for j, pitch in enumerate(chord[:bar+1]):
            play(bar*2 + step*.25, pitch, .105, .21 if step%4 else .32, .2+j*.18)
    if bar >= 2:
        for k, pitch in enumerate([77, 75, 73, 72, 70, 68, 67, 64]):
            play(bar*2 + 1 + k*.125, pitch, .08, .19, .62)

# II. Plucked droplets under a sustained melody.
for i, (root, third, fifth, melody) in enumerate([
        (49, 65, 68, 77), (44, 60, 63, 75), (46, 61, 65, 73), (48, 64, 67, 72)]):
    at = 8 + i*3
    for k, n in enumerate([root, fifth, third, fifth, root+12, third, fifth, third]):
        play(at + k*.375, n, .55, .34, .25 if k%2 else .74, True)
    for pitch, offset, duration in [(melody, 0, 1.8), (melody-1, 1.875, .32), (melody, 2.25, .68)]:
        play(at+offset, pitch, duration, .18, .46)
    play(at, root-12, 2.65, .13, .5)

# III. The two voices chase one another back to F.
for i, (bass, a, b, c) in enumerate([(41, 65, 68, 72), (37, 65, 68, 73),
                                    (34, 65, 70, 73), (36, 64, 67, 72),
                                    (41, 65, 68, 72), (36, 64, 67, 72)]):
    at = 20 + i*1.6
    for k, n in enumerate([a,b,c,b,a,b,c,a+12,c,b,c,b,a,c,b,c]):
        play(at+k*.1, n, .061, .165, .7)
        if k%2 == 0:
            play(at+k*.1, bass + (12 if k%4 else 0), .12, .26, .32)
        if k%4 == 0:
            play(at+k*.1, [c,b,a,b][k//4]+12, .29, .095, .22)
for j, n in enumerate([29,41,53,60,68,77]):
    play(29.6+j*.028, n, 1.65, .22, .15+j*.14)

for delay, gain in [(.073, .24), (.131, .2), (.293, .17), (.427, .115)]:
    shift = int(RATE*delay)
    mix[shift:] += gain * mix[:-shift, ::-1]
with wave.open("copper.wav", "wb") as audio:
    audio.setparams((2, 2, RATE, 0, "NONE", "NONE"))
    audio.writeframes((mix * (29000 / abs(mix).max())).astype("<i2").tobytes())
