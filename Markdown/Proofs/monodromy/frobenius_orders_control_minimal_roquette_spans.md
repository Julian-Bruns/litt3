# Proof using reconstruction of a generic fibre from its Abel class

Put \(X=R_Q\), \(Y=R_q\), and choose Weierstrass origins \(w_X,w_Y\). Write \(D_x\) for the pushed-forward fibre of the degree-\(a_q\) leg over \(x\in X\). The [minimal-span Abel calculation](../../Theorems/monodromy/minimal_hyperelliptic_spans_factor_through_abel_images.md) gives
\[
[D_x-a_q w_Y]=\beta([x-w_X])+z_Y,\qquad
2z_Y=\varepsilon_Y,\qquad (a_Q/e_X)\varepsilon_Y=0
\]
where \(\beta:JX\to JY\) is the mixed norm and \(z_Y=[D_{w_X}-a_q w_Y]\). The generic divisor \(D_x\) is uniquely determined by its class. Thus the joint curve in \(X\times Y\) and its normalization with both maps are determined by \(\beta,z_Y\).

The [Roquette scalar Frobenius](totally_split_levels_have_unit_frobenius_traces.md#the-two-twists) over \(\mathbf F_{Q^2}\) is \([Q]\) on both Jacobians, since each Roquette model attains its lower Weil bound over the square of its defining field and \(m\mid n\). In particular \(\beta\) is defined over \(\mathbf F_{Q^2}\). A power of this Frobenius fixes the common cover exactly when it fixes \(z_Y\). In one direction \(z_Y\) comes from an invariant fibre class. In the other direction the generic divisor is unique, so the joint curve descends and its normalization gives the common cover. Since \(q\equiv Q\equiv1\bmod4\), both \(a_q\) and \(a_Q\) are odd; for \(z_Y\) of order dividing \(2a_Q\), fixing it is therefore equivalent to fixing \(2z_Y\), as \(Q^s-1\) is even. Also \(3\nmid a_q,a_Q\) because \(p\ge5\).

Consequently \(s=\operatorname{ord}_{d_q}(Q)\). Interchanging the endpoints yields \(s=\operatorname{ord}_{d_Q}(Q)\) as well. Reduce \(Q\) modulo \(a_Q\) to get \(3\), and reduce \(Q=q^N\) modulo \(a_q\) to get \(3^N\). This proves the claimed order formula. Since \(\gcd(a_Q,Q-1)=\gcd(a_Q,2)=1\), the least degree is one exactly when \(\varepsilon_Y=0\). The minimal-span result identifies this with a lift of the two involutions.

Now take \(p=5\). If \(m=1\), then \(a_q=1\) and \(d_Q=1\), so \(s=1\) immediately; assume \(m\ge2\), hence \(n\ge4\). Since \(a_Q=(5^n-3)/2\equiv1\bmod5\), quadratic reciprocity gives \(\left(\frac{5}{a_Q}\right)=\left(\frac{a_Q}{5}\right)=1\) whenever \(a_Q\) is prime, and similarly for \(a_q\). Thus \(3\equiv5^n\bmod a_Q\) and \(3^N\equiv5^n\bmod a_q\) are both squares modulo the respective primes. If both genus defects are prime and the classes are nonzero, then \(d_q=a_Q\), \(d_Q=a_q\), and \(s\) divides both \((a_Q-1)/2\) and \((a_q-1)/2\). The greatest common divisor of those two bounds is
\[
\gcd\!\left(\frac{5^n-5}{4},\frac{5^m-5}{4}\right)
=\frac{5(5^{\gcd(n-1,m-1)}-1)}{4},
\]
as \(4\mid 5^{\gcd(n-1,m-1)}-1\). When \(\gcd(n-1,m-1)=1\) (which equals \(\gcd(N-1,m-1)\)), the bound is five. The required \(s\mid5\) would give \(a_Q\mid 3^5-1=2\cdot11^2\), impossible since \(n\ge4\) gives \(a_Q\ge311\) and \(a_Q\) is prime. For \(m=2^u,\ n=2^v\), one has \(\gcd(2^u-1,2^v-1)=2^{\gcd(u,v)}-1\), recovering the power-of-two case. Thus the torsion classes vanish.

For the condition on the prime factors of \(n-1\), assume again \(a_Q\) is prime, \(m\ge2\), and the classes are nonzero. Then \(s\mid (a_Q-1)/2=5(5^{n-1}-1)/4\), and the order on the smaller side gives \(s<a_q\). Since \(a_q\ge11>2\), the hypothesis forces \(n-1\) to be odd, so \(5^{n-1}-1\) has \(2\)-adic valuation exactly two. Any odd prime \(r\mid 5^{n-1}-1\) has \(\operatorname{ord}_r(5)>1\), and this order divides \(n-1\). Such an order has a prime factor exceeding \(a_q\), so \(r-1>a_q\). It follows that \(s\mid5\), giving the same contradiction as above. For \(n=2^v\) with \(v\) prime and \(2v+1>a_q\ge11\), \(v\) is odd and every prime \(r\mid 2^v-1\) has \(\operatorname{ord}_r(2)=v\). Thus \(2v\mid r-1\).
