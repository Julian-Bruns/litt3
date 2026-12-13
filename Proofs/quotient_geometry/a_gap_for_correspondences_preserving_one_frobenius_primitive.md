# Contacts, local inertia and the full preserving relation

[Statement](../../Theorems/quotient_geometry/a_gap_for_correspondences_preserving_one_frobenius_primitive.md). View a regular class as an element of \(k(X)/k(X)^q\) regular modulo \(q\)-th powers everywhere. This description is equivalent to the local one by normality. Pullback by a finite separable map is injective on the field quotient, by pure inseparability.

## Finiteness and descent

Take a finite reduced union \(R\subset X^2\) of the stated images, with total degree \(n\) on either side. Its normalizations are étale over both factors. Put \(2b=2g_X-2=(m-1)s\). The total delta invariant satisfies
\[
                     \delta=R^2/2+bn\le n^2+bn
\]
by adjunction and the Hodge index theorem applied to the sum of the two fibres.

At each mark use a parameter in which the class has representative \(t^m\). At a pair of marks the local branches are graphs of invertible power series and there are at most \(m\) possible slopes. Two branches with the same slope have contact at least \(q-m+1\), since the difference of the \(m\)-th powers of their series has order at least \(q\). For the differential version at \(q=p\), the leading term \(c t^{m-1}dt\) again permits at most \(m\) slopes. For an automorphism \(t\mapsto t+a t^{i+1}+\cdots\) with \(a\ne0,\ i>0\), the difference in the differential at order \(m+i-1\) has coefficient \(ca(m+i)\). Apply this to the ratio under composition of two branches with the same slope. This gives the same contact bound and the same congruence on wild elements used below.

For each source mark there are \(n\) branches in all, distributed over \(s\) target marks and at most \(ms\) choices of mark and slope. Count all pairs at one mark once and all pairs of equal slope another \(q-m\) times. Cauchy–Schwarz gives
\[
 \delta\ \ge\ \frac{s}{2}\left(\frac{n^2}s-n+(q-m)
                     \left(\frac{n^2}{ms}-n\right)\right).
\]
Thus \(n\le qms/(q-2m)\). In particular we may take the union of **all** the images.

This relation contains the diagonal and is closed under transpose and composition, by taking connected components of étale fibre products and normalizing the joint images. Its generic equivalence classes of size \(n\) give a separable quotient \(X\to S\) of degree \(n\). Explicitly take the subfield of functions constant on these classes. For any rational function the monic polynomial on its distinct generic values in a class has invariant coefficients. This gives a finite separable extension, and a primitive element has exactly \(n\) conjugates since the \(n\) projections at a geometric generic point are distinct embeddings over the subfield.

Hence the normalized self-product is the full relation. The compositum of any two completed extensions above one point, in any embeddings, is unramified over each. The residue field is algebraically closed, so they coincide, including all conjugates. The class descends as a rational class on \(S\). Indeed in the basis \(1,t,\ldots,t^{q-1}\) over \(q\)-th powers for a separating \(t\) on \(S\), each coefficient except the constant one is invariant. Thus the differential also descends. For a differential alone use its ratio with \(dt\).

After finite étale pullback the full relation is exactly the inverse image of the old one. In one direction use étale base change, and in the other project any preserving span down and normalize its joint image. Both \(n\) and \(s\) multiply by the covering degree. This also proves invariance of the stated supremum by taking common refinements.

## The only large inertia groups

Suppose \(n>ms\). The descended differential has no zeros. At a point with positive order the pullback order is at least the local index, so the entire fibre would contribute at least \(n\) to \((m-1)s\). A tame branch over a regular point has index \(m\), impossible since its fibre alone would contain \(n/m>s\) marks.

Let the local Galois group have order \(e=Pt\), with wild subgroup of order \(P>1\). Write \(r=m\) at a mark upstairs and \(r=1\) otherwise. In a parameter \(z\) with representative \(z^r\) the group preserves this class modulo \(q\)-th powers. Its tame order \(t\) divides \(r\). For each nontrivial wild element \(\sigma\), its lower ramification number
\[
 i_\sigma=\operatorname{ord}(\sigma z-z)-1
      \quad\text{satisfies}\quad i_\sigma+r\equiv0\pmod q ,
\]
by subtracting \(r\)-th powers. The different exponent is \(e-1+\sum i_\sigma\). A pole downstairs must be wild, and a simple pole would require \(\sum i_\sigma=r\), impossible since \(q-r>r\). Conversely wild inertia forces a pole. Since \(D\ne0\), there is ramification. Thus the quotient is rational, the only pole is double, and there is no other branch. All marks lie over this pole and constitute its full fibre.

In a rational coordinate \(J\) with this pole at infinity the differential downstairs is a nonzero constant times \(dJ\). Here \(e=n/s>m\), and
\[
  \sum i_\sigma=e+m,\qquad q\mid P(t+m),\qquad
  (P-1)(q-m)\le Pt+m .
\]
Thus \(q-q/P\le m+t\le 2m<q\), forcing \(P\le q\) and \(m+t=q-q/P\). All nonidentity wild elements have the same break \(q-m\). Put \(L=q/P,\ m=at\). Then \(L\mid a+1\) and \((a-1)t<L\). For \(L=1\) we get \(a=1,\ q=2m+1\). For \(L>1\), \(a=L-1\), since \(a\le L\). If \(t=1\) then \(P=2\), impossible by \(Pt>m\). The remaining possibilities are
\[
 \begin{array}{c|c|c|c}
 L & q & m & t\\ \hline
 2 & 2P & P-1 & P-1\\
 3 & 9 & 4 & 2 .
 \end{array}
\]

## Identifying the completed field

First suppose \(t=m\). We have \(P-1=m\) or \(2m\), and the break is \(P+1\) or \((P+1)/2\) respectively. Over the tame subfield \(u^m=J\) the wild extension is elementary abelian by the single positive lower jump. Its Artin–Schreier space has dimension \(\log_p P\) over \(\mathbf F_p\). Every nonzero reduced polynomial in it has degree equal to that jump \(h\), by upper numbering for the abelian extension. Leading coefficient is therefore injective on the space. The tame rotations of \(u\) act on leading coefficients by \(\mu_m^h=\mu_m\), which generates \(\mathbf F_P\) as a field since \(m\) exceeds the size minus one of every proper subfield.

Consequently the leading coefficients form a scalar multiple of \(\mathbf F_P\). To see the lower terms precisely, write each coefficient as an \(\mathbf F_p\)-linear function of the leading parameter \(\lambda\in\mathbf F_P\), hence a sum of powers \(\lambda^{p^j}\) for \(p^j<P\). A term \(\lambda^{p^j}u^i\) requires \(i\equiv hp^j\bmod m\), with \(1\le i<h,\ p\nmid i\). For \(P=2m+1\) we have \(h=m+1\) and the only option is \(i=1,\ j=0\). For \(P=m+1\) in characteristic two we have \(h=m+2\), so the only option is \(i=1,\ 2^{j+1}=P\). In both cases scaling and translating \(J\) reduce the space to
\[
               \{\lambda u^{h}:\lambda\in\mathbf F_P\}.
\]
Indeed translation adds an arbitrary multiple of \(\lambda u^{h-m}\), by expanding \((J+c)^{h/m}\) at infinity. In characteristic two \(\lambda b^2u^2\) is equivalent to \(\lambda^{P/2}b u\) modulo Artin–Schreier differences.

This is the completed field of the [special linear quotient](../cartier_and_spin/reciprocal_local_primitives_recognize_roquette_and_hermitian_covers.md#the-common-model-at-infinity) for \(q=P\), with \(d=2\) in odd characteristic and \(d=1\) in characteristic two. That quotient has inertia order \(Pm\) and local form \(J=z^m+z^{-Pm}\), hence the same single break by the translations in its Artin–Schreier model. The same normalization applies to it. In particular we may choose \(J\) to have exactly this form in all the completions.

For a differential alone \(q=p\) already forces \(P=q\), so the assertion follows at this point. The normalized self-product over \(J\) preserves \(dJ\) and attains the contact bound.

## Excluding smaller wild groups

The descended class has a polynomial representative \(H(J)\) with no exponents divisible by \(q\), by removing \(q\)-th powers at finite points, where the covering is étale. Its derivative is constant, so after scaling it has the form
\[
                H(J)=J+\sum_{1\le j<\log_p q} H_j(J)^{p^j},
\]
where the nonconstant terms of \(H_j\) have exponents prime to \(p\). For \(d_j=\deg H_j>1\), the first Laurent exponent of the summand not divisible by \(p^{j+1}\) is
\[
                      p^j\big(m-(d_j-1)e\big)<0 ,
\]
as follows by differentiating \(H_j(J)\). Its \(p\)-adic valuation is exactly \(j\).

In the odd case \(P=q\), the local model shows that linear terms, including \(J\), have only \(q\)-divisible polar exponents. The smallest \(j\) with a nonlinear term would therefore give a forbidden pole. This proves the claimed polynomial form. Conversely its classes are regular of the required orders and are preserved by every component of the normalized self-product over \(J\). The degree attains the contact bound. The [reciprocal criterion](../../Theorems/cartier_and_spin/reciprocal_local_primitives_recognize_roquette_and_hermitian_covers.md) gives the common cover with \(R_q\), and conversely its model on \(R_q\) pulls to every common level.

For \(P=q/2\) the polar order \(e=Pm\) of \(J\) has valuation \(\log_2 P\). All linear terms with \(j>0\) have \(q\)-divisible polar orders. A smallest nonlinear term with \(2^j<P\) is again impossible. At \(2^j=P\), a nonlinear \(H_j\) has odd degree at least three, and \(P(m-2e)<-e\). Hence its first non-\(q\)-divisible exponent cannot cancel the pole of \(J\). This excludes the even case.

## The apparent exception at nine

Here \(P=3,\ t=2,\ e=6,\ m=4\), with break five. Over \(u^2=J\) the reduced Artin–Schreier equation has the form \(v^3-v=A u^5+B u\). Indeed the tame involution acts by negation. An affine change of \(J\) normalizes it to \(v^3-v=u^5\). Scaling sets \(A=1\), and translation by \(c\) adds \(c u^3\) to \(u^5\) modulo regular terms, equivalent to \(c^{1/3}u\).

The map \(J\) itself cannot be the full quotient. Set
\[
          F=J-J^6,\qquad h=v^2/u^2,\qquad w=F+h^9 .
\]
Locally \(u,v\) have pole orders three and five. Expanding \(v^9=v+u^5+u^{15}\) gives
\[
          w=-v/u^3+O(z^{24}),\qquad -hw=1+O(z^{10})
\]
for a parameter \(z\). Thus \(w\) has order four and \(-h-1/w\) has positive order. The [local reciprocal calculation](../cartier_and_spin/reciprocal_local_primitives_recognize_roquette_and_hermitian_covers.md#the-boundary-calculation) gives \(F=z_1^4+z_1^{-36}\) in a new parameter. Away from the poles \(dF=dJ\) has no zeros. Therefore the normalized self-product over \(F\) is étale.

After the scaling of the class above, \(H(J)-F\) is a cube polynomial regular modulo ninth powers. It is linear in \(J^3\), up to a constant and ninth powers. Otherwise the first exponent calculation with \(j=1\) gives a forbidden pole. On the self-product over \(F\) both copies of \(J\) have equal differential, so their difference is a cube and the difference of their cubes is a ninth power. Consequently this whole self-product preserves the original class. Its degree \(36s\) contradicts \(n=6s\).
