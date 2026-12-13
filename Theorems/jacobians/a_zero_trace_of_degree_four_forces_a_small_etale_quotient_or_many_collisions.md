# A zero trace of degree four forces a small étale quotient or many collisions

Over an algebraically closed field of characteristic \(p\ge5\), let
\[
           X\xleftarrow{f} W\xrightarrow{g}Y
\]
be finite étale maps of smooth projective connected curves. Suppose \(b=g_X-1>0,\ g_Y=2,\ \deg f=4\), so \(\deg g=4b\). Assume \(W\) is the normalization of its joint image \(R\subset X\times Y\), and
\[
        \operatorname{Tr}_f g^*:H^0(Y,K_Y)\longrightarrow H^0(X,K_X)
                       \quad\text{is zero}.
\]
This is a condition on regular differentials alone. No common quotient is assumed.

Write \(\delta=p_a(R)-g_W\), the total singularity defect, counting each unordered pair of coincident local branches with its intersection multiplicity. Then \(p\mid20b-\delta\). **If \(\delta<2b\)** there are only the following possibilities.

* \(p=5,\ \delta=0\). There is a finite étale map from \(X\) to a curve of genus \(2,3\) or \(5\).
* \(p=7,\ \delta=4b/3\). In particular \(3\mid b\).

In either case there are \(k_0\in\{1,2,4\}\), a curve \(D_0\) of genus \(1+4/k_0\), a separable map \(X\to D_0\) and a smooth connected curve \(W_0\subset D_0\times Y\) of degree four over \(D_0\) and finite étale of degree \(4(p-1)/k_0\) over \(Y\). One recovers \(W\) as the normalization of \(X\times_{D_0}W_0\). The maps from \(X,W_0\) to \(D_0\) have matching uniform indices dividing four, all one when \(p=5\). The precise construction uses a [complete curve of quartic pencils](complete_curves_of_quartic_pencils_on_a_genus_two_curve.md). The alternatives are necessary conditions. In characteristic three a smooth joint image with this zero trace is impossible as well.

For \(X=R_{125}:y^2=x^{125}-x\) there is [no proper hyperbolic étale quotient](../cartier_and_spin/cartier_block_lengths_on_roquette_curves_and_their_separable_quotients.md). Thus for **any genus-two target**, including Bolza, a degree-four span as above must have \(\delta\ge125\). Larger defects, nonzero trace and other joint degrees remain open under this test.

[Proof](../../Proofs/jacobians/a_zero_trace_of_degree_four_forces_a_small_etale_quotient_or_many_collisions.md)
