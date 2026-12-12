# Proof by recovering a Kummer extension from Cartier values

[Statement](../../Theorems/cartier_and_spin/projective_images_of_generating_cartier_fixed_systems_by_frobenius_descent.md). Semilinearity here means additivity and \(T(a^p b)=aT(b)\). Its prescription is checked by testing relations over \(L^p\). The powers of \(t\) from zero to \(p-1\) are a basis, so \(B\ne0\) since \(T(1)=1\).

## Necessity

In a realization write the forms as \(t_i h\). The map to \(Y\) is separable. Otherwise all \(t_i\) would be \(p\)-th powers on the source and applying Cartier would give \(t_i^{1/p}=t_i\), impossible. By the spanning hypothesis \(\mathcal C(u h)/h\) belongs to \(L\) for every \(u\in L\), giving \(T\).

Write \(z=dt/h\) and expand \(z^{p-1}=\sum_{l=0}^{p-1} t^l a_l^p\) over the \(p\)-th powers on the source. Since \(h=z^{-p}z^{p-1}dt\), Cartier gives \(a_{p-1-j}=T(t^j)\) for the indicated \(j\). Thus \(z^{p-1}=B\). At a point above \(y\) with index \(e\) and different \(d\), the minimum order of the pulled back system is \(d-e w_y\). It must vanish.

If \(p\nmid e\), then \(d=e-1\) and the denominator of \(w_y\) gives \(e\mid p-1\). Otherwise \(d\ge e\), so \(w_y\ge1\). To see equality, first pass only to the normalization \(Y'\) of \(Y\) in \(L(z)\), with index \(m\mid p-1\) at the point in question. The same Cartier calculation in reverse makes every \(t_i\,dt/z\) fixed there. A Cartier-fixed rational differential has at most simple poles by the local Cartier formula. Thus \(m-1-mw_y\ge-1\), proving the claim. This argument also shows the weights are intrinsic, since \(B=(dt/h)^{p-1}\) on this cyclic cover, where the reconstruction works whenever \(T\) exists.

## Sufficiency

On \(Y'\) the tame index is exactly the denominator of \(w_y\), by the Kummer equation. Thus at weights below one the forms generate the regular canonical line, and at weight one their minimum order is \(-1\). They generate \(\omega_{Y'}(S)\) for the reduced divisor \(S\) over weight one. This line has positive degree since the ratios are nonconstant. Apply [realization of a logarithmic canonical line](../quotient_geometry/tame_covers/realizing_logarithmic_canonical_lines_by_finite_separable_pullback.md) to obtain \(X\). All forms stay Cartier fixed by separable naturality. For any prescribed map with \(d=e w_y\) the divisor orders of \(B\) upstairs are multiples of \(p-1\). Adjoining the root is étale and the same calculation of minimum orders proves generation. In the absence of weight one, transitivity of differents forces the map from every realization to \(Y'\) to be étale.

## Prime-field rational normal curve

Its normalization is a genus-zero curve over a finite field, hence has a rational point. The degree \(r-1\) embedding uses the complete system. In prime-field coordinates we may therefore take \(t_i=t^i\). For \(r>p\) the equation \(T(t^p)=t^p\) contradicts \(T(t^p)=t\). For \(r=p\),
\[
              B=\sum_{j=0}^{p-1} t^{p-1+(p-1)j}=(t^p-t)^{p-1}.
\]
This gives the displayed system up to a prime-field scalar. Directly its poles on the line are precisely the rational points, all simple in the generating system, and the minimum order elsewhere is zero. This proves both directions.
