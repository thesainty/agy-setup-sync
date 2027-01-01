#!/usr/bin/env python3
"""Tools for Road 3, a place painted window by window (references/painted-windows.md).

  card    a window of the scene, enlarged without smoothing: what the image model gets
  grid    on which grid an answer is REALLY painted (the first check of every answer)
  back    an answer back to one picture pixel per art pixel, with two marks for its quality
  take    set the painted part into the scene, only inside a mask; says when a thing was cut off by the mask
  beside  a figure of the game next to a thing, enlarged: is the size right?

Needs numpy and Pillow. Never writes over a file it reads.
"""
import argparse
import sys

import numpy as np
from PIL import Image

W, H = 384, 216                       # the window in art pixels
GRIDS = (128, 160, 192, 224, 240, 256, 288, 320, 352, 384, 427, 448, 480, 512, 576, 640)


def rgb(path):
    return np.asarray(Image.open(path).convert("RGB"))


def lab(a):
    """OKLab. Distances of 0.02 are hardly seen, 0.07 is another colour."""
    c = np.asarray(a, float) / 255
    c = np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)
    m = c @ np.array([[.4122214708, .2119034982, .0883024619], [.5363325363, .6806995451, .2817188376], [.0514459929, .1073969566, .6299787005]])
    return np.cbrt(m) @ np.array([[.2104542553, 1.9779984951, .0259040371], [.7936177850, -2.4285922050, .7827717662], [-.0040720468, .4505937099, -.8086757660]])


def pair(text, what):
    try:
        a, b = (int(v) for v in text.replace("x", ",").split(","))
        return a, b
    except ValueError:
        raise SystemExit(f"{what} wants two whole numbers, for example 400,320")


def edges(a, axis):
    """how much changes from one picture row or column to the next, without the slow part"""
    d = np.abs(np.diff(a.astype(float), axis=axis)).sum(-1).mean(1 - axis)
    k = min(41, len(d) | 1)
    return d - np.convolve(d, np.ones(k) / k, "same")


def grid_scores(a, extra=()):
    """strength of every candidate grid, 0 to 1. A clean answer has about 0.6 on its own grid and under 0.1 elsewhere."""
    h, w = a.shape[:2]
    ex, ey = edges(a, 1), edges(a, 0)
    out = []
    for n in sorted(set(GRIDS) | set(extra)):
        s = 0
        for e in (ex, ey):
            s += abs((e * np.exp(-2j * np.pi * np.arange(len(e)) * n / w)).sum()) / max(np.abs(e).sum(), 1e-9) / 2
        out.append((float(s), n))
    return sorted(out, reverse=True)


def phase(a, n):
    """where the first grid line lies, in art pixels (-0.5 to 0.5), for x and y"""
    w = a.shape[1]
    out = []
    for axis in (1, 0):
        e = edges(a, axis)
        z = (np.maximum(e, 0) * np.exp(-2j * np.pi * (np.arange(len(e)) + 1) * n / w)).sum()
        out.append(float(-np.angle(z) / (2 * np.pi)))
    return out


def to_grid(a, w=W, h=H):
    """one colour for every art pixel (median round its middle) and how much of each one disagrees with it"""
    p = a.shape[1] / w
    dx, dy = phase(a, w)
    pts = []
    for i in (.26, .5, .74):
        for j in (.26, .5, .74):
            y = np.clip(((np.arange(h) + i + dy) * p).astype(int), 0, a.shape[0] - 1)
            x = np.clip(((np.arange(w) + j + dx) * p).astype(int), 0, a.shape[1] - 1)
            pts.append(a[np.ix_(y, x)])
    pts = np.stack(pts)
    g = np.median(pts, 0).astype("u1")
    q = lab(pts)
    return g, np.sqrt(((q - np.median(q, 0)) ** 2).sum(-1)).max(0)


def lone(g):
    """squares that are lighter or darker than all four neighbours: noise, or a chequer"""
    L = lab(g)[..., 0]
    n = np.stack([np.roll(L, 1, 0), np.roll(L, -1, 0), np.roll(L, 1, 1), np.roll(L, -1, 1)])
    return ((n - L > .025).all(0) | (L - n > .025).all(0))


def window(a, x, y):
    if x < 0 or y < 0 or x + W > a.shape[1] or y + H > a.shape[0]:
        raise SystemExit(f"the window {x},{y} + {W}x{H} does not lie inside the picture ({a.shape[1]}x{a.shape[0]})")
    return a[y:y + H, x:x + W]


def new_file(path, *read):
    if path in read:
        raise SystemExit("give another name for the result: this file is read")
    return path


def cmd_card(o):
    a = window(rgb(o.picture), *pair(o.at, "--at"))
    Image.fromarray(a).resize((W * o.scale, H * o.scale), 0).save(new_file(o.out, o.picture))
    print(f"{o.out}: {W}x{H} art pixels, each {o.scale} picture pixels")


def cmd_grid(o):
    bad = 0
    for f in o.files:
        s = grid_scores(rgb(f), (o.want,))
        ok = s[0][1] == o.want and s[0][0] >= .3
        bad += not ok
        print(("good" if ok else "BAD ").ljust(5), f, " ".join(f"{n}:{v:.2f}" for v, n in s[:3]))
    if bad:
        print(f"{bad} not on a grid of {o.want}. Do not use them: brought to your grid they get pixels of two sizes. Usual cause: one of the pictures you sent has larger pixels than the other.")
    return 1 if bad else 0


def cmd_back(o):
    g, c = to_grid(rgb(o.answer))
    Image.fromarray(g).save(new_file(o.out, o.answer))
    print(f"{o.out}: squares with two colours {(c > .07).mean() * 100:.1f} % (up to 6 good, over 20 paint again), lone squares {lone(g)[1:-1, 1:-1].mean() * 100:.1f} % (up to 8 good, flowers up to 12)")


def cmd_take(o):
    base = rgb(o.scene)
    x, y = pair(o.at, "--at")
    old = window(base, x, y)
    a = rgb(o.answer)
    s = grid_scores(a, (W,))
    if s[0][1] != W:
        raise SystemExit(f"this answer is painted on a grid of {s[0][1]}, not {W}: do not use it")
    g, _ = to_grid(a)
    m = np.asarray(Image.open(o.mask).convert("L")) > 127
    if m.shape != base.shape[:2]:
        raise SystemExit("the mask must be as large as the scene (white = may change)")
    m = window(m, x, y)
    d = np.sqrt(((lab(g) - lab(old)) ** 2).sum(-1)) > o.limit
    part = m if o.all else m & d
    new = old.copy()
    new[part] = g[part]
    out = base.copy()
    out[y:y + H, x:x + W] = new
    Image.fromarray(out).save(new_file(o.out, o.scene, o.answer, o.mask))
    if o.layer:
        z = np.zeros((*base.shape[:2], 4), "u1")
        z[y:y + H, x:x + W][part] = np.dstack([g, np.full(g.shape[:2], 255, "u1")])[part]
        Image.fromarray(z).save(new_file(o.layer, o.scene, o.answer, o.mask, o.out))
    print(f"{o.out}: {part.sum()} squares taken")
    # a thing that goes on outside of the mask has been cut
    cut = {}
    in_, out_ = d & m, d & ~m
    for name, k, ax in (("top", 1, 0), ("bottom", -1, 0), ("left", 1, 1), ("right", -1, 1)):
        n = np.roll(out_, k, ax)
        if ax == 0:
            n[0 if k > 0 else -1] = False
        else:
            n[:, 0 if k > 0 else -1] = False
        cut[name] = int((in_ & n).sum())
    worst = {k: v for k, v in cut.items() if v >= 5}
    if worst:
        print("CUT? the painted thing goes on outside of the mask: " + ", ".join(f"{k} {v} squares" for k, v in worst.items()) + ". Make the mask larger there and look at it at 9x.")
    return 1 if worst else 0


def cmd_beside(o):
    a = Image.open(o.picture).convert("RGBA")
    f = Image.open(o.figure).convert("RGBA")
    f = f.crop(f.getbbox())
    x, y = pair(o.at, "--at")
    a.alpha_composite(f, (max(x - f.width // 2, 0), max(y - f.height, 0)))
    r = o.around
    b = (max(x - r, 0), max(y - f.height - 20, 0), min(x + r, a.width), min(y + 30, a.height))
    c = a.crop(b)
    c.resize((c.width * o.zoom, c.height * o.zoom), 0).convert("RGB").save(new_file(o.out, o.picture, o.figure))
    print(f"{o.out}: the figure is {f.height} pixels tall")


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="cmd", required=True)
    c = s.add_parser("card"); c.add_argument("--picture", required=True); c.add_argument("--at", default="0,0"); c.add_argument("--scale", type=int, default=7); c.add_argument("--out", required=True); c.set_defaults(f=cmd_card)
    c = s.add_parser("grid"); c.add_argument("files", nargs="+"); c.add_argument("--want", type=int, default=W); c.set_defaults(f=cmd_grid)
    c = s.add_parser("back"); c.add_argument("--answer", required=True); c.add_argument("--out", required=True); c.set_defaults(f=cmd_back)
    c = s.add_parser("take"); c.add_argument("--scene", required=True, help="the scene as it was SENT"); c.add_argument("--at", required=True); c.add_argument("--answer", required=True); c.add_argument("--mask", required=True); c.add_argument("--limit", type=float, default=.05); c.add_argument("--all", action="store_true", help="everything in the mask, also what did not change"); c.add_argument("--layer", help="the taken part alone, clear background"); c.add_argument("--out", required=True); c.set_defaults(f=cmd_take)
    c = s.add_parser("beside"); c.add_argument("--picture", required=True); c.add_argument("--figure", required=True); c.add_argument("--at", required=True, help="where the feet stand"); c.add_argument("--around", type=int, default=70); c.add_argument("--zoom", type=int, default=6); c.add_argument("--out", required=True); c.set_defaults(f=cmd_beside)
    o = p.parse_args(argv)
    return o.f(o) or 0


if __name__ == "__main__":
    sys.exit(main())
