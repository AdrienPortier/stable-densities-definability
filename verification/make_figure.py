"""Coordinates of the stable densities drawn in Figure 1 (TikZ macros).

Each density is computed by Fourier inversion and drawn up to a translation:
the curve is x -> f(x + beta*tan(pi*alpha/2)), which is continuous in alpha.
"""
import numpy as np

HALF = 5.0


def density(alpha, beta, x):
    shift = beta * np.tan(np.pi * alpha / 2) if alpha != 1 else 0.0
    # t = u^4 concentrates the nodes near t = 0
    n = 100001
    tmax = 45.0 ** (1 / alpha)
    u = (np.arange(n) + 0.5) / n
    t = tmax * u**4
    w = tmax * 4 * u**3 / n
    if alpha != 1:
        phase = beta * np.tan(np.pi * alpha / 2) * t**alpha
    else:
        phase = -beta * (2 / np.pi) * t * np.log(t)
    amp = np.exp(-(t**alpha)) * w / np.pi
    return np.array([np.sum(amp * np.cos(phase - t * (v + shift))) for v in x])


NAMES = {0.5: "A", 0.75: "B", 1: "C", 1.25: "D", 1.5: "E", 1.75: "F", 2: "G"}


def simplify(p, tol):
    """Douglas-Peucker: keep the points needed for a drawing error below tol."""
    keep = np.zeros(len(p), bool)
    keep[[0, -1]] = True
    stack = [(0, len(p) - 1)]
    while stack:
        i, j = stack.pop()
        if j - i < 2:
            continue
        d = p[j] - p[i]
        q = p[i + 1 : j] - p[i]
        dist = np.abs(d[0] * q[:, 1] - d[1] * q[:, 0]) / np.hypot(*d)
        k = int(np.argmax(dist))
        if dist[k] > tol:
            keep[i + 1 + k] = True
            stack += [(i, i + 1 + k), (i + 1 + k, j)]
    return keep


def macro(alpha, beta):
    if alpha < 1 and beta == 1:
        start = -np.tan(np.pi * alpha / 2)
        x = start + np.linspace(0.0, 1, 500) ** 2 * (HALF - start)
        y = np.concatenate([[0.0], density(alpha, beta, x[1:])])
        x, y = np.concatenate([[-HALF], x]), np.concatenate([[0.0], y])
    else:
        s = np.linspace(-1, 1, 801)
        x = HALF * np.sign(s) * np.abs(s) ** 1.5
        y = density(alpha, beta, x)
    y = np.maximum(y, 0)
    # tolerance in cm, with the units of the figure
    keep = simplify(np.column_stack([0.153 * x, 2.05 * y]), 0.0025)
    pts = "".join(f"({a:.3f},{b:.4f})" for a, b in zip(x[keep], y[keep]))
    return "\\newcommand{\\curve%s%s}{%s}" % (NAMES[alpha], "s" if beta else "o", pts), y.max()


if __name__ == "__main__":
    for alpha in NAMES:
        for beta in (0, 1):
            if alpha == 2 and beta:
                continue
            text, top = macro(alpha, beta)
            print(text)
