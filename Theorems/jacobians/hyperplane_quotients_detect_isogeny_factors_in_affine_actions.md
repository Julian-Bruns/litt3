# Hyperplane quotients detect isogeny factors in affine actions

Version 2. Let \(D\) be a smooth projective connected curve with an action of an elementary abelian \(p\)-group \(E\). Put \(U=D/E\) and let \(\mathcal H\) be the set of hyperplanes of \(E\), of size \(r=(|E|-1)/(p-1)\). There is an isogeny
\[
 JD\times (JU)^{r-1}\ \sim\ \prod_{H\in\mathcal H} J(D/H).
\]
For a normalizing action transitive on the hyperplanes, every additive geometric isogeny weight \(w\) therefore satisfies
\[
 w(JD)-w(JU)=r\big(w(J(D/H))-w(JU)\big)
\]
for any one \(H\). If a separating equivariant map \(D\to R\) retains the same affine action, and the weights on \(D/E,R/E\) agree and those on \(D/H,R/H\) agree, then every separating map \(D\to Y\) with hyperbolic target supported on positive-weight classes descends to \(R\). In particular an étale map descends étale. The intermediate quotient maps may ramify.

## Supersingular spectrum on the explicit affine Roquette levels

Take the degree-\((5q-4)\) affine level \(D\) of \(R_q:y^2=x^q-x\) in characteristic five, \(q=5^a\), \(a\ge3\) odd. Use its translation group \(E=\mathbf F_q\) and put \(C=D/\ker(\operatorname{Tr}_{\mathbf F_q/\mathbf F_5})\). Write \(\iota\) for the central involution. Let \(L_X(T)\) denote the monic characteristic polynomial of \(\mathbf F_{25}\)-Frobenius on \(H^1(X)\). There is an integer monic polynomial \(P_q\) of degree \(3q-6\) characterized by
\[
 P_q(T)^4=\frac{L_C(T)}{L_{C/\iota}(T)L_U(T)}.
\]
The supersingular dimension of \(JC\) is twice the number of roots of \(P_q\) of the form \(5\zeta\), with \(\zeta\) a root of unity, counted with multiplicity. One such root \(5\) comes from the quotient \(R_5\). If it accounts for the total, every separating Bolza map from \(D\) descends to \(R_q\). The extra roots of this form occur in even number. Hence on degree \(621\) an étale Bolza map requires at least two extra such roots in \(P_{125}\), whose degree is \(369\), and the supersingular dimension on that same degree-\(621\) source is at least \(186\).

Here is a one-variable trace formula for the roots \(\lambda\) of \(P_q\). Put \(K=2^{-(q-1)/4}\) and \(\mathbb F_Q=\mathbb F_{25^j}\) for \(j\ge1\). For \(Z^{q-1}\ne K\), let
\[
 s=\frac{3K}{K-Z^{q-1}},\qquad b=Z(s-1),\qquad
 A=(3Z+K^{-1/5}Z^{q/5})s-Z .
\]
The function \(A\) has only simple poles. With \(\chi_2(0)=0\) for the quadratic character,
\[
 \sum_{\lambda}\lambda^j
 =-\frac14\sum_{\substack{Z\in\mathbb F_Q\\Z^{q-1}\ne K}}
 \chi_2(b)\left(5\,\mathbf1_{\operatorname{Tr}_{\mathbb F_Q/\mathbb F_5}(A)=0}-1\right).
\]
The formula includes the normalization at all points of the compact curves. It also applies at \(q=5\) on the explicit field model in the proof, which retains an actual étale Bolza map and therefore the old root.

One can instead take the eigenvalues \(\alpha\) for \(\mathbf F_5\)-Frobenius in a single nontrivial odd translation character. Their squares are the roots of \(P_q\). The normalized polynomial on \(\alpha/\sqrt5\) is in \(\mathbb Z[1/5][T]\), is reciprocal with constant coefficient \(+1\), and has the inherited root \(-1\) for the character \(t\mapsto\exp(2\pi i t/5)\) and the positive \(\sqrt5\). Its power sums use a weighted trace histogram on \(\mathbf F_{5^j}\). The degree-\(369\) test becomes the search for cyclotomic factors after removing the one inherited \(T+1\). At most \(120\) eigenvalues can contribute to these extra factors, by the ordinary and dual ordinary slopes.

In the reduced field model \(L'^5-L'=A(Z)\), the projections defined by \(L'\) have degrees \(q-4\) on \(C/\iota\) and \(2(q-4)\) on \(C\), with all local indices at most two on both curves. At \(q=125\) the degree-\(242\) projection has a lift over \(\mathbb Z_5\) with smooth reduced branch divisor and smooth reduced inverse branch divisor. Two monic Hensel factors suffice to specify the lift to any precision, and the pushforward of its structure sheaf has the explicit frames described in the proof.

On degree \(621\), the normalized spectrum has exactly \(121\) unit roots. Their monic residual polynomial is
\[
 (T+1)(T^{12}-1)^{10}\pmod5.
\]
The inherited root \(-1\) has multiplicity one and there are no other roots of unity. The corresponding \(121\) unnormalized slopes are all \(1/2\). Consequently the degree-\(621\) affine level admits no finite étale map to Bolza.

[Proof](../../Proofs/jacobians/hyperplane_quotients_detect_isogeny_factors_in_affine_actions.md).
