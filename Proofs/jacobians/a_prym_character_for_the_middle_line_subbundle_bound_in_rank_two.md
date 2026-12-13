# Proof by the Prym projection

[Statement](../../Theorems/jacobians/a_prym_character_for_the_middle_line_subbundle_bound_in_rank_two.md). The connected kernel \(P\) of the norm is orthogonal to the image of \(J_Z\) by pullback, since pullback and norm are dual. The restriction of the Jacobian polarization to \(P\) has kernel their intersection, killed by two since the norm of a pullback is doubling. The induced map \(J_C/P\to J_Z\) is an isogeny. By properness and dimension, filling \(\operatorname{Pic}^s Z\) by norms is therefore equivalent to meeting every coset of \(P\).

Apply the [abelian cover test](a_theta_test_for_rank_m_bundles_on_the_multiplication_cover.md) with \(e=m=2\). For \(B_1\) and \(s\le b/3\) the [collision bound](sublines_of_the_plane_of_exact_forms_and_frobenius_pencils.md) gives dimension \(b-2s=g_Z-1\) for the degree-\(s\) locus. Use the [ordinary orbit criterion](an_ordinary_character_at_the_first_line_subbundle_threshold_of_exact_differentials.md) with \(\epsilon=-1\).

## Bounding the subline locus

Now suppose \(b=4s\) and use the first criterion. Saturate the image of \(L\to G\) to a line \(N\) of degree \(s+r\), \(0\le r\le s\). The choice \(L=N(-E)\) costs at most \(r\) parameters. For fixed \(r\) it suffices to bound the dimension of the possible \(N\) in the Picard variety by \(2s-r\).

The tangent space to the scheme of saturated sublines at this inclusion has dimension
\[
   h^0((\det G)N^{-2})=2s-2r+h^0(K_C N^2(\det G)^{-1}).
\]
This follows by writing first-order deformations locally as graphs in \(G/N\) and applying Riemann–Roch. The bound follows wherever the last summand is at most \(r\). Otherwise the line in that summand lies in \(W^r_{2s+2r}(C)\). For \(r=0\) use the effective divisor bound. For \(r\ge1\), \(3r\le 2s+2r\le4s\) and the [special-series estimate](a_dimension_bound_for_special_series_away_from_low_genus_double_quotients.md) gives dimension at most \(2s-r\). The squaring map on the Picard variety is finite, as required.

## Saturation

For the second criterion put \(K=K_C\). A line of degree \(s\) mapping nontrivially to \(G\) is \(N(-D)\) for a saturated subline \(N\) of degree \(t\ge s\) and \(D\) effective of degree \(t-s\). It suffices to show that the possible \(N\) have dimension at most
\[
                             h=3s-t
\]
in the Picard variety. Only finitely many \(t\) arise. Use strata with all degrees and dimensions below fixed, writing \(w\) for the dimension of the image in the Picard variety of an irreducible family of saturated sublines. The tangent to the scheme of such sublines is
\[
                    H^0(A),\qquad A=K N^{-2}.
\]
In particular \(w\le h^0(A)\).

For \(t\le2s\) the preceding argument applies verbatim to that stratum. For \(t\ge 5s/2\), \(K N^{-3}\) is effective of degree \(8s-3t\le h\), and cubing is finite. Hence assume
\[
                 s/2<h<s,\qquad w>h .
\]
Write \(F\) for the fixed divisor of \(A\), of degree \(f\), and \(M=A(-F)\). Then
\[
          n=\deg M=2s+2h-f,\qquad k=h^0(M)-1\ge h .
\]
The moving lines \(M\) vary in at least \(w-f\) dimensions since squaring on the Picard variety is finite.

## Genus estimates for the moving series

We spell out the numerical bounds used here. For a basepoint-free complete series of dimension \(r\ge2\) and degree \(d\), let \(q\) be the degree to the normalized image of genus \(j\). The map is separable, the induced series is complete, and
\[
           j\le \sum_{i\ge1}\max(0,d/q-1-i(r-1)).
\]
Indeed inseparability would give an \(r\)-dimensional series of smaller degree by taking roots of the ratios, contradicting completeness after multiplying sections. The genus bound is Castelnuovo's. Equivalently use the [generic hyperplane argument](a_dimension_bound_for_special_series_away_from_low_genus_double_quotients.md#tangent-bound) on the normalized image. On the generic hyperplane divisor the restrictions of degree-one sections have dimension \(r\). By field Kneser and primitivity their products in degree \(i\) span at least \(\min(d/q,1+i(r-1))\) dimensions. These bound the successive differences of the complete Hilbert function below. Sum and apply Riemann–Roch.

For \(M\) one has \(q<6\) by \(n/k<6\). If \(q\ge3\), \(n/q<2k\). Clifford forces \(j=n/q-k\). This is at most \((2s-h)/3,(s-h)/2,(2s-3h)/5\) for \(q=3,4,5\) respectively. All contradict the [small quotient bounds](multiplication_covers_with_small_a_number_and_no_low_genus_quotients_of_small_degree.md).

For \(q=2\), write \(\delta=n/2\), so \(j>s\). We have \(\delta>s\), since otherwise Clifford or Riemann–Roch would give \(k\le s/2\). On the normalized image the inducing line \(L\) satisfies
\[
             h^0(L^2)\le 2\delta-s .
\]
This follows by Riemann–Roch if nonspecial and by Clifford otherwise. For a fixed quotient the [tangent estimate](a_dimension_bound_for_special_series_away_from_low_genus_double_quotients.md#tangent-bound) bounds the dimension of the possible lines by \(h^0(L^2)-3k\). The proof applies also if \(\delta>j-1\), since the only use of the degree range there is to ensure \(h^0(L^2)-k-1<\delta\). Here this follows from \(\delta\le s+h\le s+k\). There are only finitely many double quotients by finiteness of the automorphism group. Hence
\[
                   w\le f+2\delta-s-3k\le s-h<h .
\]
This excludes \(q=2\). Thus \(M\) is birational.

## What the fixed points force

Set \(P=K M^{-2}\). The same tangent estimate on \(C\) gives
\[
           w\le f+h^0(M^2)-3k
                =4h-f-3k+h^0(P) .
\]
In particular \(h^0(P)\ge f+1\). Since \(K N^{-3}\) is effective, the identity
\[
               N(F)= P(-F)\otimes K N^{-3}
\]
makes \(N(F)\) effective too.

**Fixed-divisor bound.** We claim
\[
                         w\le 2f+h^0(G)-1 .
\]
Fix a general value of the divisor \(F\) in this family. The remaining lines \(N\) still vary in at least \(w-f\) dimensions, by applying the fibre dimension estimate to the pairs \((N,F)\). For each inclusion and a nonzero section of \(N(F)\) take its projective image \([v]\) in \(H^0(G(F))\). The saturation recovers the inclusion \(N(F)\subset G(F)\), so the resulting set has dimension at least \(w-f\).

On a smooth open of a reduced component of the image the saturation varies algebraically. Indeed restrict to constant length of the common zero divisor of the two entries of the universal section. By generic flatness this is a relative effective Cartier divisor after shrinking, and dividing it out gives the line. For a first-order variation \(v'\), its projection modulo \(N(F)\) is the value on \(v\) of the infinitesimal variation of the saturated line. This follows by writing the moving line as a graph. Every such variation belongs to \(H^0(A)\) and vanishes along \(F\). Thus in the principal parts
\[
               G(F)/G
\]
the image of \(v'\) belongs to \(N(F)/N\), of length \(f\). This holds also for the radial direction \(v\). Consequently the projective tangent dimension is at most \(h^0(G)+f-1\), proving the bound. No separability of a chosen parameter space over its image is needed.

## Two incompatible series

The fixed-divisor bound forces \(f>0.24s\). Also \(f<s\), since otherwise the genus bound for \(M\) with \(n\le s+2h,\ k\ge h\) gives at most \(3s+6\). Indeed the first two terms sum to at most \(2s+h+1\), the third is at most \(s-h+2\), the fourth at most three and later terms vanish.

But \(P\) has degree \(2s-2h+2f\le s+2f\) and at least \(f+1\) sections. Apply the genus estimate to its moving part. The map has degree \(q\le6\), and the genus of its normalized image is at most
\[
           \sum_{i\ge1}\max(0,(s+2f)/q-1-i(f-1)).
\]
Each summand is convex in \(f\), so one need only substitute \(0.24s\) and \(s\). For \(s\ge1000\) the bounds for \(q=1,2,3,4,5,6\) are respectively at most
\[
                3.9s,\quad 0.8s,\quad 0.31s,\quad
                0.14s,\quad 0.06s,\quad 0.01s .
\]
They contradict the genus of \(C\) or the small quotient bounds. This proves the subline estimate.
