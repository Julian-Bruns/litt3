# Proof by prescribing the two local degrees at one puncture

[Statement](../../Theorems/quotient_geometry/affine_covers_with_a_nowhere_vanishing_exact_differential_and_no_factor_of_bounded_ramification.md). We first arrange a unit differential. We will vary one coefficient without changing this property. The variation forces every intermediate field of bounded ramification to be tame locally. Two unequal \(p\)-parts of local degrees then rule out a tame factor.

## The equation over the affine curve

Set \(L=\omega_U\). Choose \(v\in H^0(U,L^p)\) such that \(b=\nabla v\in H^0(U,L^{p+1})\) is nonzero. Here \(\nabla\) differentiates coefficients in frames that are \(p\)-th powers. Choose \(n\) divisible by the order of \(L\) and nowhere zero sections \(c_n\) of \(L^{pn}\) and \(S\) of \(L^{(p+1)n}\). At the finitely many zeros of \(b\) prescribe nonzero values of \(a=du\) satisfying \(S=c_n(-a)^n\) in each fibre. This is possible by algebraic closedness and first jet interpolation for a regular function \(u\) on the affine curve. Require \(a\ne0\) also if \(b\) has no zeros. By raising \(c_n,S\) to a common sufficiently large \(p\)-power and multiplying \(n\) accordingly, arrange
\[
             S\equiv c_n(-a)^n\pmod b,\qquad p\mid n
\]
on the full zero scheme, with \(c_n,S\) both \(p\)-th powers. Fix \(r=p^k\) with \(k>\max(1,v_p(n))\). By taking further powers prime to \(p\), arrange \(n>2r\).

Complete the coefficients of \(R(T)=\sum_{i=0}^n c_iT^i\), with \(c_i\) sections of \(L^{pi}\), so
\[
                    \sum_{i=0}^n c_i(-a)^i b^{n-i}=S.
\]
After dividing the discrepancy by \(b\), the remaining coefficient map is surjective as a map of sheaves since \(a,b\) never vanish together. Use affineness again.

On the total space of \(L^{-1}\), with tautological section \(z\), put \(A=a+bz^p\). For any section \(H\) of \(L^{-r}\) take
\[
                    z A+ R(z^p)+H A^r=0.                       \tag{1}
\]
The leading coefficient is a unit, giving degree \(pn\). The fibre derivative is \(A\), which cannot vanish at a root by the identity for \(S\). Thus (1) is finite étale. On it \(f=u+vz^p\) has differential \(A\) under the étale identification.

## Local orbits

Fix a rational frame, and at \(P\) write \(K=k_0((t))\) for the completed field over the given constant field \(k_0\), with valuation \(\nu(t)=1\) extended to an algebraic closure. Set \(\gamma=-a/b\). Take \(\nu(H)=-M\), where \(M\) is large and
\[
                \gcd(M-r\nu(b)+\nu(c_n),\,p(n-r))=1.
\]
Such integers have bounded gaps. Riemann–Roch supplies \(H\) with all other poles bounded independently of \(M\).

The Newton polygon has vertices at degrees \(0,pr,pn\), since \(A^r=a^r+b^rz^{pr}\). There are \(p(n-r)\) roots with valuation \((-M+r\nu(b)-\nu(c_n))/(p(n-r))\). They form one orbit by the denominator. The remaining \(pr\) roots have valuation \(\nu(\gamma)/p\).

For each of the two sets we show that a root generates a field of the indicated degree \(e\) containing an element \(w\) with
\[
 \operatorname{den}(\nu(w))=e,\qquad
 \nu(\sigma w/w-1)\ \ge\ c M-C                                \tag{2}
\]
for every element \(\sigma\) of wild inertia, with constants \(c>0,C\) independent of \(M\). Constants may change below. A relative error of order at least \(cM-C\) will be called a high order error.

For the unbounded roots take \(w=z\). Dividing (1) by the two dominant terms shows \(z^{p(n-r)}\) equals \(-Hb^r/c_n\) up to a high order relative error. Wild inertia acts trivially on the leading residue of a ratio \(\sigma z/z\), since this residue gives a character of a finite \(p\)-group in the multiplicative group of the residue field. Thus the same estimate holds for \(\sigma z/z-1\), losing at most the fixed \(p\)-part of \(p(n-r)\) in the order.

For a bounded root write
\[
 x=z^p-\gamma,\quad D(T)=R(T)/b,\quad h=-1/(Hb^{r-1}),\qquad
 x^r=h\bigl(D(\gamma+x)+zx\bigr).
\]
Since \(z\) is bounded, \(\nu(x)\) tends to infinity. As \(D(\gamma)\ne0\), we have
\[
       s=\nu(hD(\gamma))=M-r\nu(b)+\nu(S)-n\nu(b),\qquad
       \lambda=\nu(x)=s/r.
\]
Here \(p\nmid s\) by the choices of \(M,n,c_n,S\). All \(x^r\) agree with \(hD(\gamma)\) up to relative error of order \(\lambda-O(1)\), so any two \(x\)'s agree up to high order relative error. If \(\gamma\in K^p\), take \(w=z-\gamma^{1/p}\). Its \(p\)-th power is \(x\), proving (2).

Suppose \(\gamma\notin K^p\). Express \(hD(\gamma)=T(\gamma)\) in the basis \(1,\gamma,\ldots,\gamma^{p-1}\) over \(K^p\). The coefficients of \(T\) have valuation at least \(s-O(1)\). Indeed after subtracting a fixed \(p\)-th power from \(\gamma\) its valuation is prime to \(p\), and the powers then have pairwise distinct valuations modulo \(p\). Undo the fixed basis change. In \(K(z)\) take
\[
             w=x^{r/p}-T^{[1/p]}(z)
\]
where the superscript takes coefficient roots. Expansion gives
\[
 w^p=x\bigl(h(D'(\gamma)+\gamma^{1/p})-T'(\gamma)\bigr)+E,
 \qquad \nu(E)\ge s+\lambda+\lambda/p-O(1).
\]
Indeed \(z-\gamma^{1/p}\) has valuation \(\lambda/p\). The parenthesis has valuation \(s+O(1)\) in \(\tfrac1p\mathbf Z\). For the upper bound divide by \(h\) and use that \(\gamma^{1/p}\) has a fixed first fractional Laurent exponent, which no element of \(K\) cancels. Thus \(\nu(w^p)\) has denominator exactly \(r\), as \(r\ge p^2\) and \(p\nmid s\). The main terms for any two bounded roots agree up to high order relative error. This proves (2), and also proves transitivity on the \(pr\) bounded roots.

## Excluding all factors with the given bound

In either field a monomial \(t^i w^j\) is a uniformizer by (2). Expanding in this uniformizer shows that wild conjugates of **every** integral element differ by valuation at least \(cM-C\). Take \(M=O_U(1+B)\) sufficiently large that this exceeds \(1+B\).

Any intermediate local field with upper breaks at most \(B\) has different exponent divided by degree at most \(1+B\). This follows by integrating the upper ramification groups in a Galois closure and using transitivity of the different. If wild inertia moved its uniformizer, just one conjugate difference in the derivative of its minimal polynomial would already exceed this bound in the valuation \(\nu\). A uniformizer generates the valuation ring in these totally ramified extensions. Hence every such intermediate field is tame.

Take the connected component \(V\) containing the orbit of size \(pr\). If an intermediate curve as in the statement has only one point above \(P\), its degree is tame and divides \(pr\), hence is one. If it has two, each has just one point of \(V\) over it. The two local degrees of \(V/U\) must then have the same \(p\)-part, that of the degree from \(V\) to the intermediate curve. But \(v_p(r)>v_p(n-r)\). This proves the assertion. A proper image in the bounded quotient would produce such a factor by taking the inverse image of a proper open subgroup containing the image.

Finally, in the fixed rational frame the coefficients of the monic equation have poles on a fixed set of total order \(O_U(1+M)\). The same bound holds for the poles of \(z\) on the component by the root valuation bound and the fixed degree over \(U\), hence also for \(f\). The base field of the curve and \(z\) together generate the component field. For the genus bound take the image on the product of the completed base and the projective line. Its bidegrees are the bounded degree over the base and the pole degree of \(z\). Adjunction gives arithmetic genus \(O_U(1+M)\), which bounds the genus of its normalization.
