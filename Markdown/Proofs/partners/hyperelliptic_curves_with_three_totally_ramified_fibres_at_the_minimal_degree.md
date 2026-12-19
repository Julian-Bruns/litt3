# Proof by the two norms and a square of a binary form

[Statement](../../Theorems/partners/hyperelliptic_curves_with_three_totally_ramified_fibres_at_the_minimal_degree.md). Let \(\iota\) be the hyperelliptic involution and \(P_0,P_1,P_\infty\) the three totally ramified points. A scheme covering of the marked line has degree divisible by \(d\) because all local indices are \(d\). The total different of our degree-\(d\) map is exhausted by \(3(d-1)\).

## The two norms

If two marked points are exchanged by \(\iota\), send their values to zero and infinity. Then \(\iota^*a=c/a\) by divisors, so the third ramification point is fixed. If any point is fixed, take it as \(P_\infty\), and put its hyperelliptic coordinate at infinity. The trace \(a+\iota^*a\) has degree at most \(g\) in that coordinate \(t\). But it equals \(1+N(a)-N(1-a)\), using the quadratic norm. The two norms are constants times \((t-t_0)^d,(t-t_1)^d\). Cancellation of the two top coefficients gives equal constants and \(t_0=t_1\), since \(d\) is invertible. This is the cyclic case, with trace one.

Otherwise the three points have distinct images under the hyperelliptic pencil. Normalize those images to \(0,1,\infty\). The norms are \(A t^d,B(1-t)^d\), giving the stated equation. The parameters satisfy
\[
                   AB(A-1)(B-1)(A+B)\ne0 .
\]
Indeed at zero and one the two conjugates must be distinct, and at infinity just one has a pole. Conversely these inequalities ensure the prescribed fibres on the normalization whenever the quadratic is irreducible. At zero one root has order \(d\), at one the analogous assertion holds for \(1-a\), and at infinity one root has a pole of order \(d\) and the other is a unit.

## Characteristic two

The hyperelliptic pencil is separable since a purely inseparable double of the line would have genus zero. The equation in \((t,a)\) gives a curve of bidegree \((d,2)\) on the product of lines, hence arithmetic genus \(d-1=2g\). It is smooth over \(0,1,\infty\) in \(t\) by the distinct roots there. Away from these values, setting both partial derivatives to zero gives
\[
               a=t,\qquad A t^{d-2}=B(1-t)^{d-2}=1.
\]
Indeed the quadratic has a double root, and differentiation in \(t\) gives \(a^2/t+(1-a)^2/(1-t)=a/t\). At such a point the mixed coefficient in the quadratic tangent cone is \(A t^{d-1}+B(1-t)^{d-1}=1\), so it is an ordinary node. We need \(g\) distinct such values of \(t\) to account for the genus.

If \(g\) is even, \(A t^{2g}+B(1-t)^{2g}-1\) is a fourth power of degree \(2g\) vanishing at all these points, impossible. If \(g=2j+1\), set \(u=A^{1/4} t^j,\ v=B^{1/4}(1-t)^j\). At the points in question,
\[
               1/u+1/v=t^{1/4}+(1-t)^{1/4}=1 .
\]
The polynomial \(u+v-uv\) has degree \(2j=g-1\), again impossible.

## Counting the loss in the discriminant in odd or zero characteristic

Set \(n=d-2,\ m=d-1=2g,\ T=1-t,\ P=tT\). Write
\[
 S=1+A t^d-B T^d,\qquad \Delta=S^2-4A t^d .
\]
The discriminant has degree \(2d\), and is a unit at zero and one. The required genus says that precisely \(d+1\) finite roots have odd multiplicity. Equivalently the sum of \(2\lfloor\operatorname{ord}_r(\Delta)/2\rfloor\) must be \(n+1\). This criterion also ensures irreducibility.

Multiple roots are exactly the simultaneous solutions
\[
                            A r^n=B(1-r)^n=1.                    \tag{1}
\]
Indeed at a repeated root the common value \(a=S/2\) satisfies \(a^2=A r^d,\ (1-a)^2=B(1-r)^d\). Differentiating the discriminant yields \(a^2/r+(1-a)^2/(1-r)=a/r\), hence \(a=r\). The converse follows by substitution.

Write \(n=q_0 h\) with \(h\) prime to the characteristic and \(q_0\) the full characteristic power in \(n\), taking \(q_0=1\) in characteristic zero. At a solution \(r\), put \(z=t-r,\ \alpha=h/r^{q_0},\ \beta=h/(1-r)^{q_0}\). Then
\[
 A t^d=t^2(1+\alpha z^{q_0}+\cdots),\qquad
 B T^d=T^2(1-\beta z^{q_0}+\cdots).
\]
When \(q_0=1\), direct expansion gives \(\Delta=-d n z^2+O(z^3)\). For \(q_0>1\) one gets
\[
             \Delta=4P(\beta T-\alpha t)z^{q_0}+O(z^{2q_0}).
\]
Thus the order is \(q_0\) or \(q_0+1\), the latter just when \(r\in\mathbf F_{q_0}\). The linear factor cannot vanish identically.

There are at most \((h+1)/2\) solutions of (1). In fact, with \(a_0^{q_0}=A,\ b_0^{q_0}=B\), each is a double or higher root of
\[
                     a_0 t^{h+1}+b_0 T^{h+1}-1 .
\]
This polynomial has degree \(h+1\) by \(A+B\ne0\). For \(q_0>1\) the required loss forces
\[
                q_0h+1\le(q_0+1)(h+1)/2,
\]
so \(h=1\). There must be one root \(r\in\mathbf F_{q_0}\setminus\{0,1\}\), giving exactly the last row, including sufficiency.

## When the repeated roots are double

Now \(q_0=1\). We need \(g\) different roots in (1). It follows that
\[
              G=A t^m+B T^m-1=H^2,\qquad \deg H=g
\]
with \(H\) squarefree, and \(m\ne0\) in \(k\) since otherwise \(G'=0\). Conversely such a square gives the required count by \(G'=0\) at the roots and \(G=0\).

The characteristic cannot be three since \(n,m,d\) are consecutive and all invertible. For \(g=2\), comparison of the coefficients of degrees one and three in the square shows the constant and leading coefficients of \(H\) agree, since both odd coefficients of \(G\) are \(-4B\ne0\). Thus \(A=-1\) and by exchange \(B=-1\). This works since \(t^4+T^4+1=2(t^2-t+1)^2\).

For \(g\ge3\) use
\[
                P G''=(m-1)P'G'+m(m-1)(G+1).
\]
Differentiate at each root of \(H\) to obtain \(3P H''=(m-2)P'H'\) there. By degree,
\[
 P H''=uP'H'+vH,\qquad u=(m-2)/3,\quad v\in k .
\]
Substitution back gives
\[
 P H'^2=cP' H H'+bH^2+m(m-1)/2,\qquad
 c=(2m-1)/3,\quad b=m(m-1)/2-v .
\]
Differentiating this equality and substituting the one for \(PH''\) cancels the \(H'^2\) terms and gives
\[
                 cP'H''=2(v+c-b)H'.
\]
But \(H'\) has \(g-1\ge2\) distinct roots since it divides \(G'=m(A t^n-B T^n)\), which has degree \(n\) and simple roots. Thus \(c=0\). Evaluation of the preceding square identity at zero and one now gives \(A=B\), since \(m(m-1)\ne0\) forces \(b\ne0\). Homogenize \(G\) in the three coordinates \(t,T,-1\) summing to zero. Permuting these coordinates and rescaling the equation gives equality of all three coefficients, so \(A=B=-1\).

We have \(N=2m-1=4g-1\) divisible by \(p\). At the roots in (1) one has \(t^N+T^N=1\). After taking out the full \(p\)-power from \(N\), the remaining degree is at most \(N/5<g\). The resulting polynomial must vanish identically, so \(N\) is a power of \(p\) by the binomial theorem. Conversely for \(N=q\equiv3\bmod4\), \(p>3\), (1) asks for \(r,1-r\) both nonsquare in \(\mathbf F_q\). There are \((q+1)/4=g\) such elements. Indeed summing \((1-\chi(r))(1-\chi(1-r))\) gives \(q+1\) for the quadratic character, by completing the square in the product term. This proves the middle row.

For \(d>5\) the distinct-orbit case therefore has no characteristic-zero lift preserving both maps and the marked fibres. Indeed distinctness of the three images under the double pencil persists on the generic fibre.

## The elliptic description

After choosing an ordering of the three finite branch points and normalizing two to \(t=0,1\), any such elliptic curve has model
\[
           y^2=c z(z+r)(z+r-1),\qquad z=t-r,\qquad c\in\mathbf F_q^\times
\]
with the point at infinity as origin. Put \(b=r(1-r)\) and \(T_0=(0,0)\). From the duplication formula and translation by \(T_0\) (which sends \(z\) to \(-b/z\)), one gets
\[
          z(2Q+T_0)=\frac{4b z\, t(1-t)}{(z^2+b)^2}.
\]
The formula is unaffected by the quadratic twist. The coincidence equation with \(z(\Phi Q)=z^q\) always has the solution \(z=0\). Its other solutions are precisely the roots of
\[
            z^{q-1}(z^2+b)^2-4b\,t(1-t)=0 .
\]
In the last row this polynomial equals \(b^2\Delta/z^{q+1}\) by expansion, and is squarefree by the multiplicity computation. There is no additional solution at infinity or at a pole of the formula. Finally \(\Phi Q=\pm(2Q+T_0)\) is equivalent to \(Q-T_0\in\ker(\Phi\mp[2])\). The discarded solution is \(T_0\), and translation by it descends to a projectivity of the line. This proves the asserted branch description.

## Recovering the elliptic curve

For \(q\ge7\) let \(P_E\) be the homogeneous branch form of degree \(q+3\) in the \(z\)-coordinate, with second variable \(w\). The space \(I_q=(z^q,w^q)\) is an intrinsic homogeneous ideal. There is exactly one linear form \(l\) up to scalar with \(lP_E\in I_q\). Indeed \(l=z\) works. The term \(b^2 z^{q-1} w^4\) prevents \(w\) from working, since \(5<q\). This already separates the cyclic example, whose branch form \(w(z^{q+2}-w^{q+2})\) lies in \(I_q\).

In \(lP_E=l^q Q+w^q R\) with \(Q,R\) quartics, the projective class of \(R\) is independent of the complementary variable \(w\), by uniqueness of the decomposition and the Frobenius rule for changes of variables. The equation above gives
\[
                    R=-4b z w(z+rw)((1-r)w-z).
\]
Thus the hyperelliptic branch form recovers precisely the four branch points of \(E\) in the chosen translated coordinates, and in particular its geometric \(j\)-invariant.

Conversely two elliptic curves with equal \(j\) admit a geometric isomorphism taking origin to origin. On the quotient lines it permutes the four rational branch points, so the induced projectivity is defined over \(\mathbf F_q\) by its action on three points. It thus respects the equation \(\pi(\Phi Q)=\pi(2Q)\) and the removal of the origin. This proves the equivalence. The classes are the orbits of the six cross-ratio transformations on \(\mathbf F_q\setminus\{0,1\}\). Each of the three involutions has one fixed point, and each three-cycle fixes precisely the roots of \(r^2-r+1\). Averaging the fixed-point counts gives the formula, including in characteristic three.

## The two étale legs

Take any connected component of the normalized product of the \(s\) maps over the line. All completions over each marked point are the unique tame degree-\(d\) extension, and they are trivial elsewhere, so every projection is étale. Their degrees agree by the common composite, and each is at most \(d^{s-1}\).

In the distinct-orbit case the monodromy is primitive. Otherwise factor through a proper intermediate curve \(Z\) of degree \(e>1\) over the line. Both maps are totally ramified over the marks and unramified elsewhere. Thus \(Z\) has genus \((e-1)/2\ge1\). The hyperelliptic involution descends along \(X\to Z\). Indeed pushforward of the hyperelliptic pencil gives a moving family of linearly equivalent degree-two divisors. For genus at least two this is the hyperelliptic pencil, and for genus one the two points have constant sum. In either case \(\iota\) must preserve the ramification set of \(X\to Z\), contradicting the distinct orbits.

The cover \(X\) has no nontrivial abelian intermediate extension, since primitivity would force \(a\) itself abelian. In that case the deck group commutes with \(\iota\) and the involution descends to the line, preserving the ramification set, again impossible. Thus the field of \(X\) has trivial intersection and, by Galoisness of the other leg, is linearly disjoint from the abelian covers \(C_d\) and Fermat. Both have the same local degrees \(d\) at all three marks. Tame uniqueness gives both étale projections after normalization, of the indicated degrees.
