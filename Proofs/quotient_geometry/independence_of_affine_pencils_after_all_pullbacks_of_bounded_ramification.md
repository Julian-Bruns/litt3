# Proof by separating the ramification at infinity

[Statement](../../Theorems/quotient_geometry/independence_of_affine_pencils_after_all_pullbacks_of_bounded_ramification.md). Write \(F=k((1/x))\) at infinity on the line. In a finite Galois extension of \(F\), let \(I^{a+}\) denote the union of the upper groups \(I^u\) for \(u>a\). We use compatibility of upper groups with quotients and of lower groups with subgroups (Herbrand's theorem and the definition of lower numbering).

Use \(a=0\) in the first case. In the second choose \(0<a<1\) with \(am>B_i\) for every prime-to-\(p\) part \(m\) of a pole order of \(J_i\).

## Separating the original pencils

For each pencil take the splitting field over \(F\) of the entire fibre at the generic point of the punctured disc. Pass to one common tame extension \(F'=k((s))\), \(s^d=1/x\), containing all their tame parts. The resulting Galois groups \(P_i\) are \(p\)-groups. Scaling the pencils acts by \(s\mapsto c_i s\), where \(c_i\in k^\times\) can be chosen freely.

The degree-\(p\) characters of \(P_i\) form a finite \(\mathbf F_p\)-space of Artin–Schreier classes. Each class has a unique reduced representative
\[
                   \sum_{j>0,\ p\nmid j} b_j s^{-j}.
\]
Indeed the regular part is killed by Hensel's lemma and powers divisible by \(p\) can be reduced. A nonzero class has break its largest exponent \(j\), as follows by applying a translation of the Artin–Schreier root to a monomial uniformizer in that root and \(s\).

Choose the \(c_i\) successively so no nonzero leading coefficient of exponent \(j\) in the new space, multiplied by \(c_i^{-j}\), belongs to the span of the earlier leading coefficients at that exponent. Only finitely many values are excluded. Thus no sum across spaces cancels its largest exponent. The wild groups over \(F'\) occur independently in the compositum. Indeed a proper subgroup of \(\prod P_i\) lies in a subgroup of index \(p\), giving a forbidden relation of characters.

For \(a=0\) this already gives independence of \(I^{a+}\). For \(a>0\) the \(P_i\) are elementary abelian. A character is trivial on \(I^{a+}\) exactly when its reduced exponent over \(F'\) is at most \(da\), by tame change of numbering. The no-cancellation property says this holds for a sum exactly when it holds for every summand. Dualizing gives
\[
              I^{a+}_{\rm compositum}=\prod_i I_i^{a+}.
\]
Here and below the groups on both sides are viewed by restriction, with one choice of place. Tame extension multiplies positive upper indices by \(d\) and does not change wild inertia.

## Passing to every permitted cover

Take connected finite étale \(D_i\to V_i\) of bound \(B_i\). In the new local splitting field for the composite pencil the restriction of \(I^{a+}\) to the original splitting field is **injective** as well as surjective.

Indeed write \(G\) for the new local group and \(H\) for the stabilizer of one sheet of the original pencil. Its index is the pole order \(e\). At upper index \(u>0\) the intersection \(G^u\cap H\) has upper index in \(H\) given by
\[
                v(u)=\int_0^u [G:G^s H]\,ds.
\]
To see this, write \(u\) and \(v\) as integrals of the relative sizes of lower groups of \(G,H\) up to the same lower index and divide their derivatives. For \(s>0\) the orbit size \([G^s:G^s\cap H]\) is a \(p\)-power dividing \(e\), by normality. Thus \(mu\le v(u)\le eu\). For \(u>a\) this exceeds \(B_i\). So an element of \(G^u\) fixing the old sheet fixes every new sheet above it. Apply this to all old sheets to prove injectivity.

Consequently the new local compositum still has the full product of the groups at \(a+\). Its restriction surjects onto the old product by compatibility with quotients, and each individual factor maps isomorphically.

## Global connectedness

In the global Galois closure of each composite pencil the normal closure of the local \(I^{a+}\) is the whole group. Otherwise we get a nontrivial Galois cover of the line branched only at infinity with all upper breaks at most \(a<1\). If inertia has order \(e>1\), its different exponent divided by \(e\) is at most \((1+a)(1-1/e)\), by the different formula in upper numbering. Riemann–Hurwitz gives \(2g-2<-2\). An unramified cover of the projective line is trivial as well.

The global group of the compositum contains each local \(I_i^{a+}\) separately and surjects to each global group. Conjugation therefore puts every global factor separately in the compositum group. The resulting full product acts transitively on the product of the fibres.

Finally, if \(p^2\) divides no pole order, local wild inertia has orbits of size one or \(p\) on the sheets. It embeds in a product of cyclic groups of order \(p\) by these actions. In the construction with \(g_i\), Riemann–Roch supplies the specified poles, \(dJ_i=df_i\), and the pole orders of \(J_i\) are \(p\) times those of \(g_i\).
