# Counting differences between families of Tango classes by resultants

Let \(\pi:Z\to V\) be connected finite étale of degree \(d\) between smooth projective connected curves over an algebraically closed field of characteristic three. Write \(g_V=b+1\ge2\). Use two disjoint nonempty finite families of [Tango classes](tango_pairs_and_five_term_relations_in_characteristic_three.md) on \(Z\), with each family Galois stable on the Galois closure over \(V\). For any differential \(h\) let \(n(h)\) count its distinct zeros.

## The base count

Take the product of the \(N\) cross differences. It descends to a nonzero section \(D\) of \(K_V^N\) with triple divisor. At a root \(P\) of \(D\) evaluate both families relative to the same origin, at any point above \(P\). This gives two lists of values in the canonical fibre, well defined together up to translation. Denote multiplicities by \(m_j(z)\), \(j=1,2\). Then
\[
  \frac1d\sum_{\alpha,\beta} n(\alpha-\beta)
         =\sum_{P\in\operatorname{supp}(D)}\sum_z m_1(z)m_2(z)
         \le 2bN/3 .
\]
Equality means **every** cross difference has only triple zeros. The left side divided by \(bN\) is a lower bound for the [distinct score](multiple_zeros_of_cartier_fixed_differentials_escaping_finite_sets.md). A transitive action on cross pairs gives the same count for each pair.

Both tests can use just the two monic polynomials with the indicated lists of roots. Use the resultant for \(D\). At each zero sum, over \(1\le i,j\) up to the two list sizes, the number of distinct common roots of the first polynomial with multiplicity at least \(i\) and the second with multiplicity at least \(j\). This uses gcds of initial Hasse derivatives.

## Two pairs on doubles

Take midpoints \(A,B\in\mathcal A_0(V)\) in the [Cartier quadratic map](the_cartier_quadratic_map_and_all_new_exact_classes_on_etale_doubles.md), with
\[
 q=\Psi(A),\qquad r=\Psi(B),\qquad \delta=A-B .
\]
Suppose \(q,r\) have nonzero square roots giving two disjoint pairs \(A\pm\sqrt q,B\pm\sqrt r\) on a common étale level. Then
\[
 D=(\delta^2-q-r)^2-qr=\Psi(-A-B)^2-qr.
\]
At each root count one, **two** if any of \(q,r,\delta\) vanish, **four** if all vanish. Independent square classes make all four counts equal. With \(\sqrt{qr}\) defined on \(V\), the two paired products are \(\delta^2-q-r\pm\sqrt{qr}\). For each separately count one per root and one extra where \(\delta=0\).

## Two opposite triples

Use [two disjoint Tango triples of opposite trace](six_tango_classes_on_a_quadric_and_a_cubic_in_characteristic_three.md), with coordinates \(T,U\) such that
\[
 f=T^3-T,\quad \hat f=U^3-U\quad\text{belong to }k(V),\qquad
 h=d\log f=-d\log\hat f.
\]
Write
\[
 T=S+g,\quad U=S-g,\qquad
 R=g^3-g,\quad L=S^3-S,\quad i^3=R^2-L^2=-f\hat f.
\]
All of \(R,L,i\) belong to \(k(V)\). The nine cross differences, up to sign, are
\[
              H_{a,c}=(1+(g+a)^2+(S+c)^2)h,\qquad a,c\in\mathbf F_3 .
\]

### A single cubic differential

The product of the nine displayed differences is the cube of the following nonzero regular section of \(K_V^3\)
\[
                 W=(i^2+R^2+L^2)h^3.
\]
For a section \(w\) on \(V\), let \(n(w)\) count its distinct zeros. Let \(j(w)\) count those at which \(h\) is a unit and \(i=0\), and \(m(w)\) those at which \(h\) has order at least two. Then
\[
       \frac1d\sum_{a,c} n(H_{a,c})
                      = n(W)+3j(W)+8m(W).
\]
If the two Artin–Schreier classes of \(R,L\) are independent, all nine counts are equal.

### One split component

If \(g\in k(V)\), there are three nonzero regular differentials
\[
              e_a=(1-i-(g+a)^2)h,\qquad W=e_0e_1e_{-1}.
\]
For each of them
\[
          \frac1d\sum_c n(H_{a,c})=n(e_a)+j(e_a)+2m(e_a).
\]
If \(L\) is nonsplit, the three counts on the left are equal. When \(S\) splits instead, exchange \(g,S\) and negate \(i\).

These formulas count on the prescribed cover even when the triples are already defined there without any extension. For [cubics over hyperelliptic genus three](all_tango_cubics_over_a_hyperelliptic_curve_of_genus_three.md#counting-all-differences) the entire test uses polynomials of degree at most twelve on a line.

[Proof](../../Proofs/cartier_and_spin/counting_differences_between_families_of_tango_classes_by_resultants.md)
