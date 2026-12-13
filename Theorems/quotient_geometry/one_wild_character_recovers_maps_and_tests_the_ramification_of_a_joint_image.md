# One wild character recovers maps and tests the ramification of a joint image

Work over an algebraically closed field of characteristic \(p>0\). All curves are smooth, projective and connected. Write \(h=1\) for odd \(p\) and \(h=2\) for \(p=2\).

## One point for all degrees

Fix a curve \(Y\) of genus \(g\ge2\), **any one point** \(y\) and a parameter \(t\) there. Choose
\[
  p\nmid nm,\quad m\ge(p+1)n,\quad
  \gcd(n,m)=1,\quad p\nmid (m-n)/h,\qquad
  (1-1/p)n>h(2g+1),
\]
where \((m-n)/h\) is integral. Take one character
\[
  \xi:\pi_1(Y-\{y\})\longrightarrow\mathbf Z/p^2
  \quad\text{of local Witt class}\quad (t^{-n},t^{-m}) .
\]
It exists and has exact order \(p^2\). The choice \(n\equiv1\bmod p\) and \(m=n+h(pn+1)\) works for sufficiently large \(n\).

For every finite separable \(a:C\to Y\) étale above \(y\), **the restrictions of \(a^*\xi\) to inertia alone determine \(a\)**. Their nonzero locations give the whole fibre. Their values determine jets at the fibre. Given the jets, linear equations recover two generators of \(k(Y)\) on \(C\). This works on every finite étale refinement with the very same character. In particular two distinct maps give distinct local data even modulo arbitrary unramified characters.

On the maximal étale field of \(Y\), the stabilizer of the restriction of \(\xi\) in the geometric commensurator is exactly the deck group of \(Y\). See also the [finite representation of a whole correspondence](one_character_separates_all_etale_correspondences_and_their_refinements.md).

## Testing a supplied comparison

Let \(f:C\to X,\ g:C\to Y\) be finite separable maps of degrees \(d,e\). Write \(D\) for the normalization of their joint image.

* To recover the intermediate field \(k(D)\) over \(k(X)\), one may choose the single point \(y\) away from \(g(\operatorname{Ram}g\cup f^{-1}(f(\operatorname{Ram}f)))\). On a Galois closure of \(f\), two sheets have identical local data for the pulled-back character precisely when their maps to \(Y\) coincide. The resulting partition gives \(D\).
* To test \(D\to X\) for étaleness **directly on the given source**, put \(S=g(\operatorname{Ram} f)\). If \(S\) is empty this leg is étale. Otherwise take one character on \(Y-S\) of the above local form at each point of \(S\), using individual parameters. Use the stronger bounds
  \[
   (1-1/p)n>\max_{c\in C}(\delta_f(c)+\delta_g(c))
                    +2h(2g_Y+1)de,\qquad
   m=n+hR,
  \]
  where \(\delta\) denotes a different exponent, \(n\equiv1\bmod p\) and \(R>pn\) is coprime to \(p\,n\,d!\) with \(R\equiv1\bmod p\). For instance take \(R=pnd!+1\).

On the normalization of \(C\times_X C\), compare the two pullbacks of \(g^*\xi\) at **every point above \((c,c)\)** for \(c\in\operatorname{Ram} f\). Agreement on inertia everywhere in this test is equivalent to \(D\to X\) being étale. More precisely, the resulting equivalence classes of local sheets count the exact ramification index of \(D\to X\) at the image of \(c\). One may replace the Witt character in this local test by two order-\(p\) characters of respective local breaks \(n,n+h\).

The two maps recover a common finite étale cover exactly when this test succeeds and \(f,g\) have the same ramification indices pointwise. The procedure bounds the conductor for a given input. It gives no bound on a first common cover.

[Proof](../../Proofs/quotient_geometry/one_wild_character_recovers_maps_and_tests_the_ramification_of_a_joint_image.md)
