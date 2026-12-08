# Complete degree-four Bolza cover census and unconditional all-group degree-four exclusions for \(\mathcal S_{26}\bmod5\) and \(X_\lambda\)

Version 1.

Work over \(k=\overline{\mathbf F}_5\), with Bolza curve \(B:y^2=x^5-x\). Because \(5\nmid4!\), every connected degree-four finite étale cover \(Z\to B\) (\(g(Z)=5\)) is tame with Galois closure in \(\{C_4,V_4,D_8,A_4,S_4\}\).

1. **Complete isogeny census of all degree-four finite étale covers of Bolza \(B\).** Writing \(J(Z)\sim J(B)\times\operatorname{Prym}(Z/B)\) (\(\dim\operatorname{Prym}(Z/B)=3\)), every connected degree-four finite étale cover \(Z\to B\) over \(k\) falls into one of four exhaustive classes, all defined over \(\mathbf F_{5^4}\) or \(\mathbf F_{5^6}\):
   - **Imprimitive (\(C_4,V_4,D_8\)):** all \(63\) étale double covers of the unique étale double \(Z_3:v^2=u^8-1\) of \(B\) (comprising \(28\) of type \((2,6)\) and \(35\) of type \((4,4)\)), defined over \(\mathbf F_{25}\), with \(\operatorname{Prym}(Z/B)\) belonging to four geometric isogeny types:
     \[
      E_{j=1728}\times A_{\mathrm{imp},2},\qquad E_{j=1728}\times E_{j=4a}^2,\qquad E_{j=1728}^3,\qquad E_{j=1728}^2\times E_{j=0},
     \]
     where \(L(A_{\mathrm{imp},2}/\mathbf F_{25})=625T^4-18T^2+1\) and \(L(E_{j=4a}/\mathbf F_{25})=25T^2+2T+1\).
   - **Primitive \(A_4\) above the superspecial cyclic degree-three orbit \(W_1=H_6/C_3\):** the \(40\) cyclic degree-three étale covers of \(B\) split into exactly \(2\) \(\operatorname{Aut}(B)\)-orbits of size \(20\), represented by the superspecial curve \(W_1:u^2+v^2+w^2=0,\,uvw=1\) (\(L(W_1/\mathbf F_{25})=(5T+1)^8\)) and \(W_2=O_3\times_{[B/C_3]}B\). Over \(W_1\), all \(5\) \(C_3\)-invariant \(V_4\)-subgroups of \(\operatorname{Prym}(W_1/B)[2]\) are defined over \(\mathbf F_{25}\) and have exact \(\mathbf F_{25}\)-Frobenius polynomials \((x^2+6x+25)^3\), \((x^2+6x+25)(x^2-6x+25)^2\), and \((x^2+6x+25)(x^2-2x+25)^2\), yielding only \(E_{j=1728}^3\) and \(E_{j=1728}\times E_{j=4a}^2\).
   - **Primitive \(A_4\) above \(W_2=O_3\times_{[B/C_3]}B\):** all \(5\) \(C_3\)-invariant \(V_4\)-subgroups of \(\operatorname{Prym}(W_2/B)[2]=J(O_3)[2]\) give \(\operatorname{Prym}(Z/B)=E_{O_3'}\times A_{W_2}\) defined over \(\mathbf F_{5^6}\), splitting into two orbits:
     - \(2\) covers with \(E_{O_3'}\cong E_{j=4}\) (\(\operatorname{Tr}_{\mathbf F_{5^6}}=-54\)) and \(\operatorname{Tr}_{\mathbf F_{5^6}}(A_{W_2,1})=-468\);
     - \(3\) covers with \(j(E_{O_3'})\) of minimal polynomial \(x^3+2x^2+x+3\) (\(\operatorname{Tr}_{\mathbf F_{5^6}}=-246\)) and \(\operatorname{Tr}_{\mathbf F_{5^6}}(A_{W_2,2})=-372\).
   - **Primitive \(S_4\) above the unique hyperelliptic non-Galois degree-three orbit \(Z_{\mathrm{hyp}}\):** by the \(S_4\)-character identity \(\operatorname{Ind}_{V_4'}^{S_4}(1)-\operatorname{Ind}_{D_8}^{S_4}(1)=\operatorname{Ind}_{S_3}^{S_4}(1)-1\) (for \(V_4'=\langle(12),(34)\rangle\subset D_8\)), \(\operatorname{Prym}(Z/B)\sim\operatorname{Prym}(Y_1/Z_{\mathrm{hyp}})\) for one of the \(3\) \(\tau\)-fixed (\(\mathbf F_{625}\)-rational) elements of \(\operatorname{Prym}(Z_{\mathrm{hyp}}/B)[2]\):
     - \(2\) isomorphic covers (`q_A`, `q_B`) with irreducible \(\mathbf F_{625}\)-Frobenius polynomial \(x^6-36x^5+1239x^4-23112x^3+774375x^2-14062500x+244140625\), which is **geometrically simple of dimension \(3\)** (cannot contain any genus-two Jacobian);
     - \(1\) cover (`q_A*q_B`) with \(\operatorname{Prym}(Z/B)\sim E_{S_4,1}^2\times E_{S_4,2}\) over \(\mathbf F_{625}\) (\((x^2-18x+625)^2\) and \(x^2+46x+625\)).

2. **Global absence of \(E_{j=2}\) at degree four and unconditional degree-\(\le4\) exclusion for \(\mathcal S_{26}\bmod5\).**
   - **No** connected degree-four finite étale cover \(Z\to B\) over \(k\) (imprimitive or primitive \(A_4,S_4\)) contains \(E_{j=2}\) as a geometric isogeny factor of \(J(Z)\).
   - Consequently, every genus-two curve \(X/k\) whose Jacobian has \(E_{j=2}\) as an isogeny factor—including \(\mathcal S_{26}\bmod5\), \(O_3\), and the three \(\mathbf F_{125}\)-conjugate covers of \(\mathcal S_6\bmod5\)—admits **no** degree-four common finite étale cover with \(B\).
   - Combined with [degree-three exclusions](wronskian_automorphism_rigidity_galois_descent_at_a_number_two_and_small_degree_ordinary_exclusions.md) and [imprimitive degree-four and \(5\)-group towers](imprimitive_degree_four_bolza_classification_and_ordinary_five_group_exclusion_towers.md), \(\mathcal S_{26}\bmod5\) admits **no** common finite étale cover with \(B\) of degree \(\le4\) (genus \(\le5\)) across **all** Galois and non-Galois groups, and no cover of degree \(5\) with Galois closure \(C_5\) or \(D_{10}\).

3. **CM-field discriminant bound and unconditional degree-\(\le4\) exclusion for \(X_\lambda\).**
   - By Part 1, every geometrically simple \(2\)-dimensional abelian subvariety of \(J(Z)\) for any degree-four finite étale cover \(Z\to B\) is geometrically isogenous to an abelian surface defined over \(\mathbf F_{5^6}\). For any abelian surface \(A/\mathbf F_q\) (\(q=5^6\)) with quartic Frobenius polynomial \(F_A(x)=(x^2-s_1x+q)(x^2-s_2x+q)\), the exact identity \(\operatorname{disc}(F_A)=q^2(s_1-s_2)^4(4q-s_1^2)(4q-s_2^2)\) implies that every prime \(P\ne5\) dividing the discriminant of its CM endomorphism field satisfies \(P<16q^2=16\cdot5^{12}=3{,}906{,}250{,}000\).
   - The genus-two curve \(X_\lambda:y^2=x(x-1)(x-2)(x-3)(x-\lambda)\) (\(\lambda^{11}+\lambda^2+\lambda+3=0\)) has geometrically simple Jacobian over \(k\) with \(\mathbf F_{5^{11}}\)-Frobenius polynomial \(x^4+10148x^3+51351902x^2+495507812500x+2384185791015625\), whose quartic CM field \(K_\lambda\) has discriminant \(2^{10}\cdot7^2\cdot11^3\cdot742108038869\), divisible by the prime \(P=742{,}108{,}038{,}869>16\cdot5^{12}\).
   - Consequently, \(X_\lambda\) admits **no** common finite étale cover with \(B\) of degree \(\le4\) (genus \(\le5\)) across **all** Galois and non-Galois groups, and no cover of degree \(5\) with Galois closure \(C_5\) or \(D_{10}\).

[Proof](../../Proofs/cartier_and_spin/complete_degree_four_bolza_cover_census_and_all_group_degree_four_exclusions_for_s26_and_x_lambda.md).
