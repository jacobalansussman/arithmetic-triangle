# The triangle term in synthetic arithmetic Riemann–Roch

**Jacob Sussman** · 27 December 2026

[Full verification target](full/README.md) · [Paper](paper/Arithmetic-Triangle.pdf) · [LaTeX](paper/main.tex) · [Lean statements](arithmetic/Arithmetic.lean) · [Equal-energy examples](arithmetic/Examples.lean) · [Verification instructions](arithmetic/README.md) · [Source map](notes/Sources.md)

OpenAI's [synthetic arithmetic Riemann–Roch formula](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L9476-L9487) leaves an undetermined contribution when three axes form a triangle. The pair energies record squared norms. The missing term also depends on how the three Fourier matrices multiply.

For signed seams $x=p_{01}$, $y=p_{12}$, $z=p_{02}$ and adjusted widths $w_i$, the formula at scale $\lambda$ is

$$
\chi(D)=\lambda\left(w_0w_1w_2-E(x)w_2-E(y)w_0-E(z)w_1-T(x,y,z)\right).
$$

At a common finite level, with the source multiplicities $m_\xi$,

$$
T(x,y,z)=\sum_{\xi}m_\xi\,\operatorname{Re}\operatorname{tr}
\left(A_z(\xi)^* A_y(\xi) A_x(\xi)\right).
$$

Equivalently $T=E(x*y+z)-E(x*y)-E(z)$. The order of the factors comes from the inverse representation in the Fourier transform. For each $E>0$ and $\lambda>0$, with all widths zero and all energies $E$, smooth compact nonnegative forward seams realize all three signs of $\chi$. The system is an input supplied by the upstream theory.

## What to verify

| Claim | Lean declaration | Scope |
| --- | --- | --- |
| Theorem 1.1, arbitrary scale | [SACPlus.arithmeticTriangleTrace](arithmetic/Arithmetic.lean) | Every divisor and any common level under the original synthetic statistical hypotheses |
| Theorem 1.1, scale one | [SACPlus.normalizedTriangle](arithmetic/Arithmetic.lean) | Every normalized system on three axes, with a common level chosen internally |
| Corollary 1.2 | [SACPlus.equalEnergySigns](arithmetic/Examples.lean) | Positive scale, arbitrary prescribed common positive energy |
| Lemma 4.3 | [Triangle.rigidity](registry/Solution.lean) | Standalone finite-list theorem on an abelian product, using only Mathlib |

The [full target](full/FullChallenge.lean) states both results using only upstream definitions. The [solution](full/FullSolution.lean) proves them together, including absolute convergence and independence of the level. The native proof uses Lean 4.34.1 and [OpenAI's library](https://github.com/openai/math/tree/0364b3e06d1c3b91010358658966a9ae79491f15/lean). The [release replay](checks/modular-replay.txt) covers the 28 supporting modules and the [axiom report](checks/modular-axioms.txt) covers 100 declarations. The [original replay bundle](checks/verified-original.zip) preserves the earlier source edition. See the [verification record](checks/README.md) and [source map](notes/Sources.md).

**Registry status.** The only intended submission to either platform is `ArithmeticTriangle.full`. Neither platform has issued a verdict for it. The older [Palomar](registry/README.md) and [Prove2Me](prove2me/README.md) exercises are kept for local tests of Lemma 4.3 only. See the [publication guide](Publication.md).

## Further reading

[How the path calculation works](notes/Method.md) explains why the guard and the convolution serve different purposes. [Exploratory notes](notes/Explorations.pdf) preserve the finite-graph proposal, sharp-range argument and numerical appendix for review. The additional claims are outside the arithmetic verification. Exact checks can be rerun with Python 3.10 or newer.

~~~bash
python3 notes/check.py
python3 notes/redteam.py
~~~

The optional numerical diagnostic uses NumPy and mpmath. The [recorded output](notes/spectral.txt) is approximate.

## Attribution and license

Copyright 2026 Jacob Sussman. This project is licensed under the [Apache License, Version 2.0](LICENSE).

The author directed the research. OpenAI's ChatGPT contributed substantially to proof development, formalization, testing and writing. The OpenAI preprints and software are cited dependencies. No endorsement by OpenAI or a registry is implied. Adapted Lean passages retain the [upstream Apache 2.0 terms](arithmetic/LICENSE-OpenAI). See [NOTICE](NOTICE) for details.
