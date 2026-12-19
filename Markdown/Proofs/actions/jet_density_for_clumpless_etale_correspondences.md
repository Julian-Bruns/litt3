# Proof by the subgroups of changes of parameter

[Statement](../../Theorems/actions/jet_density_for_clumpless_etale_correspondences.md). Use the [canonical jet quotient](clumpless_jet_orbits_and_compatible_frobenius_roots_of_the_canonical_line.md#canonical-quotient). At order \(n\) every orbit closure is a fibre of the same product projection. Density on one component for one orbit is therefore equivalent to \(H_n=G_n\).

## The first three coefficients

In odd characteristic degree two is free exactly when there is no compatible affine connection, by the [height criterion](clumpless_jet_orbits_and_compatible_frobenius_roots_of_the_canonical_line.md#affine-connections). Write \(J\subset G_3\) for the fractional linear substitutions fixing zero. For \(a=a_1z+a_2z^2+a_3z^3\) put
\[
 v(a)=a_3/a_1-(a_2/a_1)^2,\qquad
 v(a\circ b)=v(b)+b_1^2v(a).
\]
Thus \(J=\{v=0\}\). If degree three is forced, \(H_3\to H_2\) is an isomorphism. If \(H_2\) consists of scalars, so does \(H_3\). Otherwise \(v\) on the lifts of \(z+t z^2\) is additive in \(t\) and homogeneous of weight two by scalar conjugation. It vanishes since \(p\ne2\). Thus \(H_3\subset J\) in either case. Conversely this inclusion precludes a free cubic term. The canonical quotient now shows that a compatible \(J\)-reduction exists exactly when three is forced.

## Higher orders and the converse

When two and three are free, every higher degree \(n\) is free by the [commutator rule](clumpless_jet_orbits_and_compatible_frobenius_roots_of_the_canonical_line.md#free-degrees). Inductively use \(2,n-1\) unless \(n\equiv3\bmod p\), when \(3,n-2\) work. This proves the four equivalences.

For \(p\ge5\), a free third degree forces the second by \(\binom32\ne0\). If three is forced, in a coordinate \(x\) take any local section of \(Z_3\) with coefficients \(a\). Then \(r_x=3v(a)/a_1^2\) is independent of the section since \(H_3\subset J\). For \(y=\phi(x)\) the composition rule gives
\[
 r_y=(r_x+\{\phi,x\}/2)/(\phi')^2.
\]
Thus these regular local expressions form a compatible projective connection. Conversely the poles of a compatible rational projective connection form a proper invariant closed set and hence are absent. The function \(a_1^2r_x-3v(a)\) on third frames is then regular, coordinate independent and invariant. It varies with \(a_3\), precluding density. For a return at the given point the connection equation requires \(v(a)=(a_1^2-1)r_x/3\), proving the simultaneous test. In characteristic three a return tangent to the identity with \(a_2\ne0\) rules out an affine connection by its transformation rule. The condition \(v(a)\ne0\) precludes a fractional linear reduction since, for \(a_1=1\), conjugating by a change of frame only rescales \(v(a)\). Finally use [orbit closure under full pullback](clumpless_jet_orbits_and_compatible_frobenius_roots_of_the_canonical_line.md#canonical-quotient).
