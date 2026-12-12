# Two choices at one pole give dense cohomology classes in every characteristic

Let \(X\) be smooth projective connected of genus at least two over an algebraically closed field \(k\) of characteristic \(p>0\). Write \(H=H^1(X,\mathcal O_X)\). Fix a point \(P\) and a tuple \(a=(a_1,\ldots,a_t)\) of principal parts there, linearly independent over \(k\) modulo \(p\)-th powers. Examples are \(1/z\) alone or any finite list of distinct pole orders prime to \(p\) in a parameter \(z\).

The tuples \(v\in H^t\) for which there exists a connected finite étale \(u:Y\to X\) with
\[
               u^*v=\sum_{Q\mid P} [\epsilon_Q a],
                  \qquad \epsilon_Q\in\{0,1\},
\]
form a **Zariski dense additive subgroup** containing the Frobenius-stable part. Brackets are boundary classes on \(Y\) in the pulled-back parameter. The same bit is used in all coordinates on each sheet.

## Uniform bound on the number of steps

Let \(s,j\ge1\) satisfy \(F^s H=F^{s+1}H\) and let \(p^j\) bound the pole orders. Put
\[
                   d=1+t\sum_{m=j}^{j+s-1}(p^m-1).
\]
There is a dense additive subgroup for which any finite sample is realized on one tower of at most four connected étale steps.

1. One fixed cyclic cover of prime degree with ordinary Prym.
2. A cyclic cover of squarefree order with ordinary Prym.
3. A Galois \(p\)-cover of nilpotency class at most \(d\) and exponent dividing \(p^{\lceil\log_p(d+1)\rceil}\).
4. An elementary abelian \(p\)-cover.

The first two degrees can avoid any prescribed finite set of primes. Thus **any finite-dimensional space of polynomials**, of arbitrarily high degree, can be tested injectively on one such tower. The bound is independent of the polynomial degrees. The covering degrees need not be bounded.

## Short towers modulo Frobenius

For \(t=1\) in characteristics two and three, with pole order at most \(p\), density in \(H/FH\) holds with step 3 elementary abelian. In characteristic three one can also omit step 1. These shorter bounds give density in \(H\) itself if \(FH=F^2H\).

Density leaves open exact prescription over a finite field closure. Relations can occur without the independence assumption. For \((a,a^p)\) the second coordinate must equal Frobenius of the first modulo the stable part.

[Proof](../../Proofs/cartier_and_spin/two_choices_at_one_pole_give_dense_cohomology_classes_in_every_characteristic.md)
