# Publication guide

Prepared 27 December 2026. Both registries should check the full theorem and its sign examples. Neither has accepted the result.

## Hexagon

[Contributor instructions](https://hexagonmath.org/about)

Use the single file [main.tex](paper/main.tex) or its [source archive](paper/Hexagon-source.zip). The archive has a single root file and requires no external bibliography, figures, shell commands, proofs or auxiliary files. Run pdfLaTeX three times. The [PDF](paper/Arithmetic-Triangle.pdf) is the reading copy. The author should confirm the ORCID, contributor information and distribution license in Hexagon before deposit.

**Title**

The triangle term in synthetic arithmetic Riemann–Roch

**Contributor**

Jacob Sussman

**Suggested primary subject**

Number theory (math.NT). Suggested secondary subject is classical analysis (math.CA).

**Abstract**

For a divisor on three axes, the forest formula of synthetic arithmetic cohomology leaves a correction independent of the unary poles. We compute it as the negative real trace of an ordered product of three Fourier matrices, summed with multiplicity over the Artin zeros. Even when the adjusted widths vanish and all three energies have the same prescribed positive value, the Euler characteristic can be positive, negative or zero. We compare a restriction along two edges with a pin on the last vertex. Subdivision gives a one-sided bound on a mixed difference. Positive interpolation then forces equality by a rigidity argument that works in any finite number of coordinates. We formalize the triangle formula and the sign examples in Lean using OpenAI’s definitions.

**AI disclosure**

Jacob Sussman directed the project. OpenAI’s ChatGPT contributed substantially to developing and testing the argument, writing the Lean proofs and preparing the manuscript. The formal statements use definitions from OpenAI’s public library. Mechanical checking does not establish priority or replace a reader’s comparison with the original question.

**Relation to prior work**

[OpenAI, Synthetic arithmetic cohomology I](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L9459-L9487) proves the forest case and isolates the cycle term. The source at the pinned commit and the main branch had the same manuscript blob at review. [Artin holomorphy and positive interpolation](https://github.com/openai/math/tree/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Artin-holomorphy-and-positive-interpolation-December-25-2026) supplies background for the interpolation input. Our claim is the ordered trace evaluation and the resulting three-sign examples in that framework.

Searches for synthetic arithmetic cohomology, triangle seams, the forest formula, ordered trace corrections and mixed-difference rigidity in web and paper indexes did not locate a separate prior derivation of the stated arithmetic formula. Public search results for the registries were also checked. Two days separate the source release and this review. Indexing delays, unindexed work and independent solutions are possible. The elementary induction for the abstract lemma could have other formulations. We make no priority claim for it.

## Full verification on both platforms

The sole submission target is [ArithmeticTriangle.full](full/FullChallenge.lean). Review the [solution](full/FullSolution.lean), the [local checks and port instructions](full/README.md) and the [platform requirements](full/Platforms.md). Both the statement and its proof use OpenAI’s original synthetic arithmetic definitions. The claim includes Theorem 1.1 and Corollary 1.2, with the same system hypotheses as the paper.

The old `registry/` and `prove2me/` directories are local regression tests of Lemma 4.3. Do not submit either as a standalone entry for this project. In particular, the existing `registry/comparator.json` selects only the lemma. The full comparison template is [here](full/comparator.json.in).

Before releasing any entry, pin the accepted dependency versions, rerun the whole proof and compare the final public statement with the native target. A server verdict must identify that same statement and its accepted proof. Record the public ID and checked revision only after the service returns them.
