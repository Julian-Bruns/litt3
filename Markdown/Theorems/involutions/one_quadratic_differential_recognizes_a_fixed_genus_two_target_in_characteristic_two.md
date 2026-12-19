# One quadratic differential recognizes a fixed genus-two target in characteristic two

Over an algebraically closed field of characteristic two take the ordinary genus-two curve
\[
 H:\quad y^2+y=x+\frac1x+\frac1{x+1}.
\]
For any smooth projective connected hyperbolic \(X\) take a quadratic differential \(U\in H^0(X,K^2)\) with \(K=\omega_X\). Differentiating the local coefficients gives an intrinsic cubic differential \(dU\), since changes of frame in \(K^2\) are squares.

Require \(dU\ne0\). At **every** zero of \(dU\), in a local parameter \(z\), require
\[
             U=(v^2+v^5 z^3+O(z^4))(dz)^2
                   \quad\text{for some }v\ne0.
\]
This condition is parameter independent.

* A solution gives an actual finite étale map to \(H\) after a connected finite étale cover of \(X\) of degree dividing **12**.
  More precisely, start on the connected splitting cover of the cubic below. The [sum of evaluations](two_cartier_fixed_differentials_recognize_ordinary_genus_two_partners.md) for two roots decides if a further double is needed. This gives the least degree realizing this \(U\).
* Conversely an étale map \(X\to H\) gives such a \(U\). Thus a hyperbolic \(Y\) shares a finite étale cover with \(H\) exactly when a solution occurs on some connected finite étale \(X\to Y\).

More generally, suppose \(dU\) has only double zeros and \(U\) is a unit there. Write its local coefficient at such a zero as \(A+Bz^2+Cz^3+\cdots\). The cubic
\[
                         S^3+US+dU=0
\]
in the canonical line has étale splitting field precisely when
\[
                         C^2+A B^2+A^5=0
\]
at every such point. In that case its three roots are the three nonzero members of a basepoint-free \(\mathbf F_2\)-pencil of regular Cartier-fixed forms, and the [marked coefficient](two_cartier_fixed_differentials_recognize_ordinary_genus_two_partners.md) at the point is \(C/A^{5/2}\). The special target asks for coefficient one throughout, equivalently \(B=0\) on the étale splitting locus.

[Proof](../../Proofs/involutions/one_quadratic_differential_recognizes_a_fixed_genus_two_target_in_characteristic_two.md)
