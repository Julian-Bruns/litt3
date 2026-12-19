# The field of generic relations

[Statement](../../Theorems/partners/locally_finite_section_growth_on_coreless_towers.md)

Each endpoint has cofinally many Galois levels in \(L\), so both groups act on the limit. Each acts on \(W\) through a finite quotient since the sections are defined on one level. Over \(\overline{\mathbf F}_p\) the two finite images have their entries in a single finite field, giving finite monodromy.

## Generic independence over any algebraically closed field

No finitely generated nonconstant subfield of \(L\) can be preserved by \(\Gamma\) in the coreless case. Embed \(L\) in the maximal étale field. The full endpoint deck groups restrict onto \(K_X,K_Y\). If they preserved such a field their generated subgroup would be compact by the [stabilizer theorem](../towers/cored_orbifold_bridge.md#stabilizers-of-curve-fields), giving a core.

Take the space of generic relations among a basis of \(W\). The field generated over \(k\) by all ratios of its Plücker coordinates is finitely generated. It is preserved by \(\Gamma\), since changing the basis by a constant matrix preserves this field. For a Frobenius twist use the corresponding field under the natural semilinear identification. Thus the relation space is defined over \(k\). It must be zero by linear independence over \(k\).

Over each endpoint take the finite Galois level cut out by the kernel on that side. The sections descend there by étale descent, checked on a common Galois refinement. Their saturation and determinant divisor are invariant under the finite deck group because changes of basis are constant. They descend again, with the same pullback to the original level since saturation commutes with étale pullback. The support gives a clump if nonempty. Otherwise the sections already form a frame on each kernel cover.

## Strict growth

For a positive canonical power the rank is one and the degree positive. A stable line has finite character even over arbitrary \(k\), since its two generating finite images commute. A power of a generator descends, with nonempty matched zero set.

Equality of dimensions on two consecutive levels identifies their spaces in the limit. Each is stable under the group over which its level is Galois, giving stability under both groups. This proves strict growth, also at the first step starting on \(X\) or on a level already Galois over \(X\). The same proof works for successive spans of translates. At each step the old maps lift by composition with the covering map, and their new translates are obtained by precomposition with actual deck transformations. Thus one may select an independent subset from those translates on the indicated connected source.

Cartier commutes with étale pullback. Its kernel has dimension the \(a\)-number and its stable image has dimension the \(p\)-rank, so these too are instances of the result.
