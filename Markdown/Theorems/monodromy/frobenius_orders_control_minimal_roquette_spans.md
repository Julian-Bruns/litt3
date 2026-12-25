# Frobenius orders control minimal Roquette common covers

Let \(p\ge5\) be prime, let \(q=p^m\equiv1\bmod4\) with \(q\ge5\), and let \(Q=q^N=p^n\) with \(N\ge2\). Write \(a_q=(q-3)/2\) and \(a_Q=(Q-3)/2\), and assume these genus defects are coprime. Suppose a common cover of \(R_Q,R_q\) has the minimal degrees \(a_q,a_Q\), respectively.

Let \(d_q=\operatorname{ord}(\varepsilon_{R_q})\mid a_Q/e_{R_Q}\) and \(d_Q=\operatorname{ord}(\varepsilon_{R_Q})\mid a_q/e_{R_q}\) be the orders of its opposite-fibre torsion classes, where \(e_X\) is the degree to the [normalized Abel image](minimal_hyperelliptic_spans_factor_through_abel_images.md). The least degree \(s\) of an extension of \(\mathbf F_{Q^2}\) defining the common cover over the given endpoint models is
\[
s=\operatorname{ord}_{d_q}(3)=\operatorname{ord}_{d_Q}(3^N),
\]
with order one at modulus one. In particular \(s=1\) exactly when the two hyperelliptic involutions lift together. Coprimality of \(\operatorname{ord}_{a_Q/e_{R_Q}}(3)\) and \(\operatorname{ord}_{a_q/e_{R_q}}(3^N)\) forces \(s=1\).

Now take \(p=5\). If both genus defects are prime and \(\gcd(n-1,m-1)=1\) (equivalently \(\gcd(N-1,m-1)=1\)), then every such common cover is defined over \(\mathbf F_{Q^2}\) and its hyperelliptic involutions lift together. This includes \(m=2\) for every even \(n\ge4\) with prime \(a_Q\), as well as \(m=2^u,\ n=2^v\) with \(\gcd(u,v)=1\).

The same descent and lifting hold in characteristic five if \(a_Q\) is prime and every prime factor of \(n-1\) exceeds \(a_q\), with \(a_q\) allowed to be composite. In particular this prime-factor condition holds when \(n=2^v\) with \(v\) prime and \(2v+1>a_q\).

[Proof using reconstruction of a generic fibre from its Abel class](../../Proofs/monodromy/frobenius_orders_control_minimal_roquette_spans.md)
