# Proof by the subgroups of changes of parameter

[Statement](../../Theorems/quotient_geometry/jet_density_for_clumpless_etale_correspondences.md). For each order write \(G_n\) for the smooth group of substitutions \(a_1z+\cdots+a_nz^n\), \(a_1\ne0\). It acts simply transitively on each fibre on the right, commuting with transport. A closed invariant family of subsets means one whose inverse images agree on each edge. Orbit closures are invariant since both lifted projections are étale, hence open. Every nonempty closed invariant family projects onto every base curve. Indeed the image is constructible, invariant and infinite, so any missing points would have finite orbit since there are only finitely many curves.

If density fails at some order, choose the least such \(n\). Take a minimal nonempty closed invariant family \(Z\) inside a proper orbit closure, by noetherianity. For every \(g\in G_n(k)\), \(Zg\) is either equal to \(Z\) or disjoint from it, by minimality. Thus each fibre \(Z_x\) on geometric points is one right coset in the sense \(uH\), for \(u\in Z_x\), of the same closed subgroup \(H\) of \(G_n\). Indeed the stabilizer on \(k\)-points is exactly the inverse image of \(Z_x\) by \(g\mapsto ug\). Use its reduced structure.

For \(n>1\), \(H\to G_{n-1}\) is surjective. The image of \(Z\) in the preceding frame space is dense by minimality of the order. A dense constructible image contains an open, so the subgroup image contains a translate of an open. The kernel lies in the top additive coefficient. It is invariant under scaling by the \((n-1)\)-st powers of all nonzero scalars, by conjugation. Hence it is trivial on points, since a full kernel would give all of \(G_n\).

## The first three coefficients

Any invariant rational tensor in positive or negative nonzero integral weight must vanish. Its zeros and poles would be invariant finite sets, and a nowhere vanishing regular trivialization contradicts degree. Likewise any compatible rational affine or projective connection is regular since the polar sets match under étale maps.

We use a small descent observation. If a regular coordinate expression on the fibres of \(Z\) takes only one value over each base point, some \(p^a\)-th power of that value is a rational function in the base coordinate. Indeed its constructible image in the affine line over the base has generically one geometric point, so the reduced generic image is purely inseparable. Use a common exponent on a finite cover by coordinate opens. Identities of these values under transport give identities of rational functions.

For \(n=1\), \(H\) is finite. Raising the tangent frame to its order and then a Frobenius power thus gives an invariant nonzero tensor, impossible.

For \(n=2\), \(H(k)\to k^\times\) is bijective, so the group is abelian. Commuting with any element whose linear coefficient differs from one shows that after conjugation all quadratic coefficients vanish. Equivalently right translate \(Z\) once to arrange this. In a target parameter \(x\), write a frame as \(x-x(P)=a_1z+a_2z^2+\cdots\). The value \(b_x=a_2/a_1^2\) is now unique on each fibre. Under \(y=\phi(x)\) it satisfies
\[
 b_y=(b_x+\phi''/(2\phi'))/\phi'.
\]
This is the affine connection law in this normalization.

For \(n=3\) put \(v(a)=a_3/a_1-(a_2/a_1)^2\). Direct expansion gives
\[
 v(a\circ b)=v(b)+b_1^2 v(a).
\]
On the unique lifts in \(H(k)\) of the linear substitutions we may arrange \(v=0\) by conjugation, using commutativity and a scalar with square different from one. On the lifts of \(z+t z^2\bmod z^3\), \(v\) is additive in \(t\) and conjugation by the lifts of scalars gives \(v(\lambda t)=\lambda^2v(t)\). Thus it vanishes since \(p\ne2\). So \(v\) vanishes on the whole subgroup. The value \(r_x=3v(a)/a_1^2\) is now unique on each fibre, with transformation law
\[
 r_y=(r_x+\{\phi,x\}/2)/(\phi')^2
\]
by the same composition formula. This is precisely the projective connection law.

In either case take \(p^a\)-th powers to get rational coefficients. If \(a>0\), differentiating their change law eliminates the inhomogeneous term and gives an invariant rational tensor of weight \(p^a+1\) or \(2p^a+1\). It vanishes, so the rational functions are \(p\)-th powers. Repeat to reach the original law. In the affine case \(b'_x+b_x^2\) is a projective connection by differentiation. Thus either failure forces a compatible projective connection.

## Higher orders and the converse

For \(n\ge4\) put \(m=n-1\). Choose \(i+j=m\) with \(i,j>0\) and \(i-j\) nonzero modulo \(p\). Use \(i=1\) unless \(m\equiv2\bmod p\), when \(i=2\) works. The commutator of lifts in \(H\) of \(z+z^{i+1}\) and \(z+z^{j+1}\) has leading nonlinear term \(\pm(i-j)z^{m+1}\) by expansion, contradicting the trivial kernel.

Conversely a compatible projective connection is regular, and the value \(a_1^2r_x-3v(a)\) on third frames is coordinate independent and invariant under paths. It varies with \(a_3\), ruling out even one dense orbit. A return germ as in the statement changes this value at the fixed point, excluding compatibility.
