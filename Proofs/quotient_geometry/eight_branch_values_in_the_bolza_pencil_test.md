# The two joint curves at eight branch values

## Multiplicities

Use the [sheet estimate and passage to the joint curve](../../Theorems/quotient_geometry/coincidences_on_two_pencils_and_the_branch_value_gap_for_roquette_covers.md). At eight values it gives \(2\le D\le4\) and \(\sum k_a=6D\). In each case the minimum of \(\sum\binom{k_a}2\), obtained by distributing as equally as possible, already equals \(2D(D-1)\). Hence \(l_a\le1\) at every value. The ramification points of \(x\) on \(C\) are exactly the ramified contributions at these pairs. Hurwitz gives the table.

| \(D\) | Sheet counts \(k_a\) | Number of ramification points | \(g_C\) |
| --- | --- | ---: | ---: |
| 2 | four twos, four ones | 4 | 1 |
| 3 | two threes, six twos | 8 | 2 |
| 4 | eight threes | 8 | 1 |

A three consists of a ramified branch and an unramified one. These pairs give exactly the full genus drop \((D-1)^2-g_C\) from a bidegree \((D,D)\) curve. They are ordinary nodes, with no other singularities.

## Degree two

Choose a ramification point of \(x\) as elliptic origin, so the four ramification points are \(C[2]\). Both degree-two involutions have the form \(P\mapsto A-P\). Thus translation by \(T\in C[2]\) induces projectivities \(g_T,h_T\) on the \(x,y\) lines. The identity \(g_T=h_T^{(5)}\) follows on the four \(x\)-branch values, since the four ramification points satisfy \(x=y^5\). The unramified coincidences are therefore one coset of \(C[2]\). Following the map from the given level to \(C\) by doubling and translation gives a map to \(C\) with index two over the origin and no other ramification. The [one-marked elliptic criterion](../../Theorems/quotient_geometry/one_marked_elliptic_atlases_and_bolza.md) applies.

Conversely, for each elliptic curve with ordered branch cross-ratio outside \(\mathbf F_5\), the [sharpness construction](coincidences_on_two_pencils_and_the_branch_value_gap_for_roquette_covers.md#sharpness) gives just such a coset. The double of \(C\) branched along it maps to the one-marked curve as above. For a cross-ratio in \(\mathbf F_5\), the three possibilities \(2,3,4\) all give \(j=1728\), already in the Bolza class by the same elliptic criterion.

## Degree three

Write \(F(X,Y)=0\) for the joint equation in the two coordinates. Change the \(Y\) coordinate by a projectivity, changing \(X\) by its fifth-power twist. Put the two nodes at \((0,0),(\infty,\infty)\). The restriction \(F(T^5,T)\) has orders three there and order two at each of six other roots. After scaling the coordinates and the equation it is
\[
                           T^3 G(T)^2,\qquad G(0)=1,\quad G\text{ monic of degree six}.
\]
Exponents \(4,9,14\) are missing by bidegree. Exponents \(5,13\) are missing by singularity at the two nodes. The first and last two missing coefficients force \(G=T^6+cT^3+1\), and the middle one gives \(c^2=-2\). The restriction determines the whole equation since the monomials have distinct exponents. Thus
\[
                  X^3+Y^3+2cXY(1+XY)=0.
\]
Negating both coordinates exchanges the two choices of \(c\).

Conversely put \(z=XY\). The two cubes are \(cz(-1-z\pm w)\) where \(w^2=1+z^2\). Taking the plus sign for \(X\) and \(r=w+z\) gives
\[
                    X^3=-\frac c2\,\frac{(r-1)^2(r+1)}{r^2}.
\]
This is a connected cubic cover of genus two. The inverse formulas recover \(Y=z/X\) and \(w=X^3/(cz)+1+z\), with \(z=(r-1/r)/2\). The functions have degree three. The nodes account for the full genus drop. On the normalization \(X\) has index two at \(r=0,1\) and index one at \(r=-1,\infty\). The six other roots of \(G\) are simple. Each gives intersection order two with \(X=Y^5\) on the smooth locus, hence index two for \(X\). Hurwitz leaves no other ramification. The residual double is precisely \(v^2=r+1\), as multiplication of the orders at \(-1,\infty\) by three preserves their parity. It has genus four and the stated indices over \(r\).

## Degree four is impossible

Here \(F(T^5,T)=P(T)^3\) as binary forms after rescaling, with \(P\) of degree eight and squarefree. The exponent map \(X^iY^j\mapsto T^{5i+j}\) still has no repetitions. Put one root at infinity. At each finite root \(a\), write \(P(a+z)=p_1z+p_2z^2+p_3z^3+\cdots\). The coefficient of \(z^5\) in \(P(a+z)^3\) is \(F_X(a^5,a)\) since the \(Y\)-degree is at most four. The node condition gives \(p_2^2+p_1p_3=0\). Equivalently \(P\) divides \(P'P'''-(P'')^2\) in characteristic five.

Translate to remove the degree-six term and make \(P\) monic. At infinity use \(z^8P(1/z)\). The same node condition kills the degree-five term. Write
\[
                       P=T^7+cT^4+bT^3+aT^2+mT+n .
\]
In the remainder of \(P'P'''-(P'')^2\) modulo \(P\) the coefficients in degrees \(6,5,4,3\) are \(2b,a,-2c^2-m,-2cb-n\). Hence \(P=T(T^6+cT^3-2c^2)\) with \(c\ne0\). Scale to \(c=1\). Reading the coefficients of its cube back in bidegree \((4,4)\) gives
\[
                  F=(-2X^2Y+Y^2+X)(XY^2+2X^2+2Y),
\]
contradicting integrality.

Finally any of the stated common covers transfers the pair by pullback of both functions on the same connected étale level. All passages between atlases use connected components of normalized fibre products with equal tame indices.
