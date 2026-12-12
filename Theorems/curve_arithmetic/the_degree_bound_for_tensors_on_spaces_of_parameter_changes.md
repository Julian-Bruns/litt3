# The degree bound for tensors on spaces of parameter changes

Let \(X_i\) be any finite list of at least two smooth projective connected curves over an algebraically closed field of characteristic \(p>0\), with \(d_i=2g_i-2>0\). Over \(\prod X_i\) take the space \(J_n\) of isomorphisms from the pointed order-\(n\) neighbourhood of the first point to those of all the others, \(n\ge1\). Locally these are changes of parameter modulo \(t^{n+1}\) with invertible linear coefficient. Write \(\pi_i\) for the projections.

Take a regular tensor
\[
  T\in H^0\left(J_n,\ \pi_1^* K_{X_1}^{a}
       \otimes\bigotimes_{i,j}\pi_i^* E_{ij}\right),
\]
with vector bundles \(E_{ij}\) on \(X_i\) and a tensor spectral point \(F\). Fix a number \(M>0\) attained or exceeded by \(F(T)\) at some jet. For a tuple of formal changes of parameter, evaluate \(T\) along the first disc by moving the centre and truncating the changes about the moving point. In coordinates a change \(\phi\) gives \(\phi(t+u)-\phi(t)\bmod u^{n+1}\). Measure the resulting series by the [local order](local_orders_for_tensor_spectral_points_on_curves.md) with reference \(M\), taking order \(+\infty\) for the zero series.

Suppose \(w_i(x)\ge0\) bounds this order **from below** whenever the \(i\)-th point is \(x\). It suffices to have the bound outside a closed set of codimension at least two in some \(J_N\), \(N\ge n\), tested at the centre. Then
\[
   \boxed{\quad\sum_i\frac{\sum_{x\in X_i(k)}w_i(x)}{d_i}
        \ \le\ a+\sum_{i,j}\frac{\overline\mu_{\max}(E_{ij})}{d_i}.\quad}
\]
The same holds if several factors are grouped into one site. For line factors from other endpoints one can also use the canonical line identifications on \(J_n\).

This holds without assuming a common étale cover. In particular a tensor built this way cannot force an overlap between two marked fibres just by these uniform local bounds and one high value. This restriction leaves open estimates using new sections on the source, relations across many fibres, or a constraint on the degrees of the maps.

[Proof](../../Proofs/curve_arithmetic/the_degree_bound_for_tensors_on_spaces_of_parameter_changes.md)
