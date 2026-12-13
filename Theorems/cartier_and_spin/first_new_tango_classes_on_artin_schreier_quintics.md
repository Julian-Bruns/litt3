# First new Tango classes on Artin–Schreier quintics

Over an algebraically closed field of characteristic three let
\[
             X:\quad y^3-y=F(x)=x^5+a x^2+b x .
\]
This covers all polynomial Artin–Schreier equations of degree five up to scaling, translation and adding \(g^3-g\) to the right side.

The smallest degree of a connected finite étale level with a [Tango class](tango_triples_in_characteristic_three_give_artin_schreier_coordinates.md) other than \([dx]\) is **five or six**.

* Through degree four the only class is \([dx]\), with no condition on monodromy. At degree five a new class must have [base polynomial](tango_classes_in_finite_etale_extensions_by_translation_of_a_polynomial.md) moved by \(y\mapsto y+1\).
* Five occurs at \(a=b=0\). This curve shares a connected étale cover of degrees \(5,5\) with the Bring curve in the Fermat quartic class.
* Six always suffices even requiring an invariant polynomial. In particular every \(X\) attains [weighted triple mass](multiple_zeros_of_cartier_fixed_differentials_escaping_finite_sets.md#distinct-and-weighted-counts-on-unrestricted-levels) \(2/3\). On some finite étale level it attains at least \(2/5\) counting **distinct** multiple zeros per unit of genus minus one. These zeros lie above a fixed finite set. [Splitting towers over a ramified cubic quotient](moving_zeros_of_logarithmic_forms_from_a_wild_fibre.md) give positive escaping mass separately.

The degree-four argument also gives a restriction entirely on \(X\). If \(P\) is the point at infinity, \(E_0\in L(8P)\) is nonzero with even divisor and \(E_0^3 dx=dG\) for \(G\in L(18P)\), then \(E_0\) is constant.

## Complete list on an elliptic sextic

Take **any** [matched elliptic sextic](../quotient_geometry/elliptic_sextics_for_artin_schreier_quintics_in_characteristic_three.md), with the notation there. On the connected level \(Y\) of degree six over \(X\), all the classes are
\[
                   [dx],\qquad [dx/q_A]\quad(A\ \text{as in the elliptic calculation}).
\]
There are exactly three for ordinary \(E\) and two for supersingular \(E\). In particular all are fixed by the cyclic group of \(Y/E\). The corresponding form \(-d\log q_A\) has three zeros of order three and three of order nine on \(Y\).

On the Galois closure over \(X\), each \(A\) supplies six conjugate classes. They sum to zero and their differences generate the canonical line, but the fifth differential of the [six-class criterion](six_tango_classes_on_a_quadric_and_a_cubic_in_characteristic_three.md) is independent of the four differences, in **every** labelling. Thus even these generating configurations on the tower can miss the extra linear relation.

[Proof](../../Proofs/cartier_and_spin/first_new_tango_classes_on_artin_schreier_quintics.md)
