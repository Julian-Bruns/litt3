# Maps with one common Weierstrass fibre

Version 11. Let \(q=p^a\), \(p\ge5\), and \(R_q:y^2=x^q-x\) over \(\overline{\mathbf F}_p\).

## Counting maps with one fixed fibre on any source

Let \(h:C\to R_q\) be any connected finite étale cover, put \(D=h^{-1}(\infty)\) and \(s=q/p\). Use at each point of \(D\) the pulled-back uniformizer \(t\) with \(x=t^{-2}\) and \(y=t^{-q}(1-t^{2q-2})^{1/2}\). Define \(L_D\) to be the space of rational functions regular away from \(D\) with a Laurent expansion \(a_P t^{-s}+O(t^s)\) at every \(P\in D\). Put \(d=\dim L_D\), and let \(\mathcal L_D\subset k^D\) be its injective leading-coefficient image. The constant vector \(\mathbf1\) is outside \(\mathcal L_D\).

Every nonzero word of \(\mathcal L_D\) has support of size at least \(\lceil |D|/2\rceil\). The number of actual finite étale maps from \(C\) to \(R_q\) with the prescribed inverse fibre \(D\), up to target automorphisms, is at most
\[
 (q-2)^d\le(q-2)^{h^0(C,\mathcal O(sD))-1}.
\]
More precisely their directions are exactly the projective words in \(\mathcal L_D+k\mathbf1\) with all entries in \(\mu_{q-2}\) after scaling, with nonzero \(\mathbf1\)-component, for which the resulting ordinate \(Y\) has \(X^q-X=Y^2\) soluble in \(k(C)\). Each direction gives at most one embedded target field. For Bolza the bound is \(3^d\). On the explicit nonabelian source below the bound is sharp.

## Residues and a common ordinate differential in degree prime to five

For every \(q\) the sum of the entries of any word in \(\mathcal L_D\) is zero. For Bolza, assume \(5\nmid |D|\). If two étale maps share \(D\), their pulled-back ordinate differentials have ratio in \(\mu_8\), so target scalings can make the differentials identical. With this normalization, the leading \(t^{-1}\) words of the fifth roots of the polar ordinate coefficients belong to \(\mu_3^D\subset\mathbf F_{25}^D\). For any two normalized words \(w,z\) one has
\[
\sum_{P\in D} w_P z_P^5=|D|.
\]
After subtracting the reference word \(\mathbf1\), their \(\mathbf F_{25}\)-span is totally isotropic inside \(\mathbf1^\perp\) for the standard Hermitian form. At most one map modulo target automorphisms shares a prescribed normalized word. Distinct words of actual maps have Hamming distance at least \(\lceil |D|/2\rceil\) and divisible by five.

For \(q=p\ge5\), two maps sharing the fibre and the ordinate differential cannot have a nonconstant relative phase word using just the identity and one other phase. For prime-to-five Bolza maps this means the relative word of two distinct maps uses all three phases, with each nonidentity phase occurring at least five times. Thus the fibre determines the map when \(|D|<11\) and \(5\nmid |D|\). When \(d=\dim L_D\ge1\), at most \(2\cdot3^{d-1}\) distinct Bolza maps in degree prime to five share the fibre.

## A fixed-point bound for involution-equivariant maps

Let the source have an involution \(\iota\) with \(r\) geometric fixed points. Count étale Bolza maps intertwining \(\iota\) with hyperelliptic inversion, sharing a prescribed inverse Weierstrass fibre \(D\) of size \(N\) prime to five. Put \(r_D=|D\cap\operatorname{Fix}(\iota)|\). The relative normalized phase words have pairwise distance at least \((N+r-r_D)/2\), rounded up to a multiple of five. If their distance is at least \(\delta\), the number \(M\) of maps up to target automorphism satisfies \(M(M-1)\delta\le N\lfloor2M^2/3\rfloor\). For \(\delta>2N/3\), in particular \(M\le\delta/(\delta-2N/3)\).

## Wild stabilizers of a differential divisor

Let a finite \(p\)-group \(U\) act faithfully on a smooth connected projective curve, preserving the divisor of a nonzero regular differential \(\omega\). At a fixed point \(P\), the order of \(\omega\) is congruent to the different exponent of the quotient by \(U\) modulo \(|U|\). If every nonidentity element has lower break \(b\) at \(P\), this says \(|U|\mid \operatorname{ord}_P(\omega)+b+1\).

In particular, if \(U\ne1\) preserves the reduced infinity fibre of an étale map to \(R_q\), then every fixed point where \(U\) has pure lower break two belongs to that fibre and forces \(|U|\mid q\). On an affine refinement of \(R_{125}\), only the Bolza Weierstrass fibre through the full affine fixed point can have nontrivial translation stabilizer, and that stabilizer has at most order five.

## Abelian covers and a sharp nonabelian example

If \(h:C\to R_q\) is abelian, **every finite étale map \(C\to R_q\) with this same inverse infinity fibre differs from \(h\) by a target automorphism fixing infinity.** The abelian degree is unrestricted.

There is an exact classification when only the second *additive coordinate* descends. Let \(Y\in k(C)\) become the \(y\)-coordinate of an étale map to \(R_q\) on some connected étale refinement, with inverse infinity fibre the pullback of \(D\). Besides \(Y=cy\), \(c^2\in\mathbf F_q^\times\), the complete list is
\[
 z^2=x-b,\quad b\in\mathbf F_q,\quad z\in k(C),\qquad
 Y=c(y+\lambda z^q),\qquad (1+\lambda)/(1-\lambda)\in\mu_{q-2}.
\]
Here \(\lambda\ne0,\pm1\), and \(c^{2q-2}(1+\lambda)^{q-2}=1\). For each available \(z\) there are \(q-3\) nonzero choices of \(\lambda\). Each requires a connected étale extension of degree **exactly \(q\)** over \(C\) to acquire its abscissa. All solutions in these coordinates are obtained by adjoining a root of \(X^q-X=Y^2\).

In particular one marked fibre admits inequivalent maps in degree \(2q\) over \(R_q\). Over the double \(z^2=x-b\), the new source is an elementary abelian étale cover of degree \(q\). Its composite over the original \(R_q\) is Galois with group \(\mathbf F_q^+\rtimes\{\pm1\}\), with inversion action. The two embedded Roquette fields jointly generate its function field. This supplies explicit same-fibre self-correspondences for Bolza in degree ten and the genus-62 Roquette curve in degree 250.

For each fixed \(b\), all \(q-2\) directions occur **on one curve**, given over the double by \(2V^q-V=z^q y\). The maps have coordinates
\[
 X=c^2 z^2+2c^2\lambda V,\qquad Y=c(y+\lambda z^q).
\]
These \(q-2\) fields are the **entire list on that nonabelian source** with the specified pole fibre. Each nontrivial direction and the original map have constant function-field intersection. Their common infinity fibre is their only clump. Iteration therefore gives jointly minimal étale self-correspondences of unbounded degrees preserving that one fibre. Given any actual map from a common source to \(R_q\), its infinity divisor on the full étale tower supports infinitely many distinct embedded Roquette fields, while the other endpoint map is retained by pullback. Composing two of the explicit self-correspondences with distinct marked points and distinct quadratic subcovers yields a clumpless Roquette self-correspondence of degree at most \(4q^2\) on each side.

[Fourier support, the local code and the two maps](../../Proofs/quotient_geometry/one_weierstrass_fibre_on_abelian_roquette_covers.md).

## Two same-fibre Bolza maps in degree prime to five

Over \(\overline{\mathbf F}_5\), let \(C\) be the smooth model of
\[
w^2=3v^4+1,\qquad z^5-z=4/v^2.
\]
It is connected of genus \(13\). Put \(x=z+v^2-w/2\) and \(y=(w^5-w-v^{10})/(2v^5)\). The maps
\[
(x,y),\qquad (x+w,y+v^5)
\]
are both finite étale of degree \(12\) to Bolza. They have the same reduced inverse infinity fibre, denoted \(D\), and the same pulled-back ordinate differential. They are inequivalent, and every finite étale Bolza map with inverse infinity fibre \(D\) is equivalent to one of these two. In the normalized phase words their relative counts are \(2,5,5\). The involution \(v\mapsto-v\) has ordinary quotient of genus four and fixes exactly \(D\). An exact finite calculation using the superspecial Hermitian space shows that these are **all** the étale Bolza maps on \(C\), up to target automorphisms.
