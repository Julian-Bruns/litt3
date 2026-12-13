# Proof by interpolation of the Cartier equation

[Statement](../../Theorems/cartier_and_spin/maximal_planes_of_tango_classes_and_three_wild_fibres.md). Write \(K=k(X)\). By the logarithmic Cartier criterion the elements of \(V\) are the \(d\log x\) for rational functions \(x\) with divisor divisible by \(p\). The kernel on \(K^\times\) is \(K^{\times p}\). This proves the affine space assertion.

For a direction \(h=d\log x\ne0\), write a representative as \(f h\). Exactness of \(x^a f h\) means the coefficient of \(x^{-a}\) in \(f\) over \(K^p\) vanishes, with exponents read modulo \(p\). Indeed all \(x^i h\) with \(1\le i<p\) are exact and \(h\) is Cartier-fixed. Hence at most \(p-1\) points qualify, with equality exactly for a single monomial in \(f\).

If two full lines meet in an exact class, choose \(x,y\) in the two directions so that the common class is \([dx]=[dy]\). This uses the freedom to take a nonzero power modulo \(p\). After multiplying \(y\) by a \(p\)-th power we have \(dy=dx\). Then \(x-y\) is a nonzero \(p\)-th power and \(t=x/(x-y)\) works. Conversely for such \(t\), exactness of \(t^a(t-1)^b dt\) for \(0\le a,b<p\) means absence of the term of degree \(p-1\) in the coefficient. This is exactly \(a+b\le p-2\), by the binomial formula. The two axes meet at \([dt]\).

## The bound

Take directions \(h=d\log x,\ zh=d\log y\) forming a basis. Their ratio \(z\) is nonconstant by Cartier fixedness, hence transcendental over \(\mathbf F_p\). Write the origin as \([f h]\), put \(\partial=x\,d/dx\) and \(\xi=\partial f/f\). The points \((a,b)\) representing Tango classes are the zeros on \(\mathbf F_p^2\) of
\[
           G(a,b)=(\partial+\xi+a+bz)^{p-1}(1)-1 .
\]
Indeed \(\partial^{p-1}-1\) detects the coefficient of \(1\) over \(K^p\). Conjugating by multiplication by \(f x^a y^b\) gives the formula.

With \(L=a+bz\), the two highest homogeneous parts of \(G\) are
\[
                L^{p-1},\qquad -\xi L^{p-2}+b(\partial z)L^{p-3}.
\]
The single derivative contributes \(\binom{p-1}2=1\) in \(k\). The coefficients in the top part are independent over \(\mathbf F_p\). Taking \(\mathbf F_p\)-linear functionals on the coefficient space therefore expresses every monomial of degree \(p-1\) on the zero set by monomials of degree at most \(p-2\). Repeated reduction does the same for higher degrees. Since polynomials give all functions on a finite set of prime-field points, this proves the bound.

## Equality

At equality the monomials of degree at most \(p-2\) are a basis, still a basis over \(K\). Reducing \(L^{p-1}\) in this basis shows that **every** lower coefficient of \(G\) belongs to \(\mathbf F_p[z]\) of degree at most \(p-1\). In particular the coefficient of \(a^{p-2}\) gives \(\xi\) in that space. The coefficient of \(b^{p-2}\) gives
\[
             \partial z=z\xi+Q(z),\qquad Q\in\mathbf F_p[z],\quad \deg Q\le2.
\]
In fact \(\deg\xi\le2\). This is automatic for \(p=3\). Otherwise use the coefficient of \(ab^{p-3}\), equal to
\(-\xi z^{p-3}+(p-3)Q z^{p-4}\).

Put \(P=z\xi+Q\). We have \(\partial z\ne0\), since a \(p\)-th power ratio between two Cartier-fixed differentials must belong to \(\mathbf F_p\). The forms
\[
                 h=\frac{dz}{P(z)},\qquad zh=\frac{z\,dz}{P(z)},
              \qquad d\log f=\frac{\xi(z)\,dz}{P(z)}
\]
are Cartier-fixed already on the \(z\)-line by separability. Thus they have only simple poles with prime-field residues. The first two show that \(P\) has degree two or three and distinct roots in \(\mathbf F_p\), by the orders at infinity and the ratios of residues. Their joint poles form a set of three points, including infinity exactly in degree two. They span the prime-field space of logarithmic forms supported there, by residues.

Write \(f=f_0(z)u^p\) by integrating the logarithmic residues of \(d\log f\) multiplicatively. On the line the divisor of \(f_0 h\) modulo \(p\) is supported on those three points. The only issue is infinity in degree three. There \(h\) has a simple zero and \(d\log f\) has residue \(-1\), since \(P=z\xi+Q\). Thus the order cancels modulo \(p\). Equivalently, after sending the three points to \(0,1,\infty\) by a coordinate \(t\), the logarithmic derivative of \(f_0 h/dt\) on the line belongs to the indicated span. Pulling this identity back gives \([dt]\) in the original plane. Since both \(d\log t,d\log(t-1)\) are regular, the required three divisibilities follow.

The ratio of a basis of the direction space recovers the rational line, and the joint poles there recover the unordered triple. This proves uniqueness.

## Generation

The two standard logarithmic forms generate the logarithmic canonical line of degree one on the line. Pullback by differentiation has vanishing order equal to the different exponent off the three values and to the different exponent minus the index over them. These orders are nonnegative if the three fibres are divisible by \(p\). Equality everywhere gives the asserted degree and conversely. For a separating canonical pencil with three divisible fibres, the pulled-back line already has canonical degree, forcing equality. The differential \(dt\) then has divisor divisible by \(p\).
