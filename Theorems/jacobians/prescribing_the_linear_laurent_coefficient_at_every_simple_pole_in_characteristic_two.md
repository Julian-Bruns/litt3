# Prescribing the linear Laurent coefficient at every simple pole in characteristic two

Let \(X\) be smooth projective connected of genus \(g\ge2\) over an algebraically closed field of characteristic two. Let \(\theta=F_*\mathcal O/\mathcal O\) be the canonical theta characteristic. Take a line \(L\) with \(0<\deg L<g-1\) and \(B^2=\theta L\). Assume \(X\) has positive two-rank, \(L\) separates all subschemes of length four, and \(\theta B^{-1}\) and \(\theta L^{-1}\) are effective.

One can choose \(w\in H^0(X,L)\) **on this very curve** with simple zero divisor \(D\) having the following property. In \(F^2_*\mathcal O(D)\) take the rank-four bundle
\[
        E_w=\{j:\ d(w\sqrt{dj})|_D=0\}.
\]
Here \(\sqrt{dj}\) is a meromorphic section of \(\theta\), and the differential of \(w\sqrt{dj}\) uses square frames of \(B^2\). Then \(E_w\) admits a filtration by positive lines after a finite étale cover. Such sections \(w\) include the reduced-divisor part of a hypersurface of degree \(g-1-\deg L\) in the given linear system.

In particular, at each point of \(D\) one may prescribe the value of \(d(w\sqrt{dj})\) in \(K B^2\) independently. There is a rational function \(j\) realizing the values on every sheet of a further connected finite étale cover, with no poles outside \(D\) and a simple pole at every point of \(D\). The leading coefficients can avoid any given finite sets. This works also after any intervening étale change, for new data on that level.

## Odd roots of the canonical theta characteristic

If \(L^m=\theta\) for odd \(m\ge3\), take \(B=L^{(m+1)/2}\). At a zero use a parameter with \(w^{2m}=z^{2m}dz\). The condition is then precisely the prescription of \(c\) in
\[
                      j=a/z+b+c z+O(z^2).
\]
It leaves \(a\) free to avoid finitely many values. The choice of the divisor is part of the theorem. If the choice of \(w\) can be postponed to a higher level, [affine Frobenius coordinates](../cartier_and_spin/affine_frobenius_coordinates_of_arbitrary_level_from_a_tango_structure.md) and [interpolation in power frames](../cartier_and_spin/prescribing_nonconstant_jets_in_power_frames_on_an_etale_level.md) give more coefficients.

[Proof](../../Proofs/jacobians/prescribing_the_linear_laurent_coefficient_at_every_simple_pole_in_characteristic_two.md)
