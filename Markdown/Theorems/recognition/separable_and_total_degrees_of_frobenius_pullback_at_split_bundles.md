# Degrees of Frobenius pullback by splitting into blocks

Let \(X/k\) be a smooth projective connected curve of genus \(g\ge2\) and \(p\)-rank \(\gamma\) over an algebraically closed field of characteristic \(p>0\). Let \(F:X\to X^{(a)}\) be relative Frobenius, \(q=p^a\). On rank \(n\ge2\) bundles of trivial determinant the rational map
\[
 V_a:\mathrm{SU}_{X^{(a)}}(n)\dashrightarrow\mathrm{SU}_X(n),
 \qquad E\longmapsto F^*E
\]
is dominant. Its degrees satisfy
\[
                 \deg_{\rm sep}V_a\ \ge\ q^{\gamma(n-1)},
                    \qquad
                 \deg V_a\ \ge\ q^{g(n-1)} .
\]
In particular a general stable target has at least the first number of distinct antecedents. They may all be required to lie in any prescribed dense open of the source. When \(n\) is prime and \(n>g(p-1)\) the second bound holds for the **separable** degree by [Mehta–Pauly, Proposition 1.2](https://arxiv.org/pdf/math/0607565#page=1).

## Combining ranks

For fixed \(X,q\) write \(s_n,d_n\) for the separable and total degrees, with \(s_1=d_1=1\). For **any** partition \(n=n_1+\cdots+n_r\),
\[
 s_n\ge q^{\gamma(r-1)}\prod_i s_{n_i},\qquad
 d_n\ge q^{g(r-1)}\prod_i d_{n_i}.
\]
Thus for every prime \(\ell>g(p-1)\) and **every** \(n\ge\ell\),
\[
                   s_n\ge q^{g(\ell-1)+\gamma(n-\ell)}.
\]

The counts use one block sum on the stack, keeping an identification of the pullback. For a general sum of lines each specified point of that fibre has local length \(q^{(g-\gamma)(n-1)}\). These estimates impose no finiteness assumption over special targets.

[Proof](../../Proofs/recognition/separable_and_total_degrees_of_frobenius_pullback_at_split_bundles.md)
