# Full arithmetic triangle verification

[Read the statement](FullChallenge.lean) · [Read the proof](FullSolution.lean) · [Local results](native-checks.txt) · [Platform requirements](Platforms.md) · [Paper](../paper/Arithmetic-Triangle.pdf)

The single intended target on both services is **`ArithmeticTriangle.full`**. It combines Theorem 1.1 and Corollary 1.2. Local Lean checks passed at the original version. Neither service has issued a verdict. The earlier mixed-difference lemma is retained as a regression test only.

## What a reviewer should check

The statement uses two imports from the pinned OpenAI library. It defines the common-level condition, summand and equal-energy tests locally, with no project-specific predicate in the statement. The three forward edges are $x=p_{01}$, $y=p_{12}$, $z=p_{02}$. At every common level the correction is

$$
T=\sum_\rho\sum_t m_\rho(t)\,\operatorname{Re}\operatorname{tr}
\bigl(A_z(\rho,t)^* (A_y(\rho,t) A_x(\rho,t))\bigr).
$$

For every three-axis divisor with signed seams and adjusted widths $w_i$, the conclusion is

$$
\chi=\lambda\bigl(w_0w_1w_2-E(x)w_2-E(y)w_0-E(z)w_1-T\bigr).
$$

The theorem proves a common level exists and establishes equality of the sums at any two such levels, including at scale zero. It asserts absolute summability in the ordinate for each representation. The outer sum is finite. When $\lambda>0$, for **each** $E>0$ it supplies negative, zero and positive examples with vanishing widths and three compact nonnegative forward seams of energy $E$.

The result applies to every diagram satisfying OpenAI's `Synthetic.Stat R l` and specializes to every normalized `Synthetic.System W 1 (Fin 3)`. These are inputs. The separate existence of such systems and the exploratory extensions in the notes are outside this target.

## Proof and verification

The proof calls the [arithmetic trace theorem](../arithmetic/Arithmetic.lean), [common-level construction](../arithmetic/Divisor.lean) and [sign witnesses](../arithmetic/Examples.lean). It also proves the convergence clause directly. With $u=x*y$, the weighted summand is half the difference of the squared Fourier norms of $u+z$, $u$ and $z$, with the same multiplicity in each term. The three series are summable by the packet estimates. Polarization and the ordered convolution identity give the claim. In particular, a divergent series assigned Lean's default sum cannot satisfy this statement.

Use the [pinned build instructions](../arithmetic/README.md) and append `--full` to the last command. With the upstream imports already built and `PROJECT` pointing to this repository's `arithmetic` directory, run the following from the pinned OpenAI Lean checkout.

~~~bash
lake env bash "$PROJECT/verify.sh" --full
~~~

This first checks the 28 supporting modules. [verify.sh](verify.sh) then compiles the statement and solution separately, replays the solution with `leanchecker` and checks the axiom report. The statement has one intentional `sorry` for comparison. The solution imports no challenge. [Compare.lean](Compare.lean) reads a copy of the statement with only the theorem name changed so it can load both types in one environment. It compares universe parameters and the elaborated expressions up to bound variable names. A second check uses the Prove2Me root format. The [transcript](native-checks.txt) records these local results, with a temporary directory removed from the log.

The only reported axioms are `propext`, `Classical.choice` and `Quot.sound`. Replay is against compiled imports. These checks do not run Palomar's sandbox, certify the meaning of external definitions or upload anything.

## Reproduce the dependency census

[Prove2Me's project guide](https://prove2.me/references/upload_full_project.md) describes two extraction stages. [census.py](census.py) adapts the [Stage 1 extractor](https://prove2.me/scripts/extract_decl_graph.lean) to the project modules and the upstream OAI namespace. It checks the script digest before use. To include that step, save the cited script separately and run the following from the pinned upstream checkout with the same `PROJECT` setting.

~~~bash
TRIANGLE_EXTRACTOR=/absolute/path/to/extract_decl_graph.lean \
  lake env bash "$PROJECT/verify.sh" --full
~~~

The [census](census.json) follows both type and value dependencies, including constructor edges, before dropping rows with no source position. It reports records with source locations. Multiple records may belong to the same declaration command. The totals are neither upload counts nor lower bounds.

| Native dependency traversal | OpenAI records | OpenAI modules | Local records | Local modules |
| --- | ---: | ---: | ---: | ---: |
| Start at the theorem type and follow all dependencies | 23,101 | 924 | 0 | 0 |
| Start at the complete proof | 25,205 | 1,026 | 183 | 29 |
| Also start at all 922 instances, as requested by the guide | 26,221 | 1,060 | 183 | 29 |

For a separate estimate of the work needed to restate the problem, we stop at theorem and opaque bodies. The [source range inventory](definition-spans.tsv) covers 1,745 distinct lines of other declarations in 90 upstream files. It omits theorem proofs and surrounding context that may be necessary to compile. It identifies definitions for review. A standalone formulation could have a different size.

The [Stage 2 extractor](https://prove2.me/scripts/extract_sketch_info.lean) was run on the root only. Its SHA-256 was `e0a9164a476c61b6da70592e3c7e8f4267910ac3d433d9fd13e6ccca7b7e801b`. The saved [declaration range](native-root/root.jsonl) is in UTF-8 byte offsets for this exact proof. [root_draft.py](root_draft.py) separates the statement and proof using those offsets. [verify_root.sh](verify_root.sh) regenerates and tests the [target](native-root/theorem.json.in) and [answer](native-root/solution.lean.in). They retain native imports and the original Mathlib pin. They are local examples pending a supported environment and dependency deployment. Re-extract all source positions after porting.
