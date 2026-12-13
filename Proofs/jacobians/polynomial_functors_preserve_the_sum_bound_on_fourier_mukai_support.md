# Proof by convolution and descending cohomological degree

[Statement](../../Theorems/jacobians/polynomial_functors_preserve_the_sum_bound_on_fourier_mukai_support.md). For the tensor results on sheaves compare [Pareschi–Popa, Theorem 3.2](https://people.math.harvard.edu/~mpopa/papers/reg3.pdf#page=6).

## The two estimates on tensors

Write \(g=\dim A\) and \(\Phi\) for the normalized Fourier–Mukai transform. The union of the supports of \(\mathcal H^j\Phi V\) for \(j\ge i\) is the union of \(V^j\) for \(j\ge i\). Indeed the highest nonzero degree at a stalk is unchanged on passing to the derived fibre, by Nakayama and derived base change. Hence we can use these sheaf supports in both estimates.

By [inversion](https://doi.org/10.1017/S002776300001922X) and multiplicativity of the Poincaré line,
\[
 \Phi(V\otimes^{\mathbf L}W)
    = Ra_*(\Phi V\boxtimes\Phi W)[g]
\]
for addition \(a\) on the dual. This gives the sum bound on supports. Suppose \(v(V)\ge e,\ v(W)\ge f\) for nonnegative integers \(e,f\). A term contributing in degree \(k>0\) comes from an \(R^m a_*\) of the external product of cohomology sheaves in degrees \(i,j\), where \(k=i+j+m-g\). If \(i\le0\) then \(j>0\), since \(m\le g\). The fibres on the product of the supports have dimension at most \(g-j-f\), which gives \(k\le0\). Likewise \(j\le0\) is impossible. In the remaining case the product has dimension at most \(2g-i-j-e-f\). The support after \(R^m a_*\) has dimension at most this number minus \(m\), since each fibre there has dimension at least \(m\). This is \(g-k-e-f\), as required.

In positive characteristic, applying a Frobenius twist to each term of \(V\) takes the supports of the transform to their images under \([p]\), preserving dimensions. Indeed in the inverse transform, pullback by relative Frobenius pushes the input forward by the dual isogeny by the projection formula. This pushforward is finite. Including the base field twist gives relative Frobenius followed by Verschiebung on geometric points. Thus a tensor of twists of orders \(j_1,\ldots,j_u\) with \(\sum p^{j_l}=d\) has support in the indicated sum and index at least \(u\,v(V)\ge s(d)v(V)\) when \(v(V)\ge0\). In characteristic zero take \(d\) untwisted factors.

## From tensors to polynomial functors

Use homogeneous degree-\(d\) polynomial functors on vector spaces, meaning that the action on maps is polynomial of that degree. Every polynomial representation \(S\) of rank \(r\) occurs by evaluation. Extend the action \(\rho\) to matrices and use the space of degree-\(d\) polynomials \(f:\operatorname{Hom}(W,k^r)\to S\) with \(f(gA)=\rho(g)f(A)\). Precomposition makes this a functor of \(W\). At \(W=k^r\) evaluation at the identity gives \(S\).

Take \(d>0\). Evaluation at \(k^d\) detects zero, since every torus weight uses at most \(d\) coordinates and hence comes from the inclusion of that coordinate subspace. A submodule at \(k^d\) generates a subfunctor with exactly that evaluation by taking spans of images under all maps. This gives a finite filtration with simple evaluations, hence simple factors as functors.

Each simple factor is a quotient of a tensor as above. Here is the additive column argument, compare [Touzé, Corollary B.4](https://arxiv.org/pdf/1508.06049#page=37). In the simple evaluation at \(k^d\) take a nonzero weight vector with the largest possible number \(u\) of active coordinates. It comes from a vector \(w\) at \(k^u\). Sending its basis to arbitrary columns in \(W\) and applying the functor to \(w\) is additive in each column. Indeed first replace one basis vector by the sum of two in \(k^{u+1}\). No mixed term can occur by maximality, and for \(u=d\) by total degree. The pure terms are obtained by setting one column to zero. Now specialize the columns to \(W\). A homogeneous additive polynomial is linear or, in characteristic \(p\), linear in the \(p^j\)-th powers of the entries. Multilinearization on the corresponding twists gives a nonzero natural map from the stated tensor, necessarily onto.

## Complexes and quotients

For \(V=[D\xrightarrow{b} C]\) take the simplicial bundle with terms \(C\oplus D^{\oplus n}\). The first face adds \(b(x_1)\) to the \(C\)-entry and drops \(x_1\), interior faces add adjacent entries, and the last face drops the last entry. Degeneracies insert zero. Apply the functor termwise and take normalized chains in nonpositive degrees. [Normalization](https://stacks.math.columbia.edu/tag/0194) is exact and one may quotient by degenerate terms. In degrees \(-n\) with \(n>d\) every weight misses a copy of \(D\) and thus is degenerate. For a tensor of twists we recover the ordinary complex tensor up to homotopy by the natural [Eilenberg–Zilber maps](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/Fresse17-2.pdf#page=185), since termwise twists give precisely the simplicial bundles for the twisted maps.

Prove the two bounds for all degree-\(d\) functors by descending induction on the cohomological degree \(i\), starting above \(g\). For a simple functor, its \(i\)-th support locus is contained in the union of the tensor's \(i\)-th locus and the kernel functor's \((i+1)\)-st locus by the exact sequence. Both satisfy the required bounds. Pass from simple factors to the functor by the same long exact sequence. For degree zero the functor gives a constant bundle.

For clarity, the normalized exterior power is the internal degree-\(d\) bar complex for the exterior algebra of \(D\), with coefficients in the exterior algebra of \(C\) via \(b\). The divided-power complex in the statement maps into it by inserting the symmetric tensors \(\Gamma^iD\subset D^{\otimes i}\) in the \(i\) positive-degree slots. Interior products annihilate these tensors and the first face gives the usual divided-power differential. This is a quasi-isomorphism. Before taking coefficients the same map compares two free resolutions of the augmentation module and induces the identity on it. The divided-power resolution is exact locally by choosing a basis and tensoring the rank-one resolutions with differential multiplication by the exterior generator. The construction of the map is intrinsic, so the comparison applies to the bundles.
