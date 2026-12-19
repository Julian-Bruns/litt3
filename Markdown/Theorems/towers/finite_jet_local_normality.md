# Testing local isomorphism and normality with finite jets

Let \(k\) be algebraically closed, \(f\in zk[[z]]\) separating, \(e=v(f)\), \(\delta=v(f')\). Write \(f^{[j]}\) for the coefficient of \(u^j\) in \(f(z+u)\). Choose the least integer \(q\ge2\) with
\[
       v(f^{[j]})+(j-1)q\ge\delta\qquad(j\ge2).
\]
Only \((j-1)q<\delta\) needs checking, and \(q\le\max(2,\delta-e+2)\). Put
\[
 N=\delta+q,\qquad
 A(c)=[z^N]\bigl(f(z+cz^q)-f(z)\bigr).
\]

For any \(g\in zk[[z]]\) the following test uses only \(q-1\) source coefficients. Solve
\[
 f(\psi(z))\equiv g(z)\pmod{z^N},\qquad
 \psi(z)=b_1z+\cdots+b_{q-1}z^{q-1},\quad b_1\ne0 .
\]
Each solution lifts to **exactly \(\deg A\)** source automorphisms \(\phi\) with \(f\circ\phi=g\). Thus a solution is equivalent to fixed-base isomorphism, and \(g=f\) gives the Galois test by comparing the total count with \(e\). Count geometric points. The group itself is recovered by retaining one further source coefficient and matching modulo \(z^{N+1}\), since those solutions lift uniquely.

In particular, target tails \(t\mapsto t+O(t^2)\) can be absorbed on the source if \(2e\ge N\). For any integer \(r>q\) and \(g\equiv f\bmod z^{\delta+r}\) the correction \(\phi\equiv z\bmod z^r\) is unique and works over the coefficient field. The latter conclusion also holds at \(r=q\) when the inequalities are strict.

[Proof](../../Proofs/towers/finite_jet_local_normality.md)
