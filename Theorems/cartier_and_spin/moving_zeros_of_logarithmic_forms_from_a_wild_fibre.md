# Moving zeros of logarithmic forms from a wild fibre

Work over \(k=\overline{\mathbf F}_p\). For \(s\ge1\) count distinct zeros of order at least \(s\) of nonzero regular Cartier-fixed forms. Use their [escaping mass](../quotient_geometry/escaping_mass_of_divisors_on_etale_towers.md), allowing only \(\ell\)-groups as geometric monodromy **after** the initial étale bridge, for any prime \(\ell\ne p\). Denote this invariant by \(\eta_{s,\ell}\).

Suppose some connected finite étale \(W\to X\) has a finite separable map \(w:W\to C\) of degree \(m\) to a curve of genus \(g\ge2\). Suppose over at least one point of \(C\) **every** ramification index is divisible by \(p\). Then
\[
                        \eta_{s,\ell}(X)>0
\]
for every \(s\). The conclusion also holds for a ramified cyclic degree-\(p\) map from such a \(W\) to an elliptic curve.

**Bound.** Choose \(u\ge1\) such fibres, with
\[
       2g-u>0,\qquad (2g-u)^2/4\ \ge\ 1+2g+u .
\]
Let \(\mathbf F_{p^f}\) define the diagram, the \(u\) points individually and all the \(\ell\)-torsion of the Jacobian of \(C\). Then
\[
      \eta_{s,\ell}(X)\ \ge\
           \frac{m u}{f\,(s-\lfloor s/p\rfloor)\,(g_W-1)} .
\]
The bound permits deleting the inverse images of any fixed finite set on \(W\). The field used in the definition can be a single bounded extension of this field.

**Artin–Schreier quintics.** In characteristic three every \(X:y^3-y=x^5+a x^2+b x\) satisfies \(\eta_{2,2}(X)>0\). Using the ordered pairs of a [matched elliptic sextic](../quotient_geometry/elliptic_sextics_for_artin_schreier_quintics_in_characteristic_three.md) gives \(\eta_{2,2}(X)\ge 1/(10f)\) for the corresponding diagram. Thus the [escaping score](multiple_zeros_of_cartier_fixed_differentials_escaping_finite_sets.md) is positive throughout this family. The construction gives no equality at \(2/3\).

[Proof](../../Proofs/cartier_and_spin/moving_zeros_of_logarithmic_forms_from_a_wild_fibre.md)
