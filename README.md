# The triangle term in synthetic arithmetic Riemann–Roch

**Jacob Sussman** · 27 December 2026

[Paper](paper/Arithmetic-Triangle.pdf) · [LaTeX](paper/main.tex) · [Lean statements](arithmetic/Arithmetic.lean) · [Equal-energy examples](arithmetic/Examples.lean) · [Verification instructions](arithmetic/README.md) · [Source map](notes/Sources.md)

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

The arithmetic proof uses Lean 4.34.1 and [OpenAI's library](https://github.com/openai/math/tree/0364b3e06d1c3b91010358658966a9ae79491f15/lean). The [release replay](checks/modular-replay.txt) covers all 28 modules and the [axiom report](checks/modular-axioms.txt) covers 100 declarations. The [release replay](checks/modular-replay.txt) covers all 28 modules and the [axiom report](checks/modular-axioms.txt) covers 100 declarations. The [release replay](checks/modular-replay.txt) covers all 28 modules and the [axiom report](checks/modular-axioms.txt) covers 100 declarations. The [original replay bundle](checks/verified-original.zip) includes all 28 checked proof modules, input hashes and a 100-declaration axiom report. The [verification record](checks/README.md) distinguishes this run from the modular source edition. Lean checks the formal statements. Readers can compare them to the original question using the [source map](notes/Sources.md).

The [Palomar project](registry/README.md) and [Prove2Me files](prove2me/README.md) concern Lemma 4.3 alone. They make no claim to register the arithmetic application. For venue details see [Publication.md](Publication.md).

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
