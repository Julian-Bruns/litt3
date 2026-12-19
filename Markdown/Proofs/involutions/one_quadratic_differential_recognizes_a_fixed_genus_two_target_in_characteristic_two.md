# Proof by the cubic with the three nonzero forms as roots

[Statement](../../Theorems/involutions/one_quadratic_differential_recognizes_a_fixed_genus_two_target_in_characteristic_two.md). In a change of parameter with leading coefficient \(u\), the three coefficients \(A,B,C\) transform with factors \(u^{-2},u^{-4},u^{-5}\). Indeed the square of the derivative of the parameter change is constant modulo fourth order, and a squared parameter has no cubic term.

## Splitting and Cartier fixedness

Write \(f\) for the coefficient of \(U\) in a parameter and \(s\) for that of a root. Over the function field the cubic is separable since \(s^2+f=0\) at a root would imply \(f'=0\). Differentiating and using \(f''=0\) gives
\[
                    (s^2+f)s'=s f'=s^2(s^2+f).
\]
Thus \(s'=s^2\), the Cartier-fixed equation for \(s\,dz\). Roots are integral in local frames. They sum to zero, and a common zero would require \(U=dU=0\). Off the zeros of \(dU\) they are distinct even in the residue field.

At a double zero there is a simple root with zero constant term. Hensel lifting gives
\[
                         s=(C/A)z^2+O(z^4).
\]
The absence of a cubic term follows from \(s'=s^2\). The remaining quadratic splits exactly when \(f/s^2+1\) is Artin–Schreier trivial. Its polar part is
\[
            \frac{A^3}{C^2}z^{-4}
             +\frac{B A^2}{C^2}z^{-2}
             +\frac{A^2}{C}z^{-1}.
\]
The reduced simple pole vanishes precisely when the first coefficient plus the square of the second plus the fourth power of the last is zero. Simplification gives the stated test. Regular series are Artin–Schreier trivial here. The other two roots have value \(\sqrt A\), so the marked coefficient is \((C/A)/(\sqrt A)^3\).

## The two actual maps

Under the prescribed jet condition \(A=v^2,\ B=0,\ C=v^5\), the normalization in the splitting field is connected finite étale of degree dividing six. The three forms there pass all three [genus-two coefficient tests](two_cartier_fixed_differentials_recognize_ordinary_genus_two_partners.md) with coefficient one. Use the same theorem's evaluation functional for the remaining step. A realization of \(U\) must split the cubic by the converse below. All orderings of the roots permute \(0,1,\infty\), lifting to automorphisms of \(H\) since all three coefficients coincide. Thus the split or nonsplit answer on this cover is independent of the ordering, proving minimality.

Conversely pull the three fixed forms back from \(H\) and denote two by \(\alpha,\beta\). Set \(U=\alpha^2+\alpha\beta+\beta^2\). Fixedness gives \(dU=\alpha\beta(\alpha+\beta)\), so these forms and their sum are exactly the roots. Their zero divisors are disjoint and have only double zeros. All marked coefficients are one, forcing the required jets by the calculation above.
