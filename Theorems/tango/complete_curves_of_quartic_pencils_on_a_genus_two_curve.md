# Complete curves of quartic pencils on a genus-two curve

Let \(Y\) have genus two over an algebraically closed field of characteristic different from two. Let \(D\) normalize any integral complete curve of basepoint-free pencils of degree four on \(Y\), up to projectivity. Then
\[
                            1\le g_D\le 5 .
\]

More precisely, take any stable rank-two bundle \(H\) on \(Y\) with determinant \(K_Y\). Its [degree-zero subline scheme](../sections/dimensions_and_maximal_lines_for_vector_bundles_on_curves.md) is the determinant divisor \(\Theta_H\subset J_Y\) of numerical class \(2\Theta\), where \(\Theta\) is the principal polarization. Each subline \(N\) gives the pencil
\[
    \ker\big(H^0(K_Y^2 N^{-2})\longrightarrow k\big)
\]
defined by the extension \(0\to N\to H\to K_Y N^{-1}\to0\) via Serre duality.

Every \(D\) arises this way from a component of \(\Theta_H\) for **one fixed** \(H\), unique up to two-torsion twist. If \(Z\) normalizes that component, then \(Z\to D\) is the finite étale quotient by the translations preserving the component among the two-torsion line bundles \(M\) with \(H\otimes M\simeq H\). Put \(k_0=\deg(Z/D)\) and \(a=\deg_Z\Theta\). Then
\[
       a\in\{2,4\},\qquad
       k_0(g_D-1)=g_Z-1\le a^2/4,\qquad
       \deg E=-2a/k_0 ,
\]
where \(E\) is the tautological rank-two space of sections on \(D\) for the universal line normalized at any one point of \(Y\).

The only singularities of \(\Theta_H\) are ordinary nodes at its two-torsion points. Either it is integral with at most three nodes or it consists of two elliptic curves meeting at four nodes, with \(a=2,\ k_0=4\).

If \(g_D\ge2\), the divisor is integral, \(a=4\), and \(k_0\mid4\). Inversion on \(J_Y\) acts on \(Z\) by pulling the pencils back along the hyperelliptic involution of \(Y\). It is free for \(g_Z=5\). At any fixed point it acts trivially on the projective pencil.

## Even fibres

An even fibre of the quartic pencil is a divisor \(2D'\). Let \(s\) be the number of nodes of \(\Theta_H\).

* On \(Z\) there is one section of the projective pencil for each node, giving even fibres. The sections are disjoint. They exhaust the even fibres except that **over each preimage of a node there is one more**.
* These sections come from line subbundles of degree \(-a\) in the pulled-back pencil of degree \(-2a\). Thus a node implies semistability after every finite pullback. Two nodes give a splitting and three trivialize the projective bundle on \(Z\).
* At \(s=4\) every pencil factors through one fixed elliptic double of \(Y\). The extra even fibres all have two distinct points. For each of the four sections at most two parameters give a single point of multiplicity four.

For \(s=3\) count the extra even fibres supported at just one point. If at least three of the six have this property, **all six do** and
\[
                        Y\simeq\{y^2=x(x^4-1)\}.
\]
In this case a section gives a quadruple point only over the two preimages of its own node. With the three sections fixed at \(0,1,\infty\), the two extra directions over any one node agree. They are the harmonic conjugate of that node's section relative to the other two. Thus the three extra values are \(2,-1,1/2\), possibly coincident in characteristic three.

## The fourth evaluation degree

In odd characteristic \(p\), take a [complete saturated family of a Frobenius pencil](curves_of_pencils_and_their_first_unstable_frobenius_pullback.md) of level \(p^e\) on \(C\), with parameter \(Y\) of genus two and evaluation degree four. Then \(\Theta_H\) is **smooth** and \(C\) has an actual finite étale map to \(D^{(-n)}\) of genus \(2,3\) or \(5\), where \(n\ge e\) is the first unstable Frobenius step of \(E\). If the bundle on \(C^{(e)}\) is normalized to degree \(2(g_C-1)\), the [cost and subline degree](a_gap_for_complete_families_of_saturated_sublines_of_frobenius_pencils.md) are
\[
           c=p^n-1,\qquad
           t=(1-p^{n-e})(g_C-1).
\]
In particular a family of this type cannot have positive subline degree.

[Proof](../../Proofs/tango/complete_curves_of_quartic_pencils_on_a_genus_two_curve.md)
