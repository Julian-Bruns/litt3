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

Under the prescribed jet condition \(A=v^2,\ B=0,\ C=v^5\), the normalization in the splitting field is connected finite étale of degree dividing six. The three forms there pass all three [genus-two coefficient tests](two_cartier_fixed_differentials_recognize_ordinary_genus_two_partners.md) with coefficient one. Lifting the ratio of two roots to \(H\) gives the second finite étale map, after at most one further double.

Conversely pull the three fixed forms back from \(H\) and denote two by \(\alpha,\beta\). Set \(U=\alpha^2+\alpha\beta+\beta^2\). Fixedness gives \(dU=\alpha\beta(\alpha+\beta)\), so these forms and their sum are exactly the roots. Their zero divisors are disjoint and have only double zeros. All marked coefficients are one, forcing the required jets by the calculation above.

## The quadratic characters on the original curve

Let \(L\) be the cubic's splitting field and set \(x=\alpha/\beta\) there. Its group is a subgroup of \(S_3\) acting on \(x\) by the projectivities permuting \(0,1,\infty\). The three-part of its order is \(3^b\) by transitivity. Put
\[
      w=x+1/(x^2+x),\qquad
      J=U^3/(dU)^2=(x^2+x+1)^3/(x^2+x)^2 .
\]
Then \(w^2+w=J+1\). Each generating transposition \(x\mapsto x+1,1/x\) adds one to \(w\), so \(k(X)(w)\) is the sign subfield, possibly trivial.

Let \(A\) be the splitting field of \(y^4+y=J+1\) over \(k(X)\). It contains \(w\), since \(y^2+y\) is \(w\) or \(w+1\), and one can switch by adding a constant in \(\mathbf F_4\). Thus \(LA\) realizes \(U\), by choosing \(y^2+y=w\). Every realization contains both fields. Since \(L/k(X)(w)\) has odd degree and \(A/k(X)\) is elementary abelian of exponent two, \([LA:k(X)]=3^b[A:k(X)]\).

At each pole the polar part of \(J+1\) is \((v_P z_P)^{-4}+(v_P z_P)^{-1}\). Thus the additive torsor is étale there after normalization, with principal part \(1/(v_P z_P)\) for a local solution. These parts are intrinsic by the parameter change above. Their boundary \(R\) satisfies \(F^2R=R\). For \(\lambda\in\mathbf F_4\), the quadratic character given by \(\lambda y+\lambda^2 y^2\) has class
\[
                       \lambda R+\lambda^2 F R
\]
by the [Artin–Schreier boundary calculation](two_cartier_fixed_differentials_recognize_ordinary_genus_two_partners.md). These are all linear characters of the translation group restricted to the monodromy. Their common cover over \(k\) is \(\langle R,F R\rangle\) by taking two independent \(\lambda\)'s over \(\mathbf F_2\). For Frobenius-fixed classes independence over \(\mathbf F_2\) implies independence over \(k\), by subtracting a normalized minimal relation from its Frobenius image. This proves \([A:k(X)]=2^r\) and the two-rank bound. When the two-rank is zero no nonzero Cartier-fixed form exists, so the cubic has no root on \(X\).
