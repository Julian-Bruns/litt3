# Proof by choosing independent affine pencils

[Statement](../../Theorems/quotient_geometry/one_puncture_and_prescribed_images_on_all_etale_covers.md). Put \(L=1+B\). For each \(i\) use the [cover with a unit differential](../../Theorems/quotient_geometry/affine_covers_with_a_nowhere_vanishing_exact_differential_and_no_factor_of_bounded_ramification.md)
\[
                     V_i\longrightarrow U_i
\]
of degree \(n_i=O(1)\), with a regular function \(h_i\) of pole degree \(O(L)\) and \(dh_i\) nowhere zero. Its fundamental group maps onto \(\Pi_{\le B}(U_i)\). The number of boundary points of \(V_i\) is bounded and its completion has genus \(O(L)\).

A connected cover of \(U_i\) of bound \(B\) therefore pulls back to a connected cover of \(V_i\). Its bound on \(V_i\) is at most \(n_i B\), by the upper index formula \(v(u)\le eu\) in the [pencil lemma](../../Theorems/quotient_geometry/independence_of_affine_pencils_after_all_pullbacks_of_bounded_ramification.md), applied at each boundary point with \(e\le n_i\).

Choose one integer \(m=O(L)\) prime to \(p\) exceeding all \(n_i B\), all pole orders of the \(h_i\), and twice all the genera. Choose on each \(V_i\) a function \(g_i\) with poles of order \(m\) at the boundary and no others. Apply the pencil lemma to \(h_i+g_i^p\) with bounds \(n_i B\). Take \(W\) to be the fibre product over the affine line after the indicated scalings. It is finite étale over each \(V_i\), and remains connected after simultaneous pullback of all the indicated covers. Taking connected Galois covers at each endpoint tests surjectivity to every product of finite quotients. The image is closed, hence is the entire profinite product.

Each pencil has degree \(O(L)\), giving the asserted degrees over \(U_i\). For the genus bound the upper breaks at infinity of their Galois closures are bounded independently of \(B\). Indeed at a pole the normalized different is
\[
             \frac{\delta}{pm}=2+\frac{\operatorname{ord}(dh_i)}{pm}=O(1).
\]
The pole degree of \(dh_i\) is \(O(L)\), hence so is its zero degree, and we may choose \(m\ge L\). In the local splitting field \(G\) for a single pole, with sheet stabilizer \(H\), the different formula gives
\[
 \frac{\delta}{pm}
 =1-\frac1{pm}+\int_0^\infty
            \left(1-\frac1{[G^u:G^u\cap H]}\right)\,du.
\]
This follows by subtracting the different formula for \(H\) from that for \(G\) in lower numbering, dividing by \(|G|\), and changing variables. Whenever \(G^u\ne1\), it moves the chosen sheet by normality and faithfulness, so the integrand is at least \(1/2\). This bounds the last break. The bound passes to the compositum by compatibility with quotients. Applying the same formula to the extension for \(W\) and then Riemann–Hurwitz gives genus \(O(\deg(W/\mathbf A^1))=O(L^s)\).

Complete \(W\) to \(Z\). Each finite map has inverse image of \(U_i\) exactly \(W\), by normality and finiteness. Since \(\pi_1(W)\to\pi_1(Z)\) is onto and the endpoint projective groups are quotients of their bounded groups, the projective joint map is onto. In particular every simultaneous projective pullback is connected.

Finally, given an open subgroup of the desired product, take the connected finite étale cover of \(W\) or \(Z\) corresponding to its inverse image. The image on this new source is exactly the prescribed subgroup. In the projective version this refinement is étale also at the boundary. All other pullbacks have components indexed by the orbits of that subgroup on the respective products of fibres.
