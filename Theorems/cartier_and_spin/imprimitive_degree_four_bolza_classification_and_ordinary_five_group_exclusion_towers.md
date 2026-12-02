# Imprimitive degree-four Bolza classification and infinite ordinary \(5\)-group-by-Klein exclusion towers

Version 1.

Work over \(k=\overline{\mathbf F}_5\), with Bolza curve \(B:y^2=x^5-x\) and hyperelliptic involution \(\iota(x,y)=(x,-y)\).

1. **Exact classification of imprimitive degree-four Bolza spans with ordinary intermediate double cover.** Let \(X/k\) be any smooth projective genus-two curve, and let \(X\xleftarrow{\;2\;}Y\xleftarrow{\;2\;}Z\xrightarrow{\;g\;}B\) be a connected imprimitive degree-four common finite étale cover (i.e., \(Z\to X\) has Galois closure in \(\{C_4,V_4,D_8\}\)) whose intermediate étale double cover \(Y\to X\) is ordinary (\(a(Y)=0\)). Then:
   - \(Y\cong Y'_{222}:Z^2=m^8+m^4+1\) over \(k\) (the unique hyperelliptic ordinary \(V_4\)-cover of \([B/\langle\iota\rangle]=(0;2^6)\), while the other \(\mathrm{PGL}_2(\mathbf F_5)\)-orbit is the non-hyperelliptic Fermat quartic \(F_4:A^4+C^4-B^4=0\), which admits no free involution); and
   - \(X\cong X_{\mathrm{dih},1728}\) over \(k\) (every one of the \(9\) fixed-point-free involutions in \(\operatorname{Aut}(\mathbf P^1,W_{Y'_{222}})\cong S_4\) yields a genus-two quotient isomorphic to \(X_{\mathrm{dih},1728}\)).

2. **Zariski-open exclusion of all imprimitive degree-four spans.** Let \(\mathcal U_0\subset\mathcal M_2(k)\) be the Zariski-open dense locus of smooth projective ordinary genus-two curves \(X/k\) none of whose \(15\) four-element Weierstrass subsets has supersingular \(j\)-invariant \(j=0\) (equivalently, all \(15\) connected étale double covers \(Y\to X\) are ordinary). Certified points of \(\mathcal U_0\) include \(\mathcal S_{26}\bmod5\), \(X_\lambda\), \(X_{A_4,1728}\), and \(O_3\). For every \(X\in\mathcal U_0\):
   - \(X\) admits **no** imprimitive degree-four (\(C_4\), \(V_4\), or \(D_8\)) common finite étale cover with \(B\);
   - Combined with [Wronskian rigidity and degree-three classification](wronskian_automorphism_rigidity_galois_descent_at_a_number_two_and_small_degree_ordinary_exclusions.md), for every \(X\in\mathcal U_0\setminus\{O_3\}\) (in particular \(\mathcal S_{26}\bmod5\), \(X_\lambda\), and \(X_{A_4,1728}\)), any common finite étale cover \(X\leftarrow Z\to B\) of degree \(\le4\) over \(X\) must be a **primitive degree-four** cover (Galois closure \(A_4\) or \(S_4\)).

3. **Infinite ordinary \(5\)-group-by-Klein exclusion towers.**
   - For **every** ordinary smooth projective curve \(X/k\) of any genus \(g\ge2\) (including \(O_{63}\) and every ordinary genus-two curve), every connected finite étale \(5\)-group cover \(Z\to X\) (of any degree \(5^n\)) is ordinary (\(a(Z)=0\)), hence admits no separating morphism to \(B\) (or to any non-ordinary curve).
   - For every \(X\in\mathcal U_0\) and every finite group \(G\) fitting into an exact sequence \(1\to P\to G\to Q\to 1\) with \(P\) a finite \(5\)-group and \(Q\in\{1,C_2,V_4\}\) (including \(C_{5^n}\), dihedral groups \(D_{2\cdot5^n}\), and \(P\rtimes V_4\)), every connected Galois finite étale \(G\)-cover \(\widetilde Z\to X\) and every intermediate subcover \(X\leftarrow Z\leftarrow\widetilde Z\) is ordinary (\(a(Z)=0\)), hence admits no separating morphism to \(B\).

[Proof](../../Proofs/cartier_and_spin/imprimitive_degree_four_bolza_classification_and_ordinary_five_group_exclusion_towers.md).
