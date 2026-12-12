# Proof by pulling back the tame root

[Statement](../../../Theorems/quotient_geometry/local_actions/only_finitely_many_supersingular_genus_two_partners_with_a_core_in_characteristic_two.md)

The two atlas degrees coincide by Riemann–Hurwitz. A positive-genus coarse target gives degree at most three unless both maps are isomorphisms. Indeed an elliptic target requires branching, with normalized different at least \(2/3\). On a rational target each wild value contributes at least one, each tame value at least \(2/3\). With three or more values the smallest positive excess over two is at least \(2/15\), by increasing a tame index three to five. Thus the degree is at most fifteen there.

On either \(S_c\) the differential \(dx\) has divisor \(2O\) at infinity, and the basis \(dx,x\,dx\) has Cartier images \(0,dx\). In particular there is no nonzero regular Cartier-fixed form, the only exact line is \(k\,dx\), and the Jacobian has no nonzero geometric two-torsion. Two wild values are impossible since pulling back a logarithmic differential with simple poles there would give a regular Cartier-fixed form. A single branch value must be wild. Putting it at infinity, the differential of the coarse coordinate is regular, since Riemann–Hurwitz forces the local different to exceed twice the index.

Take a connected component of the fibre product over the orbifold. It is smooth projective connected and finite étale over both endpoints, with the same coarse coordinate. In the single-value case the regular exact derivatives just found force equal inverse images of \(O\), impossible by the [marked cubic coefficient](../../../Theorems/cartier_and_spin/a_secondary_class_of_exact_forms_and_the_cubic_coefficient_in_characteristic_two.md). Thus by the [two-branch bound](../../../Theorems/quotient_geometry/local_actions/two_branch_genus_two_atlases_in_characteristic_two.md) only its two exceptional forms need examination.

## The wild fibre

Write \(J\) for the coarse coordinate with tame zero and wild pole, \(R,W\) for the respective reduced fibres, \(m,e\) for their indices, \(a=\deg W\), \(r=\deg R\). For \(M\) the wild different minus \(e\),
\[
        \operatorname{div}J=mR-eW,\qquad
        \operatorname{div}(dJ/J)=MW-R,\qquad
        mM-e=2m/a .
\]
It follows that \((2m/a)W\sim 2mO\).

### One point and \(m=3,5\)

For \(W=P\) we get \(m(P-O)\sim0\). On \(S_c\) with \(c\ne0\) this forces \(P=O\). Indeed three is a gap at \(O\), and a function of pole order five is, up to scale, \(y\) plus a quadratic in \(x\). Its norm down to the \(x\)-line has cubic coefficient \(c\), which a fifth power of a linear polynomial cannot have.

On this endpoint \(R\sim rO\), hence \(J=H^m\) with \(H\) rational. The differential \(dH=H\,dJ/J\) has divisor \(2O\), so is proportional to \(dx\). If the wild point on \(S_0\) is \(O\) as well, the marked obstruction applies. Otherwise \(m=5\), and \(J\) is not a fifth power there since \(R-rP\sim2P-2O\) is nontrivial.

On the actual common source above, \(H\) thus defines a map to the connected étale cyclic degree-five cover \(C=S_0(\sqrt[5]J)\), étale since the divisor of \(J\) is divisible by five. The map to \(C\) is finite étale by the tower law. Take a connected component of the fibre product of this map with its translate by a generator of the deck group of \(C/S_0\). Its two projections followed by the maps to \(S_c\) give two étale legs for which the derivatives of \(H\) differ by a primitive fifth root. Their zero sets agree, so the marked cubic coefficient on this self-span forces that root to have cube one, impossible.

### Three points and \(e=5gq,\ m=3g\)

Work only on \(S_0\), with \(g=1\) or \(3\) and \(q>2\). We have \(gW\sim 3gO\) by absence of two-torsion. Adjoin \(H^m=J\) on a connected component \(T\). This auxiliary cover of \(S_0\) is tamely ramified of index three over \(W\) and unramified elsewhere. On \(T\) put
\[
                 \Omega=dH=H\,dJ/J,\qquad t^2=\Omega/dx .
\]
The square root exists since both forms are exact. Then \(t^m\) belongs to \(k(S_0)\) since its square does and the extension is separable. Its divisor downstairs is \(gW-3gO\), using \(\Omega^m=J(dJ/J)^m\). Also \(t\) generates the extension since \(H=t^2dx/(dJ/J)\). Thus \(T\) is a component of the [nine-root construction](../../../Theorems/cartier_and_spin/three_distinct_points_on_the_curve_y_squared_plus_y_equals_x_to_the_fifth.md) with \(F=(t^m)^{3/g}\). The differential \(\Omega\) has zeros of order four exactly above \(W\), with nonzero secondary class for the order-three inertia.

We check the [local vanishing test](../../../Theorems/cartier_and_spin/a_secondary_class_at_zeros_of_order_four_and_a_local_vanishing_test.md). At a wild pole let \(L/K\) be the original Galois completion, \(K=k((1/J))\), and put \(K'=k((1/H))\). The intersection \(K_0=L\cap K'\) is the degree-\(g\) tame subextension of \(K\), by the indices and uniqueness of tame extensions. The new Galois completion \(LK'/K'\) has degree \(E=5q\). In a uniformizer obtained by taking a cube root of one on \(L\), each wild element acts trivially modulo the fourth power of the maximal ideal. The order-three inertia over \(L\) preserves the line \(kH\).

Any quadratic subextension over \(K'\) would be the tame cubic base change of a quadratic extension inside \(L/K_0\), by restriction of Galois groups. Its break would be at least three, since an Artin–Schreier equation in reduced form has its odd pole order tripled. The different exponent over \(K'\) would then be at least \(4(E/2)+(E/2-1)\) by the tower law. But it is \(2E+4\) by the divisor of \(dH\), impossible for \(E>10\). All hypotheses of local vanishing hold, contradicting nonvanishing.

## Passage to spans

For completeness a genus-two curve of two-rank zero has a separable canonical double cover of the line, since a purely inseparable double of the line is rational. Two branch values would again give a regular logarithmic differential. With one branch value, Riemann–Hurwitz and Artin–Schreier reduction give a quintic, which after scaling has odd terms \(x^5+c x^3+d x\). Translation by \(b\) followed by reduction changes the linear coefficient to \(d+b^4+b^{1/4}+c b^2+(cb)^{1/2}\). This vanishes for some \(b\) by algebraic closure.

By the [orbifold bridge](../../../Theorems/quotient_geometry/cored_orbifold_bridge.md) a nonconstant intersection gives such a common orbifold. [Bounded atlas finiteness](../../../Theorems/quotient_geometry/bounded_atlas_partner_finiteness.md) gives finitely many partner classes. An isomorphism between two displayed models preserves \(O\) via the exact line, so acts affinely on \(x\), and changes \(y\) by a polynomial of degree at most two, by the involution and the pole orders. Comparing degrees five and three shows that the multiplier of \(x\) is a fifth root of unity and the cubic coefficients differ by its cube. Thus each class accounts for only finitely many parameters.
