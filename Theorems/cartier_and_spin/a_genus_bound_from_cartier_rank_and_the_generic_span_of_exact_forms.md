# Genus and the ranks of all Cartier powers

Let \(X/k\) be a smooth projective connected curve of genus \(g\) over an algebraically closed field of characteristic \(p>0\). Write \(K=k(X)\), let \(C\) be Cartier on regular differentials and put
\[
 q=p^e,\qquad r_e=\operatorname{rank}C^e,\qquad
 u_e=\dim_{K^q}K^q(\ker C^e)\le q-1
\]
for \(e\ge1\), with \(r_0=g\). Put
\[
 b_e=\begin{cases}
       \min(u_e,q-2)& p\text{ odd and }r_e>0,\\
       u_e&\text{otherwise}.
     \end{cases}
\]
Then
\[
 \boxed{\quad g\le q r_e+\binom{b_e+1}{2}.\quad}
\]
For \(e=1\) this implies \(a(X)=g-r_1\le (1-1/p)g+(p-1)/2\), the bound in [van der Geer, Conjecture 14.3](https://arxiv.org/pdf/2112.08704#page=25).

On **every** connected finite étale cover \(Y\to X\) of degree \(n\), put \(G=1+n(g-1)\). Then
\[
 \operatorname{rank}C_Y^e\ \ge\
 \left\lceil\frac{G-\binom q2}{q}\right\rceil .
\]
In odd characteristic replace \(\binom q2\) by \(\binom{q-1}2\) whenever the rank upstairs is positive. This holds in particular if \(G>\binom q2\) or if \(r_e>0\) downstairs. The estimate eventually becomes vacuous as \(e\) increases at fixed genus. It gives no positive lower bound for the stable rank.

**Sharpness.** Equality holds at rank zero for every \(q\) on the Hermitian curve of degree \(q+1\). The original bound is attained at positive rank for \(q=2\) in every odd genus. For \(q=3\) the improved positive-rank bound is attained in genus four.

## Residual differentials

For a general reduced divisor \(D\) of degree \(r_e+j\), \(0\le j\le b_e\),
\[
 h^0(X,\omega_X(-qD))\le\binom{b_e-j+1}{2}.
\]
If \(r_{e-1}>r_e\), the generic rank over \(K^q\) of these sections is at most \(b_e-j\). It drops strictly with each further general point until zero.

For \(e=1\) both residual bounds with \(u_1\) in place of \(b_1\) also hold starting from **any** reduced divisor \(A\) of degree \(r_1\) on which evaluation of \(\operatorname{im} C\) is injective, followed by \(j\) general points. This fixed-divisor assertion uses a product argument independent of the exchange of general points.

[Proof](../../Proofs/cartier_and_spin/a_genus_bound_from_cartier_rank_and_the_generic_span_of_exact_forms.md) · [Jet ranks of arbitrary vector bundles](equal_successive_jet_ranks_and_pure_pole_multipliers.md)
