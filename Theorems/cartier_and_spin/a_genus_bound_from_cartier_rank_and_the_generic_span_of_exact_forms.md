# Genus and the ranks of all Cartier powers

Let \(X/k\) be a smooth projective connected curve of genus \(g\) over an algebraically closed field of characteristic \(p>0\). Write \(K=k(X)\), let \(C\) be Cartier on regular differentials and put
\[
 q=p^e,\qquad r_e=\operatorname{rank}C^e,\qquad
 u_e=\dim_{K^q}K^q(\ker C^e)\le q-1
\]
for \(e\ge1\), with \(r_0=g\). Then
\[
 \boxed{\quad g\le q r_e+\binom{u_e+1}{2}.\quad}
\]
In particular \(a(X)=g-r_1\le (1-1/p)g+(p-1)/2\), the bound in [van der Geer, Conjecture 14.3](https://arxiv.org/pdf/2112.08704#page=25).

On **every** connected finite étale cover \(Y\to X\) of degree \(n\),
\[
 \operatorname{rank}C_Y^e\ \ge\
 \left\lceil\frac{1+n(g-1)-q(q-1)/2}{q}\right\rceil .
\]
One may replace \(q(q-1)/2\) by \(\binom{u_e(Y)+1}{2}\) computed upstairs. The estimate eventually becomes vacuous as \(e\) increases at fixed genus. It gives no positive lower bound for the stable rank.

## Residual differentials

For a general reduced divisor \(D\) of degree \(r_e+j\), \(0\le j\le u_e\),
\[
 h^0(X,\omega_X(-qD))\le\binom{u_e-j+1}{2}.
\]
If \(r_{e-1}>r_e\), the generic rank over \(K^q\) of these sections is at most \(u_e-j\). It drops strictly with each further general point until zero.

For \(e=1\) both bounds on the residual space also hold starting from **any** reduced divisor \(A\) of degree \(r_1\) on which evaluation of \(\operatorname{im} C\) is injective, followed by \(j\) general points. This fixed-divisor assertion uses a product argument independent of the exchange of general points.

[Proof](../../Proofs/cartier_and_spin/a_genus_bound_from_cartier_rank_and_the_generic_span_of_exact_forms.md) · [Jet ranks of arbitrary vector bundles](equal_successive_jet_ranks_and_pure_pole_multipliers.md)
