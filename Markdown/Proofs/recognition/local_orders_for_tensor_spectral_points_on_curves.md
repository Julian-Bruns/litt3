# Interpolating tensor powers on the source curve

The starting point is the use of uniform polynomial families and tensor powers in [Arithmetic tensor geometry, §§16.1–16.4](https://github.com/openai/math/blob/2c4c41bc28c6b9ea621a8ca587988cfff55c269c/preprints/Arithmetic-tensor-geometry-December-11-2026/paper.pdf). On a curve one can interpolate the powers directly from local jets. The proof of the bound uses only the spectral axioms.

## Local estimates and changes of frame

The ordinary sum of tensors is a restriction of their direct sum, so \(F\) is subadditive. It is invariant under invertible changes at each site and under nonzero scalar multiples. A nonzero tensor restricts to the unit, and the number of simple tensors in any expression bounds \(F\) from above. In particular there is a uniform finite bound in each format.

For a formal tensor \(A\), let \(N_h(A)\) be the exponentially weighted sum of the values of its coefficients, as in the statement before taking powers. It is finite and submultiplicative by convolution. Hence \(g_A(h)\) exists by subadditivity of the logarithms. A nonzero first coefficient in order \(j\) gives \(g_A(h)\ge e^{-hj}\). The function \(\log g_A\) is convex as the pointwise limit of convex functions. The binomial expansion gives \(g_{A+B}\le g_A+g_B\). Indeed for every \(\epsilon>0\) bound the norm of every \(m\)-th power of \(A\) by a fixed constant times \((g_A+\epsilon)^m\), and likewise for \(B\). The shuffles permute factors within each site and the constants disappear on taking roots.

For a polynomial family of value bounded by \(c\), the coefficients of its \(n\)-th power lie in the span of polynomially many evaluations of that power by interpolation over the infinite field. The number of parameters is fixed and the degrees grow at most linearly. This still bounds the value of every coefficient after formal substitution by \(\operatorname{poly}(n)c^n\). Summing the geometric weights gives \(g_A\le c\). This proves the local estimate since multiplication by \(z^a\) multiplies \(g_A\) by \(e^{-ah}\).

Separate local matrices with formal entries cannot increase \(g_A\). Indeed the coefficients of their grouped \(n\)-fold maps are in the span of polynomially many constant grouped maps by the same interpolation, taking the matrix entries as parameters. Applied to the tensor power, convolution loses at most a polynomial factor times \(1/(1-e^{-h})\) before taking roots. Invertible matrices give equality. This includes changes of the line frame.

For \(z=z(u)\) of order \(e>0\), the new \(g(h)\) equals the old \(g(eh)\). Each coefficient at \(u^j\) uses only old coefficients through \(\lfloor j/e\rfloor\). Conversely triangular elimination recovers each old coefficient at \(z^i\) using only new coefficients through \(ei\). In both directions summing the weights loses at most a constant depending on \(e,h\), removed by taking roots. This proves parameter independence and the asserted scaling since a finite map preserves \(M\).

## The global bound

First take trivial site bundles and write \(d=\deg L\). All coefficients at all points of \(T^{\otimes n}\) are linear combinations of at most \(nd+1\) fibre evaluations, by taking a basis of evaluations in the dual of \(H^0(L^n)\). Hence \(g_P(h)\le M\). Conversely jets through order \(nd\) at a single point suffice to recover any evaluation by degree, so \(g_P(h)\ge M e^{-hd}\). In particular \(\log g_P(0)=\log M\) by continuous extension. Convexity identifies the order with the negative right derivative at zero. If \(F(T(P))=M\), the constant coefficient forces order zero. If smaller, separate that coefficient from the tail and use the local estimate at large \(h\) to obtain strict positivity.

Suppose a finite subsum exceeds \(d\). At each contributing point choose \(0<r_P<\nu_P\) with sum still greater than \(d\), and choose \(h_P>0\) such that \(e^{h_P r_P}g_P(h_P)<M\). For all large \(n\) every coefficient of order at most \(n r_P\) at those points has value at most \(\lambda^n\) for one \(\lambda<M\). These jets determine the section by degree. Thus every fibre value of its \(n\)-th power is at most \(O(n)\lambda^n\). Taking the supremum gives the contradiction \(M^n\le O(n)\lambda^n\).

For general site bundles, embedding each in a sum of copies of a sufficiently positive line with locally free quotient reduces all assertions about \(g_P,M\) to the trivial case. Indeed local left inverses preserve both values. In characteristic \(p\) first pull back by the \(k\)-linear relative Frobenius of degree \(p^e\) from the inverse twist of \(X\). The maximal slopes of the pulled site bundles equal those of the absolute Frobenius pullbacks. Each pulled bundle of maximal slope \(m_i\) embeds as above with line degree at most \(m_i+2g_X+1\), by global generation of its dual after twisting. This follows by Serre duality after subtracting one point. Divide the resulting inequality by \(p^e\) and pass to the limit. The normalized slopes increase weakly by pulling up subbundles and are bounded by an initial embedding into sums of a line.

For matrices, Smith form gives the diagonal \(z^{b_i}\), \(1\le i\le r\), padded by zeros. In every tensor power the rank of each coefficient counts the diagonal positions of that weight, so \(g_P(h)=\sum_i e^{-b_i h}\). Differentiating gives the asserted minor formula. For a common cover sum the maximum of the two lower bounds and apply Hurwitz on both legs.

## Putting all marked series in the same disc

First, \(F(T(P))\) is within any given positive tolerance of \(M\) outside finitely many points. Indeed if it falls short by \(\epsilon>0\), the estimate separating the constant coefficient and the tail gives \(g_P(h)\le M-\epsilon+C e^{-h}\) with \(C\) depending only on the format. Fixing a sufficiently large \(h\) gives a positive uniform lower bound for \(\nu_P\). The single-section bound just proved gives finiteness. Consequently generic suprema multiply and add for grouped products and direct sums of rational tensors, also after pulling to a common curve. For rational tensors clear poles by a line and disregard its finitely many exceptional frames.

The first joint inequality follows directly from submultiplicativity of \(g\) and the right derivatives at zero. For the other, fix \(h>0\). A change in the series in orders at least \(N\) changes \(g_A(h)\) by at most \(C e^{-Nh}\), by the sum and polynomial family estimates. Thus we need only approximate the prescribed parameters to arbitrary finite order.

On each \(X_j\) take a separating function \(z_j\) with simple zeros at the marked points, equal there to the required parameters through order \(N\), and with all other zeros simple. Use a sufficiently large pole away from the markings, Riemann–Roch for the prescribed jets, and the two independent conditions for an extra multiple zero at a varying point. Omit empty sets, since \(D(T_j)\ge0\). Identify the function lines via \(z_j=z\), and take the smooth curve \(C\) of a common finite Galois closure over \(k(z)\). Its map to the line of degree \(n\) is unramified over zero, since the original completions there are all trivial.

Form on \(C\) the tensor product of all conjugate copies of all \(T_j\). For \(X_j\) of degree \(d_j\) over the line these are the pullbacks by all \(d_j\) maps of degree \(n/d_j\). Its degree bound is at most \(n\sum_j D(T_j)\). For arbitrary site bundles, pull the Frobenius embeddings used above to the same inverse twist of \(C\), tensor within sites, divide by the Frobenius degree and pass to the limit. The generic supremum is \(\prod_j M_j^{d_j}\).

At each of the \(n\) points above zero, the series from any one curve occur once each, up to permutations within sites, by complete splitting. Denote the product of the marked ones by \(A_N\). Every other factor has \(g(h)\le M_j\). Thus at every such point the order of the full tensor is at least
\[
             \frac{\sum_j |S_j|\log M_j-\log g_{A_N}(h)}h .
\]
Apply the single-section bound, divide by \(n\), and take \(N\to\infty\), then the supremum over \(h\).

## Beyond cuts

For this illustration use the Euclidean prices asserted in [Euclidean geometry in the asymptotic spectrum of tensors, Theorem 1.1](https://github.com/openai/math/blob/2c4c41bc28c6b9ea621a8ca587988cfff55c269c/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf). At the vertices of a unit equilateral triangle the normalized spectral point values a diagonal of size \(d\) at \(d\) and a two-site identity of size \(d\) at \(d^{2/3}\). Use the example from [Arithmetic tensor geometry, §1.2](https://github.com/openai/math/blob/2c4c41bc28c6b9ea621a8ca587988cfff55c269c/preprints/Arithmetic-tensor-geometry-December-11-2026/paper.pdf). In dimension \(d\ge27\) take the diagonal \(B\) and
\[
   A=\sum_{i=2}^{d}(e_1\otimes e_i\otimes e_i+
         e_i\otimes e_1\otimes e_i+e_i\otimes e_i\otimes e_1).
\]
The section \(A+zB\) of \(\mathcal O(1)\) has \(M\ge d\) by infinity and \(F(A)\le3(d-1)^{2/3}<d\). Hence its order at zero is positive. Each matrix flattening has rank \(d\) there by disjoint nonempty row supports, so every cut gives order zero. Only this illustration uses the cited spectral existence result.
