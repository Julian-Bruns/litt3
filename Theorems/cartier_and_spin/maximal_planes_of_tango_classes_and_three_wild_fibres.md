# Maximal planes of Tango classes and three wild fibres

Let \(X\) be a smooth projective connected hyperbolic curve over an algebraically closed field of odd characteristic \(p\). Take nonzero rational differentials with divisor divisible by \(p\), modulo multiplication by rational \(p\)-th powers. When nonempty this is an affine space under the \(\mathbf F_p\)-space \(V\) of regular Cartier-fixed differentials, by
\[
                   [\alpha]-[\beta]=d\log(\alpha/\beta).
\]
Its exact classes are the [Tango classes](affine_frobenius_coordinates_of_arbitrary_level_from_a_tango_structure.md).

A line contains at most \(p-1\) Tango classes. It attains the bound precisely for the line through \([h]\) in direction \(h\in V\setminus\{0\}\) with \(\operatorname{div}h\) divisible by \(p\). Its missing point is \([h]\).

## Plane theorem

An affine plane contains at most \(\binom p2\) Tango classes. For a given plane the following are equivalent.

1. It attains the bound.
2. It contains two intersecting distinct lines attaining the line bound, with a Tango class at the intersection.
3. There is a separating \(t\) with \(\operatorname{div}t,\operatorname{div}(t-1),\operatorname{div}dt\) all divisible by \(p\), for which the plane is
   \[
                  [dt]+\langle d\log t,d\log(t-1)\rangle_{\mathbf F_p}.
   \]

Its Tango classes are exactly
\[
       [t^a(t-1)^b dt],\qquad a,b\ge0,\quad a+b\le p-2 .
\]
The direction space determines the plane uniquely and recovers \(t\) up to permuting \(0,1,\infty\).

## Generating directions

If the directions have no common zero, the resulting map is étale off \(0,1,\infty\) with **different equal to index** over those three values. Its degree is \(2g_X-2\). Conversely any such map gives a maximal plane with generating directions. One can test this on \(X\) just by finding a basepoint-free canonical pencil with separating ratio and three members having \(p\)-divisible divisors. No Cartier condition on that pencil is needed.

[Such maps exist](../quotient_geometry/tame_covers/realizing_logarithmic_canonical_lines_by_finite_separable_pullback.md) in every odd characteristic. Thus universality requires such a plane on some étale level of every tower. The assertion on three fibres alone leaves their local extensions unspecified.

[Proof](../../Proofs/cartier_and_spin/maximal_planes_of_tango_classes_and_three_wild_fibres.md)
