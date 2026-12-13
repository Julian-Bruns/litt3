# Proof by taking the norm of the quadratic differential

[Statement](../../Theorems/cartier_and_spin/a_binary_quartic_detects_all_mixed_tango_doubles_of_a_hyperelliptic_genus_four_curve.md). We use the [quadratic map](the_cartier_quadratic_map_and_all_new_exact_classes_on_etale_doubles.md) with \(R=0\). The invariant origin is \([\omega]\). For any hyperelliptic curve with \(3\mid g-1\), writing \(h=P\omega\) gives
\[
            \Psi([\omega]+h)=-(F''+P^2+y P')\omega^2 .
\]
Indeed \(1/y=F/y^3\). All its orders are divisible by three. In genus four \(P'\) is a binary linear form. If \(P'=0\) and \(P\ne0\), write \(P=U^3\). Fixedness gives \(\mathcal C(\omega)=U^2\omega\), so the value vanishes. For \(P=0\) use the invariant test.

Now \(P'\ne0\). This nonzero quadratic differential cannot be the square of a differential on \(C\), since a regular differential is anti-invariant under the hyperelliptic involution. Its norm coefficient has triple orders and is a polynomial on the line, giving the displayed quartic. Moreover evenness of orders is detected by the norm. At a branch point there is just one order in the norm. Over an unbranched argument two positive orders would force the difference of the two coefficients to vanish to order at least three, impossible for \(yP'\). The same argument applies at infinity in reciprocal binary coordinates. Thus evenness is equivalent to \(M\) being a square. In this case the two zeros counted with multiplicity of its quadratic root correspond to two points downstairs and their lifts to the étale double. A quadratic in characteristic three has discriminant equal to the middle coefficient of its square.

## Recovering the split

An anti-invariant differential on the double is a sum of the two indicated pullbacks by decomposition under the two sign changes. If one summand vanishes its square is invariant under the hyperelliptic involution. Otherwise both double lines have positive genus, so the split must be \(4+6\) and the form is \(a\,dx/z+b\,dx/w\). Fixedness forces \(a^2=A_2\). The product of its two conjugate expressions, changing the sign of \(b\), has coefficient \(a^2 B-b^2 A\) in the frame \(\omega^2\). Triple orders give a cube on the line since all indices to it are prime to three. Conversely such a cube implies that \(b\,dx/w\) is fixed. Indeed extracting the coefficients in degrees \(2\bmod3\) of \(b(a^2 B-b^2 A)\) gives zero from \(b L^3\), and the term \(b^3 A\) gives \(A_2 b^3\) after replacing \(x^3\) by \(x\).

No zero of \(L\) is a zero of \(A\), nor of \(B\) since there a common zero would require \(b=0\) and give a simple zero of the cube. Over each zero of \(L\), the two expressions do not vanish simultaneously. Thus they have triple divisors with the asserted multiplicities. Differentiation gives
\[
         d\log(a w+b z)=\frac{b'A-bA'}a\,\frac{dx}{y}.
\]
It follows that \(P'=a b\ne0\). The two expressions give opposite \(P\), hence one input line. Uniqueness for a chosen split follows because \(A\) times a nonzero binary quadratic cannot be a cube: four distinct roots would require at least eight more zeros. Thus only these two anti-invariant lines occur on this double. They give four new classes by the quadratic map. An unmixed new pair on the same double is impossible because the invariant binary test in this genus gives only a \(2+8\) split.

## Comparing the two conjugate pairs

By the quadratic map the four classes, relative to the invariant origin, are
\[
         (P\pm(aw+bz))\omega,\qquad (-P\pm(aw-bz))\omega .
\]
Their four other differences follow by subtraction. Multiplying opposite signs gives \(U\omega^2,V\omega^2\). The orders are triple, so \(U,V\) are cubes since all indices to the line are prime to three. They are nonzero because the classes are distinct.

At a root of \(V\), the sign of \(w\) giving a zero of \(P+aw\) is unique, including at a branch root. There are two choices of \(z\) except at \(A=0\). For \(P+bz\) the same reasoning works if \(b\ne0\). At the single zero of \(b\), the formula for \(P\) gives \(P=0\) only when \(A=0\), so there is still just one choice of \(z\). This proves the counts. Squaring the expression for \(aP\) gives the last identity.

## Computing fixed lines together

More generally, over a finite field let \(p^{(3)}=M p\) be any fixed-column system (the superscript cubes entries). Restrict to the stable subspace for inverse Frobenius after \(M\), of dimension \(f\), and use the resulting invertible matrix. There are \(3^f\) geometric solutions forming a prime-field vector space with a basis independent over the algebraic closure, by semilinear descent. A row \(v\) nonzero on each nonzero solution gives a separating scalar \(t=vp\). To find one, successive rows \(v\mapsto v^{(3)}M\) must give an invertible matrix in the first \(f\) rows. Indeed evaluation on a fixed basis gives the Moore matrix of its scalar values. The trial rows \((1,u,\ldots,u^{f-1})\) exclude at most \((f-1)(3^f-1)/2\) values of \(u\). A field larger than this bound suffices.

Inverting the row matrix expresses \(p=t\,A(t^2)\). The next row gives \(t^{3^f}\) as a linear combination of \(t,t^3,\ldots,t^{3^{f-1}}\). Divide by \(t\) and use \(T=t^2\). The resulting monic polynomial has the required degree and all its roots are distinct, since the nonzero solutions modulo sign already give that many distinct roots. All polynomial equalities on the lines can now be imposed by gcd, with inequalities removing the corresponding factors.

For the genus-four test \(p\) is the column of coefficients of \(P\). Replace \(p_i^3\) by \((M p)_i\) in the norm calculation, so the remaining expressions are constant plus quadratic in \(p\). This explains why only \(T\) is needed. The independent computation on a prescribed split uses the four linear equations above.
