# A cubic equation for a canonical pencil

The [two-section reconstruction](two_sections_and_one_derivative_recover_a_curve_from_a_birational_linear_system.md) for the binary sextic \(X^5Y-XY^5\) gives the Wronskian equation, actual map and different divisor. On Bolza Cartier kills both canonical forms, and it commutes with separating pullback. Hence both forms are exact on the source. Linearity of \(W\) on the exterior square gives the stated necessary Plücker condition.

## A trilinear equation and a finite candidate scheme

Under a change \(t=t(s)\) with \(r=dt/ds\), the coefficients \(G,w\) become \(rG,r^3w\). The chain rule multiplies \(G'w-2Gw'\) by \(r^5\) because the extra term has factor \(1-6=0\). In a uniformizer its coefficients are regular. Thus \(T\) is intrinsic, alternating in the first two entries and linear in the third.

If the Wronskian equation holds for an independent pair, differentiation gives \(2ww'=A'B^5-B'A^5\). Substitution and \(w\ne0\) give \(T(\alpha,\beta;\alpha)=\alpha^5\) and \(T(\alpha,\beta;\beta)=\beta^5\). Conversely \(A(B'w-2Bw')-B(A'w-2Aw')=w^2\), which recovers the Wronskian equation. If \(w=0\), the normalized cubic equations force both forms to vanish. For \(\alpha\ne0\) one can also put \(x=\beta/\alpha,\ D=d/\alpha\); the two cubic coefficients after division by \(\alpha^5\) are \(-2D^2x,\ (Dx)^2-2xD^2x\). On a solution the actual functions are \(x,Dx\).

Changing the basis of \(P\) multiplies \(T(\alpha,\beta;-)\) by the basis determinant. If its image equals \(P^{[5]}\), the equation \(T(\alpha,\beta;e)=e^5\) for \(e\in P\) takes the form \(v^{[5]}=Mv\) with \(M\) an invertible constant matrix. These equations have 25 geometric solutions: the two leading monomials are the pure fifth powers, and the Jacobian matrix is \(-M\). The solutions form a prime-field vector space, with at most five on any geometric line. Choose an independent fixed basis \(e,f\). If its determinant relative to \(\alpha,\beta\) is \(\delta\), multiplying both \(e,f\) by a square root of \(\delta\) gives a normalized solution. Basepoint freeness is now exactly étaleness by the preceding paragraph on the intrinsic curve equation.

For the pairing choose a rational primitive \(t\) of \(\alpha\) as separating parameter. Now \(A=1\) and exactness gives \(B=b_0+b_1t+b_2t^2+b_3t^3\) with \(b_i\in k(T)^5\). The pairing \(C(t\beta)\) vanishes exactly when \(b_3=0\). This is also exactly when \(-2B''\), the coefficient of \(T(\alpha,\beta;\alpha)\), is a fifth power.

Finally choose a constant-linear projection of regular fifth tensors onto \(E^{[5]}\) that restricts to the identity there. In coordinates on \(E^2\) the projected cubic equations have respective leading monomials the pure fifth powers of the \(2e\) separate variables. These monomials are pairwise coprime, giving a Gröbner basis and a quotient of length \(5^{2e}\). At the origin the local length is at least \(3^{2e}\). Indeed the parameter ideal \(J\) lies in \(\mathfrak m^3\) in a regular local ring of dimension \(2e\). Compare the leading coefficients of the lengths modulo \(J^n\) and \(\mathfrak m^{3n}\) using the regular sequence formula.

Any dependent solution is zero by alternation. Starting with an independent solution, a change of basis \(U\) preserves the equations exactly when \(U^{[5]}=(\det U)U\), since projection is linear. Projectively this says \([U]\in\operatorname{PGL}_2(\mathbf F_5)\). Each of the 120 classes has two lifts, since for a representative \(V\) over \(\mathbf F_5\) we need \(U=cV\) with \(c^2=\det V\). These changes preserve the full equations as well as common zeros. This proves the plane count and the test.

## Certification at fixed-point jets

The difference of the two sides of the global equation is a section of \(\Omega_T^{\otimes6}\). At a fixed point an odd form has even coefficients in an odd parameter. Substitution of \(u=t^2\) gives \(d/ dt=2t\,d/du\), and the square of the Wronskian coefficient is \(4u(ab'-a'b)^2\). Truncating \(a,b\) modulo \(u^m\) preserves the congruence since differentiating loses at most one power and the leading \(u\) restores it. If all congruences hold, the section has zeros of order at least \(2m\) at the chosen points. The sum exceeds its degree \(12(g(T)-1)\), so the global section vanishes. The converse follows by expansion. The full-source étaleness condition is the common-zero criterion in the main proof.

## Degree comparison before reduction by the translation equation

Put \(u=x^q-x\in K\). Differentiation in \(t\) has \(x'=-u'\), so it never raises degree in \(x\). Both cubic outputs therefore have degree at most \(\deg A+\deg B+d\le3d\) before reduction. If \(0<5d<q\), one fifth power has degree \(5d\) and needs no reduction, a contradiction. When \(d=0\), the recovered functions lie in \(K\) and the descended map is separating. This is impossible for an ordinary base, which has no nonzero regular exact differential.

For the finer bound reduce \(x^{5i}=x^{5b}(x+u)^a\). For a fixed \(b\) the highest occurring \(a\) gives a noncancelling leading term in the block of degrees \(5b,\ldots,5b+4\). Different blocks are disjoint. The cubic bound therefore applies to every indicated exponent.
