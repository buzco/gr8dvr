"""Sound Glitch: the picture tears in time with the clip's own sound.

Sudden sounds - a clap, a knock, a shout, a bass hit - shift the colour channels apart, and the strongest ones
make the picture slip vertically like a VHS losing hold. Steady sound stays clean, even loud. It works on top of any look, as an
ffmpeg `sendcmd` script driving one `rgbashift` filter after the looks.
"""
import random
import subprocess

import numpy as np

RATE = 8000          # hits only need a coarse copy of the sound
FLOOR_DB = -45.0     # never trigger on near-silence
SENS = 4.0           # how far above its usual level the onset strength must spike (in MADs)


def onsets(media, fps, run=subprocess.run):
    """Per video frame: onset strength (how suddenly the sound changed) and level in dBFS; None without sound.

    Onset strength is spectral flux - the rise in energy across the spectrum from one frame to the next - so a
    clap, a knock or a bass hit stands out even over constant wind or traffic noise, where loudness alone would
    stay flat."""
    r = run(['ffmpeg', '-v', 'error', '-i', media, '-vn', '-ac', '1', '-ar', str(RATE), '-f', 's16le', '-'],
            capture_output=True)
    pcm = np.frombuffer(r.stdout or b'', np.int16).astype(np.float32) / 32768
    hop, win = RATE / fps, 512
    n = int(len(pcm) // hop)
    if n < 4:
        return None
    w = np.hanning(win).astype(np.float32)
    pcm = np.pad(pcm, (0, win))
    spec = np.array([np.abs(np.fft.rfft(pcm[int(i * hop):int(i * hop) + win] * w)) for i in range(n)])
    logs = np.log1p(spec * 10)
    flux = np.r_[0, np.maximum(0, np.diff(logs, axis=0)).sum(1)]
    level = 20 * np.log10(np.sqrt((pcm[:int(n * hop)].reshape(n, -1) ** 2).mean(1)) + 1e-6) if hop == int(hop) else \
        np.array([20 * np.log10(np.sqrt(np.mean(pcm[int(i * hop):int((i + 1) * hop)] ** 2)) + 1e-6) for i in range(n)])
    return flux, level


def script(data, fps, seed=8):
    """sendcmd text for the frames where the sound hits, or '' when nothing does."""
    if data is None:
        return ''
    flux, level = data
    rnd = random.Random(seed)
    k = max(3, int(fps))                                  # surroundings: about one second either side
    pad = np.pad(flux, k, mode='edge')
    med = np.array([np.median(pad[i:i + 2 * k + 1]) for i in range(len(flux))])
    mad = np.median(np.abs(flux - np.median(flux))) + 1e-6
    score = (flux - med) / mad
    lines, i = [], 0
    while i < len(flux):
        if level[i] > FLOOR_DB and score[i] > SENS:
            power = min(1.0, (score[i] - SENS) / 10 + 0.3)
            hold = 1 + int(power * 3)                     # a stronger hit tears for a few frames
            for j in range(i, min(len(flux), i + hold)):
                a, b = j / fps, (j + 1) / fps
                s = int(6 + power * 28)
                rh, bh = rnd.choice((-1, 1)) * s, rnd.choice((-1, 1)) * s
                gv = rnd.randint(-3, 3) * int(power * 4)
                roll = rnd.randint(-60, 60) if power > 0.75 and j == i else 0
                vals = {'rh': rh, 'bh': bh, 'rv': roll, 'bv': roll, 'gv': gv + roll}
                lines.append(f'{a:.4f}-{b:.4f} '
                             + ', '.join(f'[enter] rgbashift@g {c} {v}' for c, v in vals.items()) + ', '
                             + ', '.join(f'[leave] rgbashift@g {c} 0' for c in vals) + ';')
            i += hold + int(fps * 0.12)                   # short rest so one sound is one tear, not a strobe
        else:
            i += 1
    return '\n'.join(lines)


FILTER = 'sendcmd=f=glitch.cmd,rgbashift@g=edge=wrap'
