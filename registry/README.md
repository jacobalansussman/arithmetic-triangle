# One-sided rigidity for ordered mixed differences

**Local regression test only.** Do not submit this lemma separately. The intended result is the [full arithmetic triangle theorem](../full/README.md).

This local example covers **Lemma 4.3** of [the manuscript](../paper/Arithmetic-Triangle.pdf). [Challenge.lean](Challenge.lean) and [Solution.lean](Solution.lean) have the same statement. The Challenge has one deliberate proof hole, the standard Comparator convention. The Solution supplies the complete argument. Its only import is Mathlib.

## Claim

Let $X$ be any abelian group and $I$ any index set. Take a real function $F$ on $X^I$. A finite list $L$ and a final index $j$ are all distinct. At coordinate $i$ a predicate $A_i$ on $X$ specifies admissible increments. Write $D_i^a F(x)=F(x[i:=x_i+a])-F(x)$.

For each listed $i$ (including $j$) and each $p\in X$, there must be admissible $u_n$ such that $F(x[i:=p+u_n])\to0$ for every fixed background $x$. For $j$ also require admissible $v_n$ with the corresponding limit at $p-v_n$. The sequences may depend on $i,p$. They work for every fixed choice of the other coordinates. No rate or joint continuity is required.

Start with $F$, and for each pair $(i,a)$ in a list of steps replace the current function by its difference $D_i^a$. The projection of the steps onto their indices must be exactly $L$. Suppose every resulting function $H$ satisfies $H(x[j:=x_j+b])\le H(x)$ at every base $x$ and for every admissible $b$ at $j$. Then $F$ vanishes everywhere.

## Proof

If $L$ is empty, forward and backward shifts on $j$ squeeze the value between two limits of zero. Otherwise take a fixed forward difference on the first coordinate. The boundary limits for the remaining indices survive because updates on distinct coordinates commute. Apply induction to make the first difference zero for every admissible step. The forward limit on the first coordinate now forces the function itself to be zero.

The order of the quantifiers is important. A sign bound only at the origin fails already for $F(x,y,z)=-(xyz)^2$. For positive increments the mixed difference at the origin is nonpositive, while unit increments at $(0,0,-1)$ give $1$.

## Local checks

Use the pinned toolchain and manifest. Build the two modules separately. Each intentionally declares the same name.

~~~bash
lake exe cache get Mathlib.Analysis.SpecificLimits.Basic
lake build Challenge Solution
lake env leanchecker -v Solution
lake comparator --config=comparator.json
~~~

The [recorded local check](../checks/registry.txt) used the pinned Lean 4.37.0 and Mathlib sources, direct compilation, kernel replay and an axiom inspection. No hosted Comparator verdict or external review is claimed.

## Scope

The [arithmetic application](../arithmetic/README.md) is a separate development at Lean 4.34.1. It proves the analytic and geometric ingredients needed to apply the three-coordinate case. Its imports include OpenAI's library. Palomar's restricted statement dependencies preclude importing those types directly. The comparator file here tests only the displayed abstract lemma. This result alone establishes no arithmetic formula.

Prepared under the direction of Jacob Sussman with substantial research, formalization and writing assistance from ChatGPT.
