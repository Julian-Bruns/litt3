# Proof by \(\mathbf F_q\)-jet invariance of Artin–Schreier principal parts

[Statement](../../Theorems/towers/wild_branching_along_a_clump_preserves_noncompactness.md). Write \(\wp(x)=x^p-x\).

## Jet invariance of finite-field Artin–Schreier subspaces

Fix an integer \(m\ge1\) and a finite subfield \(\mathbf F_q\subset k\). Inside the local field \(K=k((t))\) with valuation ring \(R=k[[t]]\), consider the \(\mathbf F_p\)-subspace
\[
  W_{q,m}(t) := \bigoplus_{\substack{1\le r\le m\\ p\nmid r}}\mathbf F_q\cdot t^{-r}
  \ \subset\ K/(R+\wp(K)).
\]
First, the displayed sum maps injectively into \(K/(R+\wp(K))\): if a nonzero sum \(h=\sum_{r\le m,\,p\nmid r}a_r t^{-r}\) of valuation \(-r_0<0\) (\(p\nmid r_0\)) satisfied \(h=u+(g^p-g)\) with \(u\in R\) and \(g\in K\), then \(v_t(g)\ge0\) would give \(h\in R\) while \(v_t(g)=-n<0\) would give \(v_t(u+g^p-g)=-pn\), contradicting \(p\nmid r_0\). Hence \(|W_{q,m}(t)|=q^{m-\lfloor m/p\rfloor}\).

Second, for any \(a\in\mathbf F_q\) and any \(1\le i\le m\), the class of \(a t^{-i}\) in \(K/(R+\wp(K))\) lies in \(W_{q,m}(t)\): if \(p\mid i\), write \(i=pi'\) and choose \(a'\in\mathbf F_q\) with \((a')^p=a\) (using that \(\mathbf F_q\) is perfect), so \(a t^{-pi'}-a' t^{-i'}=\wp(a' t^{-i'})\); descending induction on \(i\) reduces to \(p\nmid i\).

Third, let \(\phi:R\xrightarrow{\sim}R\) be any continuous \(k\)-algebra automorphism with \(\phi(t)\equiv\sum_{i=1}^m c_i t^i\pmod{t^{m+1}}\), where \(c_1\in\mathbf F_q^\times\) and \(c_2,\dots,c_m\in\mathbf F_q\). Write \(\phi(t)=t\,h(t)\) with \(h(t)\in R^\times\). Computing the inverse modulo \(t^m\) inside \(\mathbf F_q[t]/(t^m)\) gives \(h(t)^{-1}\equiv\sum_{s=0}^{m-1}b_s t^s\pmod{t^m}\) with all \(b_s\in\mathbf F_q\). For every \(a\in\mathbf F_q\) and \(1\le r\le m\), raising to the \(r\)-th power and multiplying by \(a t^{-r}\) (noting \(t^{-r}\cdot t^m R\subseteq R\)) expresses \(\phi(a t^{-r})\) modulo \(R\) as an \(\mathbf F_q\)-linear combination of \(t^{-1},\dots,t^{-r}\), whose class in \(K/(R+\wp(K))\) therefore lies in \(W_{q,m}(t)\). Because the truncated inverse series of \(\phi(t)\) in \(\mathbf F_q[[t]]/(t^{m+1})\) also has coefficients in \(\mathbf F_q\) with unit linear term, the same holds for \(\phi^{-1}\). Thus \(\phi\) induces a bijection on \(W_{q,m}(t)\). Moreover, the set of such truncated automorphisms is closed under composition and inversion.

## Canonical genuinely ramified Galois atlases

Let \(X/k\) be a smooth projective connected curve of genus \(g\ge2\), let \(S_X\subset X(k)\) be a nonempty finite subset with local uniformizers \(u_P\) (\(P\in S_X\)), and fix \(m\ge1\) and a finite subfield \(\mathbf F_q\subset k\). For each \(Q\in X(k)\), write \(K_Q=\widehat{k(X)}_Q\), \(R_Q=\widehat{\mathcal O}_{X,Q}\), and let \([h]_Q\) be the image of \(h\in k(X)\) in \(K_Q/(R_Q+\wp(K_Q))\). Define the \(\mathbf F_p\)-subspace
\[
  \mathcal W_{q,m}(X,S_X,u) := \Bigl\{[h]\in k(X)/\wp(k(X)) : [h]_Q=0\ \forall Q\notin S_X,\text{ and }[h]_P\in W_{q,m}(u_P)\ \forall P\in S_X\Bigr\}.
\]
The localization map \(\mathrm{pp}:\mathcal W_{q,m}(X,S_X,u)\to\bigoplus_{P\in S_X}W_{q,m}(u_P)\) has kernel \(\mathcal E(X)=\{[h]:[h]_Q=0\ \forall Q\in X(k)\}\cong H^1_{\mathrm{\acute{e}t}}(X,\mathbf F_p)\) of order \(p^{\gamma(X)}\), and we claim \(\mathrm{pp}\) is **surjective**.

Given any tuple \((h_P)_{P\in S_X}\in\bigoplus_{P\in S_X}W_{q,m}(u_P)\), put \(U_0=X\setminus S_X\) and choose an affine open neighborhood \(U_1\subset X\) of \(S_X\). Both \(U_0\) and \(U_1\) are affine (since \(S_X\ne\varnothing\)), so \(H^1(X,\mathcal O_X)=\mathcal O_X(U_0\cap U_1)/(\mathcal O_X(U_0)+\mathcal O_X(U_1))\). Since \(U_1\) is affine, choose \(h\in\mathcal O_X(mS_X)(U_1)\) with principal part \(h_P\bmod R_P\) at each \(P\in S_X\) and regular on \(U_1\setminus S_X\). Because \(k\) is algebraically closed, the \(p\)-linear Frobenius operator splits \(H^1(X,\mathcal O_X)=V_{\mathrm{ss}}\oplus V_{\mathrm{nilp}}\), so \(F-1\) is surjective on \(V_{\mathrm{ss}}\) and bijective on \(V_{\mathrm{nilp}}\), hence surjective on \(H^1(X,\mathcal O_X)\). Choose \(g\in\mathcal O_X(U_0\cap U_1)\), \(f_0\in\mathcal O_X(U_0)\), and \(f_1\in\mathcal O_X(U_1)\) with \(g^p-g=-h+f_0-f_1\). Then \(\tilde h:=h+f_1=f_0-\wp(g)\in k(X)\) satisfies \([\tilde h]_Q=[f_0]_Q=0\) for all \(Q\in U_0=X\setminus S_X\) and \([\tilde h]_P=[h]_P=h_P\) for all \(P\in S_X\). This proves surjectivity of \(\mathrm{pp}\).

Thus \(\mathcal W_{q,m}(X,S_X,u)\) is finite of order \(p^{\gamma(X)}q^{|S_X|(m-\lfloor m/p\rfloor)}\). By Artin–Schreier theory, adjoining roots of \(y^p-y=h\) for all \([h]\in\mathcal W_{q,m}(X,S_X,u)\) produces a smooth projective connected Galois abelian \(p\)-cover \(X_{q,m}\to X\) with group \(\operatorname{Gal}(X_{q,m}/X)\cong\operatorname{Hom}_{\mathbf F_p}(\mathcal W_{q,m}(X,S_X,u),\mathbf F_p)\). It is unramified outside \(S_X\), and at every \(P\in S_X\) surjectivity of \(\mathrm{pp}\) makes the completed local extension precisely \(L_{q,m}(P)/K_P\) of degree \(q^{m-\lfloor m/p\rfloor}\). Let \(A_{q,m}\to X\) be the subcover corresponding to \(\mathcal E(X)=\ker(\mathrm{pp})\); it is the canonical maximal elementary abelian étale \(p\)-cover of \(X\) (hence finite étale Galois over \(X\)). Under Pontryagin duality, the inertia group \(I_P\le\operatorname{Gal}(X_{q,m}/X)\) at \(P\in S_X\) annihilates \(\ker(\mathrm{pp}_P)\), so \(\langle I_P:P\in S_X\rangle\) annihilates \(\bigcap_{P\in S_X}\ker(\mathrm{pp}_P)=\mathcal E(X)\) and therefore equals \(\operatorname{Gal}(X_{q,m}/A_{q,m})\). Consequently \(X_{q,m}\to A_{q,m}\) is **genuinely ramified**: \(A_{q,m}\) is the maximal intermediate cover étale over \(A_{q,m}\).

When \(|S_X|=1\) and \(\gamma(X)=0\), we have \(\mathcal E(X)=0\), so \(A_{q,m}=X\) and \(X_{q,m}\to X\) is a Galois \(p\)-cover totally ramified at the unique point \(P\in S_X\) and unramified elsewhere. By the Deuring–Shafarevich formula, \(\gamma(X_{q,m})-1=e_P(\gamma(X)-1)+(e_P-1)=-1\), so \(\gamma(X_{q,m})=0\).

Note also that any two curve atlases \(X',X''\to\mathcal X\) of the same effective orbifold share a connected finite étale cover: every connected component of the normalization of \(X'\times_X X''\) has the same completed local Galois extension over every point of \(X\) as both \(X'\) and \(X''\), hence is finite étale over both.

## Induction to a single clump and common-cover equivalence

As in [tame clump branching](tame_branching_along_a_clump_preserves_noncompactness.md), induction on \(t\) reduces parts 1 and 2 to a single clump \(t=1\): an atlas \(X_{q_1,m_1}\to X\) ramified only at \(S_{X,1}\) is étale over every disjoint clump \(S_{X,j}\) (\(j\ge2\)), so pulling back the uniformizers at \(S_{X,j}\) preserves their truncated transition coefficients in \(\mathbf F_{q_j}\) on the lifted span constructed below.

Fix \(t=1\), drop the subscript \(1\), and put \(S_Z=f^{-1}(S_X)=g^{-1}(S_Y)\). Form \(W_1=X_{q,m}\times_X Z\) and \(W_2=Z\times_Y Y_{q,m}\). Since \(f,g\) are finite étale, \(W_1\to X_{q,m}\) and \(W_2\to Y_{q,m}\) are finite étale, while \(W_1\to Z\) and \(W_2\to Z\) are unramified outside \(S_Z\). At each \(z\in S_Z\), the completed extension of \(W_1\to Z\) is generated by \(W_{q,m}(f^*u_{f(z)})\), and that of \(W_2\to Z\) is generated by \(W_{q,m}(g^*v_{g(z)})\). By the jet-invariance lemma above, \(W_{q,m}(g^*v_{g(z)})=W_{q,m}(f^*u_{f(z)})\), so the two completed local Galois extensions of \(\widehat{k(Z)}_z\) are identical. Taking any connected component \(W\) of the normalization of \(W_1\times_Z W_2\) yields a smooth projective connected curve finite étale over both \(W_1\) and \(W_2\), and hence over both \(X_{q,m}\) and \(Y_{q,m}\). This proves part 1.

## Preservation of noncompactness and iteration

Assume now that \(X\xleftarrow{f}Z\xrightarrow{g}Y\) is coreless, and let \(X_{q,m}\to A_{q,m}\to X\) be the canonical tower constructed above (writing \(\pi:A_{q,m}\to X\) for the finite étale Galois map). Exactly as in the proof of [tame clump branching](tame_branching_along_a_clump_preserves_noncompactness.md), since \(H=\langle U_X,U_Y\rangle\le\operatorname{Aut}_k(M)\) is noncompact (by the [cored-span bridge](cored_orbifold_bridge.md)) and only finitely many double cosets of \(N_A=\operatorname{Gal}(M/k(A_{q,m}))\) have a core (by the [coreless dichotomy](one_coreless_etale_correspondence_gives_infinitely_many_at_fixed_prime_support.md)), there exists \(a=u_1v_1\cdots u_rv_r\in H\) (\(u_i\in U_X,v_i\in U_Y\)) with \(k(A_{q,m})\cap a(k(A_{q,m}))=k\) inside \(M\). Taking a connected component \(C_r\) of \((Z\times_Y Z^t)^{\times_X r}\) realizing outer legs \(K_X,a(K_X)\) and forming the compositum \(k(\widetilde W)=k(A_{q,m})\cdot k(C_r)\cdot a(k(A_{q,m}))\subset M\) yields a smooth projective connected curve \(\widetilde W\) with finite étale maps \(\tilde f,\tilde g:\widetilde W\to A_{q,m}\) such that
\[
  \tilde f^*k(A_{q,m})\cap\tilde g^*k(A_{q,m})=k,\qquad
  \tilde f^{-1}(S_{A_{q,m}})=\tilde g^{-1}(S_{A_{q,m}})=:S_{\widetilde W}.
\]

At each \(w\in S_{\widetilde W}\), put \(t_w:=(\pi\circ\tilde f)^*(u_{\pi(\tilde f(w))})\). Because \(\pi\circ\tilde f,\pi\circ\tilde g:\widetilde W\to X\) factor through the outer legs of \(C_r\subset(Z\times_Y Z^t)^{\times_X r}\), the local transition sending \(t_w\) to \((\pi\circ\tilde g)^*(u_{\pi(\tilde g(w))})\) is a composition of the local transitions \(f^*u_{f(z)}\leftrightarrow g^*v_{g(z)}\) and their inverses over \(z\in S_Z\). By closure of truncated \(\mathbf F_q\)-automorphisms under composition and inversion, its first \(m\) jet coefficients lie in \(\mathbf F_q\) with unit linear term. By the jet-invariance lemma,
\[
  W_{q,m}\bigl((\pi\circ\tilde g)^*u_{\pi(\tilde g(w))}\bigr) = W_{q,m}(t_w)
  \qquad\text{for every }w\in S_{\widetilde W}.
\]
Consequently, pulling back \(\mathcal W_{q,m}(X,S_X,u)\) along both \(\pi\circ\tilde f\) and \(\pi\circ\tilde g\) lands inside \(\mathcal W_{q,m}(\widetilde W,S_{\widetilde W},t)\). Letting \(\widetilde W_{q,m}\to\widetilde W\) be the canonical Galois cover for \(\mathcal W_{q,m}(\widetilde W,S_{\widetilde W},t)\) therefore produces finite morphisms
\[
  X_{q,m}\xleftarrow{\ \tilde f_{q,m}\ }\widetilde W_{q,m}\xrightarrow{\ \tilde g_{q,m}\ } X_{q,m}
\]
lifting \(\tilde f\) and \(\tilde g\). Outside \(S_{\widetilde W}\) the composites to \(A_{q,m}\) are unramified; at every point over \(w\in S_{\widetilde W}\), both \(\widetilde W_{q,m}\to\widetilde W\to A_{q,m}\) and \(X_{q,m}\to A_{q,m}\) have ramification index \(q^{m-\lfloor m/p\rfloor}\), so \(\tilde f_{q,m}\) and \(\tilde g_{q,m}\) have ramification index \(1\) everywhere and are hence **finite étale**. Clearly \(\tilde f_{q,m}^{-1}(S_{X_{q,m}})=S_{\widetilde W_{q,m}}=\tilde g_{q,m}^{-1}(S_{X_{q,m}})\) (and likewise for any disjoint clump).

Finally, put \(G_0=\operatorname{Gal}(k(\widetilde W_{q,m})/k(\widetilde W))\) and \(L=\tilde f_{q,m}^*k(X_{q,m})\cap\tilde g_{q,m}^*k(X_{q,m})\). Since \(X_{q,m}\to A_{q,m}\) is Galois and \(G_0\) fixes \(k(\widetilde W)\supseteq\tilde f^*k(A_{q,m}),\tilde g^*k(A_{q,m})\), the group \(G_0\) preserves both \(\tilde f_{q,m}^*k(X_{q,m})\) and \(\tilde g_{q,m}^*k(X_{q,m})\), hence preserves \(L\). Because \(X_{q,m}\to A_{q,m}\) is genuinely ramified while \(\widetilde W\to A_{q,m}\) is étale, \(\tilde f_{q,m}^*k(X_{q,m})\cap k(\widetilde W)=\tilde f^*k(A_{q,m})\) and \(\tilde g_{q,m}^*k(X_{q,m})\cap k(\widetilde W)=\tilde g^*k(A_{q,m})\). Thus
\[
  L^{G_0} = L\cap k(\widetilde W) = \tilde f^*k(A_{q,m})\cap\tilde g^*k(A_{q,m}) = k.
\]
Since \(G_0\) is finite and \(k\) is algebraically closed, \(L=k\). Therefore \(X_{q,m}\xleftarrow{\tilde f_{q,m}}\widetilde W_{q,m}\xrightarrow{\tilde g_{q,m}}X_{q,m}\) is a connected coreless bi-étale self-span preserving the matched clump, and the [coreless dichotomy](one_coreless_etale_correspondence_gives_infinitely_many_at_fixed_prime_support.md) gives noncompactness of \(\operatorname{Aut}_k(M)\) and infinitely many coreless normalized self-images at fixed finite prime support.

If both \(f:Z\to X\) and \(g:Z\to Y\) have finite \(p\)-group monodromy, then \(k(A_{q,m})\), \(k(C_r)\), and \(k(\widetilde W)\) all lie inside the common maximal pro-\(p\) étale field \(M^{\{p\}}=M_X^{\{p\}}=M_Y^{\{p\}}\) (taking \(a\in\langle U_X^{\{p\}},U_Y^{\{p\}}\rangle\le\operatorname{Aut}_k(M^{\{p\}})\), which is noncompact since \(f^*k(X)\cap g^*k(Y)=k\), and using that only finitely many double cosets at prime support \(\{p\}\) have a core). Thus both legs \(\tilde f,\tilde g:\widetilde W\to A_{q,m}\) have finite \(p\)-group monodromy; since \(\widetilde W_{q,m}\to\widetilde W\) is an abelian \(p\)-group Galois cover, the Galois closure of \(\widetilde W_{q,m}\to A_{q,m}\) is a finite \(p\)-group, and hence the monodromy groups of \(\tilde f_{q,m},\tilde g_{q,m}:\widetilde W_{q,m}\to X_{q,m}\) are finite \(p\)-groups as well. This propagates inductively across \(j=1,\dots,t\), and proves \(\operatorname{Aut}_k(M_{X_{q,m}}^{\{p\}})\) is noncompact.

For part 3, when \(k=\overline{\mathbf F}_p\) every finite set of jet coefficients lies in some finite subfield \(\mathbf F_q\subset k\). Since both [tame clump branching](tame_branching_along_a_clump_preserves_noncompactness.md) and part 2 produce a new connected coreless bi-étale self-span preserving the preimage of the clump, they can be iterated in any finite sequence.
