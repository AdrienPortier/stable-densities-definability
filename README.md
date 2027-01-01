# Nonexistence of Closed-Form Densities for Stable Distributions beyond the Gaussian, Cauchy, and Lévy Cases

**Adrien Portier** · Master's student in Actuarial Science, UCLouvain, Belgium

[![Paper PDF](https://img.shields.io/badge/Paper-PDF-b31b1b.svg)](paper/stable-densities-definability.pdf)
[![Hexagon](https://img.shields.io/badge/Hexagon-2612.09826v1-0d7a72.svg)](https://hexagonmath.org/2612.09826v1)
[![Zenodo](https://zenodo.org/badge/DOI/10.5281/zenodo.25869308.svg)](https://doi.org/10.5281/zenodo.25869308)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0008--5975--0419-A6CE39.svg)](https://orcid.org/0009-0008-5975-0419)
[![Code license: Apache-2.0](https://img.shields.io/badge/Code-Apache--2.0-blue.svg)](LICENSE)
[![Paper license: CC BY 4.0](https://img.shields.io/badge/Paper_license-CC_BY_4.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)

The stable distributions are the nondegenerate limits in distribution of normalized sums of independent and identically distributed random variables. Their characteristic functions are explicit: with index $`\alpha\in\,]0,2]`$ and skewness $`\beta\in[-1,1]`$,

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/eq-cf-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/eq-cf-light.svg">
    <img alt="Characteristic function of the stable distribution with index alpha and skewness beta" src="assets/eq-cf-light.svg">
  </picture>
</p>

An elementary formula for the density, however, is known in three cases only: Gaussian, Cauchy, and Lévy. The [manuscript](paper/stable-densities-definability.pdf) proves that no other stable density is definable in the o-minimal structure $`\mathbb{R}_{\mathrm{an},\exp}`$, classifies when stable densities and distribution functions satisfy a linear differential equation with polynomial coefficients (D-finiteness), shows that the other stable densities satisfy no algebraic differential equation at all, and gives an exact criterion for Laplace transforms and characteristic functions. This repository contains the [LaTeX source](paper/stable-densities-definability.tex) and the programs behind Figures 1 and 2 and the illustrations of this page.

## Results

A function has a *closed form* (Definition 1.3) if it is definable in $`\mathbb{R}_{\mathrm{an},\exp}`$: on finitely many intervals and points it is built in finitely many steps from arithmetic operations, $`\exp`$, $`\log`$, and restrictions to compact boxes of real-analytic functions.

| Object | Exact criterion | Reference |
| :--- | :--- | :--- |
| Stable density $`f_{\alpha,\beta}`$ definable in $`\mathbb{R}_{\mathrm{an},\exp}`$ | Gaussian ($`\alpha=2`$), Cauchy ($`\alpha=1`$, $`\beta=0`$), or Lévy ($`\alpha=\tfrac12`$, $`\beta=\pm1`$) | Theorem&nbsp;1.5 |
| Distribution function and quantile function definable in $`\mathbb{R}_{\mathrm{an},\exp}`$ | Cauchy only ($`\alpha=1`$, $`\beta=0`$) | Corollary&nbsp;1.6 |
| Stable density and distribution function D-finite on $`\mathbb{R}`$ | $`\alpha\in\mathbb{Q}`$, and $`\alpha\ne1`$ or $`\beta=0`$ | Theorem&nbsp;1.7 |
| Stable density, distribution function, or quantile function solution of an algebraic differential equation, linear or not, on some interval where the density is positive | the same: $`\alpha\in\mathbb{Q}`$, and $`\alpha\ne1`$ or $`\beta=0`$ | Theorem&nbsp;1.8 |
| Laplace transform of $`X\ge0`$ (all moments finite) definable near $`0^+`$ | $`\mathrm{E}[e^{rX}]\lt\infty`$ for some $`r\gt0`$, which excludes the lognormal and the Weibull with shape $`\tau\lt1`$ | Theorem&nbsp;1.9, Corollary&nbsp;1.10 |
| Laplace transform of the Weibull distribution with shape $`0\lt\tau\le1`$ solution of an algebraic differential equation | $`\tau\in\mathbb{Q}`$; never for the lognormal distribution | Corollary&nbsp;1.11 |

The definability proofs combine asymptotic power-series expansions at $`0`$ or $`\infty`$ with a theorem of van den Dries, Macintyre, and Marker (1997): a function definable in $`\mathbb{R}_{\mathrm{an},\exp}`$ cannot have a divergent asymptotic power series. The D-finiteness classification uses Fourier transformation and analytic continuation around the origin. That a rational index suffices for a linear differential equation was known (Uchaikin and Zolotarev, 1999; Hatzinikitas and Pachos, 2008); the converse, the case $`\alpha=1`$, and Theorem 1.8 are new. Theorem 1.8 rests on a theorem of Malgrange (1989) and Sibuya (1990): the growth order of a divergent formal solution of an algebraic differential equation is a rational number. In particular, the Landau distribution ($`\alpha=1`$, $`\beta=1`$), used in physics for the energy loss of particles, satisfies no algebraic differential equation.

![Classes of functions: known functions on the left, results of this paper on the right](assets/function-classes.png)

> Additional illustration, not in the manuscript. The two closed-form hierarchies: o-minimal definability ($`\mathcal{D} = \mathbb{R}_{\mathrm{an},\exp} \subset \mathbb{R}_{\mathrm{an}^*,\exp}`$) and differential-algebraic classes (D-finite and nonlinear algebraic differential equations).

![Structure of the proofs (Figure 3 of the manuscript)](assets/proof-structure.png)

## Figures

These figures show computed values and are not used in the proofs.

![The shape of the stable densities](assets/stable-densities.png)

> Figure 1 of the manuscript. Each small curve is the density of $`S_\alpha(\beta)`$, up to a translation, at the point $`(\alpha,\beta)`$ where it is drawn, on a common scale. Only the framed densities have a closed form in $`\mathbb{R}_{\mathrm{an},\exp}`$ (Theorem 1.5).

![Growth of the coefficients of three expansions](assets/coefficient-growth.png)

> Figure 2 of the manuscript. Growth of the coefficients in the expansions at infinity of three stable densities. For the Cauchy distribution the values stay bounded, and the series converges for large $`x`$. In the two other cases they tend to infinity, and the series diverges for every $`x`$. This divergence is what excludes a closed form.

## Reproduce the results

| Script | What it does |
| :--- | :--- |
| [`function_classes.py`](figures/function_classes.py) | Draws the diagram of the classes of functions on this page (needs LaTeX). |
| [`make_figure.py`](verification/make_figure.py) | Computes the density curves of Figure 1 by Fourier inversion and prints their TikZ macros. |
| [`make_figure_growth.py`](verification/make_figure_growth.py) | Computes the coefficients of Figure 2 with high precision. |

```sh
cd verification
python -m pip install -r requirements.txt
python make_figure.py
python make_figure_growth.py
cd ../figures
python function_classes.py
```

The proofs do not depend on any numerical computation.

## Build the paper

```sh
cd paper
latexmk -pdf stable-densities-definability.tex
```

## Use of AI

This paper was written with extensive help from Claude Opus (Anthropic), an AI tool. It assisted with the proofs, the programs and the text. The author directed the work and is responsible for its content. The author has checked and understood some parts of the paper, but not all of them. The paper has not been peer reviewed, and corrections are welcome as issues in this repository.

## Citation

```bibtex
@misc{portier2026stable,
  title  = {Nonexistence of Closed-Form Densities for Stable Distributions beyond the {G}aussian, {C}auchy, and {L}{\'e}vy Cases},
  author = {Portier, Adrien},
  year   = {2026},
  note   = {Preprint, Hexagon 2612.09826v1},
  doi    = {10.5281/zenodo.25869308},
  url    = {https://hexagonmath.org/2612.09826v1}
}
```

## License

The paper is available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) and the code under the [Apache License 2.0](LICENSE).
