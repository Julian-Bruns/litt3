# Proof using reconstruction of a generic fibre from its Abel class

Put \(X=R_Q\), \(Y=R_q\), and choose Weierstrass origins \(w_X,w_Y\). Write \(D_x\) for the pushed-forward fibre of the degree-\(a_q\) leg over \(x\in X\). The [minimal-span Abel calculation](../../Theorems/quotient_geometry/minimal_hyperelliptic_spans_factor_through_abel_images.md) gives
\[
[D_x-a_q w_Y]=\beta([x-w_X])+z_Y,\qquad
2z_Y=\varepsilon_Y,\qquad a_Q\varepsilon_Y=0
\]
where \(\beta:JX\to JY\) is the mixed norm and \(z_Y=[D_{w_X}-a_q w_Y]\). The generic divisor \(D_x\) is uniquely determined by its class. Thus the joint curve in \(X\times Y\) and its normalization with both maps are determined by \(\beta,z_Y\).

The \(\mathbf F_{Q^2}\)-Frobenius is \([Q]\) on both Jacobians, since each Roquette model attains its lower Weil bound over the square of its defining field and \(m\mid n\). In particular \(\beta\) is defined over \(\mathbf F_{Q^2}\). Indeed its conjugate by Frobenius agrees with it after composition with the surjective endomorphism \([Q]\). A power of this Frobenius fixes the span exactly when it fixes \(z_Y\). In one direction \(z_Y\) comes from an invariant fibre class. In the other direction the generic divisor is unique, so the joint curve descends and its normalization gives the span. For \(z_Y\) of order dividing \(2a_Q\), fixing it is equivalent to fixing \(2z_Y\), since \(Q^s-1\) is even and \(a_Q\) is odd.

Consequently \(s=\operatorname{ord}_{d_q}(Q)\). Interchanging the endpoints yields \(s=\operatorname{ord}_{d_Q}(Q)\) as well. Reduce \(Q\) modulo \(a_Q\) to get \(3\), and reduce \(Q=q^N\) modulo \(a_q\) to get \(3^N\). This proves the claimed order formula. Since \(\gcd(a_Q,Q-1)=1\), the least degree is one exactly when \(\varepsilon_Y=0\). The minimal-span result identifies this with a lift of the two involutions.

If both genus defects are prime and the classes are nonzero, \(d_q=a_Q\) and \(d_Q=a_q\). The residue \(3\bmod a_Q\) and the residue \(3^N\bmod a_q\) are both represented by the square \(5^n\). Their orders divide \((a_Q-1)/2\) and \((a_q-1)/2\), respectively. The greatest common divisor of those two bounds is
\[
\gcd\!\left(\frac{5^n-5}{4},\frac{5^m-5}{4}\right)
=\frac{5(5^{\gcd(n-1,m-1)}-1)}{4}.
\]
For \(\gcd(u,v)=1\), one has \(\gcd(2^u-1,2^v-1)=1\), so the bound is five. The required \(s\mid5\) would give \(a_Q\mid 3^5-1=2\cdot11^2\), impossible since \(n\ge4\) and \(a_Q\) is prime. Thus the torsion classes vanish.

For the condition on the prime factors of \(n-1\), assume again \(a_Q\) is prime and the classes are nonzero. Then \(s\mid (a_Q-1)/2=5(5^{n-1}-1)/4\), and the order on the smaller side gives \(s\le a_q\). Any odd prime \(r\mid 5^{n-1}-1\) has \(\operatorname{ord}_r(5)>1\), and this order divides \(n-1\). Such an order has a prime factor exceeding \(a_q\), so \(r-1>a_q\). Also \(5^{n-1}-1\) has \(2\)-adic valuation exactly two because \(n-1\) is odd. It follows that \(s\mid5\), giving the same contradiction as above. For prime \(v\) with \(2v+1>a_q\ge11\), \(v\) is odd and every prime \(r\mid 2^v-1\) has \(\operatorname{ord}_r(2)=v\). Thus \(2v\mid r-1\).
