# Proof by translating a family by characteristic-primary torsion

[Statement](../../Theorems/primitives/a_polar_divisor_bound_for_families_of_lifts_through_frobenius_direct_images.md). Orders along divisors in \(J\) can be measured at the generic point of \(X\). Write \(K=k(X)\).

## The upper bound and ampleness

Use a large multiple \(mP\) so \(E(mP)\otimes T\) has zero first cohomology for every \(T\). Evaluation to principal parts is a square matrix of bundles on \(J\), generically invertible. Its determinant divisor has class \((\operatorname{rk}E)\Theta\) by the [determinant calculation](../sections/generation_of_stable_rank_two_bundles_by_cyclic_etale_covers.md#the-dimension-estimates), which adds one theta class per line in a filtration. The adjugate bounds \(D\) by this divisor.

Clearing \(D\) gives a nonzero section of \(M(P)\boxtimes\mathcal O_J(D)\) tensored with the normalized Poincaré bundle on \(X\times J\). Indeed there are no other divisorial poles and the product is smooth. Thus for general \(x\in X\) the twist of \(\mathcal O(D)\) by the Abel image of \(x\) has a section. If the reduced connected kernel of the polarization map contained a positive-dimensional abelian subvariety \(A\), the restriction to \(A\) would be numerically trivial, with isomorphism class independent of translation of \(A\) by symmetry of the polarization map. Restricting to a general translate forces this restriction after twisting to be trivial. The images of general \(x\) in \(A^\vee\) would therefore all be the same, impossible since the Abel image generates by differences. This proves ampleness. Effective divisors on an abelian variety are nef, giving the upper bound by intersection.

## Full poles in ranks one and two

For stable \(E\) of rank two and slope \(g-1\) use the [dimension estimates](../sections/generation_of_stable_rank_two_bundles_by_cyclic_etale_covers.md#the-dimension-estimates). For a line use the dimension of symmetric powers of \(X\). These give generic acyclicity. Let \(G\) be the upper elementary modification of \(E\) allowing the single polar direction \(b\ne0\), so \(G/E=k_P\). It is stable, since any subline in rank two gains at most one degree. The locus of \(T\) with \(H^1(G\otimes T)\ne0\) has dimension at most \(g-2\), applying the same estimates to \(K_X G^\vee\).

Thus near the generic point of every theta component, sections of \(G\otimes T\) form a line bundle and evaluating the polar coefficient is a map of lines. Its zero divisor is the determinant divisor of \(E\) there, by the restriction exact sequence. Inverting the evaluation gives precisely the lift. The leading polar coefficient along that component is a nonzero section of \(E\otimes T\). No nonzero \(\lambda\) kills it, since the kernel is zero or a line of degree at most \(g-2\), which acquires sections only in dimension at most \(g-2\). This proves the second assertion.

## The action on a principal part and on the generic fibre

Suppose \(E=F_*^a W\) and put \(G=J[q](k)\), of order \(q^\gamma\). Use \(R=k[z]/(z^q)\) at \(P\). For \(\tau\in G\) choose a rational frame of \(\tau\) regular and nonvanishing at \(P\). Trivialize \(\tau^q\) so that the \(q\)-th power of this frame becomes \(u_\tau\in K^\times\) with \(u_\tau(P)=1\). Write \(\bar u_\tau\in R\) for its jet. Changes of frame give factors in \(K^{\times q}\) with jet one. In the \(q^2\)-dimensional algebra over \(K^q\)
\[
                 V=K[z]/(z^q),\qquad
                 v_\tau=u_\tau^{-1}\bar u_\tau ,
\]
the classes of \(v_\tau\) thus multiply as \(G\) up to \(K^{\times q}\).

At the generic point of \(X\), in the indicated frames, \(s(T\otimes\tau)\) is a **linear** function of \(v_\tau\) with coefficients rational in \(T\). Scalars \(K^q\) in this assertion act on the output through their \(q\)-th roots. Indeed the projection formula identifies \(E\otimes\tau\) with \(E\) by multiplication inside the direct image by \(u_\tau\). A simple pole in \(E\) is a pole of order at most \(q\) in \(W\). Thus the input is multiplied by \(\bar u_\tau\), using the \(R\)-module of such parts. Lift with twist \(T\), multiply inside the generic fibre by \(u_\tau^{-1}\) and apply \(\lambda\). The lift is linear for the twisted scalar structure. This yields the asserted map on \(K\otimes_k R\) with that structure, equivalently on \(V\). For comparing divisorial orders the identifications of Poincaré lines under translation are regular isomorphisms by normalization at \(P\).

## Few of these vectors lie in a proper subspace

We show that every proper \(K^q\)-linear subspace contains \(v_\tau\) for a fraction at most \(\epsilon\) of \(G\). Assume \(h\ge2\), since otherwise the bound is trivial. The forms \(d\log u_\tau\) are the regular Cartier-fixed forms. Indeed the map has kernel \(J[q/p](k)\) by taking \(p\)-th roots in \(K\), and its image consists of regular fixed forms of dimension \(\gamma\) over \(\mathbf F_p\), the full fixed dimension by Artin–Schreier and Serre duality. They are independent over \(k\) on a prime-field basis by semilinearity. The evaluation is injective over the prime field at a general point because the set is finite.

If \(H\subset G\) has index less than \(p^{h-1}\), choose \(u=u_\tau,\ w=u_\sigma\) from \(H\) with independent logarithmic differentials and \(d\log u(P)\ne0\). This is possible since the evaluation image on \(H\) has dimension at least two. The \(v_\tau,v_\sigma\) generate \(V\) as a \(K^q\)-algebra. In fact reduction modulo \(z\) gives all \(K\) since \(u^{-1}\) is separating. Write \(w^{-1}=f(u^{-1})\) with \(f\) a polynomial over \(K^q\). In \(v_\sigma-f(v_\tau)\) the constant coefficient vanishes and the linear coefficient is
\[
             w^{-1}\left(\frac{dw}{w\,dz}(P)-
                    \frac{d\log w}{d\log u}\frac{du}{u\,dz}(P)\right)\ne0.
\]
Powers of this difference generate the successive graded pieces over the residue field, proving the claim.

Thus a proper subspace containing one of the units \(v_\tau\) has stabilizer of relative size at most \(\delta=p^{1-h}\) under multiplication by the \(v_\sigma\). Otherwise it would be an ideal containing a unit. If \(f_j\) is the maximum fraction in a proper subspace of dimension at most \(j\), then
\[
                          f_j^2\le\delta+f_{j-1},\qquad f_0=0 .
\]
Indeed average the fraction in the intersection of a maximizing subspace with its translate. The average is the square by the group law, and off the stabilizer the dimension drops. Induction gives \(f_j\le2\delta^{1/2^j}\), as needed.

## Descent of the maximal pole divisor

Let \(D_*\) be the coefficientwise maximum of the translates of \(D\) by \(G\). At each component of \(D_*\), the vectors giving a pole of smaller order than the maximum belong to a proper subspace by the linearity above. More explicitly take the leading coefficient map on the span of the \(v_\tau\) at that order. Its kernel is proper and the scalars are constant in the parameter \(T\). Hence
\[
                  \frac1{|G|}\sum_{\tau\in G} t_\tau^*D
                          \ \ge\ (1-\epsilon)D_* .
\]
The invariant divisor \(D_*\) descends along the étale isogeny \(J\to J/G\), and is ample since it dominates \(D\). Thus \(D_*^g/g!\) is a positive multiple of \(q^\gamma\) by abelian variety Riemann–Roch. Intersecting the inequality, with all translates numerically equivalent, proves the lower bound when \(\epsilon<1\). Otherwise it is vacuous.

On the indicated cyclic levels the genus grows and \(g-\gamma\) stays fixed. The span of fixed forms surjects onto jets of lengths tending to infinity at every point. The coefficients in degrees \(p^j-1\) on fixed forms are the \(p^j\)-th powers of their values. As many such coefficients as fit in the jet are linearly independent on the scalar extension, so \(h\) tends uniformly to infinity. The lower bound therefore tends to \(q\).
