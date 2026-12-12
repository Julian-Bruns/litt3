# Proof by two applications of Swan divisibility

[Statement](../../../Theorems/quotient_geometry/local_actions/two_branch_genus_two_atlases_in_characteristic_two.md)

Use the [local ramification constraints](../../../Theorems/quotient_geometry/local_actions/ramification_constraints.md). Write \(P\) for the wild subgroup and \(\epsilon=\sum_{i\ge1}(|P_i|-1)\), so the wild different is \(e-1+\epsilon\). In particular \(\epsilon\ge q-1\) is odd and \(T\mid\epsilon\).

## Two coprime fibre sizes

Let \(r\) be the number of points of the tame fibre. Riemann–Hurwitz and the degree give
\[
                 a(\epsilon-1)=r+2,\qquad aqT=rm.
\]
Thus \(\gcd(a,r)\mid 2\). If \(a\) were even then \(4\mid r\), impossible in the first equation. Hence
\[
       T=gu,\quad m=ga,\quad r=qu,\quad
       a+2=\ell u,\quad \epsilon=u(q+\ell)/a,\quad ga\mid q+\ell
\]
for odd \(g,u,\ell\). Here \(g=\gcd(T,m)\), and \(u\mid a+2\) follows from \(u\mid\epsilon\).

If \(q=2\), the inequality \(u\le\epsilon\) gives \(a(u-1)\le2(u+1)\). For \(u=1\) we have \(a\mid4\), and otherwise \(a\ge u-2\) gives \(u\le5\) and \(a\le4\). The degrees are at most \(2\cdot5\cdot(2+6)\). For \(q\ge4\), using \(\epsilon\ge q-1\) gives
\[
                       ((q-2)\ell-q)u\le 2q-2.
\]
For \(q=4\), either \(\ell=1,\ a\mid5,\ u\le7\), or \(\ell\le5,\ u\le3\), giving degree at most \(4\cdot7\cdot9\). For \(q\ge8\) the only case with \(\ell>1\) is \(\ell=3,u=1,a=1\).

## One wild point

Assume \(q\ge8\). Write \(b\) for the first positive break, \(Q=2^h=|P/P_{b+1}|\), \(s=q/Q\), and \(R=2^{\lceil h/2\rceil}\). We have \(T\mid b(Q-1)\) and \(R\mid\epsilon-b(q-1)\).

If \(a=1,u=1\), then \(\epsilon=q+3\), so \(b=1\) and the tail is four. Since breaks are odd, \(2(s-1)\le4\) and \(s>1\), whence \(s=2\). Now \(m\mid Q-1\) and \(m\mid q+3\), giving \(m=5\).

If \(a=1,u=3\), then \(\epsilon=3(q+1)\). At \(b=3\) we have \(R\mid6\) and \(3m\mid3(Q-1)\), forcing \(m=3\). At \(b=1\) we have \(R\mid2q+4\), hence \(Q\le16\), and \(3m\mid Q-1\) forces \(m=5\). No other first break is possible.

## Bounding the first quotient

For \(a\ge3\) we have \(u=a+2\), \(m\mid q+1\), and \(\epsilon\le5(q+1)/3<3(q-1)\), so \(b=1\). The tail is
\[
           \Delta=\epsilon-(q-1)=2(q+a+1)/a>0.
\]
Thus \(s\ge2,\ R\mid2(a+1)\), and \(g(a+2)\mid Q-1\). Write
\[
            M=R/2,\qquad Q=cM^2,\quad c\in\{2,4\},
                 \qquad a+1=jM .
\]
Here \(M\ge2\) since \(Q\ge a+3\). We have \(j<cM\) and \(jM+1\mid j^2-c\), by multiplying \(Q-1\) by \(j^2\). The latter difference cannot be negative. If zero, \(j=2,c=4\), and \(a=2M-1\) divides \(q+1\). A number \(2^d-1\) with \(d\ge3\) cannot divide \(2^k+1\), by reducing \(k\) modulo \(d\). Thus \(a=3,\ Q=16\) and \(g\mid3\).

Otherwise \(v=(j^2-c)/(jM+1)\) satisfies \(1\le v<c\) and \(j\mid c+v\). Substituting \(M=(j^2-c-v)/(jv)\) and retaining powers of two at least two gives

| \(c\) | \(v\) | \(j\) | \(M\) | \(Q\) | \(a\) |
|---|---|---|---|---|---|
| 2 | 1 | 3 | 2 | 8 | 5 |
| 4 | 3 | 7 | 2 | 16 | 13 |
| 4 | 1 | 5 | 4 | 64 | 19 |

## Bounding the tail

Let \(b_2\) be the second positive break. Apply Swan divisibility to \(P/P_{b_2+1}\). The first two lower breaks are unchanged. Indeed for \(N=P_{b_2+1}\) and uniformizer \(z\), the norm \(w(z)=\prod_{\tau\in N}\tau z\) is a uniformizer in the fixed field. The power series \(w(U)-w(z)\) is a unit times \(\prod_{\tau\in N}(U-\tau z)\), by division and setting \(z=0\). For \(\sigma\notin N\), all the factors at \(U=\sigma z\) have the same valuation, giving the original ramification number after dividing by \(|N|\).

The tail of this quotient is \(b_2-1\) times an odd number. Hence \(R\mid b_2-1\), and
\[
                         R(s-1)\le\Delta=2(Qs+a+1)/a.
\]
In the three rows this gives \(s\le8,4,8\), respectively. The condition \(a\mid q+1\) forces equality in each row. Finally \(g(a+2)\mid Q-1\) gives precisely the listed possibilities, with largest degree \(512\cdot63\cdot19=612864\).
