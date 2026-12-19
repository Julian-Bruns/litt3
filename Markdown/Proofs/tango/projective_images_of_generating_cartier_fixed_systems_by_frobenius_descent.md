# Proof by recovering a Kummer extension from Cartier values

[Statement](../../Theorems/tango/projective_images_of_generating_cartier_fixed_systems_by_frobenius_descent.md). Semilinearity here means additivity and \(T(a^p b)=aT(b)\). Its prescription is checked by testing relations over \(L^p\). The powers of \(t\) from zero to \(p-1\) are a basis, so \(B\ne0\) since \(T(1)=1\).

## Necessity

In a realization write the forms as \(t_i h\). The map to \(Y\) is separable. Otherwise all \(t_i\) would be \(p\)-th powers on the source and applying Cartier would give \(t_i^{1/p}=t_i\), impossible. By the spanning hypothesis \(\mathcal C(u h)/h\) belongs to \(L\) for every \(u\in L\), giving \(T\).

Write \(z=dt/h\) and expand \(z^{p-1}=\sum_{l=0}^{p-1} t^l a_l^p\) over the \(p\)-th powers on the source. Since \(h=z^{-p}z^{p-1}dt\), Cartier gives \(a_{p-1-j}=T(t^j)\) for the indicated \(j\). Thus \(z^{p-1}=B\). At a point above \(y\) with index \(e\) and different \(d\), the minimum order of the pulled back system is \(d-e w_y\). It must vanish.

## The intermediate curve

Conversely suppose \(T\) exists and adjoin \(z^{p-1}=B\), giving \(Y'\). The calculation in reverse makes all \(t_i\,dt/z\) Cartier fixed. Above \(y\) the tame index \(m\) is exactly the denominator of \(w_y\) by the Kummer equation. Their minimum order is \(m-1-mw_y\). It is at least \(-1\), since a Cartier-fixed rational form has at most simple poles. A positive minimum can never be removed by separable pullback. Thus the only possibilities for a realization are \(0,-1\), exactly the stated weights. The weights are intrinsic since the construction recovers the fixed system up to a prime-field scalar.

For these weights the forms generate \(\omega_{Y'}(S)\). Its degree is positive by the nonconstant ratios. On any further curve the forms generate the canonical line precisely when differentiation identifies the pullback of this logarithmic line with that line. Such maps exist by [logarithmic realization](realizing_logarithmic_canonical_lines_by_finite_separable_pullback.md). For any prescribed \(f\) with \(d=e w_y\), the orders of \(f^*B\) are multiples of \(p-1\). Thus adjoining its root is étale, and the same minimum-order formula proves generation.

## Prime-field rational normal curve

Its normalization is a genus-zero curve over a finite field, hence has a rational point. The degree \(r-1\) embedding uses the complete system. In prime-field coordinates we may therefore take \(t_i=t^i\). For \(r>p\) the equation \(T(t^p)=t^p\) contradicts \(T(t^p)=t\). For \(r=p\),
\[
              B=\sum_{j=0}^{p-1} t^{p-1+(p-1)j}=(t^p-t)^{p-1}.
\]
This gives the displayed system up to a prime-field scalar. Directly its poles on the line are precisely the rational points, all simple in the generating system, and the minimum order elsewhere is zero. Every index over a pole must be wild, giving \(p\mid\deg t\). The log canonical degree on the line is \(p-1\). For \(p=2,3\) use \(p-1\mid p+1\) in the realization bound. Otherwise use \(\gcd(p-1,(p+1)-2)=p-1\).
