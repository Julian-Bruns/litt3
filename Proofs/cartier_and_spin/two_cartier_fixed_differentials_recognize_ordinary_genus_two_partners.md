# Proof by the three local Artin–Schreier classes

[Statement](../../Theorems/cartier_and_spin/two_cartier_fixed_differentials_recognize_ordinary_genus_two_partners.md). In characteristic two a genus-two hyperelliptic map is separable since a purely inseparable double of the rational field would be rational. In reduced Artin–Schreier form its 2-rank is the number of poles minus one by Deuring–Shafarevich. The ordinary case has three poles, all simple by the genus formula. Normalize them to \(0,1,\infty\). Constants are Artin–Schreier differences. The hyperelliptic projection is unique up to projectivity, and the six projectivities permuting the three points just permute the coefficients modulo constants, as seen on \(x+1,1/x\). Simple principal parts cannot be changed by an Artin–Schreier difference.

Locally a fixed form \(v\,ds\) satisfies \(v'=v^2\) by the Cartier formula. In particular every zero has even order. The quotient \(x=h/g\) satisfies
\[
 d\log x=h+g,\qquad g=\frac{dx}{x(x+1)},\qquad h=\frac{dx}{x+1}.
\]
Thus it is separating, with no ramification off the three fibres by basepoint freeness. For each fibre use the respective local target parameter \(z=x,x+1,1/x\), so \(z=l/m\). At a zero of \(l\) of order \(e\ge2\), write \(l/ds=A s^e+O(s^{e+2})\), \(m/ds=B+B^2s+O(s^2)\), where \(A B\ne0\). The missing coefficient follows from the differential equation. In particular the ratio in the statement is well-defined by the parameter change formula at a double zero and is zero at higher orders. The two choices of \(m\) have the same value.

The local pullback has right side \(d/z\) plus a regular term, \(d=a,b,c\) respectively. Its first two coefficients in degrees \(-e,1-e\) are \(dB/A,dB^2/A\). For \(e>2\) the second cannot occur in a difference \(u^2+u\) with \(u\) of pole order \(e/2\). For \(e=2\) the polar part is such a difference precisely when \((dB^2/A)^2=dB/A\), equivalently \(A=dB^3\). Regular terms are harmless over the completed ring since the residue field is algebraically closed.

When these conditions hold, take one component of the normalized pullback as \(D'\). The map to \(D\) is finite étale by the local calculation, of degree one or two. The local degrees of \(D\to\mathbf P^1\) at the three fibres are two, equal to those of \(X_{a,b,c}\), so the other leg is also étale. Conversely étale refinement preserves completed local fields and cannot remove a failed local test.

Finally on \(X_{a,b,c}\) the indicated \(h,g\) are logarithmic and regular, with respective divisors twice the points over zero and infinity, by the local different two at each of the three branch points. They pull back to a qualifying pair on any common étale source. In the other direction compose \(D'\to D\to Y\) and retain \(D'\to X_{a,b,c}\).
