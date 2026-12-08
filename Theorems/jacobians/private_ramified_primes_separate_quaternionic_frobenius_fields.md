# Private ramified primes separate quaternionic Frobenius fields on the same fibre

Fix the fine discriminant-six quaternionic curve \(Z=X_1^{6}(7)\) in characteristic five, with its universal abelian surface. Let \(f_i:W\to Z\), \(1\le i\le m\), be actual finite étale maps on one smooth connected projective curve. Suppose their geometric projective Tate systems at one good coefficient prime are pairwise inequivalent, even after finite étale restriction. Take a common finite-field model over a square field of order \(Q\), with all maps and quaternionic endomorphisms defined. At \(w\in W(\mathbf F_{Q^n})\) write the Frobenius polynomial of the \(i\)-th surface as \((T^2-a_i T+Q^n)^2\) and put \(D_i=a_i^2-4Q^n\).

For any fixed finite set of primes and any fixed \(k\ge1\), the proportion of points with the following property tends to one as \(n\to\infty\). All the fibres are ordinary, and **each** \(D_i\) has at least \(k\) primes outside the specified set with valuation one in \(D_i\) and valuation zero in **every other** \(D_j\). The primes may all be taken congruent to two or three modulo five. In particular the imaginary quadratic Frobenius fields \(K_i=\mathbf Q(\sqrt{D_i})\) have compositum of degree \(2^m\). Their private ramification, as a property of the fields, survives every subsequent residue extension at that point. The density assertion also applies after any fixed connected finite étale refinement.

The discriminants can simultaneously have large common factors. Prescribe any finite set \(J\) of sufficiently large allowed primes. A positive limiting proportion of points have valuation exactly one in **every** \(D_i\) at **every** prime in \(J\), as well as the private primes above. Thus even the fundamental field discriminants can share arbitrarily large squarefree divisors. Private primes give pairwise coprime divisors one may select from the factors.

In a putative span \(B\leftarrow C\to R_{125}\), take a common étale refinement carrying a complete orbit of translates of the fine quaternionic projective system under the Roquette normalizer. This gives actual maps \(f_i\) as above, with \(162750\mid m\) by the marked orbit calculation. Unconditionally, the **same fine system** has arbitrarily many independent translates already on smooth finite étale Bolza levels. They persist after pulling back along the known \(B\leftarrow V_{25}\to R_{25}\) span. Consequently even an arbitrarily large number of private quadratic ramification primes on one fibre is compatible with the positive control. The specified group permuting the systems is extra information.

For a fixed family put \(P=\prod_i |D_i|\) and let \(p_j\) be the \(j\)-th rational prime. At the points above, \(P\ge\prod_{j\le km}p_j\). A degree-normalized probability bound is sharper. For every \(u>0\),
\[
 \limsup_{n\to\infty}\Pr\!\left(
 \left|\frac1m\log\frac{P}{Q^{nm}}-1\right|\ge u\right)
 \le \frac{\pi^2/3-3}{m u^2}.
\]
For \(A=\prod_i |a_i|/(2\sqrt{Q^n})^m\) the corresponding centre of \(m^{-1}\log A\) is \(-\log2-1/2\), and the numerator in the bound is \((\pi^2/3+1)/4\). These are limiting proportions of rational points on the fixed common refinement. There is no positive uniform lower bound for either normalized product from these distributions alone.

For example, at \(m\ge162750\) the limiting proportion with \(0.295^m\le A\le0.312^m\) is at least 99 percent. For the discriminants, the limiting proportion with \(2.682Q^n\le P^{1/m}\le2.755Q^n\) is separately at least 99 percent. Both intervals round outward.

The normalized trace product also admits an effective finite-field estimate. Put \(N_n=\#W(\mathbf F_{Q^n})>0\) and \(g=g(W)\). Then
\[
 \left|\frac1{N_n}\sum_w A(w)^2-4^{-m}\right|
 \le (2g-2)(1-4^{-m})\frac{Q^{n/2}}{N_n}.
\]
In particular dividing the right-hand upper estimate for the mean by \(t^2\) bounds the proportion with \(A\ge t\), for every \(t>0\). The absolute error has no factor growing with \(m\).

[Proof](../../Proofs/jacobians/private_ramified_primes_separate_quaternionic_frobenius_fields.md) · [Marked orbit calculation](../quotient_geometry/local_actions/marked_quaternionic_orbits_on_roquette_towers.md)
