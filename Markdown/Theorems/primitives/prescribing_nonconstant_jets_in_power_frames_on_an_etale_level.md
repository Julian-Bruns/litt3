# Prescribing nonconstant jets in power frames on an étale level

Let \(X\) be smooth projective connected of genus \(g\ge2\) over an algebraically closed field of characteristic \(p>0\). Take a positive line \(U\), an integer \(n\ge1\) and a \(p\)-power \(P>n\). At the points of a reduced divisor \(D\) fix local parameters and local frames of \(U\). Suppose
\[
              \big(n-\lfloor n/p\rfloor\big)\deg D\le g-1 .
\]
Then in the induced frames of \(U^P\) one can prescribe **all coefficients of orders one through \(n\)** of a section, simultaneously on every sheet of a connected finite étale cover. The same holds for any initial affine translates of the coefficient lists. The constant terms can additionally be prescribed over any subset of fewer than \(\deg U\) of these points, and can avoid any finite sets at all remaining points.

## Separate bounds by valuation

More generally write \(P=p^a\). For each \(0\le i<a\) one may take all orders \(p^i j<P\) with \(1\le j\le n_i<P/p^i\) prime to \(p\), allowing \(n_i=0\). Put \(b=g-1\) and \(d_i=\deg(U^{P/p^{i+1}})\). It suffices that
\[
       (n_i-\lfloor n_i/p\rfloor)\deg D
             < b+\min\{(p-1)d_i,\ d_i+(p-2)b/p\}\qquad(0\le i<a).
\]
The kernel in \(F^a_*U^P\) of the specified nonconstant coefficient functionals admits a filtration by positive lines after finite étale pullback.

The use of power frames matters. In particular this gives no interpolation of arbitrary values at all points of \(D\) when \(\deg D\ge\deg U\).

[Proof](../../Proofs/primitives/prescribing_nonconstant_jets_in_power_frames_on_an_etale_level.md)
