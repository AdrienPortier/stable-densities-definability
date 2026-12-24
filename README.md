# Definability and Differential Finiteness of Stable Densities

**Adrien Portier**

[![Paper PDF](https://img.shields.io/badge/Paper-PDF-b31b1b.svg)](paper/stable-densities-definability.pdf)
[![License: Apache-2.0](https://img.shields.io/badge/License-Apache--2.0-blue.svg)](LICENSE)

The stable distributions are the nondegenerate limits in distribution of normalized sums of independent and identically distributed random variables. Their characteristic functions are explicit: with index $\alpha\in\,]0,2]$ and skewness $\beta\in[-1,1]$,

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/eq-cf-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/eq-cf-light.svg">
    <img alt="Characteristic function of the stable distribution with index alpha and skewness beta" src="assets/eq-cf-light.svg">
  </picture>
</p>

An elementary formula for the density, however, is known in three cases only: Gaussian, Cauchy, and Lévy. The [manuscript](paper/stable-densities-definability.pdf) proves that no other stable density is definable in the o-minimal structure $\mathbb{R}_{\mathrm{an},\exp}$, classifies when stable densities and distribution functions satisfy a linear differential equation with polynomial coefficients (D-finiteness), and gives an exact criterion for Laplace transforms and characteristic functions. This repository contains the [LaTeX source](paper/stable-densities-definability.tex) and the program behind Figure 1.

## Results

A function has a *closed form* (Definition 1.3) if it is definable in $\mathbb{R}_{\mathrm{an},\exp}$: on finitely many intervals and points it is built in finitely many steps from arithmetic operations, $\exp$, $\log$, and restrictions to compact boxes of real-analytic functions.

| Object | Exact criterion | Reference |
| :--- | :--- | :--- |
| Stable density $f_{\alpha,\beta}$ definable in $\mathbb{R}_{\mathrm{an},\exp}$ | Gaussian ($\alpha=2$), Cauchy ($\alpha=1,\,\beta=0$), or Lévy ($\alpha=\tfrac12,\,\beta=\pm1$) | Theorem 1.5 |
| Distribution function and quantile function definable in $\mathbb{R}_{\mathrm{an},\exp}$ | Cauchy ($\alpha=1,\,\beta=0$) only | Corollary 1.6 |
| Stable density and distribution function D-finite on $\mathbb{R}$ | $\alpha\in\mathbb{Q}$ and ($\alpha\ne1$ or $\beta=0$) | Theorem 1.7 |
| Laplace transform of $X\ge0$ (all moments finite) definable on $]0,\varepsilon[$ | $\mathrm{E}[e^{rX}]<\infty$ for some $r>0$ (excludes lognormal and Weibull $\alpha<1$) | Theorem 1.8, Corollary 1.9 |

The definability proofs combine asymptotic power-series expansions at $0$ or $\infty$ with a theorem of van den Dries, Macintyre, and Marker (1997): a function definable in $\mathbb{R}_{\mathrm{an},\exp}$ cannot have a divergent asymptotic power series. The D-finiteness classification uses Fourier transformation and analytic continuation around the origin.

![Structure of the proofs (Figure 2 of the manuscript)](assets/proof-structure.png)

## Illustration

This figure complements the manuscript. It shows computed densities and is not used in the proofs.

![The shape of the stable densities](assets/stable-densities.png)

> Figure 1 of the manuscript. Each small curve is the density of $S_\alpha(\beta)$, up to a translation, at the point $(\alpha,\beta)$ where it is drawn, on a common scale. Only the densities in orange have a closed form in $\mathbb{R}_{\mathrm{an},\exp}$ (Theorem 1.5).

## Reproduce the figure

| Script | What it does |
| :--- | :--- |
| [`make_figure.py`](verification/make_figure.py) | Computes the density curves of Figure 1 by Fourier inversion and prints their TikZ macros. |

```sh
cd verification
python -m pip install -r requirements.txt
python make_figure.py
```

The proofs do not depend on any numerical computation.

## Build the manuscript

```sh
cd paper
latexmk -pdf stable-densities-definability.tex
```

## Citation

```bibtex
@misc{portier2026stable,
  title  = {Definability and Differential Finiteness of Stable Densities},
  author = {Portier, Adrien},
  year   = {2026},
  note   = {Preprint}
}
```
