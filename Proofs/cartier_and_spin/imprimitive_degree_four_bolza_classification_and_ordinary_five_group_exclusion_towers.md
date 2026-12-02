# Proof of imprimitive degree-four Bolza classification and infinite ordinary \(5\)-group-by-Klein exclusion towers

[Statement](../../Theorems/cartier_and_spin/imprimitive_degree_four_bolza_classification_and_ordinary_five_group_exclusion_towers.md).

## 1. Classification of imprimitive degree-four spans with ordinary intermediate double cover

Let \(X\xleftarrow{2}Y\xleftarrow{2}Z\xrightarrow{g}B\) be a connected imprimitive degree-four common finite étale cover with \(g(X)=2\), \(g(Y)=3\), \(g(Z)=5\), and \(a(Y)=0\). Because \(p=5\nmid 2\), the trace decomposition \(H^0(Z,\omega_Z)=f_{Z/Y}^*H^0(Y,\omega_Y)\oplus\ker(\operatorname{Tr}_{Z/Y})\) is Cartier-stable with \(C_{Y/k}\) bijective on the first summand, whence
\[
 a(Z)\;\le\;\dim_k\ker(\operatorname{Tr}_{Z/Y})\;=\;g(Z)-g(Y)\;=\;2.
\]
Since \(g:Z\to B\) is finite étale, \(a(Z)\ge a(B)=2\), so \(a(Z)=2\). Applying [Galois descent at \(a(Z)=2\)](wronskian_automorphism_rigidity_galois_descent_at_a_number_two_and_small_degree_ordinary_exclusions.md), Part 2 to the \(C_2\)-cover \(Z\to Y\) yields a finite étale stack morphism \(\bar g:Y\to[B/H]\) for a subgroup \(H\le\operatorname{Aut}(B)\) of order dividing \(2\):
- \(H=1\) gives a finite étale morphism \(Y\to B\), impossible since \(a(Y)=0<2=a(B)\).
- \(H=C_2(\text{biell})\) gives a nonconstant morphism \(Y\to B/H\cong E_{j=0}\) onto the supersingular elliptic curve, impossible since \(Y\) is ordinary (\(\operatorname{Hom}(J_Y,E_{j=0})=0\)).

Hence \(H=\langle\iota\rangle\) is forced, and \(\bar g:Y\to[B/\langle\iota\rangle]=(\mathbf P^1;\mathbf P^1(\mathbf F_5)_2)\) is a finite étale stack morphism of degree \(\chi(Y)/\chi_{\mathrm{orb}}([B/\langle\iota\rangle])=(-4)/(-1)=4\). At every point \(y\in Y\) above \(p\in\mathbf P^1\), stack-étaleness gives \(e_y(\bar g)=1\) for \(p\notin\mathbf P^1(\mathbf F_5)\) and \(e_y(\bar g)=2\) for \(p\in\mathbf P^1(\mathbf F_5)\). Thus every fibre above \(\mathbf P^1(\mathbf F_5)\) has cycle type \((2,2)\) in \(S_4\). Since \(5\nmid 4!\) and all elements of cycle type \((2,2)\) in \(S_4\) lie in the normal Klein four-group \(V_4\trianglelefteq S_4\), the map \(\bar g:Y\to\mathbf P^1\) is a Galois \(V_4\)-cover branched at the \(6\) points \(\mathbf P^1(\mathbf F_5)\).

Writing \(n_a,n_b,n_c\) for the numbers of points of \(\mathbf P^1(\mathbf F_5)\) with inertia equal to the three nontrivial elements \(a,b,c\in V_4\), we have \(n_a+n_b+n_c=6\) and \(n_a\equiv n_b\equiv n_c\pmod2\), leaving only the unordered partitions \(\{4,2,0\}\) and \(\{2,2,2\}\):
- For \(\{4,2,0\}\), one quadratic subcover of \(Y\to\mathbf P^1\) is branched at all \(6\) points \(\mathbf P^1(\mathbf F_5)\), i.e. is \(B\) itself, forcing \(a(Y)\ge2\), contradicting \(a(Y)=0\).
- For \(\{2,2,2\}\), \(\mathbf P^1(\mathbf F_5)\) is partitioned into \(3\) pairs \(P_1\sqcup P_2\sqcup P_3\). Under \(\mathrm{PGL}_2(\mathbf F_5)\) (order \(120\)), the \(15\) partitions of \(\mathbf P^1(\mathbf F_5)\) into \(3\) pairs split into exactly \(2\) orbits (verified directly in Sage):
  1. **Orbit 1 (size \(5\))**, represented by \(\{0,\infty\},\{1,4\},\{2,3\}\) with quadratics \(q_1=x,\,q_2=x^2-1,\,q_3=x^2+1\) (\(u^2=q_2q_3\), \(v^2=q_1q_3\), \(w^2=q_1q_2\)). In canonical coordinates \([A:B:C]=[1/u:1/v:1/w]\), \((1/w^2+1/v^2)(1/w^2-1/v^2)=4/u^4\) yields the smooth plane quartic \(A^4+C^4-B^4=0\cong F_4\) (non-hyperelliptic). However, every connected étale double cover \(Y\to X\) of a genus-two curve \(X:y^2=q(x)h(x)\) (\(\deg q=2,\deg h=4\)) is given by \(v^2=q(x),\,w^2=h(x)\), where \(v^2=q(x)\) has genus \(0\), so \(Y\) is **always hyperelliptic** of genus \(3\). (Equivalently, any involution on a smooth plane quartic has a fixed eigenline in \(\mathbf P^2\) meeting the quartic in at least one point, so no smooth plane quartic admits a free involution.) Thus Orbit 1 cannot cover any genus-two curve étale.
  2. **Orbit 2 (size \(10\))**, represented by \(\{0,\infty\},\{1,3\},\{2,4\}\) with \(q_1=x,\,q_2=x^2+x+3,\,q_3=x^2+4x+3\), which satisfy the linear relation \(q_2-q_3=2q_1\). Setting \(t=v/w\) gives \(q_1/q_3=(1-t^2)/(2t^2)\), so \(s=tv/q_3\) satisfies the genus-zero conic \(2s^2+t^2=1\), parameterized by \(t=(2m^2-1)/(2m^2+1)\). Eliminating \(x\) from \(t^2=q_3/q_2\) yields the discriminant \(4t^4+t^2+4\), giving the explicit hyperelliptic model
     \[
      Y'_{222}\;:\;Z^2\;=\;4m^8+4m^4+4\;\cong\;(Z^2=m^8+m^4+1)
     \]
     (verified in Sage: squarefree, \(a(Y'_{222})=0\), \(5\)-rank \(3\), zeta numerator \((5T^2+2T+1)(5T^2-2T+1)^2\)).

Every free involution \(\sigma\) on a hyperelliptic genus-three curve \(Z^2=F_8(m)\) commutes with the hyperelliptic involution and descends to an involution \(M\in\operatorname{Aut}(\mathbf P^1,W_{Y'_{222}})\) fixing none of the \(8\) roots of \(F_8(m)\); sending the two fixed points of \(M\) to \(\{0,\infty\}\) puts \(F_8\) into even form \(\prod_{i=1}^4(u^2-u_i^2)\), where the unique free lift \(\sigma_-:(u,Z)\mapsto(-u,-Z)\) gives the genus-two quotient with branch points \(\{0,\infty,u_1^2,u_2^2,u_3^2,u_4^2\}\). Exhaustive enumeration in Sage over \(\mathbf F_{25}\) finds \(|\operatorname{Aut}(\mathbf P^1,W_{Y'_{222}})|=24\) (\(\cong S_4\)) with exactly \(9\) fixed-point-free involutions on \(W_{Y'_{222}}\), and explicit \(\mathrm{PGL}_2(\overline{\mathbf F}_5)\)-isomorphism checks confirm that **all \(9\)** genus-two quotients are isomorphic to \(X_{\mathrm{dih},1728}\) (which has \(2\) supersingular double covers).

## 2. Zariski-open exclusion on \(\mathcal U_0\)

On \(X:y^2=f(x)\) (\(\deg f=6\)), the \(15\) connected étale double covers \(Y:v^2=q(x),w^2=h(x)\) correspond to the \(15\) partitions \(f=qh\) (\(\deg q=2,\deg h=4\)), and \(J_Y\sim J_X\times E_Y\) where \(E_Y:w^2=h(x)\) is the elliptic double cover branched at the \(4\) roots of \(h\). Hence \(Y\) is ordinary if and only if \(X\) is ordinary and \(j(E_Y)\ne0\). Requiring \(X\) ordinary and \(j(E_Y)\ne0\) for all \(15\) four-element subsets of \(W_X\) defines a nonempty Zariski-open subset \(\mathcal U_0\subset\mathcal M_2(k)\). Direct Sage computation of all \(15\) cross-ratio \(j\)-invariants certifies \(0/15\) supersingular double covers on \(\mathcal S_{26}\bmod5\), \(X_\lambda\), \(X_{A_4,1728}\), and \(O_3\).

For every \(X\in\mathcal U_0\), every intermediate étale double cover \(Y\to X\) is ordinary, so by Part 1 an imprimitive degree-four common finite étale cover with \(B\) forces \(X\cong X_{\mathrm{dih},1728}\notin\mathcal U_0\) (since \(X_{\mathrm{dih},1728}\) has \(2/15\) supersingular double covers), a contradiction. Combining this with [degree-two and degree-three classification](wronskian_automorphism_rigidity_galois_descent_at_a_number_two_and_small_degree_ordinary_exclusions.md), Parts 3–4 shows that for \(X\in\mathcal U_0\setminus\{O_3\}\), no degree-\(2\), degree-\(3\) (Galois or non-Galois), or imprimitive degree-\(4\) cover of \(X\) maps étale to \(B\), leaving only primitive degree-four covers (\(A_4\) or \(S_4\)) at degree \(\le4\).

## 3. Infinite ordinary \(5\)-group-by-Klein exclusion towers

Let \(W/k\) be any smooth projective ordinary curve of genus \(g(W)\ge2\) (\(\gamma(W)=g(W)\)), and let \(\widetilde Z\to W\) be a connected finite étale Galois cover whose Galois group \(P\) is a finite \(5\)-group. By Riemann–Hurwitz, \(g(\widetilde Z)-1=|P|(g(W)-1)\). By the Deuring–Shafarevich formula for unramified \(p\)-group covers, the \(5\)-rank satisfies
\[
 \gamma(\widetilde Z)-1\;=\;|P|(\gamma(W)-1)\;=\;|P|(g(W)-1)\;=\;g(\widetilde Z)-1,
\]
so \(\gamma(\widetilde Z)=g(\widetilde Z)\), i.e. \(\widetilde Z\) is ordinary (\(a(\widetilde Z)=0\)). Every subcover \(Z\) of \(\widetilde Z\) therefore also has \(a(Z)=0\) and admits no separating morphism to any non-ordinary curve (in particular to \(B\)).

For \(X\in\mathcal U_0\), \(X\) is ordinary, every \(C_2\)-étale cover \(Y\to X\) is ordinary by definition of \(\mathcal U_0\), and every \(V_4\)-étale cover \(W\to X\) satisfies \(J_W\sim J_X\times E_{Y_1}\times E_{Y_2}\times E_{Y_3}\) where \(Y_1,Y_2,Y_3\to X\) are its three intermediate étale double covers, so \(W\) is also ordinary. Thus for any exact sequence \(1\to P\to G\to Q\to 1\) with \(P\) a finite \(5\)-group and \(Q\in\{1,C_2,V_4\}\), the intermediate quotient \(W=\widetilde Z/P\to X\) has Galois group \(Q\) and is ordinary, whence \(\widetilde Z\to W\) is an unramified \(5\)-group cover of an ordinary curve, forcing \(\widetilde Z\) and every intermediate subcover \(Z\) to be ordinary (\(a(Z)=0\)).
