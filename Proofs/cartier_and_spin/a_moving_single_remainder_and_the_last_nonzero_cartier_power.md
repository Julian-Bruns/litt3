# Proof by differentiating a moving logarithmic pole

[Statement](../../Theorems/cartier_and_spin/a_moving_single_remainder_and_the_last_nonzero_cartier_power.md)

## Why the three-rank must vanish

The degree condition is \(3\mid g\). Put \(t=(2g-3)/3\) and write \(X_1\) for the first Frobenius twist. The [adjoint divisor map](../jacobians/sublines_of_the_plane_of_exact_forms_and_frobenius_pencils.md) from \(I_t(B_{1,X})\) to \(X\) is finite. Every line map here is saturated, since a common zero costs three degrees and there is only one. Its geometric fibre at \(P\) is the set of exact classes of remainder \(P\). Thus infinitely many nonempty fibres imply (1).

Only finitely many fibres can contain two different classes by the [pair count](tango_pairs_and_five_term_relations_in_characteristic_three.md). Hence a component dominating \(X\) has normalization purely inseparable over \(X\). On that normalization there is a lift of the map \(P\mapsto K_X(-P)\) through the isogeny
\[
                F_{X/k}^*:\operatorname{Pic}^t X_1\to\operatorname{Pic}^{3t}X .
\]
If the three-rank were positive this isogeny would have a nontrivial étale quotient, since its geometric kernel has size \(3^{f_X}\) by the factorization of multiplication by three. Such a quotient pulls back to a connected étale cover by the Abel map. Indeed after translation, a disconnected pullback would give a lift of the Abel map to a nontrivial intermediate isogeny, hence a section of that isogeny by the universal property of the Jacobian. Connectedness persists after purely inseparable pullback, contradicting the lift. Now the kernel has just one geometric point. A line with the given pullback admits at most one class, since its adjoint map is an isomorphism up to scalar.

## The tensor

For the remainder of the test assume just \(3\mid g\) and \(f_X=0\). The sum of the specified residues is zero in the field. A differential with only these simple poles and residues exists by duality and may be chosen rationally in a generic \(P\) by linear algebra. Cartier preserves the residues and introduces no other poles. The difference between any two choices, or between a choice and its Cartier image, is regular. Thus applying \(\mathcal C^e\) gives the unique fixed form. It equals \(d\log(\alpha_P/dx)\) for the unique rational differential class with divisor \(3D_P+P\), before requiring exactness. Indeed take a cube root of \(K_X(-P)\) in the Picard variety.

Extracting coefficient roots in the Cartier calculation makes \(\lambda\) rational on \(X\times Z\) with \(P=F(z)\). In a local parameter \(w\) on \(X\) one replaces \(\lambda\,dx\) by
\[
                    \lambda\,dx-d\log(dw/dx).
\]
Its only moving pole is the graph \(w=u^q\), where \(u\) is the corresponding local coordinate on \(Z\), with principal part \(dw/(w-u^q)\). There are no extra poles over special parameters. Indeed Cartier fixation gives \(\partial_x^2\lambda=-\lambda^3\), incompatible with a pole along \(X\times\{z_0\}\) since differentiation in \(x\) cannot increase its order. After the local principal part is removed the remainder is regular, by regularity in codimension one on the smooth product.

Differentiation in \(Z\) kills the coordinate correction and the polar term. Thus \(\beta\) is a regular bidifferential, exact in the second variable and exact in the first by \(\partial_x^2 B=0\). Here and below a rational one-form \(a\,dx\) in characteristic three is exact precisely when \(\partial_x^2 a=0\), by expansion over cubes.

For fixed general \(x\), the function \(\lambda(x,-)\) has just one pole on \(Z\), with principal part \(-v^{-q}\) in the translated coordinate \(v\) at \(F^{-1}(x)\). Under
\[
 H^0(Z^{(1)},B_{1,Z})\simeq
             \ker\big(F:H^1(\mathcal O_Z)\to H^1(\mathcal O_Z)\big)
\]
with the Frobenius scalar convention, its differential corresponds up to sign to \([v^{-q/3}]\). Indeed take the local primitive regular at the pole by subtracting the polar cube and take the cube root of the difference of primitives. The simple principal parts \([v^{-1}]\) at general points span by duality. Hence the span of these differentials has dimension \(\operatorname{rank}F^{e-1}=m\) by Cartier duality. Evaluations in the first variable span the dual of the canonical space, proving the rank assertion.

## The identity and the rank gap

Write a representative as \(a\,dx\). Then \(a_x/a=\lambda\) and \(a_{xx}/a=\partial_x\lambda+\lambda^2\). Thus the first equation tests exactness at the generic parameter, which suffices by finiteness of the adjoint divisor map. Differentiating in \(z\) gives \(B_x=\lambda B\). Conversely differentiating the latter in \(x\) gives the first equation since \(B_{xx}=0,\ B\ne0\). Now differentiate \(B_x/B=\lambda\) in \(z\) to get the boxed identity. For general \(z\) the resulting slice in \(x\) is a regular representative of the class with remainder \(F(z)\), by equality of logarithmic derivatives. In the other variable \(B\) vanishes to order at least \(q\) at the moving pole for general \(x\), since the graph is a component of its zero divisor. This gives \(q\le 2g-2\).

Take a minimal expression \(\beta=\sum_{i=1}^m a_i\otimes b_i\). The boxed equation reads
\[
             \sum_{i<j} W(a_i,a_j)\otimes W(b_i,b_j)
                         =\sum_i a_i^3\otimes b_i^3 .
\]
Comparison of ranks gives \(\binom m2\ge m\), hence \(m\ge3\). The last nonzero power of a nilpotent semilinear map has rank at most \(g/e\), by the successive kernel dimensions or by lifting a basis of its image to chains of length \(e\).

For \(m=3\), the three Wronskians on \(X\) span the cubes of the three forms. They give a separable map to a smooth Hermitian plane quartic even if the forms have fixed zeros. Indeed away from the fixed divisor, for the column \(a\) of their coefficients the tangent line is \(A a^{[3]}\) for an invertible matrix \(A\). Thus \(a^{\mathsf t} A a^{[3]}=0\), which is the [Fermat equation after a projectivity](generating_linear_series_closed_under_roots_of_wronskians_are_hermitian_planes.md#the-tangent-lines). At the moving point \(P=F(z)\) a general slice has order one modulo three. Over the same image point all other points would have the same order, since this general fibre is étale and misses the fixed divisor. The remainder is a singleton, so the map has degree one.

If \(e=1\), every point admits a function with just a triple pole by the same principal-part calculation. Two such degree-three pencils can be chosen distinct since each has only finitely many totally ramified points and a purely inseparable degree-three map to a line is impossible. They give a birational image of bidegree \((3,3)\), so \(g\le4\) and \(3\mid g\) forces \(g=3\). If \(g<9\), the only other possibility would be \(g=6,\ e=2,\ m=3\), already excluded. At \(g=3\) the rank inequalities force \(e=1,\ m=3\).

## Hermitian examples

Put \(Q=3^a\). On \(x^{Q+1}+y^{Q+1}+1=0\), for each finite point \(A=(a,b)\) the tangent line cuts out \(Q A+P\) where \(P=(a^{Q^2},b^{Q^2})\). Indeed substitute a line through \(A\) in the equation, using tangency to remove the linear term. The order is at least \(Q\), and the displayed second point lies on both curves. It suffices to take general \(A\). Multiply this tangent section by the \((Q-3)\)-rd power of the line at infinity to get a canonical form. In the affine frame it is
\[
                   (a^Q x+b^Q y+1)\,dx/y^Q .
\]
This is exact since \(y=-(x^Q x+1)/y^Q\) is affine in \(x\) over cubes. Its only remainder is \(P\), which varies. This proves (1).
