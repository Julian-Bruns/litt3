# Proof by the derivative on an elliptic curve and a local cubic

[Statement](../../Theorems/quotient_geometry/elliptic_sextics_for_artin_schreier_quintics_in_characteristic_three.md). First forget \(X\). We have \(\operatorname{div}dx=6(O)-2S\) since \(dx\) has double poles at the three simple poles and no other zero or pole away from \(O\). In particular \(2T=0\).

## A primitive on the elliptic curve

Write \(d=\omega\partial\) with \(\omega\) an invariant differential on \(E\). Then \(\partial^3=\kappa\partial\), with \(\kappa=1\) after scaling in the ordinary case and zero in the supersingular case. Indeed on a Weierstrass equation \(v^2=w^3+c w^2+d_1w+d_0\) take \(\omega=dw/v\). Then \(\partial^3 w=cv\), and Cartier on \(\omega\) gives \(c^{1/3}\omega\). Exact \(f\omega\) satisfies \(\partial^2 f=\kappa f\).

Choose \(A\) as in the statement, provisionally allowing \(A=T=O\) when supersingular. There is a function \(q\) with the prescribed divisor by the group law. Put \(e=q^2\partial x\), of divisor \(6(A)-6(O)\). Then \(\partial e=j_0 e\) for a constant \(j_0\), since \(d\log e\) is regular. Here \(j_0^2=\kappa\). Indeed in the ordinary case \(e\) is not a cube since \(2A\ne0\), and in the supersingular case it is a cube.

Now \(eq\omega=q^3dx\) is exact. Applying \(\partial^2\) gives \(\partial^2q=j_0\partial q\). Thus \((\partial q)/e\) is a cube. Its only possible pole is bounded by \(3(A)\), as differentiation preserves the order bounds \(3,-6\) at \(A,O\) when distinct. If \(A=O\), the bound follows from \(q\in L(3O)\). A cube root with at most a single simple pole is constant. Also \(dq\ne0\) by the simple poles of \(x\) in \(S\), which occur in \(\operatorname{div}q\) with orders one modulo three. Consequently \(dq\) is a nonzero constant times \(q^2dx\), giving
\[
                        x=z^3+C/q .
\]
The case \(A=O\) would make \(O\) the only pole of \(z\), simple, which is impossible. Nor can \(A\) lie in \(S\), for then \(q\) would have order four there and \(dq\) order three instead of six. Comparing poles gives \((z)_\infty=(O)+(A)\).

## Ordinary normal form

Translate the Weierstrass coordinate \(w\) so \(w(A)=0\), scale to \(c=1\) and choose the sign so \(j_0=1\). This gives \(v(A)=B\ne0\) and the displayed equation of \(E\). The coordinates are unique for the chosen \(A\), as a change between square-completed equations only translates \(w\) and scales by weights two and three.

Normalize \(e\) to leading term \(w^3\). Comparing coefficients of \(1,w,v,w^2,wv,w^3\) in \(\partial e=e\) and imposing \(e(A)=0\) gives
\[
             e=w^3-w^2+l(w-B)+v(w+l),\qquad (n+1)l=-B .
\]
To see when its zero has order six, write \(v=B+n w+U w^2+M w^3+\cdots\) at \(A\), with \(U=(n^2-1)/B,\ M=(-nU-1)/B\). The cubic coefficient \(1+U+l M\) vanishes exactly for \(n=1\) or \(U=1\). Zero orders are multiples of three by the eigenvector equation. This proves both rows of the table, since \(n=1\) means a flex and hence \(3A=O\). Conversely both rows are smooth, as the cubic in \(w\) takes the nonzero value \(B^2(1-n^2-n^3B)\) at its only critical point.

Since \(\partial q\) is proportional to \(e\), after scaling \(q-e\) is a cube with pole bounded by \(6O\) and zero of order at least three at \(A\). Thus \(q=e+(V^{-1}-1)w^3\), with \(V\ne0,1\) by the exact pole and zero orders. The function \(u=(v+B)/w\) spans \(L(O+A)\) with \(1\), so \(x=L^3u^3+G+C/q\). Cancelling the pole at \(A\) gives \(C=L^3 B^3(V^{-1}-1)\) since \(u\sim -B/w\) there.

Conversely \(q\) has a triple zero at \(A\) and three other simple zeros by \(dq=e\omega\). Cancellation works through all polar orders at \(A\) as \(e\) has order six there. The divisor of \(dx\) verifies étaleness over the affine line.

## Supersingular normal form

Here \(A=T\) is nonzero of order two. Normalize to \(v^2=w^3-w,\ A=(0,0)\). We may take \(e=w^3\), and \(\partial(wv)=w^3\). The same cube ambiguity gives \(q=wv+w^3/j\) up to scale, \(j\ne0\). Use \(u=v/w\) and \(x=L^3u^3+G+C/q\). At \(A\), \(u^3 wv=(w^2-1)^2\) and \(u^3 w^3=v^3\). Cancellation forces \(C=-L^3\) and is sufficient. Again the three other zeros of \(q\) are simple and \(dx\) has the required divisor.

## Matching the cyclic cubic

Put \(s=w/v,\ r=1/v\) at \(O\). In the ordinary case
\[
 r(1-s^2)=s^3-nBs r^2+B^2r^3,\quad
 r=s^3+s^5+(1-nB)s^7+O(s^9).
\]
Thus \(u=(1+B r)/s\), and modulo \(s^6\)
\[
 \frac e{w^3}-1=H=s-s^2+(1+l)s^3+(l-1)s^4+(1-nB-l)s^5 .
\]
In the supersingular case \(r=s^3-s r^2,\ u=1/s\). Writing \(x=L^3s^{-3}+G+\delta\), we have modulo \(s^{12}\)
\[
 \delta=
 \begin{cases}
 L^3B^3s^6\big(1+(1-V)/(1+VH)\big)&\text{ordinary},\\
 -L^3j s^6/(1+j(s-s^5))&\text{supersingular}.
 \end{cases}
\]

The criterion is \(F(x)=y_0^3-y_0\) modulo regular series, since regular remainders can be removed by Hensel's lemma and both completions have degree three over the completed line. Take \(y_0=\sum_{i=1}^5 y_i s^{-i}\). For clarity the whole expansion uses just
\[
 F(x)\equiv F(L^3s^{-3}+G)
       -(L^{12}s^{-12}+L^9G s^{-9})\delta \pmod {k[[s]]}.
\]
In the supersingular case write \(h=j,\ l=0,\ D_0=-1\) for this comparison only. The coefficients in degrees \(-15,-5,-4,-12,-9\), in order, give
\[
 y_5=L^5,\qquad
 \begin{cases} B^3L^{10}V(1-V)=-1&\text{ordinary},\\
 j^2L^{10}=1&\text{supersingular},\end{cases}\qquad
 y_4=-hL^5,\quad G=h^3L^3,\quad y_3=h^2L^5 .
\]
Degrees \(-2,-1\) give \(y_2=lhL^5,\ y_1=D_0L^5\). It remains to compare degrees \(-6,-3\) with \(y_2^3,\ y_1^3-y_3\). In the ordinary case the coefficients on the left are
\[
 L^6(B^3L^9h+G^3+a),\qquad
 L^3\big(-L^2(h^2+l)+B^3L^9hG-G^4-Ga+b\big).
\]
These give precisely the equations in the statement. In the supersingular case one gets
\(a=-L^9(j+j^9),\ b=L^{12}(j^4-1)\), as claimed. This checks necessity and sufficiency.

In the ordinary case changing \(A\) to \(-A\) negates \(v\), since \(e(w,v)e(w,-v)=w^6\) by divisors and leading terms. This keeps \(B,n,l\) and negates \(s\). The leading term and constant term of \(x\) then negate \(L,h\). These exhaust the choices. In the supersingular case the changes are \(w\mapsto d^2w,\ v\mapsto d^3v,\ d^4=1\), replacing \((L,j)\) by \((L/d,dj)\).

## Counting the ordinary row with \(T=O\)

Put \(U=L^2,\ W=h^2\). Eliminating \(B\) gives
\[
 B=b/U+1+W-W^2,\qquad
 U^2(1-W)\big(b+U(1+W-W^2)\big)^3=-1,\qquad
 a=h/L-(hL)^9 .
\]
All denominators below are nonzero for the roots counted.

For \(a\ne0\) put \(A_0^9=a,\ Z=hL\). The last equation gives \(U(Z+A_0)^9=Z\). With \(t=Z/(Z+A_0)\), the pair \((L,h)\) up to simultaneous sign is recovered from
\[
 U=A_0^{-8}t(1-t)^8,\qquad W=A_0^{10}t(1-t)^{-10},\qquad hL=Z .
\]
Put \(Q=b(1-t)^{12}+A_0^{-8}t(1-t)^{20}+A_0^2t^2(1-t)^{10}-A_0^{12}t^3\).
Clearing denominators gives
\[
 (A_0^{-16}t^2(1-t)^{10}-A_0^{-6}t^3)Q^3+(1-t)^{30}=0 .
\]
The polynomial has degree 75, derivative \(-A_0^{-16}t(1-t)^9Q^3\) and no roots at \(0,1\) or the zeros of \(Q\).

For \(a=0,\ h=0\) one gets the five simple roots of \(U^5+b^3U^2+1=0\). Otherwise \(W^4U^5=1\). Put \(U=t^4,\ W=t^{-5}\), uniquely. Then \(hL\) may have either sign with square \(t^{-1}\). The equation is
\[
 (t^5-1)(t^{10}+bt^6+t^5-1)^3+t^{15}=0.
\]
It has 35 simple roots, all nonzero, by differentiation. Both signs of \(hL\) occur, so this gives 70 additional matches.

Hence the count is again 75. In fact both ordinary rows map étale to the parameter plane. With the sign retained use \(l,V\) as local parameters, since the first equation determines \(L\) étale locally. Then
\[
 dL/L=-h\,dV/(1-h^2),\qquad da=dV/(L(1-h^2)),
 \qquad db=L^2dl\bmod dV .
\]
The sign acts freely. The first row before its quotient is irreducible since \(L^{10}=-1/(l^3V(1-V))\) has a right side of valuation \(-1\) at \(V=0\). The first row after the quotient is finite by constant fibre size. Indeed after strict henselization at any point the 75 lifts give disjoint open and closed sections by étaleness and separatedness, and exhaust every geometric fibre.

## The connected covers

Let \(D\) denote the Galois closure over the \(x\)-line. Its inertia at infinity is generated by a single 3-cycle by matching. The group is transitive and generated by such cycles, since the line has no nontrivial connected étale cover. Thus it is \(A_6\). Indeed the supports must form a connected hypergraph, and intersecting supports generate the alternating group on their union. For the latter observation, two triples meeting in two letters generate \(A_4\), and if they meet in only one, first conjugate one by the other to get two triples meeting in two letters. One may then adjoin each further letter by a triple meeting the earlier set in two.

The simple group \(A_6\) gives disjointness from the cyclic cubic \(X\) over the line. In the connected compositum \(DX\) both projections are étale by the equal completed extensions. This proves the claims for \(Y\) and its Galois closure over \(X\). In \(A_6\) a subgroup of order 60 containing a single 3-cycle must be a point stabilizer. If transitive its letter stabilizers would have order ten, and all intransitive partitions without singletons give order below 60. Thus \(D\) determines the match up to isomorphism. The product group \(A_6\times C_3\) has a unique quotient field with group \(A_6\), since the central factor must map trivially. Hence distinct matches give distinct Galois closures over \(X\). Joint disjointness follows by induction since every surjection from a product of copies of \(A_6\) to \(A_6\) factors through a single factor.

Finally embed \(A_5\) by its transitive action on its six Sylow 5-subgroups. This action is even by simplicity, with no 3-cycle fixing a letter. Thus \(D\to Z=D/A_5\) is étale and the inertia acts on the six sheets of \(Z\) in two triples. The two completed cubics each have different exponent twelve by the jump five on \(X\). Riemann–Hurwitz gives genus seven. Composing \(DX\to D\to Z\) supplies the claimed second leg.
