# Proof by removing a line from the appropriate end

[Statement](../../Theorems/sections/line_flags_with_bounded_degrees_on_finite_etale_covers.md)

Centre degrees at \(t\), subtracting \(t\) times the rank and dividing by \(b\) after the usual normalization. In the semistable case take \(t=\mu(E)\) and choose nonnegative rational \(\alpha,\beta\) just below \(\alpha_r,\beta_r\), within \(\epsilon\). In the general criterion take \(\alpha=\beta=0\). We seek degrees in \((\alpha-1,1-\beta)\).

Refine the [Harder–Narasimhan filtration, preserved under étale pullback](slopes_and_subbundles_of_frobenius_algebra_representations_are_universal.md#separable-descent-facts). Our invariant for each semistable piece of rank \(s\) and centred degree \(d\) is
\[
                    s\alpha-1<d<1-s\beta .
\]
It holds initially by the two sums in the general criterion, or by \(d=0\) in the semistable case. At rank one this is the conclusion.

## Removing a line from either end

A semistable piece of rank \(s>1\) acquires a subline of degree
\[
                   l=d/s-(1-1/s)-\delta
\]
for arbitrarily small positive rational \(\delta\). Indeed choose a line \(L\) of this degree on a level clearing denominators. The actual normalized slope of \(E\otimes L^{-1}\) is \(b(1-1/s+\delta)\), so [uniform generation](changing_the_base_while_preserving_a_finite_etale_action.md) applies. A general section is nowhere zero since vanishing at a moving point has codimension at least \(s-1>0\).

For small \(\delta\) this line is in the required interval. Each Harder–Narasimhan piece of the quotient has slope at least \(d/s\), and the **total excess** above that slope is \(1-1/s+\delta\). Thus a new piece of rank \(j<s\) has degree between
\[
           jd/s \quad\text{and}\quad jd/s+1-1/s+\delta .
\]
The lower bound preserves the invariant automatically. The upper one does so for all \(j\le s-1\) if \(d<1/(s-1)-s\beta\). Dually one may remove a last quotient line if \(d>s\alpha-1/(s-1)\), by swapping \(\alpha,\beta\) and negating \(d\).

## Why a choice is always possible

The two ranges overlap whenever \(s(s-1)(\alpha+\beta)<2\). This handles the general criterion and all ranks \(2\le s\le r-2\). In the semistable case always start with a subline since \(d=0\) and \(\beta<1/(r(r-1))\). The only later piece not covered by the overlap test has rank \(r-1>1\). It must be the entire first quotient of a rank-\(r\) bundle, of degree \((r-1)/r+\delta\). Remove a last line since \(\alpha<1/r\). This proves the claimed width.

The finitely many strict margins needed at a round are uniform. On a fixed current level the possible centred degrees in the invariant have bounded denominators for bounded denominators of \(t\). Choose \(\delta\) small enough for all of them, then one degree increase clearing all line degrees and one uniform generation step. There are fewer rounds than the rank bound. These steps are available on all prescribed intermediate curves by the same base-change theorem.

For jets of the first line, first separate the marks. Increase degree until their total length, keeping one lift per mark and dividing by the level degree, is less than \(b\delta\). Apply interpolation and generation to \(E\otimes L^{-1}\) twisted down by the marked divisor. This realizes the chosen local generators on every sheet and gives arbitrary variation away from those fibres. The same dimension argument produces a subbundle.
