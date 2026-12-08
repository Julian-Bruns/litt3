# Trace quotients determine the intersections of the Roquette étale fields

Fix \(p\ge5\), \(k=\overline{\mathbf F}_p\) and \(B:y^2=u^p-u\). Embed each \(R_r:y^2=x^{p^r}-x\) over this specific \(B\) by \(u=x+x^p+\cdots+x^{p^{r-1}}\). Write \(M_r\) for its maximal everywhere-étale field inside one separable closure of \(k(B)\). Then
\[
 M_r\cap M_s=M_{\gcd(r,s)}.
\]
The fields are Galois over the common base and linearly disjoint over this intersection. Containment holds exactly for divisibility of the exponents.

More generally, the elementary abelian covers of \(B\) unramified away from infinity, of upper break at most two, whose Artin–Schreier character classes are fixed by hyperelliptic inversion, correspond precisely to finite \(\mathbf F_p\)-subspaces \(L\subset k\). Adjoin the solutions of \(v^p-v=a u\) for \(a\in L\) and take the smooth model \(Y_L\). Intersection of the maximal étale fields corresponds to intersection of coefficient spaces. The only such cover of rank \(r-1\) with source geometrically isomorphic to \(R_r\) has coefficient space \(\ker(\mathrm{Tr}_{\mathbf F_{p^r}/\mathbf F_p})\).

At \(p=5\), take **all** degree-five Galois quotient maps from the positive control \(R_2\) to the fixed Bolza curve. Even the maximal étale field of the normalized compositum of these covers intersects \(M_3\) in exactly \(M_1\). This rules out obtaining the canonical degree-25 trace cover from these positive-control fields by composita and étale extensions over that fixed base. The unrestricted problem asks whether \(M_3\) and \(M_1\) are abstractly \(k\)-isomorphic.

The disjointness also survives **arbitrarily many iterations** of the explicit positive correspondence with its Bolza étale leg and its Roquette leg followed by the trace to Bolza. Allow intermediate Bolza coordinate changes fixing infinity and take any component of the iterated fibre product. Over the final infinity its local extension is elementary of rank equal to the word length \(m\), entirely of break two. Its character coefficient space is \(\ker(F+1)^m\), with \(F(c)=c^5\). In contrast the canonical \(R_3\) plane is \(\ker(F^2+F+1)\). Even the compositum of the Galois closures of all these words' maximal étale fields meets \(M_3\) only in \(M_1\). This computation concerns pointed iteration of the specified correspondence.

The field-intersection exclusion also holds when intermediate Bolza automorphisms move infinity. For these words the local ranks need not equal the word length. The obstruction instead comes from arithmetic Frobenius acting with order three on the proposed local character plane.

[Proof](../../Proofs/quotient_geometry/trace_quotients_determine_intersections_of_roquette_etale_fields.md)
