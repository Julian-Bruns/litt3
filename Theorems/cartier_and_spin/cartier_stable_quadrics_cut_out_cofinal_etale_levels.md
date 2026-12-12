# Cofinal levels cut out by Cartier-stable quadrics

## Mixed products

Let \(D\) be a smooth projective connected curve over an algebraically closed field of any characteristic, of genus \(g\ge9\) and gonality at least five. Put \(J=\operatorname{Pic}^0(D)\) and \(K=\omega_D\). There is a proper closed set \(S\subset J\) with the following properties.

* For \(L\notin S\), \(KL\) is very ample.
* For \(L,M,M/L\notin S\), the multiplication
\[
 H^0(KL)\otimes H^0(KM)\longrightarrow H^0(K^2LM)
\]
is onto. In the tensor product of the two dual spaces the nonzero decomposable tensors annihilating its kernel are exactly the multiples of joint evaluation at one point of \(D\).

The conditions concern three individual classes in \(J\). In particular the same \(S\) works for all distinct nontrivial powers of a torsion class whose nontrivial powers avoid \(S\).

[Proof](../../Proofs/cartier_and_spin/cartier_stable_quadrics_cut_out_cofinal_etale_levels.md#mixed-products)

## Cofinal covers

Over any algebraically closed field of characteristic \(p>0\), every smooth projective connected curve \(X\) of genus at least two has cofinally many connected finite étale covers \(D\to X\) with the following properties. Cofinal means that each given connected finite étale level is dominated by one of these covers.

1. The [Cartier-stable system](../../Definitions/cartier_quadrics.md) \(U(D)\) generates \(\omega_D\), embeds \(D\), and separates jets of length \(p\) at every point.
2. The common zero set of \(Q(D)\) in \(\mathbf P(U(D)^\vee)\) is exactly \(D\), as a set over every algebraically closed extension.
3. Products of two members of \(U(D)\) span \(H^0(D,\omega_D^2)\).

One can use just two stages over the given level, an elementary abelian cover followed by a cyclic cover, both of prime-to-\(p\) degree. In particular the hypotheses include curves of \(p\)-rank zero. No assertion of scheme-theoretic generation of the ideal is required.

[Proof](../../Proofs/cartier_and_spin/cartier_stable_quadrics_cut_out_cofinal_etale_levels.md#cofinal-covers)
