# Proof by the denominators of consecutive upper breaks

[Statement](../../../Theorems/quotient_geometry/local_actions/ramification_constraints.md).

Use Serre's lower groups \(G_i\), break function \(i_G\), and graded
maps \(\theta_i\). The standard inputs are in
[Serre, *Local Fields*, IV§1 Proposition4; IV§2 Propositions 7, 9, 10, 11;
VI§2 Theorem1′ and Proposition2, Corollary1′](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/Serre-Local.pdf#page=68).
These chapters assume a separable residue extension, so they apply to
the totally ramified extension \(k((z))/k((z))^G\).

## Break differences

Write the positive breaks as \(b_1<\cdots<b_\ell\), put \(s_i=s_{b_i}\), \(s_0=0\), and set
\[
             u_i=\frac{1}{|G|}\sum_{a=1}^{b_i}|G_a| .
\]
For each \(i\) take a complex irreducible \(V\) of \(G/G_{b_i+1}\) which is nontrivial on \(G_{b_i}\). It exists by the regular representation. The invariant spaces for the lower groups are zero through \(b_i\) by normality and full thereafter. Thus the Swan conductor is \(u_i\dim V\), an integer.

The last group \(G_{b_i}/G_{b_i+1}\) is central in this quotient by the lower commutator rule. It acts by scalars, so character orthogonality gives
\[
            (\dim V)^2\le [G:G_{b_i}]=p^{s_{i-1}} .
\]
Since irreducible degrees of a finite \(p\)-group are powers of \(p\), the denominator of \(u_i\) divides \(p^{\lfloor s_{i-1}/2\rfloor}\). Consequently
\[
 b_{i+1}-b_i=p^{s_i}(u_{i+1}-u_i)
           \ \in\ p^{\lceil s_i/2\rceil}\mathbf Z .
\]
Also \(\epsilon(G)+b_\ell=|G|u_\ell\) is divisible by \(p^{\lceil s_\ell/2\rceil}\). Subtract successive differences to obtain the assertion for every break. The quotient \(A=G/G_{b_i+1}\) has \(\epsilon(A)+b_i=p^{s_i}u_i\) by transitivity of differents, or by applying the Swan formula to its inflated regular representation. This gives the quotient assertion.

## Tame characters and positive breaks

Serre IV§2 Proposition9 gives
\(\theta_i(s\tau s^{-1})=\theta_0(s)^i\theta_i(\tau)\).
For a tame generator \(s\), the image of \(\theta_{b_i}\) is therefore
a vector space over \(\mathbf F_p(\theta_0(s)^{b_i})\). This gives
\(t\mid b_i(p^{r_i}-1)\). Proposition11 gives the common residue of
the positive breaks. It is nonzero here: the last ramification group
has an order-\(p\) element, whose break is prime to \(p\) by
Artin–Schreier reduction over the perfect residue field.

Finally, counting elements of each exact break gives
\[
 \epsilon=\sum_{\sigma\ne1}(i_G(\sigma)-1)
 =\sum_i b_i p^{d_i}(p^{r_i}-1),\qquad
 d_i=\sum_{j>i}r_j.
\]
Tame divisibility of each summand gives \(t\mid\epsilon\).
