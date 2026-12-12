# Cubic contractions and one curve with three uniform elliptic maps

## The test

A degree-three map with the required local degrees has four simple ramification points by Hurwitz. Their values are distinct, each with a single unramified preimage. These four preimages are the four chosen marks. The other marked fibres are triples.

Take elliptic doubles on both sides at the distinguished four points. The normalized pullback of the target double is the source double by parity of the local degrees. The lifted map, taking the origins over infinity and its image, is a three-isogeny. Its nonzero kernel points have a common abscissa \(c\) on
\[
                   y^2=u(u-1)(u-\lambda).
\]
The equality of the abscissae of \(P\) and \(2P\) gives the displayed quartic by the tangent formula. None of \(0,1,\lambda\) is a root. The other point over the image of \(u=0\) on the quotient lines is double, at abscissa \(\lambda/c\) by translation by \((0,0)\). The pole divisor is \([\infty]+2[c]\), giving \(f_{\lambda,c}\) after scaling. Conversely any such kernel gives this map by quotienting the isogeny by inversion.

A fibre of value \(e\) off the four is cut out by
\[
              u(u-\lambda/c)^2-e(u-c)^2 .
\]
Comparing coefficients gives the two equations with \(e=s_3/c^2\). Distinct triples necessarily give distinct values, and three distinct preimages rule out a branch value. This proves both directions.

## Seven marks

Work now in characteristic five. Write \(s^2-2s-1=0\), \(A=3s+3,\ B=2s+4\). Then \(A+B=2,\ AB=3\). Take \(b^2=B,\ a=sb\), so \(a^2=A\). The marks are \(\infty,\pm1,\pm a,\pm b\). Each map below goes from these double marks to a line with order four at infinity and three double marks. We give both the degrees and the resulting Legendre parameters.

First take \(t=x^2\). This puts order four at infinity and order two at \(0,1,A,B\). Follow by \(f_{B,A}(t)\). Indeed \(A\) satisfies the quartic for \(\lambda=B\), so the four values from \(\infty,0,1,B\) have exactly the required indices for the elliptic quotient. Above infinity the double point is \(A\), accounting for the extra marking and the order four. The Legendre parameter \(f_{B,A}(B)/f_{B,A}(1)=2s+3\) gives \(j=s+1\) by
\[
                    j(\lambda)=\frac{(1-\lambda+\lambda^2)^3}{\lambda^2(1-\lambda)^2}.
\]
Exchanging \(A,B\) gives the conjugate. These are precisely the two roots of \(j^2+j+2=0\).

For the third map put \(v=s-1\), so \(v^2=2\). Use
\[
     u=\frac{2a}{x+a},\qquad h=\frac{f_{v,-1}(u)}{f_{v,-1}(1)} .
\]
The points \(\infty,a,-a,b\) have \(u\)-coordinates \(0,1,\infty,v\). The kernel condition holds since \(v^2=2\). The other three points \(1,-1,-b\) have \(h=v\). For example their \(u\)-coordinates are the roots of
\[
                u(u+v)^2-v(1+v)^2(u+1)^2/4=0
\]
by substitution of \(a^2=A,\ a=sb\). The five double marks are now \(0,1,\infty,3-s,v\). In the coordinate \(H=(s+1)(1-1/h)\) they become \(\infty,0,s+1,-s,1\). The quotient \((2H-1)^2\) has order four at infinity and double marks \(0,1,2s\). Here \(j(2s)=1\).

## A simultaneous smooth source

Adjoin to \(k(x)\) the four square roots of
\[
                  x-1,\quad x^2-1,\quad x^2-A,\quad x^2-B .
\]
Independence follows from the valuations at \(1,-1,a,b\). The resulting degree-sixteen cover has index two at each of the seven marks and is étale elsewhere. Hurwitz gives \(2g-2=24\).

For each of our degree-six maps, pull back the elliptic double branched at its four target marks. For the first two the odd preimages are \(\{\pm1,\pm b\}\) and \(\{\pm1,\pm a\}\). For the third they are the six finite marks, since \(h=0\) is the omitted mark under the quadratic pullback and \(x=\infty\) the unique simple point above it. Each square class therefore lies in the displayed span. All three elliptic maps exist on this same smooth projective normalization. They have degree \(16\cdot6/2=48\), index two throughout the origin fibre and no other ramification, by the local degrees on the lines. Pull back the three chosen smooth atlases and take any connected component of the fibre product over this source. Equality of the tame local indices makes every leg to an atlas finite étale.
