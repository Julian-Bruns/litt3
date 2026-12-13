# Rank-two interpolation and the Tango locus inside Raynaud theta

Let \(X\) be a smooth projective connected curve of genus \(g=b+1\ge2\) over an algebraically closed field. Write \(W_m\subset\operatorname{Pic}^m X\) for the effective lines.

**Characteristic three.** Use absolute Frobenius and the [exact-forms bundle](../../Definitions/theta_cartier.md) \(B_1=F_*\mathcal O/\mathcal O\). For any line \(A\) of degree \(m\ge 2b/3\),
\[
 W_m A^{-1}\ \subseteq\ \Theta_{B_1}
 \quad\Longleftrightarrow\quad
 A\hookrightarrow B_1
 \quad\Longleftrightarrow\quad
 m=2b/3\ \text{and } A \text{ represents a Tango class}.
\]
Here the last condition means \(A=\mathcal O(\operatorname{div}(\omega)/3)\) for a nonzero rational exact differential \(\omega\) of triple divisor.

In particular, for \(m>2b/3\) and a general effective divisor \(D\) of degree \(m\), put \(T=\mathcal O(D)A^{-1}\). Then \(AT\) has a section and
\[
           F:H^1(T)\longrightarrow H^1(T^3)
\]
is bijective. One can impose this bijectivity for \(T\) times each of finitely many prescribed degree-zero lines. Over \(\overline{\mathbf F}_3\) one may also exclude any finite set of primes from the order of \(T\). This tests the first step of [ordinary character lifting](../sections/lifting_an_ordinary_character_section_makes_a_degree_zero_subline_positive.md). Lifting by that argument requires every step around the power orbit.

**Interpolation in any characteristic.** For a rank-two bundle \(E\), \(V\subset H^0(E)\) of dimension \(n\), set \(c=\max_{L\subset E}\dim(V\cap H^0(L))\) over line subbundles. At a general effective divisor \(D\) of degree \(d\),
\[
 \dim(V\cap H^0(E(-D)))=\max(0,n-2d,c-d).
\]
In particular, for any rank-two \(G\) of determinant \(K_X\) and any \(A\) of degree \(m\ge0\), the generic value of \(h^0(GT)\) on \(W_m A^{-1}\) is
\[
   \max\bigl(h^0(G A^{-1}),\ \max_{N\subset G} h^0(N A)-m\bigr).
\]

[Proof](../../Proofs/tango/rank_two_interpolation_and_the_tango_locus_inside_raynaud_theta.md)
