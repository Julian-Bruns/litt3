# Proof: Exact Bolza Verschiebung on \(\mathcal SU_B(2, \mathcal O_B) \cong \mathbf P^3\) and Complete Census of All \(\mathrm{SL}_2(\mathbf F_5)\)-Covers

Let \(k = \overline{\mathbf F}_5\) and \(B : y^2 = x^5 - x\) over \(\mathbf F_5\).

## Proof of Part 1

For \(B : y^2 = x^5 - x\), a generic divisor \(\{(x_1, y_1), (x_2, y_2)\}\) on \(J(B)\) has Cassels–Flynn Kummer coordinates \(K_1 = 1\), \(K_2 = x_1 + x_2\), \(K_3 = x_1 x_2\), and \(K_4 = (F_0(x_1, x_2) - 2 y_1 y_2)/(x_1 - x_2)^2\), where \(F_0(x_1, x_2) = (x_1 + x_2)(x_1^2 x_2^2 - 1)\). Eliminating \(y_1 y_2\) via \(4(x_1^5 - x_1)(x_2^5 - x_2) = (F_0 - K_4(x_1 - x_2)^2)^2\), dividing out \((x_1 - x_2)^2\), homogenizing with \(K_1\), and reducing modulo \(5\) yields the quartic surface \(\mathrm{Kum}(J(B)) \subset \mathbf P^3 = |2\Theta|\) given by
\[
K_5(X_0, X_1, X_2, X_3) = X_0^4 - X_0 X_1^2 X_2 - 2 X_0^2 X_2^2 + X_2^4 + 2 X_0^2 X_1 X_3 - 2 X_1 X_2^2 X_3 + X_1^2 X_3^2 + X_0 X_2 X_3^2 = 0,
\]
whose singular locus has Hilbert polynomial \(16\) (the \(16\) nodes of \(J(B)[2]\), all in \(\mathbf P^3(\mathbf F_5)\)).

The generators \(T : (x, y) \mapsto (x + 1, y)\), \(M : (x, y) \mapsto (2x, \sqrt{2}\,y)\), and \(S : (x, y) \mapsto (-1/x, y/x^3)\) of \(\operatorname{Aut}(B)/\langle\iota_B\rangle \cong \mathrm{PGL}_2(\mathbf F_5)\) act on \([X_0 : X_1 : X_2 : X_3]\) by the \(\mathbf F_5\)-matrices
\[
T = \begin{pmatrix} 1&0&0&0 \\ 2&1&0&0 \\ 1&1&1&0 \\ 4&1&2&1 \end{pmatrix}, \qquad
M = \begin{pmatrix} 1&0&0&0 \\ 0&2&0&0 \\ 0&0&4&0 \\ 0&0&0&3 \end{pmatrix}, \qquad
S = \begin{pmatrix} 0&0&1&0 \\ 0&4&0&0 \\ 1&0&0&0 \\ 0&0&0&1 \end{pmatrix},
\]
each fixing \(K_5\) identically. Translation on \(J(B)\) by \(T_0 = [(0, 0) - \infty] \in J(B)[2]\) acts linearly on \(\mathbf P^3\) by
\[
A_{T_0} = \begin{pmatrix} 0&0&1&0 \\ 0&0&0&1 \\ 4&0&0&0 \\ 0&4&0&0 \end{pmatrix}
\]
(verified on random Kummer points over \(\mathbf F_{125}\)), which also preserves \(K_5\) identically; conjugating \(A_{T_0}\) by \(\langle T, M, S\rangle\) generates all \(15\) nontrivial Heisenberg involutions \(A_T\) (\(T \in J(B)[2] \setminus \{0\}\)), all preserving \(K_5\). In the \(\mathbf F_5\)-eigenbasis of \(A_{T_0}\) (columns \((1, 0, 3, 0)^T, (0, 1, 0, 3)^T\) for eigenvalue \(3\) and \((1, 0, 2, 0)^T, (0, 1, 0, 2)^T\) for eigenvalue \(2\)), \(K_5\) takes the even Göpel form \(K_Y\).

Now consider the relative Frobenius pullback \(V = F_{\mathrm{rel}}^* : \mathcal SU_B(2, \mathcal O_B) \dashrightarrow \mathcal SU_B(2, \mathcal O_B)\) on \(\mathbf P^3\) (defined over \(\mathbf F_5\) since \(B\) is defined over \(\mathbf F_5\)).
1. **Degree \(5\):** Under Narasimhan–Ramanan, \(\mathcal O_{\mathbf P^3}(1)\) is the determinant of cohomology \(\mathcal L_\kappa = (\det R\Gamma(B, E \otimes \kappa))^{-1}\) for a theta characteristic \(\kappa\) on \(B\). By the projection formula, \(R\Gamma(B, F_{\mathrm{rel}}^* E \otimes \kappa) \cong R\Gamma(B, E \otimes F_{\mathrm{rel}, *}\kappa)\); since \(F_{\mathrm{rel}, *}\kappa\) has rank \(5\) and Euler characteristic \(5 \chi(\kappa) = 0\), we have \(V^* \mathcal O_{\mathbf P^3}(1) \cong \mathcal O_{\mathbf P^3}(5)\). Thus \(V\) is given by four homogeneous quintics \((f_0, f_1, f_2, f_3) \in \mathbf F_5[X_0, X_1, X_2, X_3]_5\).
2. **Restriction to \(\mathrm{Kum}(J(B))\):** Direct point counting gives \(L(B/\mathbf F_5, T) = (1 - 5 T^2)^2\), so the Frobenius endomorphism \(F\) of \(J(B)\) satisfies \(F^2 = +5\) and hence the abelian Verschiebung is \(V_{\mathrm{ab}} = +F\). On \(\mathrm{Kum}(J(B)) = J(B)/\{\pm 1\}\), \(V(L \oplus L^{-1}) = V_{\mathrm{ab}}(L) \oplus V_{\mathrm{ab}}(L)^{-1} = F(L) \oplus F(L)^{-1}\), so \(V|_{\mathrm{Kum}(J(B))}\) equals the coordinatewise \(5\)-th power map \([X_0^5 : X_1^5 : X_2^5 : X_3^5]\). Consequently \(f_i(X) - X_i^5\) vanishes on the irreducible quartic \(K_5 = 0\), whence
   \[
   f_i(X) = X_i^5 + L_i(X) K_5(X)
   \]
   for linear forms \(L_i(X) = \sum_j c_{ij} X_j \in \mathbf F_5[X]_1\).
3. **\(\operatorname{Aut}(B)\)-equivariance:** Since \(T, M, S\) are defined over \(\mathbf F_5\), they commute with \(V\) and satisfy \((A X)_i^5 = (A X^5)_i\) and \(K_5(A X) = K_5(X)\). Equivariance \(V(A X) = A V(X)\) therefore reduces to the linear commutation equation \(C A = A C\) for \(C = (c_{ij})\) and \(A \in \{T, M, S\}\). Direct linear algebra over \(\mathbf F_5\) shows that the commutant space has dimension \(1\), spanned by \(C = I_4\). Hence \(V(X) = [X_i^5 + c X_i K_5(X)]\) for a single scalar \(c \in \mathbf F_5\).
4. **Pinning down \(c = -1\):** On the Prym line \(L_P \subset \mathbf P^3\) corresponding to the eigenvalue-\(3\) eigenspace of \(A_{T_0}\) (parametrizing pushforwards \(\pi_* M\) from the étale double cover \(Z_3 \to B\), with \(L_P \cong E_{j=1728}/\{\pm 1\}\)), \(K_5|_{L_P}(s, t) = -s^4 + s^2 t^2 - t^4\) has four distinct roots of \(j\)-invariant \(3 \equiv 1728 \bmod 5\). Since \(V|_{L_P}\) must induce the degree-\(5\) Verschiebung endomorphism of the ordinary elliptic curve \(E_{j=1728} : y^2 = -u^4 + u^2 - 1\), the rational map \(u \mapsto (u^5 + c u f(u))/(1 + c f(u))\) must have degree \(5\) (no common factors) and pull back \(f(u)\) to \(f(u)\) times a square in \(\mathbf F_5(u)\). Checking all \(c \in \mathbf F_5\): \(c = 0\) is inseparable; \(c = 1\) has \(\gcd\) of degree \(4\) (collapsing to degree \(1\)); \(c = 2\) has \(\gcd\) of degree \(2\) (degree \(3\)); \(c = 3\) fails squareness; and \(c = 4 = -1\) has \(\gcd = 1\) and exact square quotient \((u^8 + 4u^4 + 1)^2\). Thus \(c = -1\) uniquely.

For \(V(X) = [X_i^5 - X_i K_5(X)]\), a point \(X \in \mathbf P^3(k)\) lies in the base locus if and only if \(X_i(X_i^4 - K_5(X)) = 0\) for all \(i\). Since \(K_5(X) = 0\) would force all \(X_i = 0\), we have \(K_5(X) \ne 0\); rescaling \(X\) by \(K_5(X)^{-1/4}\) gives \(X_i^4 = 1\) whenever \(X_i \ne 0\), hence \(X \in \mathbf P^3(\mathbf F_5)\) with \(K_5(X) = 1\). Evaluating \(K_5\) on all \(156\) points of \(\mathbf P^3(\mathbf F_5)\) yields the partition
\[
\#\{K_5 = 0\} = 16\;(1+15), \quad \#\{K_5 = 1\} = 80\;(20+30+30), \quad \#\{K_5 = 2\} = 20, \quad \#\{K_5 = 3\} = 0, \quad \#\{K_5 = 4\} = 40\;(10+30).
\]
The base ideal \((X_i^5 - X_i K_5(X))\) has Hilbert polynomial \(80\), and the Jacobian matrix of \((f_0, \dots, f_3)\) has maximal projective rank \(3\) at representatives of all three \(\operatorname{Aut}(B)\)-orbits of \(K_5 = 1\). Thus all \(80\) base points are simple, and generic fibers of \(V\) (also verified directly by saturation over \(\mathbf F_{125}\)) have cardinality \(5^3 - 80 = 45 = (5^3 + 2 \cdot 5)/3\).

## Proof of Part 2

By Lange–Stuhler's equivalence, an irreducible representation \(\rho : \pi_1^{\text{ét}}(B) \to \mathrm{SL}_2(\mathbf F_5)\) corresponds to a stable rank-\(2\) bundle \(E \in \mathcal SU_B(2, \mathcal O_B) = \mathbf P^3 \setminus \mathrm{Kum}(J(B))\) satisfying \(F_{\mathrm{abs}}^*(E) \cong E\). Since \(F_{\mathrm{abs}}^* = F_{\mathrm{rel}}^* \circ \mathrm{Frob}_5 = V \circ \mathrm{Frob}_5\), the fixed-point equation is
\[
X_i^{25} - X_i^5 K_5(X)^5 = \mu X_i \qquad (i = 0, 1, 2, 3,\ \mu \in k^*).
\]
On any affine chart, say \(X_0 = 1\), we have \(\mu = 1 - K_5^5\) and therefore for \(i = 1, 2, 3\):
\[
0 = x_i^{25} - K_5^5 x_i^5 - (1 - K_5^5) x_i = (x_i^{25} - x_i) - K_5^5(x_i^5 - x_i) = (x_i^5 - x_i)\Bigl((x_i^5 - x_i)^4 + 1 - K_5^5\Bigr).
\]
Whenever \(x_i, x_j \notin \mathbf F_5\), we obtain \((x_i^5 - x_i)^4 = (x_j^5 - x_j)^4 = K_5^5 - 1\), so \(x_j^5 - x_j = c(x_i^5 - x_i)\) for some \(c \in \mathbf F_5^*\), whence \((x_j - c x_i)^5 = x_j - c x_i\) and \(x_j = c x_i + d\) for some \(d \in \mathbf F_5\). Thus every point \(P \in \mathbf P^3(k) \setminus \mathbf P^3(\mathbf F_5)\) fixed by \(F_{\mathrm{abs}}^*\) lies on a **unique** \(\mathbf F_5\)-rational line \(L \subset \mathbf P^3(\mathbf F_5)\) (uniqueness holds because two distinct \(\mathbf F_5\)-lines intersect only in \(\mathbf P^3(\mathbf F_5)\)).

There are \((156 \cdot 155)/(6 \cdot 5) = 806\) \(\mathbf F_5\)-lines in \(\mathbf P^3(\mathbf F_5)\), splitting into \(19\) \(\operatorname{Aut}(B)\)-orbits. On each line \(L = \{p_1 + u p_2\}\) (\(p_1, p_2 \in \mathbf F_5^4\)), non-\(\mathbf F_5\), non-Kummer, non-base fixed points are precisely the roots of
\[
G_L(u) = (u^5 - u)^4 + 1 - K_5(p_1 + u p_2)^5 = 0
\]
after dividing out all powers of \(\gcd(G_L, u^5 - u)\) and \(\gcd(G_L, K_5(p_1 + u p_2))\). Direct factorization across all \(19\) \(\operatorname{Aut}(B)\)-orbits shows that every cleaned polynomial is squarefree, with irreducible factor degrees lying exclusively in \(\{3, 4, 6\}\), yielding:
- In \(\mathbf P^3(\mathbf F_5)\): \(60\) stable fixed points (\(K_5 \in \{2, 4\}\));
- Outside \(\mathbf P^3(\mathbf F_5)\), on the \(30\) Prym lines (the single \(\operatorname{Aut}(B)\)-orbit of the \(15\) pairs of eigenspace lines of \(A_T\)): \(30 \times 16 = 480\) points, all of degree \(4\) over \(\mathbf F_5\);
- Outside \(\mathbf P^3(\mathbf F_5)\), off the \(30\) Prym lines: \(4{,}960\) points, with residue-field degree breakdown \(960\) of degree \(3\), \(1{,}600\) of degree \(4\), and \(2{,}400\) of degree \(6\).

We now classify all \(5{,}500\) stable fixed points by the image \(H = \rho(\pi_1^{\text{ét}}(B)) \le \mathrm{SL}_2(\mathbf F_5)\). Since \(E\) is stable, \(\rho\) is irreducible over \(k\), so \(H\) is non-abelian and has no normal \(5\)-subgroup (ruling out \(C_5 \rtimes C_4\)). Every non-abelian subgroup of \(\mathrm{SL}_2(\mathbf F_5)\) contains \(-I\), so \(H/\{\pm I\} \le \mathrm{PSL}_2(\mathbf F_5) \cong A_5\) must be one of \(V_4\), \(S_3\), \(A_4\), or \(A_5\), corresponding to \(H \cong Q_8\), \(\mathrm{Dic}_3\), \(2 A_4 = \mathrm{SL}_2(\mathbf F_3)\), or \(\mathrm{SL}_2(\mathbf F_5)\).
- A bundle \(E\) lies on a Prym line for \(T \in J(B)[2] \setminus \{0\}\) if and only if \(E \otimes T \cong E\), which holds if and only if \(H\) has an index-\(2\) subgroup (i.e., \(H \cong Q_8\) or \(\mathrm{Dic}_3\)).
  - For \(H \cong Q_8\), \(E \otimes T \cong E\) for an isotropic \(V_4\)-subgroup of \(J(B)[2]\); there are \(15\) isotropic \(V_4\)-subgroups, each with \(4\) lifts (twists by \(J(B)[2]/V_4\)), giving exactly \(15 \times 4 = 60\) points—precisely the \(60\) points in \(\mathbf P^3(\mathbf F_5)\) (each confirmed fixed by \(3\) matrices \(A_T\)).
  - For \(H \cong \mathrm{Dic}_3\), \(E \otimes T \cong E\) for a unique \(T \in J(B)[2] \setminus \{0\}\), corresponding to one of the \(15\) étale double covers \(Z_3 \to B\), one of the \(4\) cyclic \(3\)-isogenies of \(E_{j=1728}\), and \(|J(B)[2]/\langle T \rangle| = 8\) \(2\)-torsion twists, giving exactly \(15 \times 4 \times 8 = 480\) points—precisely the \(480\) non-\(\mathbf F_5\) points on the \(30\) Prym lines.
- Every remaining point \(E\) (\(4{,}960\) points off the \(30\) Prym lines) has trivial stabilizer in \(\mathcal H_2\), so its \(\mathcal H_2\)-orbit has exact size \(16\), yielding \(4{,}960 / 16 = 310\) projective \(\mathrm{PGL}_2(\mathbf F_5)\)-isomorphism classes of representations with image \(A_4\) or \(A_5\) (note that \(\mathrm{GL}_2(\mathbf F_5)\)-conjugation identifies the two \(\mathrm{SL}_2(\mathbf F_5)\)-conjugacy classes of both \(2 A_4\) and \(\mathrm{SL}_2(\mathbf F_5)\), so each \(w_2 = 0\) \(A_4\)-cover or \(A_5\)-cover gives exactly one projective class in \(\mathbf P^3/\mathcal H_2\)).

## Proof of Part 3

To determine the exact number of \(2 A_4\)-covers among the \(310\) projective classes, consider any connected finite étale \(A_4\)-cover \(Z_4 \to B\), with Galois closure \(W_{12} \to W_3 \to B\) where \(W_3 \to B\) is cyclic of degree \(3\) and \(W_{12} \to W_3\) is a \(C_3\)-invariant \(V_4\)-cover corresponding to a \(C_3\)-invariant \(2\)-plane \(V \subset \operatorname{Prym}(W_3/B)[2] \cong \mathbf F_2^4\). Since \(3\) is odd, both \(H^2(A_4, \mathbf Z/2\mathbf Z) \to H^2(V_4, \mathbf Z/2\mathbf Z)^{C_3}\) and \(\operatorname{res} : H^2(B, \mathbf Z/2\mathbf Z) \to H^2(W_3, \mathbf Z/2\mathbf Z)\) are isomorphisms. Hence \(Z_4 \to B\) lifts to \(2 A_4 = Q_8 \rtimes C_3 \subset \mathrm{SL}_2(\mathbf F_5)\) if and only if \(W_{12} \to W_3\) lifts to \(Q_8\), if and only if \(V\) is isotropic for the Weil pairing on \(\operatorname{Prym}(W_3/B)[2]\).

The \(C_3\)-action on \(\operatorname{Prym}(W_3/B)[2] \cong \mathbf F_2^4\) is symplectic and fixed-point-free; there is a unique conjugacy class of such order-\(3\) elements in \(\mathrm{Sp}_4(\mathbf F_2) \cong S_6\) (cycle type \((3, 3)\)). Direct linear algebra over \(\mathbf F_2\) shows that among its \(5\) invariant \(2\)-planes, exactly \(3\) are isotropic (\(w_2 = 0\)) and \(2\) are non-isotropic (\(w_2 = 1\)). Direct computation on \(J(B)[3]\) over \(\mathbf F_{625}\) shows that the \(40\) cyclic degree-\(3\) covers \(W_3 \to B\) form two \(\operatorname{Aut}(B)\)-orbits of size \(20\) (\(W_1\)-type and \(W_2\)-type), and every line in \(\mathbf P(J(B)[3])\) has \(\operatorname{Frob}_5\)-orbit length \(2\) (since \(F^2 = 5 \equiv -1 \pmod 3\) acts trivially on lines while \(F\) fixes no line). Therefore:
1. Bolza \(B\) has exactly \(40 \times 3 = 120\) \(\mathrm{SL}_2(\mathbf F_5)\)-liftable \(A_4\)-covers (\(60\) above \(W_1\) and \(60\) above \(W_2\)), and every such cover has field of definition of **even** degree over \(\mathbf F_5\) (containing \(\mathbf F_{5^2}\)).
2. Subtracting \(120\) from \(310\) gives **exactly \(190\)** \(\mathrm{SL}_2(\mathbf F_5)\)-liftable finite étale \(A_5\)-covers of \(B\).

Grouping the \(310\) projective classes in \(\mathbf P^3/\mathcal H_2\) into \(\operatorname{Aut}(B)\)-orbits and \(\operatorname{Aut}(B) \times \operatorname{Gal}(k/\mathbf F_5)\)-orbits yields five \(\operatorname{Aut}(B) \times \operatorname{Gal}\)-orbits:
- \(d = 3\): \([60]\) (pure \(\operatorname{Aut}(B)\): \([60]\)),
- \(d = 4\): \([40, 60]\) (pure \(\operatorname{Aut}(B)\): \([20, 20, 60]\)),
- \(d = 6\): \([60, 90]\) (pure \(\operatorname{Aut}(B)\): \([20, 20, 20, 30, 30, 30]\)).

Because \(\operatorname{Aut}(B) \times \operatorname{Gal}(k/\mathbf F_5)\) preserves the monodromy group (\(A_4\) vs \(A_5\)) and every \(A_4\)-cover has even degree \(d \in \{4, 6\}\), the \(120\) \(A_4\)-covers must be a union of orbits from \(\{40\;(d=4),\, 60\;(d=4),\, 60\;(d=6),\, 90\;(d=6)\}\) summing to \(120\). The **unique** such subset is \(60\;(d=4) + 60\;(d=6) = 120\) (matching the \(60\) \(W_1\)-family covers over \(\mathbf F_{5^4}\) and the \(60\) \(W_2\)-family covers over \(\mathbf F_{5^6}\), where \(E_{j=2}[2]\) has \(\operatorname{Frob}_5\)-order \(3\) and \(\operatorname{lcm}(2, 3) = 6\)). The complementary orbits—\(60\;(d=3)\), \(40\;(d=4)\), and \(90\;(d=6)\)—are therefore precisely the \(190\) \(\mathrm{SL}_2(\mathbf F_5)\)-liftable \(A_5\)-covers of \(B\).

Finally, for any projective class defined over \(\mathbf F_{5^d}\) (\(d \in \{3, 4, 6\}\)), its representative bundle \(E\) is defined over \(B_{\mathbf F_{5^d}}\) and carries an isomorphism \(\phi : F_{\mathrm{abs}}^*(E) \xrightarrow{\sim} E\) defined over \(\mathbf F_{5^d}\). Rescaling \(\phi\) by \(\det(\phi)^{-1/2} \in \mathbf F_{5^{2d}}^*\) yields a \(\det = 1\) isomorphism \((E, \phi_1)\) over \(B_{\mathbf F_{5^{2d}}}\), whose Lange–Stuhler \(\mathrm{SL}_2(\mathbf F_5)\)-torsor \(\widetilde Z_{120} \to B_{\mathbf F_{5^{2d}}}\), quotient \(A_5\)-cover \(\widetilde Z_{60} \to B_{\mathbf F_{5^{2d}}}\), and degree-\(5\) subcover \(Z_5 = \widetilde Z_{60}/A_4 \to B_{\mathbf F_{5^{2d}}}\) are all defined over \(\mathbf F_{5^{2d}}\) (\(2d \in \{6, 8, 12\}\)). Applying the CM-field discriminant bound \(P < 16 q^2\) for geometrically simple abelian surfaces over \(\mathbf F_q\) (from [Complete degree-4 Bolza census](complete_degree_four_bolza_cover_census_and_all_group_degree_four_exclusions_for_s26_and_x_lambda.md)) with \(q = 5^{2d} \le 5^{12}\) gives \(P < 16 \cdot 5^{24}\) for all \(190\) covers (and \(P < 16 \cdot 5^{12} < 742{,}108{,}038{,}869\) for the \(60\) covers with \(d = 3\), excluding them for \(X_\lambda\)). \(\square\)
