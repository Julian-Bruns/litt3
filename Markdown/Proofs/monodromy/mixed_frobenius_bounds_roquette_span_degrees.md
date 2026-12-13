# Proof using a mixed-power Segre determinant

Use the smooth model of \(F\) throughout. The two maps to the abscissa lines are tame with indices at most two, by the finite étale legs to the Roquette curves. They ramify only over their respective rational abscissa sets. If a point over an \(\mathbf F_Q\)-rational \(x\) is unramified for \(x\), then the local degree from \(W\) to \(F\) is two. Hence \(y\) is \(\mathbf F_q\)-rational and its map from \(F\) is also unramified there. The reverse implication holds by swapping the maps.

Let \(T_x=2g-2+2r\) and \(T_y=2g-2+2s\) be the numbers of ramified points of the two maps by Hurwitz. All ramification is simple. The degree equality from the two actual étale legs gives
\[
M=r(Q-3)=s(q-3).
\]
The number \(B\) of points unramified for both maps and having both coordinates in their respective rational abscissa sets is
\[
B=r(Q+1)-2T_x=M+4-4g.
\]

## The determinant

Let \(t\) be a separating parameter and use Hasse derivatives with respect to it. Form the determinant with rows
\[
(1,x^Q,y^q,x^Qy^q),\quad (1,x,y,xy),\quad
D_t^{(1)}(1,x,y,xy),\quad D_t^{(2)}(1,x,y,xy).
\]
After multiplying by \((dt)^3\), this defines a rational cubic differential \(\mathscr D\), by the chain rule and the triangular transformation of the derivative rows. Under \(x\mapsto1/x\) the differential is multiplied by \(\pm x^{-(Q+3)}\), since the columns are permuted and the respective row factors are \(x^{-Q}\) and \(x^{-1}\) for the other three rows, up to triangular row operations. Similarly \(y\mapsto1/y\) gives the factor \(\pm y^{-(q+3)}\). Translations of either coordinate by an element of its respective finite field preserve the determinant up to constant. Consequently \(\mathscr D\) is a section of a line bundle of degree
\[
6g-6+(Q+3)r+(q+3)s=6g-6+2M+6(r+s).
\]

The determinant is nonzero. Put \(U=x^Q-x,\ V=y^q-y\) and \(v=dy/dx\). With \(t=x\) the vanishing equation is \(UV D_x^{(2)}y-Vv+Uv^2=0\). It would imply \(d(v(U/V)^2)=0\), making that ratio a \(p\)-th power. At a point where \(x\) is a rational abscissa and \(y\) is outside its rational subline, the indices from \(F\) to \(x,y\) are respectively two and one. Indeed their indices from \(W\) are two and one. In finite local coordinates the valuation of \(v(U/V)^2\) is then \(3\), inconsistent with a \(p\)-th power. The reverse case gives \(-3\). Inversions allow this argument also when an abscissa is infinite. Thus vanishing would force the marked subline pullbacks to agree as sets, and as divisors since the indices then agree. This gives \(r(Q+1)=s(q+1)\), incompatible with \(M=r(Q-3)=s(q-3)\) for \(q\ne Q\).

## Local orders

Use finite coordinates at each point, moving marked coordinates to zero. At each of the \(B\) unramified grid points the mixed-power row is constant through order two in a uniformizer. Its constant row is congruent modulo \(t^3\) to the second row minus \(t\) times the third plus \(t^2\) times the fourth, by Hasse Taylor expansion. The determinant has order at least three.

With \(x_i=D_t^{(i)}x\) and \(y_i=D_t^{(i)}y\), expansion gives, up to sign,
\[
(x_1 y_2-x_2 y_1)UV-x_1^2y_1V+x_1 y_1^2U .
\]
At a point ramified only for \(x\), the coordinate \(x\) has order two and \(y\) is outside its marked subline. Thus \(U,x_1\) have orders two and one, and the determinant has order at least two. The same holds for ramification only for \(y\). At a point ramified for both, \(U,V\) have order two, and \(x_1y_2-x_2y_1\) has order at least two because the two leading terms cancel. The terms of order five in the last two summands cancel as well, by \(U=-x+O(t^6)\) and \(V=-y+O(t^6)\) and the quadratic leading terms of \(x,y\). Hence such a point contributes at least six.

The divisor of the nonzero section therefore has degree at least \(3B+2(T_x+T_y)+2S\). Comparing with its degree gives
\[
M\le10g+2(r+s)-10-2S .
\]
Castelnuovo–Severi gives \(g\le(r-1)(s-1)\), and hence \(M<10rs\). Since \(M=s(q-3)\) and \(r\le2D\), this yields the two strict lower bounds. If the defects have greatest common divisor \(c\), the divisibility minimum over \(R_Q\) is \(a_q/c=(q-3)/(2c)\), which the strict inequality excludes for \(c\ge10\).
