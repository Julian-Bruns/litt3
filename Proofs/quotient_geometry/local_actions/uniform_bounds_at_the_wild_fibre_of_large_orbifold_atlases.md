# Proof by the first wild break and two divisibilities

[Statement](../../../Theorems/quotient_geometry/local_actions/uniform_bounds_at_the_wild_fibre_of_large_orbifold_atlases.md). Put \(B=2g-2\). At each wild value the different is \(e-1+\epsilon\), where \(\epsilon=\sum_{i\ge1}(|P_i|-1)\). For \(Q=p^r,\ R=p^{\lceil r/2\rceil}\), the [local bounds](ramification_constraints.md) give
\[
  \epsilon\ge b(q-1),\qquad T\mid\epsilon,\qquad
  T\mid b(Q-1),\qquad R\mid\epsilon-b(q-1).
\]
In particular a wild value contributes at least one to the normalized different.

## The branch values

Riemann–Hurwitz bounds \(d\) by \(42B\) for positive target genus or purely tame ramification, using the usual tame signature gap \(1/42\). For rational target, at least one wild and at least four branch values contribute at least \(5/2\) in total. With three values the same applies to two or more wild ones. One wild and two tame contributions add to at least \(2+1/6\) unless both tame orders are two. In that case \(B=a(\epsilon-1)\). With just two wild values and no others \(B\) is the sum of two such terms. A positive term implies \(a\le B,\ \epsilon\le B+1,\ T\le B+1,\ q\le B+2\), so \(d\le B(B+1)(B+2)\).

## The one wild value

In the remaining signatures \(B=a(\epsilon-1)-d/m\). Write \(d/m=qu,\ aT=um\). Divide \(a,u,B\) by the common factor \(d_0=\gcd(a,u)\) to obtain \(A,U,H\), respectively. Then
\[
 A(\epsilon-1)=qU+H,\quad \gcd(A,U)=1,\quad
 T=cU,\quad m=cA .
\]
Since \(T\mid\epsilon\), we have
\[
      \ell=(A+H)/U\in\mathbf Z_{>0},\qquad
      \epsilon=U(q+\ell)/A,\qquad m\mid q+\ell .
\]

First bound \(A\). Suppose \(A>4B+24\). If \(U=1\), then \(A\mid q+H\). If \(U\ge2\), then \(1\le\epsilon/U=1/U+(q+H/U)/A\). Either way \(q\ge A/2-H>12\). If \(\ell\ge2\), then \(U/A\le5/8\), giving \(\epsilon\le 1+5q/8+1/4<q-1\). Hence
\[
      U=A+H,\qquad A\mid q+1,\qquad
      \epsilon=(1+H/A)(q+1)<2(q-1).
\]
So \(b=1,\ U\mid Q-1\), and multiplying the first-break divisibility by \(A\) gives \(R\mid 2A+H\), since \(R\mid q\).

Write \(2A+H=jR\), \(Q=R^2/p^\nu\) with \(\nu=0\) or \(1\). Then \(j<2R\), and
\[
       jR+H=2U\mid 2(R^2-p^\nu),\qquad
       jR+H\mid 2(H^2-p^\nu j^2)
\]
by multiplying by \(j^2\). A positive right-hand side gives \(R\le2B^2\). In the negative case put
\[
        v=\frac{2(p^\nu j^2-H^2)}{jR+H}.
\]
It is a positive integer less than \(4p\). Reduction modulo \(j\) gives \(j\mid vH+2H^2\), hence \(j\le4pB+2B^2,\ R<2pj\).

In the zero case \(\nu=0,\ j=H\), so \(2A=H(R-1)\) and \(R-1\mid 2(q+1)\). For \(R=p^i\), reduce \(q=p^k\) modulo \(R-1\) to \(p^{k\bmod i}\le R/p\). If \(R>9\) twice this residue plus two is smaller than \(R-1\), except possibly for \(p=2\) and residue \(R/2\), giving \(R+2\), also impossible.

## Constants and the differential

Set
\[
 R_*=10+2B^2+2p(4pB+2B^2),\qquad A_*=4B+24+R_*^2 .
\]
This gives \(A\le A_*\), since in the large case \(A<U<Q\le R^2\). Always \(U\le A+H\), so \(b\le\epsilon/(q-1)\le b_*=3(1+B)\). The local divisibility after multiplication by \(A\) gives \(R\mid (b+1)A+H\). Thus \(Q\le Q_*=((b_*+1)A_*+B)^2\) and \(T\le b_*Q_*\), \(m\le T A_*\). One can take
\[
 C=42B+B(B+1)(B+2)+B A_*+b_*Q_* A_* .
\]

For any positive break \(h\), use \(a\epsilon=(aT/m)q+a+B\), where \(aT/m=u\) is integral. [Swan divisibility at \(h\)](ramification_constraints.md) gives the displayed congruence since \(p^{s_h}\mid q\).

Finally the order of the displayed differential above zero is \(m(m-1)-(m-1)m=0\). Above infinity it is \(m(\epsilon-1)-e=mB/a\), and elsewhere it is zero.
