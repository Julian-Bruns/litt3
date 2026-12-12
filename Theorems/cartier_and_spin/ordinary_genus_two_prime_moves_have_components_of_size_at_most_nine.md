# Prime moves among ordinary genus-two curves in characteristic two

## Primary confluence in characteristic two

Let \(k\) be algebraically closed of characteristic two. For any hyperbolic smooth projective connected \(X\), successively take effective stack quotients by involutions, retaining inertia. Every maximal chain ends at the same isomorphism class \(M_2(X)\). Two such curves have a connected common finite étale cover with both geometric monodromy groups 2-groups exactly when their terminal orbicurves are isomorphic.

Writing \(\gamma,g\) for the 2-rank and genus of \(X\), the product of degrees in any chain is at most
\[
 \begin{cases}
  4(\gamma-1)&\gamma\ge2,\\
  2g-2&\gamma=1,\\
  |\operatorname{Aut}(X)|&\gamma=0 .
 \end{cases}
\]
This supplies the remaining prime and characteristic for [primary confluence](../quotient_geometry/confluent_terminal_primary_orbicurves_shimura_mod_five_marks_and_adjoint_trace_invariance.md).

[Proof](../../Proofs/cartier_and_spin/ordinary_genus_two_prime_moves_have_components_of_size_at_most_nine.md#primary-confluence-in-characteristic-two)

## Double covers

In characteristic two over an algebraically closed field write the [ordinary genus-two curves](two_cartier_fixed_differentials_recognize_ordinary_genus_two_partners.md) as
\[
 X_{a,b,c}:\qquad y^2+y=a/x+b/(x+1)+c x,\quad a b c\ne0.
\]
The order of the coefficients is immaterial. For a repeated coefficient write the triple as \((a,a,c)\) and define the two-dimensional \(\mathbf F_2\)-subspace
\[
 W(a,c)=a\langle 1,d^2\rangle_{\mathbf F_2}\subset k,\qquad d^2+d=c .
\]

Two such curves have a common connected finite étale cover with both monodromies 2-groups exactly in the following cases.

* With pairwise distinct coefficients the unordered triples must coincide.
* With repeated coefficients on both sides the spaces \(W\) must coincide as subspaces of \(k\).

Each repeated-coefficient class contains exactly three isomorphism classes, one per nonzero member of \(W\) as repeated coefficient. All three share **one genus-three source** by étale double covers. Thus even allowing arbitrarily large non-Galois 2-primary covers of ordinary genus-two curves gives no additional partners.

The restriction is on both monodromy groups. A power of two as the degree of a leg need not imply this restriction.

[Proof](../../Proofs/cartier_and_spin/ordinary_genus_two_prime_moves_have_components_of_size_at_most_nine.md#double-covers)

## Changing the prime

Work in characteristic two over an algebraically closed field. Join two isomorphism classes of ordinary genus-two curves if there is a common finite étale source with both monodromies groups of powers of the same prime. Allow the prime to change from edge to edge, keeping **all vertices** ordinary of genus two.

* Distinct vertices are joined only at two or three. The [2-primary classes](#double-covers) have size one or three.
* At three only equilateral triples \(E_t=X_{t,t,t}\) can move, using the [simple-pole coefficients](two_cartier_fixed_differentials_recognize_ordinary_genus_two_partners.md). For \(d^2+d=t\), their complete 3-primary class is
\[
 E_t,\qquad E_{t/d^3},\qquad E_{t/(d+1)^3}.
\]
The entries are distinct unless \(t=1\), when they coincide. Distinct members share a connected étale cyclic triple cover.
* Every connected component has at most nine vertices, and nine occurs. For any fixed \(t\) the component of \(E_t\) is exactly the union of the 2-primary classes of the displayed curves.

The result imposes no bound on paths through higher genus endpoints or spans with mixed monodromy.

[Proof](../../Proofs/cartier_and_spin/ordinary_genus_two_prime_moves_have_components_of_size_at_most_nine.md#changing-the-prime)

## A shared fibre

In characteristic two take the ordinary genus-two curve
\[
 X:\quad y^2+y=a t+b/t+c/(t+1)
\]
with \(a,b,c\ne0\). Write \(h=dt/(t(t+1)),\ g=t h\), so \(h\) has its double zero above infinity. Define \(h'\) similarly on \(X'\) with coefficients \(a',b',c'\).

Suppose a connected smooth projective curve has finite étale maps to \(X\) and \(X'\), with **equal pullbacks of \(h,h'\)**. If the monodromy over \(X\) is a 2-group, then, for \(d^2+d=a\),
\[
 a'\in\{a,\ a/d^3,\ a/(d+1)^3\}.
\]
There is no condition on the second monodromy group or the degrees. Equality of the two marked zero fibres suffices. The three possible values are exactly the [three-primary list](#changing-the-prime) for the single parameter \(a\), even when the other coefficients differ.

For arbitrary first monodromy the same conclusion holds if the nonzero span modulo \(h\) of the conjugates of \(g'=t'h'\) has a nonzero invariant vector. The restriction on \(a'\) is sharp as the other coefficients vary.

[Proof](../../Proofs/cartier_and_spin/ordinary_genus_two_prime_moves_have_components_of_size_at_most_nine.md#a-shared-fibre)
