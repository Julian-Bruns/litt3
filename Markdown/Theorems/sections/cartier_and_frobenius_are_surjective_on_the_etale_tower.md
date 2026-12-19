# Cartier and Frobenius are surjective on the étale tower

Let \(X\) be smooth projective connected of genus \(g\ge2\) over an algebraically closed field of characteristic \(p\). On the direct limits over connected pointed finite étale levels,
\[
 C:\varinjlim H^0(\omega)\to\varinjlim H^0(\omega),
 \qquad
 F:\varinjlim H^1(\mathcal O)\to\varinjlim H^1(\mathcal O)
\]
are both surjective. Both kernels have countably infinite dimension. The second space is locally nilpotent for \(F\). In particular the two spaces with their respective semilinear operators, considered separately without multiplication, have isomorphism types independent of \(X\).

## Uniform lifts with coefficients

For \(a\ge1\) and relative \(F:X\to X^{(a)}\), \(q=p^a\), put \(B_a=F_*\mathcal O_X/\mathcal O_{X^{(a)}}\) and \(b=g-1\). If \(F^*E\) is semistable, both \(B_a\otimes E\) and \(B_a^\vee\otimes\omega_{X^{(a)}}\otimes E\) are semistable of slope \(b+\mu(E)\).

For fixed \(a\) and a bound on \(r=\operatorname{rk}E\), **one** connected finite étale Galois cover works simultaneously for every such \(E\) with
\[
                       r(q-1)(d-\mu(E))< b,\qquad d\ge0.
\]
It can have solvable group with abelianization of order prime to any finite list of primes, in particular be disjoint from a given finite étale Galois cover. On this level the two bundles above become globally generated and pullback kills their first cohomology, even after twisting them down on the base by any effective divisor of degree \(d\). In particular all classes in the target of each arrow
\[
 \begin{split}
 H^1(X,F^*E)&\ \xleftarrow{F^*}\ H^1(X^{(a)},E),\\
 H^0(X,\omega_X\otimes F^*E)&\ \xrightarrow{C^a}\ H^0(X^{(a)},\omega_{X^{(a)}}\otimes E)
 \end{split}
\]
lift after pullback. The Cartier lifts allow compatible prescribed jets on the \(q\)-fold thickening of a divisor of degree \(d\) on the base, on every sheet. **On the same Galois cover** one can also prescribe compatible jets independently above any divisor of bounded length upstairs. More precisely, for any fixed bound \(n\) one can prescribe on the Frobenius inverse image of \(D'+Z\), where \(D'\) is the pullback of that base divisor and \(Z\) has length at most \(n\). The data over \(D'\) must come from the base. Compatibility means that applying Cartier gives the restriction of the form to be lifted.

If \(E\) is nonzero and \(F^*E\) is semistable of slope zero, the spaces of sections of both bundles can be made arbitrarily large under the same disjointness condition. At finitely many distinct points of the pointed inverse limit one can prescribe arbitrary compatible finite jets of Cartier lifts on some level.

In particular, one can arrange a nonzero **exact** regular differential with only simple zeros in odd characteristic, or only double zeros in characteristic two. Over a finite field closure in characteristics two and three one [cyclic étale step with prime avoidance](generation_of_stable_rank_two_bundles_by_cyclic_etale_covers.md) suffices for this.

[Proof](../../Proofs/sections/cartier_and_frobenius_are_surjective_on_the_etale_tower.md)
