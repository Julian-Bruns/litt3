# Testing line subbundles on one abelian cover

Let \(X\) be a smooth projective connected curve of genus \(g\ge2\) over an algebraically closed field. Let \(P\subset J_X\) be an abelian subvariety of dimension \(h>0\), with restricted symmetric theta line \(M\) and polarization \(\lambda:P\to\widehat P\). Suppose \(\ker\lambda\) is killed by \(e\) and \(em\) is invertible in the field for a positive integer \(m\).

Let \(f:X\to\widehat P\) be the Abel map followed by the dual of the inclusion, using the Jacobian polarization. Pull \(m\lambda:P\to\widehat P\) back along \(f\) to form a connected finite étale cover \(u:Y\to X\) with second map \(j:Y\to P\). Put
\[
 L=M^m,\qquad r=h^0(P,L),\qquad \deg u=r^2,\qquad S=j^*L .
\]
Then \(\deg S/r^2=h/m\).

## The test at any degree

For **any** bundle \(B\) of rank at most \(m\), set
\[
 W=\{z\in P:H^0(X,B\otimes f^*z)\ne0\},\qquad
 N(z)=h^0(Y,u^*(B\otimes f^*z)\otimes S).
\]
Here \(P\) parametrizes degree-zero lines on \(\widehat P\). Then
\[
       W\ne\varnothing\quad\Longleftrightarrow\quad
       N(z)>0\text{ for general }z\quad\Longleftrightarrow\quad
       N(z)>0\text{ for every }z .
\]
In fact \(N(z)\ge r\max_{w\in P} h^0(X,B\otimes f^*w)\) everywhere.

For \(P=J_X\) take \(e=1\) and \(B=G A^{-1}\) with \(\deg A=t\). The test detects exactly whether \(G\) has a subline of degree at least \(t\), with **no assumption on its slope**. One can choose \(m\) larger than the rank, so this applies in every characteristic.

## Counting on the cover

Suppose now that \(B\) has rank \(m\). Let \(I\) parametrize \(z\in P\) with a nonzero section of \(B\otimes f^*z\) up to scalar, with the usual zero-scheme structure. Put \(n=-\chi(X,B)\).

* If \(W\) is finite, then for general \(z\)
  \[
                 N(z)=r\,\operatorname{length}\mathcal Q .
  \]
  Here \(\mathcal Q\) is the cokernel of the dual of a two-term presentation of the family cohomology in degrees zero and one. Its fibre is \(H^0(X,B\otimes f^*w)^\vee\) at \(w\). If \(I\) is finite, this length is exactly \(\operatorname{length} I\), including multiplicities.
* If \(I\) is nonempty of the expected dimension \(h-n-1\), then for general \(z\)
  \[
                        N(z)=r^2(h-n),
  \]
  with vanishing of the first cohomology upstairs.
* For \(1\le n\le h\) both general-twist formulas hold outside the inverse image under \(m\lambda\) of a translate of the sum of \(n-1\) copies of \(\pm f(X)\). For \(n\le0\) there is no exception. See the [exact jump locus and the counts over finite fibres](the_exact_exceptional_locus_for_sections_on_an_abelian_cover.md) when the incidence scheme is empty or has expected dimension.

## When the test line has degree zero after normalization

If \(h=ms\), there is a line \(L_0\) of degree \(s\) on \(X\) such that \(T=S\otimes u^*L_0^{-1}\) has order dividing \(em\). In particular \(u^*A\otimes T\) has sections for every line \(A\) of degree at least \(s+g-h\).

For a bundle \(G\) of rank at most \(m\) put \(W_s(G)=\{U\in\operatorname{Pic}^s X:H^0(GU^{-1})\ne0\}\). For fixed \(\alpha\in J_X\), the coset \(L_0\alpha^{-1}P\) meets \(W_s(G)\) exactly when \(u^*(G\otimes\alpha\otimes f^*z)\otimes T\) has sections for general \(z\in P\). This is the test with \(B=G\otimes\alpha L_0^{-1}\). See the [ordinary character criterion](an_ordinary_character_at_the_first_line_subbundle_threshold_of_exact_differentials.md).

[Proof](../../Proofs/jacobians/a_theta_test_for_rank_m_bundles_on_the_multiplication_cover.md)
