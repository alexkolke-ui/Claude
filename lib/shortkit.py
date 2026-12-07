"""Shorts toolkit for the free formats s068+ (1080x1920): safe zones, burned-in word-by-word captions, scene helper.

A scenes.py must import SIZE from here (`from lib.shortkit import SIZE, ...`): engine/build read the
module attribute SIZE to render 1080x1920. The template formats in lib/shorts.py are a separate toolkit.

Safe zones (YouTube Shorts overlays): keep important content inside SAFE. The bottom ~380 px
carry title/channel/music, the right ~140 px the like/comment/share buttons.
"""
from . import gfx
from .engine import Scene

SIZE = (1080, 1920)
W, H = SIZE
SAFE = (60, 230, 930, 1530)          # x0, y0, x1, y1
CX = (SAFE[0] + SAFE[2]) / 2          # optical centre of the safe area (left of the buttons)
CAP_Y = 1440                          # caption line centre
CAP_SIZE = 66
CAP_MAX_W = 820


def scene(name, lines, draw, extra=0.0):
    """lines: list of str or (spoken, shown) pairs. Numbers are spelled out for the voice,
    `shown` carries digits for captions/SRT. Captions are drawn on top of `draw`."""
    spoken = [l if isinstance(l, str) else l[0] for l in lines]
    shown = [l if isinstance(l, str) else l[1] for l in lines]

    def wrapped(img, d, t, S):
        draw(img, d, t, S)
        caption(d, t, S)

    return Scene(name, spoken, wrapped, captions=shown, extra=extra)


def _chunks(words, size):
    """Group words into short caption chunks that fit on one line."""
    f = gfx.font(size, "Black")
    out, cur = [], []
    for w in words:
        trial = " ".join(cur + [w])
        if cur and (f.getlength(trial) > CAP_MAX_W or len(cur) >= 4):
            out.append(cur)
            cur = [w]
        else:
            cur.append(w)
    if cur:
        out.append(cur)
    return out


def _word_times(words, c, e):
    """Spread word start times over [c, e] proportional to word length."""
    weights = [len(w) + 2 for w in words]
    tot = sum(weights)
    times, acc = [], 0
    for wt in weights:
        times.append(c + (e - c) * acc / tot)
        acc += wt
    return times


def caption(d, t, S, y=CAP_Y, size=CAP_SIZE):
    caps = S.captions or S.sentences
    for i, (txt, c, e) in enumerate(zip(caps, S.cues, S.ends)):
        nxt = S.cues[i + 1] if i + 1 < len(S.cues) else S.dur
        if not (c - 0.05 <= t < min(nxt, e + 0.6)):
            continue
        words = txt.split()
        times = _word_times(words, c, e)
        chunks = _chunks(words, size)
        chunk, k0, k = chunks[0], 0, 0
        for ch in chunks:
            if t >= times[k]:
                chunk, k0 = ch, k
            k += len(ch)
        f = gfx.font(size, "Black")
        line = " ".join(chunk)
        x = CX - f.getlength(line) / 2
        pop = gfx.prog(t, times[k0], 0.18)
        yy = y + (1 - pop) * 14
        for j, w in enumerate(chunk):
            active = times[k0 + j] <= t and (k0 + j + 1 >= len(times) or t < times[k0 + j + 1])
            col = gfx.AMBER if active else gfx.FG
            d.text((x, yy), w, font=f, fill=col, anchor="lm", stroke_width=7,
                   stroke_fill=(5, 8, 15))
            x += f.getlength(w + " ")
        return


def tag(d, text, t, start, y=SAFE[1] + 20, color=gfx.MUTED):
    """Small label at the top of the safe area (e.g. source / 'Modellrechnung')."""
    gfx.text(d, (CX, y), text, 30, color, gfx.prog(t, start, 0.5), "mm", "Medium")
