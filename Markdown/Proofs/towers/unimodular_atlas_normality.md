# The two rays and the polar obstruction

[Statement](../../Theorems/towers/unimodular_atlas_normality.md). By the [order formula](cored_ring_and_marking_spectrum.md), a monomial basis in weight \(d\) consists of \(t^{-a}(dt)^d\) with
\[
                   (m+1)d/m\le a\le\delta d/E .
\]
The two boundary vectors \((m,m+1),(E,\delta)\) have determinant \(mc-E=1\). Thus every lattice point has unique nonnegative integral coordinates in these rays. Their generators \(U,V\) form a polynomial ring. Pullback orders at zero are \(1,0\) and at infinity \(0,1\), with no other zeros. The determinant gives \(U^E/V^m=t\). Differentiating \(V\) gives the identity since \((m+1)c=\delta+1\).

Conversely \(m\delta=1\) in \(k\), so
\[
                   d\pi=U^\delta/V^{m+1}.
\]
At a zero of \(U\) this gives different \(\delta\). At every zero of \(V\) the connection identity forces a simple zero, hence tame index \(m\) for \(\pi\). Elsewhere the derivative is a unit. The divisor of \(\pi\) gives the degree. The [completed-field criterion](completed_local_orbifold_rigidity.md) now only needs checking at zero.

## Global primitives and local jets

In a horizontal frame the derivative has kernel the \(p\)-th powers and image the Cartier kernel. The local primitives therefore glue up to the obstruction in \(H^1(\omega_C^{E/p})\), zero for \(E>p\) by duality. The kernel gives exactly the stated freedom. Since \(\omega_C^{E/p}\) is generated, each forbidden value at a zero of \(U\) removes just one proper affine hyperplane.

In the indicated example Galois inertia has wild subgroup of order \(125\). The remaining contribution to the different beyond \(999+124\) is \(20\), forcing five further lower groups of order five, then triviality. Thus the Hermitian criterion applies. The numerator of \(\pi\) has order \(1000\), so only \(V\bmod z^{150}\) is needed, hence only \(\eta\bmod z^{30}\).

Let \(Z=\operatorname{div}U\). The kernel line for restriction to \(30Z\) is \(\omega_C^{200}(-30Z)\simeq\omega_C^{-10}\), by division by \(U^{30}\). It has no sections. The boundary of the jet data pairs with \(H^0(\omega_C^{11})\) by exactly the displayed sum of residues, by Serre duality. Its vanishing is necessary and sufficient for interpolation.
