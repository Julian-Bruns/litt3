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
The differentials with \(i>s\) may have poles. Then every index \(r_P\) above a mark \(a\) is at most \(e_a\). Count **all** the index excess above the marks, including partial matches. Put
\[
 R=\frac{1}{Nd}\sum_a\sum_{P\mapsto a}(r_P-1).
\]
Here \(Nd=2g_Y-2+2d\) is the different degree when \(t\) separates. Separation follows from the required segment except possibly in characteristic two with all indices three. No separation hypothesis is needed for the test.

* Either
\[
          R\le \frac{N-1-\lfloor (N-1)/q\rfloor}{N},
\]
or all \(q\) identities hold and \(R=1\).
* All \(q\) identities hold exactly for the pullbacks of \(x,dx/y\) under a finite étale map \(Y\to Z\), allowing a scalar in \(\mathbf F_q^\times\) on the differential.
* The supremum over all such data on all connected finite étale levels over a given curve, taken as zero if empty, is a common-cover invariant. It exceeds the bound exactly in the class of \(Z\).

## Stopping earlier

If the first failing index is \(i\), then already
\[
 \sum_a\ \sum_{\substack{P\mapsto a\\r_P\le e_a}}
        \left\lfloor\frac{i r_P}{q}\right\rfloor
 \ \le\ \left\lfloor\frac{(q-1)s+i}{q}\right\rfloor d .
\]
On a hyperelliptic source in odd characteristic one may round each summand up to an even integer at Weierstrass points. Matching just through \(\max_a (q-1)/e_a\) enforces all the index bounds. From there one can rule out **every** later failure by testing the inequality at most twice, at the next index and at the first remaining increase of the right side.

## Hyperelliptic targets

Take a squarefree polynomial of even degree \(2g+2\), \(m=2,\ q=p\) odd. Only the powers through \((p-1)/2\) need be matched. The bound is \((g-\lfloor g/p\rfloor)/(g+1)\), and one counts just ramified points over the roots, all simple. If \(g\ge p\), matching Cartier on the first \(p\) elements of the regular system already supplies a map with no ramification count needed.

In characteristic three the genus-two test becomes the [single quadratic differential](one_quadratic_differential_of_a_cartier_fixed_plane_in_characteristic_three.md). In characteristic five write Bolza as
\[
                 y^2=x^6-2x^5+1 .
\]
Then the initial segment asks for **two generating exact forms** \(h,w=th\) with \(w^2/h\) logarithmic, meaning fixed by Cartier as a rational differential. Above the six roots a fraction greater than \(2/3\) forces an étale map. This requires the precise logarithmic condition on the chosen pair.

[Proof](../../Proofs/tango/cartier_moments_and_a_ramification_gap_for_tame_cyclic_targets.md)
