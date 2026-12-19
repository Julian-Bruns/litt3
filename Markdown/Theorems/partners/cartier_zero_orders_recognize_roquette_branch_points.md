# Recognizing hyperelliptic branch points from Cartier orders

Work over an algebraically closed field of characteristic \(p=2m+1\ge5\). Let \(X\) be a hyperelliptic curve of genus \(g\ge2\) with branch set \(B\). Suppose some degree-\(s\) rational function \(\phi\) satisfies
\[
         g-ms-|B\setminus\{x=\phi(x)^p\}|\ge0 .
\]
This includes the doubles of all \(ps+1\) comparison points for odd \(s\), in particular \(R_q:y^2=x^q-x\) for \(q=p^a\).

At any point take the residues modulo \(p\) of orders of nonzero regular exact differentials. **The point is Weierstrass exactly when these residues contain no consecutive pair modulo \(p\).** For the full comparison set this is equivalent to the occurrence of order \(p-3\bmod p\). Away from its marks the only possible residues in that full case are \(0,\ldots,m-1\).

Every finite étale map between any two curves satisfying the displayed hypothesis is an isomorphism. For any smooth projective target, a point admitting \(m\) distinct nonconsecutive residues has its entire étale inverse image among the marks. For the full comparison set on the source, a single order \(p-3\bmod p\) on the target suffices. These tests are on the given source, since a further cover can acquire new forms.

[Proof](../../Proofs/partners/cartier_zero_orders_recognize_roquette_branch_points.md)
