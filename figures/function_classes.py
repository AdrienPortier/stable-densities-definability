"""Draws assets/function-classes.png (illustration of the README)
for stable-densities-definability: the two closed-form hierarchies and all results.

Usage: python function_classes.py
Needs matplotlib and LaTeX.
"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

plt.rcParams.update({
    "text.usetex": True,
    "font.family": "serif",
    "font.size": 9.3,
    "text.latex.preamble": r"\usepackage[T1]{fontenc}\usepackage{lmodern,amsmath,amssymb}",
})

BLUE = "#1f4e8c"
WIDTH, STEP, LINE, GAP, PAD = 8.45, 0.16, 0.175, 0.07, 0.125
GREYS_OM = ["1.0", "0.95", "0.88"]
GREYS_DA = ["1.0", "0.95", "0.88"]

# Hierarchy (a): O-minimal closed forms (Definition 1.3 & Proposition 10.1)
CLASSES_OM = [
    (
        "All functions",
        r"listed here: not definable even in $\mathbb{R}_{\mathrm{an}^*,\exp}$",
        [
            [r"normal CDF $\Phi(x)$: van den Dries et al.\ (1997)"],
        ],
        [
            [r"\textbf{all other stable densities:} neither Gaussian, Cauchy,",
             r"nor L\'evy (Theorem 1.5, Proposition 10.1)"],
            [r"\textbf{all non-Cauchy CDFs and quantiles} (Corollary 1.6)"],
            [r"\textbf{Laplace transforms} when $\mathrm{E}[e^{rX}]=\infty$ for all $r>0$:",
             r"lognormal, Weibull($\tau<1$) on $]0,\varepsilon[$ (Thm.\ 1.9, Cor.\ 1.10)"],
        ],
    ),
    (
        r"Definable in $\boldsymbol{\mathbb{R}_{\mathrm{an}^*,\exp}}$",
        "exp and convergent generalized power series",
        [
            [r"$\zeta(x)$ on $]2,\infty[$; $\Gamma(x)$ on bounded intervals"],
        ],
        [
            [r"no additional stable density or Laplace transform",
             r"enters this larger structure (Proposition 10.1)"],
        ],
    ),
    (
        r"Closed forms $\boldsymbol{\mathcal{D} = \mathbb{R}_{\mathrm{an},\exp}}$",
        r"Definition 1.3: arithmetic, $\exp$, $\log$, restricted analytic",
        [
            [r"Gaussian ($\alpha=2$), Cauchy ($\alpha=1,\beta=0$),",
             r"and L\'evy ($\alpha=\frac12,\beta=\pm 1$) densities"],
            [r"Cauchy CDF and quantile; Lambert $W$, $\arctan$"],
        ],
        [
            [r"these three densities and the Cauchy CDF/quantile are",
             r"the \textbf{only} stable ones in $\mathcal{D}$ (Thm.\ 1.5, Cor.\ 1.6)"],
            [r"Laplace transform of $X\ge 0$ (all moments finite) on $]0,\varepsilon[$",
             r"iff $\mathrm{E}[e^{rX}]<\infty$ for some $r>0$ (Theorem 1.9)"],
        ],
    ),
]

# Hierarchy (b): Differential-algebraic classes (Theorems 1.7, 1.8 & Corollary 1.11)
CLASSES_DA = [
    (
        "All analytic functions",
        "listed here: no algebraic differential equation on any interval",
        [
            [r"$\Gamma(x)$: H\"older (1886)"],
        ],
        [
            [r"\textbf{irrational $\boldsymbol{\alpha\notin\mathbb{Q}}$:} density $f$, CDF $G$, quantile $G^{-1}$ (Thm.\ 1.8)"],
            [r"\textbf{skew $\boldsymbol{\alpha=1,\ \beta\ne 0}$} (incl.\ Landau): $f, G, G^{-1}$ (Thm.\ 1.8)"],
            [r"\textbf{Laplace transforms:} lognormal; Weibull with $\tau\notin\mathbb{Q}$ (Cor.\ 1.11)"],
        ],
    ),
    (
        "Algebraic differential equations",
        "nonlinear polynomial ODE of any order",
        [
            [r"$\exp(\exp x)$, $\tan x$, Painlev\'e transcendents"],
        ],
        [
            [r"stable quantile $G^{-1}$ for $\alpha\in\mathbb{Q}$ ($\alpha\ne 1$ or $\beta=0$),",
             r"e.g.\ Cauchy $G^{-1}(p)=-\cot(\pi p)$ (Theorem 1.8)"],
        ],
    ),
    (
        "D-finite functions",
        "linear ODE with polynomial coefficients",
        [
            [r"rational $\alpha\ne 1$: density $f$ (Uchaikin--Zolotarev 1999,",
             r"Hatzinikitas--Pachos 2008); Cauchy density"],
        ],
        [
            [r"\textbf{exact characterization:} $f$ and $G$ are D-finite on $\mathbb{R}$ iff",
             r"$\alpha\in\mathbb{Q}$ and ($\alpha\ne 1$ or $\beta=0$) (Theorem 1.7)"],
            [r"Weibull($\tau$) Laplace transform iff $\tau\in\mathbb{Q}$ (Corollary 1.11)"],
        ],
    ),
]


def column_height(items):
    return sum(LINE * len(lines) + GAP for lines in items)


def block_height(classes):
    heights = [0.31 + max(column_height(c[2]), column_height(c[3])) + 0.04 for c in classes]
    return heights, PAD * (len(classes) - 1) + sum(heights)


def draw_items(ax, x, y, items, new):
    colour = BLUE if new else "black"
    for lines in items:
        ax.plot(x, y - LINE / 2, "s" if new else "o", ms=4.4, mew=0.9, mec=colour,
                mfc=BLUE if new else "white")
        for i, line in enumerate(lines):
            ax.text(x + 0.115, y - LINE * (i + 0.5), line, va="center_baseline", color=colour)
        y -= LINE * len(lines) + GAP


def draw_panel(ax, classes, greys, top_y, middle, banner):
    heights, total_h = block_height(classes)
    bottom_y = top_y - total_h
    ax.text(0.08, top_y + 0.16, banner, va="center", fontsize=10.2)
    cur_top = top_y
    for k, (title, text, known, new) in enumerate(classes):
        x = 0.06 + STEP * k
        y0 = bottom_y + PAD * k
        ax.add_patch(Rectangle((x, y0), WIDTH - 2 * x, cur_top - y0,
                               fc=greys[k], ec="black", lw=0.85, zorder=k - 10))
        label = r"\textbf{%s}" % title + (r"\quad{\small(%s)}" % text if text else "")
        ax.text(x + 0.11, cur_top - 0.155, label, va="center")
        y = cur_top - 0.31
        draw_items(ax, x + 0.19, y, known, False)
        draw_items(ax, middle + 0.19, y, new, True)
        ax.plot([middle, middle], [cur_top - heights[k] + 0.06, y - 0.01],
                color="0.45", lw=0.75, ls=(0, (4, 3)))
        cur_top -= heights[k]
    return bottom_y


def main():
    _, h_om = block_height(CLASSES_OM)
    _, h_da = block_height(CLASSES_DA)
    header_h = 0.34
    banner_gap = 0.36
    inter_gap = 0.44
    total_height = 0.14 + h_da + inter_gap + h_om + banner_gap + header_h + 0.12

    fig = plt.figure(figsize=(WIDTH, total_height))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, WIDTH)
    ax.set_ylim(0, total_height)
    ax.axis("off")

    middle = 3.88
    ax.text(0.20, total_height - 0.18, r"\textbf{Known functions and results}", va="center", fontsize=10)
    ax.text(middle + 0.12, total_height - 0.18, r"\textbf{Results of this paper}", va="center", fontsize=10, color=BLUE)

    top_om = total_height - header_h - banner_gap
    bot_om = draw_panel(ax, CLASSES_OM, GREYS_OM, top_om, middle,
                        r"\textbf{(a) O-minimal closed forms} {\small(Definition 1.3, Proposition 10.1)}")

    top_da = bot_om - inter_gap
    draw_panel(ax, CLASSES_DA, GREYS_DA, top_da, middle,
               r"\textbf{(b) Differential-algebraic classes} {\small(Theorems 1.7--1.8, Corollary 1.11)}")

    here = os.path.dirname(os.path.abspath(__file__))
    repo_root = os.path.dirname(here)
    png_out = os.path.join(repo_root, "assets", "function-classes.png")
    os.makedirs(os.path.dirname(png_out), exist_ok=True)
    fig.savefig(png_out, dpi=220)
    plt.close(fig)
    print("Saved:", png_out)


if __name__ == "__main__":
    main()
