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

A [wild fibre over a positive-genus curve](moving_zeros_of_logarithmic_forms_from_a_wild_fibre.md) under the stated hypotheses gives a positive lower bound. This applies to every polynomial Artin–Schreier quintic, even with the further monodromy restricted to two-groups.

## Distinct and weighted counts on unrestricted levels

Write \(\tau(X)\) for the supremum of \(\deg D(h)/(g_Y-1)\) over **all** connected finite étale \(Y\to X\) and nonzero geometric regular Cartier-fixed \(h\) on \(Y\). It is a common-cover invariant, as is the existence of an attaining level. A single level with every zero of order three certifies \(\tau=2/3\). A finite list of unsuccessful levels gives no strict upper bound. See the [Cartier divisor](a_cartier_divisor_for_fixed_forms_on_etale_levels_and_all_hyperelliptic_sources.md) for a test covering whole families of levels.

On all connected finite étale levels over \(X\) let \(\delta_j(X)\) be the infimum of \(\deg R/(g_Y-1)\) over reduced effective \(R\) admitting at least \(j\) distinct classes of rational exact differentials with divisor \(R\) modulo three. Use \(+\infty\) for an empty set. These are common-cover invariants. Write \(\delta_1\) for the [exact-form defect](critical_value_interpolation_and_the_degree_spectrum_of_exact_forms_in_characteristic_three.md).

Give each zero of \(h\) weight \(\lfloor\operatorname{ord}_P(h)/3\rfloor\), now including all points on all finite étale levels, without restrictions on constants or groups. Then
\[
  \eta(X)\ \le\ \tau(X)\ \le\ \sup_{Y,h}
    \frac{\sum_P\lfloor\operatorname{ord}_P(h)/3\rfloor}{g_Y-1}
       =\frac{2-\delta_2(X)}3\ \le\ \frac{2-\delta_1(X)}3 .
\]
Thus a positive lower bound for either defect would suffice for a counterexample. Universal escaping mass \(2/3\) forces both defects to vanish. Attainment of the weighted supremum at \(2/3\) is equivalent to two Tango classes on a single level. If the base has no Tango class, even one on a finite étale level suffices for the weighted maximum after passing to a Galois closure. This applies in particular if \(3\nmid g_X-1\). Attainment by distinct multiple zeros requires all zeros to have order three.

## A finite-level test

For a reduced divisor \(D\) on \(Y/k\), let \(H\) be \(H^1(Y,\mathcal O_Y)\) modulo its Frobenius-nilpotent subspace. Let \(P_D\subset H\) be the projected image of principal parts with pole divisor bounded by \(2D\). For any integer \(a\ge1\) set
\[
 r_a(D)=\operatorname{codim}_H\sum_{j\ge0}F^{aj}P_D .
\]
There are exactly \(3^{a r_a(D)}-1\) nonzero geometric regular forms fixed by \(\mathcal C^a\) vanishing on \(2D\). The sum stops growing after at most \(\dim H\) steps. For \(a=1\) this tests whether \(D\le D(h)\) for some geometric \(h\). Over a specified finite field one must also impose descent.

[Proof](../../Proofs/cartier_and_spin/multiple_zeros_of_cartier_fixed_differentials_escaping_finite_sets.md)
