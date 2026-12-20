"""Draws the evolutionary branching figure on the front page.

Oligomorphic adaptive dynamics of a Lotka-Volterra competition model with a
Gaussian carrying capacity K(x) and Gaussian competition kernel a(x, y). Each
morph follows the canonical equation; a morph that reaches a singular strategy
under disruptive selection splits in two. The output is an SVG snippet in which
the line is the trait value and the band width is the abundance.

Run with: python3 figure-branching.py > figure.svg
"""
import numpy as np

SK, SA, R = 1.0, 0.42, 1.0          # width of K, width of competition, growth rate
DT, T_END = 0.02, 46.0
SPLIT = 0.03                         # trait distance between daughters at a split


def K(x): return np.exp(-x**2 / (2 * SK**2))
def dK(x): return -x / SK**2 * K(x)
def a(x, y): return np.exp(-(x - y)**2 / (2 * SA**2))


def equilibrium(xs):
    A = a(xs[:, None], xs[None, :])
    return np.clip(np.linalg.solve(A, K(xs)), 1e-9, None)


def fitness(y, xs, ns):
    return R * (1 - (a(y, xs) * ns).sum() / K(y))


def gradient(i, xs, ns, h=1e-4):
    return (fitness(xs[i] + h, xs, ns) - fitness(xs[i] - h, xs, ns)) / (2 * h)


def curvature(i, xs, ns, h=1e-3):
    return (fitness(xs[i] + h, xs, ns) - 2 * fitness(xs[i], xs, ns)
            + fitness(xs[i] - h, xs, ns)) / h**2


def simulate():
    xs, t = np.array([-1.55]), 0.0
    paths = [[(t, xs[0], K(xs[0]))]]      # one list of (t, x, n) per lineage
    alive = [0]
    while t < T_END:
        ns = equilibrium(xs)
        g = np.array([gradient(i, xs, ns) for i in range(len(xs))])
        ready = [i for i in range(len(xs))
                 if abs(g[i]) < 2e-5 and curvature(i, xs, ns) > 0]
        if ready and len(xs) + len(ready) <= 4:
            new_xs, new_alive = [], []
            for i, x0 in enumerate(xs):        # all morphs that are ready split together
                if i in ready:
                    start = paths[alive[i]][-1]
                    if len(xs) == 1:
                        x0 = 0.0                 # the monomorphic singular strategy is exactly 0
                    new_xs += [x0 - SPLIT, x0 + SPLIT]
                    new_alive += [len(paths), len(paths) + 1]
                    paths += [[start], [start]]
                else:
                    new_xs.append(x0); new_alive.append(alive[i])
            xs, alive = np.array(new_xs), new_alive
        else:
            xs = xs + DT * 0.6 * g * ns      # canonical equation, mutation rate absorbed
            if len(xs) > 1:                  # the model is symmetric about 0; keep rounding from breaking that
                xs = np.sort(xs); xs = (xs - xs[::-1]) / 2
            t += DT
            ns = equilibrium(xs)
            for k, x, n in zip(alive, xs, ns):
                paths[k].append((t, x, n))
    return paths


def svg(paths, width=1200, height=300):
    colours = ["#2f6b72", "#6f8f56", "#b8892a", "#96566a"]
    tx = lambda t: 6 + (width - 12) * t / T_END
    ty = lambda x: height / 2 - x * 92
    out = [f'<svg viewBox="0 0 {width} {height}" xmlns="http://www.w3.org/2000/svg" role="img" '
           'aria-label="One lineage converges on an intermediate trait value and then splits into four.">',
           f'<line x1="6" y1="{height/2}" x2="{width-6}" y2="{height/2}" stroke="#e6e8e8" '
           'stroke-width="1" stroke-dasharray="2 6"/>']
    for k, p in enumerate(paths):
        if len(p) < 2:
            continue
        p = p[::12] + [p[-1]]
        top = [f"{tx(t):.1f},{ty(x) - 14 * n:.1f}" for t, x, n in p]
        bot = [f"{tx(t):.1f},{ty(x) + 14 * n:.1f}" for t, x, n in reversed(p)]
        line = [f"{tx(t):.1f},{ty(x):.1f}" for t, x, n in p]
        c = colours[k % len(colours)]
        out.append(f'<path d="M{" L".join(top + bot)} Z" fill="{c}" fill-opacity=".14"/>')
        out.append(f'<path d="M{" L".join(line)}" fill="none" stroke="{c}" stroke-width="2.4" '
                   'stroke-linecap="round" stroke-linejoin="round"/>')
    out.append("</svg>")
    return "\n".join(out)


if __name__ == "__main__":
    print(svg(simulate()))
