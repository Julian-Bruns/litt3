# Testing a Bolza differential in a Lagrangian plane

Let \(X\) be smooth projective connected of genus \(g\ge2\) over an algebraically closed field of characteristic five. Write \(K=\omega_X\), and \(\mathcal B\) for the rank-four bundle of [locally exact forms with the Cartier pairing](pairing_of_regular_exact_differentials.md). Fix a regular exact \(\omega\ne0\) with simple zeros. The question is whether it passes the [reciprocal test for Bolza](../primitives/reciprocal_local_primitives_recognize_roquette_and_hermitian_covers.md) up to scaling.

## The bundle and the section

In \(\mathcal B\) take
\[
             Q_\omega=\omega^\perp/\mathcal O\omega,\qquad
             s=[f\omega]\quad(df=\omega).
\]
Local regular primitives give a canonical nowhere-zero section of \(Q_\omega\). This is the marked extension in the reciprocal test, up to scaling the outside lines. Thus passing is equivalent to return of this bundle with the specified section line under Frobenius and normalization. In particular every [Lagrangian plane](lagrangian_planes_of_exact_forms_and_cartier_killed_squares_in_characteristic_five.md) containing \(\omega\) has determinant degree at most \(g-1\) if the test passes. This bound holds even after further finite étale pullback.

## Two linear restrictions

Choose any saturated Lagrangian \(E\subset\mathcal B\) containing \(\omega\) whose Wronskian \(w\) has only simple zeros. Such a choice always exists. Put \(\mathcal A=\det E\). In a local parameter use coefficients \(a,r\) for \(\omega,w\), with a frame of \(\mathcal A\), to form
\[
 w\in H^0(K^3\mathcal A^{-5}),\qquad
 M^5=ra'-2r'a,\quad M\in H^0(K\mathcal A^{-1}).
\]
The three zero divisors are pairwise disjoint. Write \(W=\operatorname{div}w,\ G=\operatorname{div}M\), keeping multiplicities. On \(G\) define \(\lambda\) in \(K\mathcal A^{-2}\) uniquely by
\[
                   \lambda^5=w^2/\omega\quad\text{on }5G.
\]

The test is equivalent to existence of \(N\in H^0(K^3\mathcal A^{-6})\) satisfying, up to a **separate nonzero constant on each row**,
\[
 \begin{aligned}
      N|_W&=-2M^6/\omega^3,\\
      N|_G&=-\lambda^3/2 .
 \end{aligned}
\]
If \(\deg\mathcal A>0\), the first row alone determines \(N\) up to scale if it exists. These restrictions apply on each level separately, including to newly occurring \(\omega\).

## The Roquette tower

Let \(q=5^j,\ s=q/5=2r+1\), and let \(X\to R_q:y^2=x^q-x\) be connected finite étale. Use \(\mathcal O(i)\) from the \(x\)-line, pulled to \(X\). The natural plane is generated in rational frames by \(dx/y,x\,dx/y\), with bundle \(\mathcal O(r)^{\oplus2}\). Take any
\[
                    \omega=(A^5+xB^5)\,dx/y,\qquad A,B\in H^0(\mathcal O(r))
\]
with only simple zeros. Then the two restrictions read, again up to independent constants,
\[
 \begin{aligned}
       NM^9&=-2 &&\text{above }\mathbf P^1(\mathbf F_q),\\
       NB^3&=1/2 &&\text{modulo }M=A+x^s B,
       \qquad N\in H^0(\mathcal O(3r+3)).
 \end{aligned}
\]
Evaluate the first row in rational homogeneous coordinates, or in the affine frame and the leading frame at infinity. Its total weight is \(3(q-1)\). The second row is in the affine chart since \(M\) misses infinity.

On \(R_{125}\) itself this treats **every** possible input. The degrees of \(A,B,M,N\) are bounded by \(12,12,37,39\), respectively. The first row prescribes \(N\) at all 126 rational points of the line. On higher levels \(A,B,N\) need not descend, and there may also be exact forms outside the natural plane. The bundle and the first version of the two restrictions apply to those as well.

[Proof](../../Proofs/equations/testing_a_bolza_differential_in_a_lagrangian_plane.md)
