# Multiple zeros of Cartier-fixed differentials escaping finite sets

Work over \(k=\overline{\mathbf F}_3\). On smooth projective geometrically connected curves \(Y\) of genus at least two, use the divisors
\[
             D(h)=\sum_{\operatorname{ord}_P h\ge2}P,\qquad
        0\ne h\in H^0(Y,\omega_Y),\qquad \mathcal C h=h ,
\]
where \(\mathcal C\) is Cartier. Over a finite field use forms defined over that field. Write \(\eta(X)\) for the [escaping mass](../quotient_geometry/escaping_mass_of_divisors_on_etale_towers.md) of these divisors, using groups of order \(2^i3^j\), \(i,j\ge0\). Thus after **one arbitrary finite étale cover** and a fixed choice of constants, the further covers have geometric Galois closure of this type. The number of distinct multiple zeros outside the prescribed fibres is divided by \(g_Y-1\).

Then \(\eta\) is a common-cover invariant and
\[
                0\le \eta(X)\le \tfrac23,\qquad
                \eta(\text{Fermat quartic})=\tfrac23.
\]
The same conclusion holds if only zeros of order exactly three count, or if one allows any larger class of groups as in the definition. In particular **any strict upper bound below \(2/3\)** for a curve in this characteristic separates it from the Fermat quartic. It must control every initial cover and fixed field of definition.

## A finite-level test

For a reduced divisor \(D\) on \(Y/k\), let \(H\) be \(H^1(Y,\mathcal O_Y)\) modulo its Frobenius-nilpotent subspace. Let \(P_D\subset H\) be the projected image of principal parts with pole divisor bounded by \(2D\). For any integer \(a\ge1\) set
\[
 r_a(D)=\operatorname{codim}_H\sum_{j\ge0}F^{aj}P_D .
\]
There are exactly \(3^{a r_a(D)}-1\) nonzero geometric regular forms fixed by \(\mathcal C^a\) vanishing on \(2D\). The sum stops growing after at most \(\dim H\) steps. For \(a=1\) this tests whether \(D\le D(h)\) for some geometric \(h\). Over a specified finite field one must also impose descent.

[Proof](../../Proofs/cartier_and_spin/multiple_zeros_of_cartier_fixed_differentials_escaping_finite_sets.md)
