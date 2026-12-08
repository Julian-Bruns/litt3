# Wronskian automorphism rigidity, Galois descent at \(a(Z)=2\), and complete degree-two and degree-three Bolza classifications

Version 2.

Work over \(k=\overline{\mathbf F}_5\), with Bolza curve \(B:y^2=x^5-x\) and hyperelliptic involution \(\iota(x,y)=(x,-y)\).

1. **Exact Wronskian automorphism rigidity and canonical-plane uniqueness.** In the ordered basis \((\omega_1,\omega_2)=(x\,dx/y,\,dx/y)\) of \(H^0(B,\omega_B)\), the Bolza Wronskian identity \(W(\omega_2,\omega_1)^2=\omega_2\omega_1^5-\omega_2^5\omega_1\) has exact linear stabilizer inside \(\mathrm{GL}_2(k)\) (under \((\omega_1',\omega_2')^T=A(\omega_1,\omega_2)^T\) and \(W(\omega_2',\omega_1')=(\det A)W(\omega_2,\omega_1)\)) equal to
   \[
    G_B\;=\;\bigl\{\,\lambda M\;:\;M\in\mathrm{GL}_2(\mathbf F_5),\ \lambda\in\mathbf F_{25}^\times,\ \lambda^2=\det M\,\bigr\}\;\subset\;\mathrm{GL}_2(\mathbf F_{25})
   \]
   of order \(240\). This coincides with the faithful pullback image of \(\operatorname{Aut}(B)\cong\mathrm{SL}_2(\mathbf F_5)\rtimes C_2\) on \(H^0(B,\omega_B)\), via \(\varphi_{M,\lambda}(x,y)=\bigl((a_0x+b_0)/(c_0x+d_0),\,\lambda y/(c_0x+d_0)^3\bigr)\). Consequently, if \(g_1,g_2:Z\to B\) are any two separating morphisms from a smooth projective connected curve \(Z/k\) with the same pullback plane \(g_1^*H^0(B,\omega_B)=g_2^*H^0(B,\omega_B)\subset H^0(Z,\omega_Z)\), then there exists a unique \(\psi\in\operatorname{Aut}(B)\) such that \(g_2=\psi\circ g_1\).

2. **Unconditional Galois descent at \(a(Z)=2\) and small quotient stacks \([B/H]\).** Let \(f:Z\to X\) be a connected Galois finite étale cover with Galois group \(G\), and let \(g:Z\to B\) be a separating morphism whose pullback plane \(g^*H^0(B,\omega_B)\) is \(G\)-invariant (which holds automatically whenever \(a(Z)=2\), since then \(g^*H^0(B,\omega_B)=\ker(C_{Z/k})\)). Then there is a unique group homomorphism \(\rho:G\to\operatorname{Aut}(B)\) such that \(g\circ\gamma=\rho(\gamma)\circ g\) for all \(\gamma\in G\). Putting \(K=\ker(\rho)\) and \(H=\rho(G)\le\operatorname{Aut}(B)\), if \(g\) is finite étale then \(g\) factors through a finite étale \(H\)-equivariant map \(Z/K\to B\) and descends to a finite étale morphism of Deligne–Mumford stacks \(\bar g:X\to[B/H]\): at every point \(x\in X\) with image \(q=\bar g(x)\in B/H\), the completed local ring extension \(\widehat{\mathcal O}_{B/H,q}\hookrightarrow\widehat{\mathcal O}_{X,x}\) is isomorphic to \(\widehat{\mathcal O}_{B/H,q}\hookrightarrow\widehat{\mathcal O}_{B,b}\) (for \(b\in B\) over \(q\)), with exact ramification index \(e_x(\bar g)=|H_b|\). In particular:
   - If \(\gcd(|G|,30)=1\), then \(H=1\) and \(g\) descends directly to a finite étale morphism \(X\to B\) (impossible whenever \(a(X)<2\)).
   - If \(|G|=3\) and \(a(X)<2\), then \(H\cong C_3\) (unique conjugacy class in \(\operatorname{Aut}(B)\), with \(4\) fixed points) and \(\bar g\) factors through finite étale stack morphisms
     \[
      X\;\longrightarrow\;[B/C_3]\;=\;(\mathbf P^1;\,1_3,2_3,3_3,4_3)\;\xrightarrow{\;\deg 2\;}\;[B/(C_3\times\langle\iota\rangle)]\;=\;\mathcal S_6\bmod5.
     \]
   - Up to conjugacy in \(\operatorname{Aut}(B)\), the subgroups \(H\le\operatorname{Aut}(B)\) of orders \(2,3,4,5,6,8\) and their quotient orbifold signatures \([B/H]\) are:
     - order \(2\): \(\langle\iota\rangle\mapsto(0;2^6)\) and bielliptic \(C_2\mapsto(1;2,2)\) (with quotient \(E_{j=0}\) marked at two points of difference order \(3\));
     - order \(3\): \(C_3\mapsto(0;3^4)_{\mathrm{harm}}\);
     - order \(4\): \(V_4\mapsto(0;2^5)\) and \(C_4\mapsto(0;2,2,4,4)_{\mathrm{harm}}\);
     - order \(5\): \(C_5\mapsto(\text{wild};5)\);
     - order \(6\): \(C_3\times\langle\iota\rangle\mapsto(0;2,2,3,3)_{\mathrm{harm}}=\mathcal S_6\bmod5\), \(S_3\mapsto(0;2,2,3,3)\), and non-central \(C_6\mapsto(0;3,6,6)\);
     - order \(8\): \(Q_8\mapsto(0;4,4,4)\), \(D_8\mapsto(0;2,2,2,4)_{\mathrm{harm}}=(E_{j=1728},O/2)/\{\pm1\}\) (containing \(C_4\)), and \(C_8\mapsto(0;2,8,8)\).

3. **Complete degree-two classification across all of \(\mathcal M_2(k)\).** Let \(X/k\) be any smooth projective genus-two curve with \(X\not\cong B\) (so \(a(X)\in\{0,1\}\)). Every connected étale double cover \(Z\to X\) satisfies \(a(Z)\le a(X)+1\le2\). Consequently, \(X\) admits a connected degree-two common finite étale cover \(X\leftarrow Z\to B\) **if and only if**
   \[
    X\;\cong\;C_1\;:\;y^2=(z^2-1)(3z^4+2z^2+1)
   \]
   over \(k\) (a \(5\)-rank-\(1\) curve with bielliptic quotients \(E_{j=0}\) and \(E_{j=1}\)). In particular, no ordinary genus-two curve admits a degree-two étale cover carrying a separating morphism to \(B\).

4. **Complete degree-three classification across all ordinary genus-two curves (Galois and non-Galois).** Let \(X/k\) be any smooth projective ordinary genus-two curve (\(a(X)=0\)).
   - Every connected degree-three finite étale cover \(f:Z\to X\) (Galois or non-Galois) satisfies \(a(Z)\le2\). If \(Z\) admits a separating morphism \(g:Z\to B\), then \(a(Z)=2\), \(g^*H^0(B,\omega_B)=\ker(C_{Z/k})=\ker(\operatorname{Tr}_{Z/X})\), and \(\operatorname{Prym}(Z/X)\) is a superspecial abelian surface (\(J_Z\sim J_X\times J_B\)).
   - Every non-Galois degree-three finite étale cover \(Z\to X\) is hyperelliptic of genus \(4\) (with hyperelliptic involution \(\iota_Z\) covering \(\iota_X\)). Up to \(\operatorname{Aut}(B)\) and \(\operatorname{Gal}(\mathbf F_{625}/\mathbf F_5)\), there is a unique hyperelliptic degree-three finite étale cover \(Z_{\mathrm{hyp}}\to B\) commuting with the hyperelliptic involutions (arising from the \(4\) Frobenius-conjugate cyclic \(3\)-isogenies onto \(E_{j=1728}\)), and \(B\) itself is the **unique** genus-two degree-three hyperelliptic étale quotient of \(Z_{\mathrm{hyp}}\).
   - Consequently, \(X\) admits a connected degree-three common finite étale cover \(X\leftarrow Z\to B\) (**Galois or non-Galois**) **if and only if** \(X\cong O_3:y^2=x^6+x^3+1\) over \(k\), in which case \(Z\to X\) is necessarily cyclic Galois (\(C_3\)). Zero ordinary genus-two curves over \(k\) admit a non-Galois degree-three common finite étale cover with \(B\), and every ordinary genus-two curve \(X\not\cong O_3\)—including the three \(\mathbf F_{125}\)-conjugate covers of \(\mathcal S_6\bmod5\), \(\mathcal S_{26}\bmod5\), \(X_\lambda\), \(X_{\mathrm{split}}\), \(X_{\mathrm{dih},1728}\), and \(X_{A_4,1728}\)—has minimum common-cover degree \(\ge4\) (genus \(\ge5\)) with \(B\).

5. **Application to \(O_{63}\).** On the ordinary genus-\(62\) Roquette companion \(O_{63}:y^2=x^{126}+x^{63}+1\), no connected Galois finite étale cover \(Z\to O_{63}\) of degree coprime to \(30\) with \(a(Z)\le2\) admits a separating morphism \(Z\to B\); and any connected cyclic degree-three finite étale cover \(Z\to O_{63}\) with \(a(Z)\le2\) carrying a finite étale morphism \(Z\to B\) forces a direct finite étale stack morphism \(O_{63}\to[B/C_3]\) of degree \(183\) (hence a direct finite étale morphism \(O_{63}\to\mathcal S_6\bmod5\) of degree \(366\)).

[Proof](../../Proofs/cartier_and_spin/wronskian_automorphism_rigidity_galois_descent_at_a_number_two_and_small_degree_ordinary_exclusions.md).
