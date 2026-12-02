# Exact \(O_3\)-factorization of cyclic degree-three Bolza spans on hyperelliptic curves, isogeny decomposition of \(J(O_{63})\), and exclusion of \(a(Z)\le2\) cyclic degree-three covers of \(O_{63}\)

Version 1.

Work over \(k=\overline{\mathbf F}_5\), with Bolza curve \(B:y^2=x^5-x\), \(O_3:Y^2=V^6+V^3+1\), and the ordinary genus-\(62\) Roquette companion \(O_{63}:y^2=x^{126}+x^{63}+1\).

1. **Exact \(O_3\)-factorization of cyclic degree-three Bolza spans on arbitrary hyperelliptic curves.** Let \(X/k\) be **any** smooth projective hyperelliptic curve of genus \(g\ge2\) with \(a(X)<2\) (in particular, any ordinary hyperelliptic curve of any genus \(g\ge2\)). Suppose \(f:Z\to X\) is a connected cyclic degree-three finite étale cover with \(a(Z)\le2\) carrying a finite étale morphism \(g:Z\to B\). Then:
   - The hyperelliptic involution \(\iota_X\) lifts to an order-two automorphism \(\tilde\iota\in\operatorname{Aut}(Z)\) generating \(\widetilde G=C_3\rtimes\langle\tilde\iota\rangle\cong S_3\), and \(g\) is \(\widetilde G\)-equivariant onto the unique conjugacy class of \(S_3\le\operatorname{Aut}(B)\) (not containing \(\iota_B\)), with quotient stack \([B/S_3]=(0;2,2,3,3)_{\mathrm{equi}}\) of cross-ratio \(\omega\) (\(\omega^2+\omega+1=0\)).
   - Consequently, \(X\) admits a **direct finite étale morphism** \(\Phi:X\to O_3\) of degree \(g-1\) commuting with the hyperelliptic involutions. (Conversely, pulling back the cyclic degree-three cover \(Z_{O_3}\to O_3\) along any finite étale \(\Phi:X\to O_3\) yields a cyclic degree-three common finite étale cover of \(X\) and \(B\).)

2. **Exact geometric isogeny decomposition of \(J(O_{63})\) and ramification barrier for \(E_{j=2}\).** Over \(\mathbf F_{5^6}\), the \(C_{63}\)-action decomposes \(H^1_{\text{ét}}(O_{63},\overline{\mathbf Q}_\ell)=\bigoplus_{j=1}^{62}V_j\) into \(62\) two-dimensional eigenspaces with \(\det(\mathrm{Frob}_{5^6}\mid V_j)=+5^6\) and real traces \(S_j=S_{63-j}\) (since \(5^3\equiv-1\pmod{63}\) and \(O_{63}\) is ordinary). Exact character-sum computation and cyclotomic resultant certification across all five divisor pieces \(d=\gcd(j,63)\in\{21,9,7,3,1\}\) give the geometric isogeny decomposition
   \[
    J(O_{63})\;\sim\;E_{j=2}^2\;\times\;E_{(d=9)}^6\;\times\;E_{(d=7)}^6\;\times\;A_{(d=3)}^6\;\times\;A_{(d=1)}^6
    \qquad(2+6+6+12+36=62),
   \]
   in which \(E_{j=2}\) occurs with **exact geometric multiplicity \(2\)**, coming solely from the existing ramified degree-\(21\) morphism \(\pi_{21}:O_{63}\to O_3\) (\(x\mapsto x^{21}\)). The complementary \(60\)-dimensional abelian subvariety \(B_{60}=\ker(\pi_{21,*})^0\subset J(O_{63})\) has cotangent annihilator \(\operatorname{Lie}(B_{60})^\perp=\langle x^{20}dx/y,\,x^{41}dx/y\rangle\subset H^0(O_{63},\omega_{O_{63}})\). Consequently:
   - **Every** nonconstant separable morphism \(O_{63}\to E_{j=2}\) pulls back \(H^0(E_{j=2},\omega_{E_{j=2}})\) into \(\langle x^{20}dx/y,\,x^{41}dx/y\rangle\), hence must ramify to order \(\ge21\) at all four points \(x\in\{0,\infty\}\) of \(O_{63}\).
   - \(O_{63}\) admits **no** finite étale morphism to \(O_3\), **no** finite étale morphism to any of the four ordinary genus-two covers of \(\mathcal S_6\bmod5\), and **no** finite étale morphism to \(E_{j=2}\).

3. **Unconditional exclusion of all cyclic degree-three covers of \(O_{63}\) with \(a(Z)\le2\).** Combining Parts 1 and 2, **no** connected cyclic degree-three finite étale cover \(Z\to O_{63}\) with \(a(Z)\le2\) admits a finite étale morphism \(Z\to B\). Every cyclic degree-three common finite étale cover of \(O_{63}\) and \(B\) (if one exists) must satisfy \(a(Z)\ge3\).

[Proof](../../Proofs/cartier_and_spin/o3_factorization_of_cyclic_degree_three_bolza_spans_and_o63_isogeny_exclusion.md).
