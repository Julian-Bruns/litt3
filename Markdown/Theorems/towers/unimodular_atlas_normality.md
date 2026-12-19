# Two differential generators for a wild atlas

Let \(C\) be smooth projective connected of genus \(g\ge2\) over an algebraically closed field of characteristic \(p>0\). Assume \(E,m\ge2,\ p\mid E,\ m\mid E+1\), and put \(c=(E+1)/m,\ \delta=E+c\).

Consider a representable finite étale atlas from \(C\) to an effective orbifold on the line with two marks, wild of order \(E\) and different \(\delta\) at zero, tame of order \(m\) at infinity. Its canonical ring is polynomial in weights \(m,E\). The generators pull back to
\[
 U\in H^0(\omega_C^m),\qquad V\in H^0(\omega_C^E),\qquad
                  \nabla V=-\delta U^c ,
\]
where \(\nabla\) is differentiation in Frobenius frames. Their zero divisors are reduced and disjoint. The coarse map \(\pi=U^E/V^m\) has degree \(mE(2g-2)\).

Conversely require only that \(U\) have simple zeros, \(V\) avoid them and the identity hold. Then \(\pi\) is separating with exactly the indicated branch values, indices and differents. It gives such an atlas exactly when the completions at the zeros of \(U\) are mutually isomorphic Galois fields over \(k((\pi))\).

## Finding the second generator

If \(E>p\), a given \(U\) with simple zeros admits such \(V\) precisely when twisted Cartier kills \(U^c\). All solutions of the differential equation are
\[
                     V_0+\eta^p,\qquad \eta\in H^0(\omega_C^{E/p}),
\]
and a general one avoids the zeros of \(U\).

For \((p,E,m)=(5,1000,7)\) the remaining atlas test is finite on those zeros. Choose a length-\(30\) jet \(\eta_P\) at each. Require \(V_0+\eta_P^5\) to be a unit and the resulting \(\pi\) to pass the [Hermitian jet test](hermitian_local_normality.md) through degree \(1149\), with one common scalar invariant. The sole further condition on these choices is
\[
    \sum_{U(P)=0}\operatorname{Res}_P
              \frac{\eta_P\tau}{U^{30}}=0
           \qquad\text{for every }\tau\in H^0(\omega_C^{11}).
\]
If it holds the jets determine a unique \(\eta\).

[Proof](../../Proofs/towers/unimodular_atlas_normality.md)
