# Cartier moments and a ramification gap for tame cyclic targets

Work over an algebraically closed field of characteristic \(p>0\). Give distinct finite points \(a\) of a line indices \(e_a\ge2\) dividing \(q-1\), where \(q=p^r\). Suppose
\[
 m=\operatorname{lcm}_a e_a,\qquad
 N=\sum_a(1-1/e_a)\in\mathbf Z,\quad N\ge3 .
\]
Use the smooth connected model
\[
 Z:\quad y^m=F(x)=\prod_a(x-a)^{m(1-1/e_a)} .
\]
A nonzero scalar factor on \(F\) is allowed. Set \(s=N-2\). Compute \(q\) polynomials \(B_i\) by separating powers modulo \(q\):
\[
 F(x)^{(q-1)/m}=\sum_{i=0}^{q-1}x^{q-1-i}B_i(x)^q .
\]

## Matching only an initial segment

On a smooth projective connected hyperbolic curve \(Y\) take a nonconstant function \(t\) of degree \(d\) and a regular differential \(h\) with
\[
            \operatorname{div}h=sD,\qquad D=(t)_\infty .
\]
Equivalently \(h,th,\ldots,t^s h\) are regular and generate the canonical line. Require just the following Cartier identities:
\[
 \mathcal C^r(t^i h)=B_i(t)h,\qquad
        0\le i\le q-1-\min_a\frac{q-1}{e_a}.
\]
The differentials with \(i>s\) may have poles. In characteristic two when all indices are three, also require \(t\) to be separating.

Then \(t\) separates and every index above \(a\) is at most \(e_a\). Count precisely the points where equality holds, with weight \(e_a-1\). Write \(R\) for the weighted count divided by \(Nd\), the total different degree.

* Either
\[
          R\le \frac{N-1-\lfloor (N-1)/q\rfloor}{N},
\]
or all \(q\) identities hold and \(R=1\).
* All \(q\) identities hold exactly for the pullbacks of \(x,dx/y\) under a finite étale map \(Y\to Z\), allowing a scalar in \(\mathbf F_q^\times\) on the differential.
* The supremum over all such data on all connected finite étale levels over a given curve, taken as zero if empty, is a common-cover invariant. It exceeds the bound exactly in the class of \(Z\).

More precisely, if \(i\) is the first failing index then the weighted count is at most \(\lfloor ((q-1)s+i)/q\rfloor d\). On hyperelliptic \(Y\) in odd characteristic one may round each weight **up to the next even integer** at a Weierstrass point in this last bound.

## Hyperelliptic targets

Take a squarefree polynomial of even degree \(2g+2\), \(m=2,\ q=p\) odd. Only the powers through \((p-1)/2\) need be matched. The bound is \((g-\lfloor g/p\rfloor)/(g+1)\), and one counts just ramified points over the roots, all simple. If \(g\ge p\), matching Cartier on the first \(p\) elements of the regular system already supplies a map with no ramification count needed.

In characteristic three the genus-two test becomes the [single quadratic differential](one_quadratic_differential_of_a_cartier_fixed_plane_in_characteristic_three.md). In characteristic five write Bolza as
\[
                 y^2=x^6-2x^5+1 .
\]
Then the initial segment asks for **two generating exact forms** \(h,w=th\) with \(w^2/h\) logarithmic, meaning fixed by Cartier as a rational differential. Above the six roots a fraction greater than \(2/3\) forces an étale map. This requires the precise logarithmic condition on the chosen pair.

[Proof](../../Proofs/cartier_and_spin/cartier_moments_and_a_ramification_gap_for_tame_cyclic_targets.md)
