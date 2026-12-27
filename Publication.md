# Publication guide

Prepared 27 December 2026. The manuscript and the two registry targets have different scopes. No identifier or acceptance is claimed here.

## Hexagon

[Contributor instructions](https://hexagonmath.org/about)

Use the single file [main.tex](paper/main.tex) or its [source archive](paper/Hexagon-source.zip). The archive has a single root file and requires no external bibliography, figures, shell commands, proofs or auxiliary files. Run pdfLaTeX three times. The [PDF](paper/Arithmetic-Triangle.pdf) is the reading copy. The author should confirm the ORCID, contributor information and distribution license in Hexagon before deposit.

**Title**

The triangle term in synthetic arithmetic Riemann–Roch

**Contributor**

Jacob A. Sussman

**Suggested primary subject**

Number theory (math.NT). Suggested secondary subject is classical analysis (math.CA).

**Abstract**

For a divisor on three axes, the forest formula of synthetic arithmetic cohomology leaves a correction independent of the unary poles. We compute it as the negative real trace of an ordered product of three Fourier matrices, summed with multiplicity over the Artin zeros. Even when the adjusted widths vanish and all three energies have the same prescribed positive value, the Euler characteristic can be positive, negative or zero. We compare a restriction along two edges with a pin on the last vertex. Subdivision gives a one-sided bound on a mixed difference. Positive interpolation then forces equality by a rigidity argument that works in any finite number of coordinates. We formalize the triangle formula and the sign examples in Lean using OpenAI’s definitions.

**AI disclosure**

Jacob A. Sussman directed the project. OpenAI’s ChatGPT contributed substantially to developing and testing the argument, writing the Lean proofs and preparing the manuscript. The formal statements use definitions from OpenAI’s public library. Mechanical checking does not establish priority or replace a reader’s comparison with the original question.

**Relation to prior work**

[OpenAI, Synthetic arithmetic cohomology I](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L9459-L9487) proves the forest case and isolates the cycle term. The source at the pinned commit and the main branch had the same manuscript blob at review. [Artin holomorphy and positive interpolation](https://github.com/openai/math/tree/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Artin-holomorphy-and-positive-interpolation-December-25-2026) supplies background for the interpolation input. Our claim is the ordered trace evaluation and the resulting three-sign examples in that framework.

Searches for synthetic arithmetic cohomology, triangle seams, the forest formula, ordered trace corrections and mixed-difference rigidity in web and paper indexes did not locate a separate prior derivation of the stated arithmetic formula. Public search results for the registries were also checked. Two days separate the source release and this review. Indexing delays, unindexed work and independent solutions are possible. The elementary induction for the abstract lemma could have other formulations. We make no priority claim for it.

## Palomar

[Submission page](https://submit.palomar-registry.org/) · [Policy](https://github.com/PalomarRegistry/PalomarPolicy/blob/main/CONTRIBUTING.md) · [Toolchains](https://github.com/PalomarRegistry/PalomarSubmission/blob/main/toolchains.json)

The template [formalization.yaml.example](registry/formalization.yaml.example) passed the v0.4 schema check. Its proposed Apache-2.0 license is pending author selection. There is no license grant for new work in this snapshot. To finalize the project after a choice, include the full chosen license at the repository root, match its SPDX identifier in the template, and save it as `registry/formalization.yaml`. The upstream license applies to upstream material.

The entry title is **One-sided rigidity for ordered mixed differences**. Use the full public commit hash, the project directory `registry`, the repository-relative configuration `registry/comparator.json`, and the formalization metadata for that directory. The statement is `Triangle.rigidity` (Lemma 4.3). Confirm the repository license and that the metadata names the same SPDX identifier. A maintainer completes GitHub authentication and the author declaration. Review the automated report before final registration.

The Challenge dependency rule excludes OpenAI's project modules. The minimum listed version at preparation was 4.35.0-rc2. The arithmetic checkout is 4.34.1. Simply changing its toolchain string or moving the arithmetic assumptions into an opaque definition would not resolve these issues. Keep the larger result linked as independent evidence. The registry guide gives the local test commands.

## Prove2Me

[Proof format](https://prove2.me/references/prove.md) · [Project guidance](https://prove2.me/references/upload_full_project.md)

Use [theorem.json](prove2me/theorem.json) and [solution.lean](prove2me/solution.lean) for the same abstract lemma, with the environment given in the JSON. Search for an existing matching target before creating one. Check that the service still lists that environment. The target name, imports, statement and proof are prepared separately. Record a verification ID only after a passing server verdict.

The complete arithmetic proof depends on the pinned OpenAI library, including 1,082 Lean source files in the transitive import set. A full platform import would require a compatible environment, a port of the participating dependencies and separate verification on the service. The uploaded lemma alone would not certify Theorem 1.1 or Corollary 1.2.
