# Elliptic sextics for Artin–Schreier quintics in characteristic three

Over an algebraically closed field of characteristic three take
\[
          X:\quad y^3-y=F(x)=x^5+a x^2+b x .
\]
An **elliptic sextic** here is a degree-six map \(x:E\to\mathbf P^1\) from a smooth genus-one curve, étale over the affine line, with pole divisor \(3O+S\) for three distinct simple poles \(S\). Keep the coordinate \(x\) fixed. Call it matched if the cubic completion at \(O\) equals the completion of \(X\) at infinity.

* Every \(X\) has matched elliptic sextics. Among ordinary \(E\) with \(S\sim3O\), the matches up to isomorphism over the line form a connected finite étale family of degree **75** over the entire \((a,b)\)-plane.
* For **any** match, the normalized fibre product \(Y\) is connected and finite étale of degree six over \(X\). Its monodromy is \(A_6\), and the Galois closures of distinct matches are jointly linearly disjoint over \(X\).
* The Galois closure \(D\) of \(E\) over the line and its degree-six quotient \(Z\) in the other six-letter action of \(A_6\) both share an étale cover with \(X\). The curve \(Z\) has genus seven and \(x\) has two triple poles there.

The map \(Y\to E\) itself is ramified. Its fixed points and the [Tango classes on \(Y\)](../cartier_and_spin/first_new_tango_classes_on_artin_schreier_quintics.md) distinguish the ordinary and supersingular cases.

## The elliptic calculation

In the group law with origin \(O\) let \(T\) be the sum of the three simple poles. Then \(2T=0\). For ordinary \(E\) take either solution of \(3A=T\) with \(2A\ne0\). For supersingular \(E\) one has \(T\ne O\) and takes \(A=T\). In either case
\[
 \operatorname{div}q=3(A)+S-6(O),\qquad
 x=z^3+C/q,\qquad (z)_\infty=(O)+(A),\quad C\ne0 .
\]
Here \(q\) is determined up to scale, and \(A\notin S\). In particular \(\operatorname{div}(dq)=6(A)-6(O)\). This holds before matching.

## All matches in coordinates

For ordinary \(E\) choose a row, \(L\ne0\) and \(V\notin\{0,1\}\). Put \(h=1+V,\ D_0=-nB-l\).

| case | parameters |
|---|---|
| \(T=O\) | \(n=1,\ B=l\ne0\) |
| \(T\ne O\) | \(n\ne\pm1,\ l=1-n,\ B=n^2-1\) |

Use
\[
\begin{aligned}
 E:\ v^2&=w^3+w^2-nBw+B^2,\qquad A=(0,B),\\
 e&=w^3-w^2+l(w-B)+v(w+l),\qquad
 q=e+(V^{-1}-1)w^3,\\
 z&=L((v+B)/w+h),\qquad C=L^3B^3(V^{-1}-1).
\end{aligned}
\]
The complete conditions are
\[
\begin{aligned}
 B^3L^{10}V(1-V)&=-1,\\
 a&=h/L-h^9L^9+(l-B)^3h^3L^9,\\
 b&=lL^2+L^{12}(D_0^3+B^3 h^4+l^3 h^6).
\end{aligned}
\]
Identify just \((L,h)\) with \((-L,-h)\).

For supersingular \(E\) take \(L\ne0,\ \epsilon=\pm1,\ j=\epsilon L^{-5},\ t=L^4\). Use
\[
 E:\ v^2=w^3-w,\qquad A=(0,0),\qquad
 q=wv+w^3/j,\qquad z=L(v/w+j),\qquad C=-L^3 .
\]
The matches are indexed without repetition by \((t,\epsilon)\) satisfying
\[
              a=-\epsilon(t+t^{-9}),\qquad b=t^{-2}-t^3 .
\]

[Proof](../../Proofs/quotient_geometry/elliptic_sextics_for_artin_schreier_quintics_in_characteristic_three.md)
