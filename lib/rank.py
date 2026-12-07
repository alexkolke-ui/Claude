"""Diverging ranking bars for Shorts (positive = red/right, negative = green/left of a zero axis).

items: [(key, label, value)] in display order; reveal: {key: start_time}; colors via `color(key, value)`.
"""
from .gfx import BLUE, FG, GREEN, MUTED, RED, fade, prog, rrect, text


def draw(d, t, items, reveal, top=450, row=66, bh=48, zx=480, scale=1.35, lx=300,
         color=None, name_size=31, val_size=34, fmt=None, axis_from=0.2):
    fmt = fmt or (lambda v: f"+{v:.0f} %" if v >= 0 else f"−{abs(v):.0f} %")
    ax = prog(t, axis_from, 0.4)
    d.line((zx, top - 20, zx, top + row * len(items) - row + bh + 10), fill=fade((70, 82, 108), ax),
           width=3)
    for i, (key, label, v) in enumerate(items):
        p = prog(t, reveal.get(key, 1e9), 0.5)
        if p <= 0:
            continue
        y = top + i * row
        col = color(key, v) if color else (RED if v > 0 else GREEN)
        w = abs(v) * scale * p
        text(d, (lx, y + bh / 2), label, name_size, FG, p, "rm", "Bold")
        if v >= 0:
            rrect(d, (zx, y, zx + max(6, w), y + bh), 9, fill=fade(col, p))
            text(d, (zx + w + 12, y + bh / 2), fmt(v), val_size, col, p, "lm", "Black")
        else:
            rrect(d, (zx - max(6, w), y, zx, y + bh), 9, fill=fade(col, p))
            text(d, (zx + 14, y + bh / 2), fmt(v), val_size, col, p, "lm", "Black")
