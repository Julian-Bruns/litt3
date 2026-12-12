# Proof by concentrating both differents over a single value

[Statement](../../Theorems/quotient_geometry/common_sources_with_equal_differents_and_first_frobenius_matching_in_characteristic_three.md). Write \(D_f\) for the different divisor of a separable finite map \(f\). In a square over the line with \(f:X'\to\mathbf P^1\), \(g:Y'\to\mathbf P^1\) and projections \(a',b'\) from any component of the normalized fibre product, transitivity gives
\[
 D_{a'}+a'^*D_f=D_{b'}+b'^*D_g .
\]
If both differents downstairs are the same rational multiple of the respective pole divisors, the pulled-back terms agree. This proves equality even after composing the projections with étale maps to the original endpoints. All projections are separable by separability over the line.

## Putting the primitive's poles at the zeros

By [Raynaud's theorem](https://doi.org/10.1023/A:1001840726893), take a connected finite étale level with a nonzero exact regular differential \(\omega\), using nonordinarity. Write \(D=\operatorname{div}\omega\). We will allow a further étale cover of degree divisible by \(p\). We keep the notation for the pullbacks of \(\omega,D\).

Such a further cover always exists. First obtain positive \(p\)-rank if necessary. On the first Frobenius twist choose an order-\(\ell\) line bundle, for a large prime \(\ell\ne p\), with every nontrivial power off the [Raynaud theta divisor](../../Definitions/theta_cartier.md). Indeed that divisor contains \(O(\ell^{2g-2})\) points of the \(\ell\)-torsion, by intersecting it with \(g-1\) general pullbacks under \([\ell]\) of very ample sections through the origin. Their common base locus is finite and \([\ell]^*\) multiplies divisor classes numerically by \(\ell^2\). Avoiding all powers therefore removes \(O(\ell^{2g-1})\) of \(\ell^{2g}\) points. On the associated cyclic étale cover, Frobenius is bijective on the sum of the nontrivial character spaces in \(H^1(\mathcal O)\), by tensoring the defining exact sequence of the Raynaud bundle with those powers. This sum has dimension \((\ell-1)(g-1)>0\). Positive \(p\)-rank gives a connected étale cyclic cover of degree \(p\) by Artin–Schreier theory.

Locally \(\omega\) admits regular primitives. Indeed the negative part of a rational primitive is a \(p\)-th power locally. We seek a rational primitive \(f\) with poles bounded by \(pD\). The obstruction is in \(H^1(\mathcal O(D))\). More generally prescribe at each point of \(D\) any finite sum of polar terms of orders divisible by \(p\) **above** the bound \(pD\), in chosen parameters. Add these to the local primitives. On overlaps the differences have unique \(p\)-th roots and these roots form a cocycle in \(\mathcal O(D)\), taking opens small enough that each marked point lies in just one. Vanishing of the class allows correction by \(p\)-th powers of local sections of \(\mathcal O(D)\) to glue the primitives.

This obstruction pulls back to zero under the further cover above. Indeed \(\mathcal O(D)\simeq\omega_{X'}\) by the chosen differential, and pullback on \(H^1\) of the canonical line is dual to trace on constants, zero in degree divisible by \(p\). Prescribed polar data pull back unchanged in the pulled-back parameters.

For \(m>1\) prescribe poles of exact order \(mpD\). For \(m=1\), once the bound is obtained we may add the \(p\)-th power of a general global section of \(\mathcal O(D)\). Basepoint freeness of the canonical line ensures exact pole orders at all points of \(D\). Thus
\[
 (f)_\infty=mpD,\qquad D_f=\operatorname{div}(df)+2(f)_\infty=(1+2mp)D .
\]
Applying this on both sides proves the first part.

## Simple zeros in characteristic three

We use a rank-two observation on a smooth projective curve \(T\) of genus \(g\ge2\). Let \(B\) be stable of rank two and determinant \(\omega_T\). Suppose a set of degree-zero twists with nonzero sections of \(B\otimes L\) is dense in a divisor in \(\operatorname{Pic}^0(T)\).

* The sections from these twists span rank two generically. Otherwise one saturated line \(A\subset B\) accounts for all sections, putting the twists in a translate of an effective locus of dimension at most \(\deg A\le g-2\).
* For every fixed \(P\), there is such a section nonzero in the fibre at \(P\). In fact the locus with \(H^0(B\otimes L(-P))\ne0\) has dimension at most \(g-2\).

For the latter claim saturate \(L^{-1}(P)\to B\) to a line \(A\) of degree \(1\le d\le g-2\). The dimension of the family of these subbundles at \(A\) is bounded by the tangent dimension
\[
 h^0(\omega_T A^{-2})=g-1-2d+h^0(A^2).
\]
Here first-order changes are graphs of maps to \(B/A\). If \(h^0(A^2)\le d\), add at most \(d-1\) parameters for the residual effective divisor of the inclusion to get the bound. Otherwise Clifford's theorem and its equality case force \(T\) hyperelliptic and \(A^2\) the \(d\)-th power of its hyperelliptic pencil. This gives only finitely many possibilities for the line bundle \(A\), so the twists themselves vary in dimension at most \(d-1\).

Apply this to \(T=X^{(1)}\) and the [stable bundle of locally exact differentials](../../Definitions/theta_cartier.md). The determinant is canonical by the alternating pairing \((u,v)\mapsto\operatorname{Cartier}(u\,dv)\) on functions modulo cubes, perfect in a parameter by the basis \(t,t^2\). The density hypothesis holds for prime-to-three torsion on a component of Raynaud's divisor by Raynaud and Anderson–Indik, as in [Yang, Proposition 2.3 and proof of Theorem 2.4](https://www.kurims.kyoto-u.ac.jp/preprint/file/RIMS1844.pdf).

Take finitely many sections giving generic rank two and at least rank one everywhere, by adding sections at the finitely many remaining points. Trivialize their twists together by a connected prime-to-three abelian étale cover, and take the corresponding cover of \(X\) by untwisting. The exact-differential bundle commutes with étale pullback. A general linear combination on the cover is nowhere zero as a bundle section. Vanishing would impose two conditions at a variable point or at least one at a point of a fixed finite set. In a local parameter a primitive modulo cubes has the form \(a^3 t+b^3 t^2\). Nonvanishing in the bundle means that \(a,b\) do not both vanish, so the exact differential has order zero or one. This proves the simple-zero assertion.

## Matching the cubic algebras

Use this differential on each side. At each simple zero normalize a parameter \(t\) so that the quadratic term of a local primitive is \(t^2\). Prescribe the term \(t^{-6}\) in the pole construction, using \(D\) reduced. After the further étale cover we have
\[
 f(t)=t^{-6}+c t^{-3}+c_0+t^2+O(t^3)
\]
at all poles, and the analogous formula for \(g(s)\). On the common source over infinity, \(t,s\) have the same valuation. Write \(v(t)=v(s)=1\) by rescaling the valuation. Equality of the two functions gives \(v((s/t)^6-1)\ge3\), hence \(s/t\equiv\epsilon\) modulo terms of valuation at least one, for a sign \(\epsilon\).

Let \(\partial\) be differentiation with respect to \(t\) in the completed source field. Then
\[
 \partial s=f'(t)/g'(s),\qquad
 \partial^2s=\frac{f''(t)-g''(s)(\partial s)^2}{g'(s)} .
\]
Since the first derivatives start with \(-t,-s\), the first expression equals \(\epsilon\) up to valuation at least one. The second derivatives both have constant \(-1\), so the second expression is integral as well. Write \(s=a_0^3+a_1^3 t+a_2^3 t^2\) in the completed field, possible by separability. Both derivatives and \(s\) being integral implies all \(a_i\) are integral by triangular substitution. Interchanging \(s,t\) proves equality of the algebras. Away from the poles the projections are étale. The algebra condition is unchanged on composing with the étale endpoint maps.

## Remaining local extensions

In the completed field at a pole of \(f\), take \(w^2=f\) with leading term \(t^{-3}\). The extension over \(k((1/w))\) has degree three and
\[
 w=t^{-3}+b+d t^3-t^5+O(t^6).
\]
It is the Artin–Schreier extension with class \(w^4+B w^2+Cw\) for some \(B,C\). To check this, reduce negative powers of \(t\) modulo \(z^3-z\). In \(w^4=w^3 w\), the terms \(t^{-12}\) and \(-t^{-4}\) cancel after reduction. The remaining polar terms reduce to orders at most two. The reduced \(w^2\) has leading order two and \(w\) order one, so choose \(B,C\) successively to cancel them. The regular part is Artin–Schreier over the complete ring with algebraically closed residue field. Downstairs the class is nonzero by order four, proving the description.

On the joint normalization use the same \(w\) on both sides, changing the sign of \(s\) if needed. The completed compositum over either field is obtained by adjoining a root for the **difference** of the two classes. Its leading quartic cancels. A nonzero quadratic term gives reduced pole order two over either field, and a nonzero linear term alone gives order one. If both vanish the extension is trivial. This gives exactly the asserted possibilities.
