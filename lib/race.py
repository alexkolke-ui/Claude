"""Bar-chart race for Shorts: monthly series, smooth re-ranking, highlights, month label.

Usage in a scenes.py:
    R = Race.from_csv(path, names)            # csv: month,code1,code2,... (index values)
    R.draw(d, t, keys=[(time, month_idx), ...], highlights={code: alpha}, color=fn)
"""
from pathlib import Path

import numpy as np

from .gfx import AMBER, FG, GRID, MUTED, clamp, fade, lerp, prog, rrect, text

MON = "Jan Feb Mär Apr Mai Jun Jul Aug Sep Okt Nov Dez".split()


class Race:
    def __init__(self, months, codes, index, names):
        self.months, self.codes, self.names = months, codes, names
        self.idx = index
        self.cum = 100 * (index / index[0] - 1)          # % change vs first month
        self.series = {c: self.cum[:, i] for i, c in enumerate(codes)}
        self.final = {c: v[-1] for c, v in self.series.items()}

    @classmethod
    def from_csv(cls, path, names):
        rows = [l.split(",") for l in Path(path).read_text().splitlines()
                if l and not l.startswith("#")]
        codes = rows[0][1:]
        months = [r[0] for r in rows[1:]]
        idx = np.array([[float(v) for v in r[1:]] for r in rows[1:]])
        return cls(months, codes, idx, names)

    def m(self, month):
        return self.months.index(month)

    def label(self, i):
        y, mo = self.months[int(i)].split("-")
        return f"{MON[int(mo) - 1]} {y}"

    def ranking(self, final=True):
        return sorted(self.codes, key=lambda c: -(self.final[c] if final else 0))

    def _ranks(self, row):
        order = sorted(range(len(self.codes)), key=lambda i: -row[i])
        r = np.empty(len(self.codes))
        r[order] = np.arange(len(self.codes))
        return r

    def month_at(self, t, keys):
        return float(np.interp(t, [k[0] for k in keys], [k[1] for k in keys]))

    def draw(self, d, t, keys, highlights=None, color=None, top=470, row=98, bh=70, lx=330,
             bx0=345, bw=470, vmax=100.0, ticks=(25, 50, 75), name_size=31, alpha=1.0):
        highlights = highlights or {}
        m = self.month_at(t, keys)
        i0 = int(m)
        i1 = min(i0 + 1, len(self.months) - 1)
        f = m - i0
        vals = lerp(self.cum[i0], self.cum[i1], f)
        rk = lerp(self._ranks(self.cum[i0]), self._ranks(self.cum[i1]), f)
        for g in ticks:
            x = bx0 + bw * g / vmax
            d.line((x, top - 15, x, top + row * len(self.codes) - 20), fill=fade(GRID, 0.8),
                   width=2)
            text(d, (x, top - 32), f"+{g} %", 24, MUTED, alpha, "mm", "Medium")
        for k, code in enumerate(self.codes):
            y = top + rk[k] * row
            v = vals[k]
            h = highlights.get(code, 0)
            base = color(code) if color else (88, 104, 134)
            col = AMBER if h > 0.5 else base
            text(d, (lx, y + bh / 2), self.names[code], name_size,
                 FG if h > 0.5 else MUTED, alpha, "rm", "Bold")
            w = bw * clamp(v / vmax)
            rrect(d, (bx0, y, bx0 + max(8, w), y + bh), 10, fill=fade(col, alpha))
            sign = "+" if v >= -0.5 else "−"
            text(d, (bx0 + w + 12, y + bh / 2), f"{sign}{abs(v):.0f} %", 34, FG, alpha, "lm",
                 "Black")
        return m


def spans(t, items):
    """items: [(start, end, codes)] -> {code: alpha} with short fades."""
    out = {}
    for st, en, codes in items:
        p = prog(t, st, 0.3) * (1 - prog(t, en, 0.3))
        for c in codes:
            out[c] = max(out.get(c, 0), p)
    return out
