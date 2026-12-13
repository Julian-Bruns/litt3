# Proof by a binary quartic on the branch line

[Statement](../../Theorems/cartier_and_spin/three_exceptional_parameters_for_tango_differences_on_tetrahedral_covers.md). Write \(k=1+B,\ D=1+x^2\). The [conic test](tango_classes_on_doubles_of_cyclic_cubics_over_genus_two.md#the-direct-tests) gives repeated zeros exactly for tangency at a branch point \(S=0,\ x=x_0\). In particular \(B\ne0,\ k\ne0\). The elliptic quotient by negating \(S\) has plane equation
\[
              T^3+T^2-DT=H,\qquad H=1+E+k x^2+A x^3 .
\]

## Contact and monodromy

At contact \(T=1-w,\ w=x_0^2\). The conic equation gives \(B=w^2/(1+w)\), hence \(k=(1-w)^2/(1+w)\). Its tangent line is
\[
                T=\frac{k}{1-w}(1+x_0x).
\]
Its cube must give \((B/k)T^3-Ax^3+B-E=0\) up to scalar. This gives the stated \(A,E\), and conversely. In the variable \(z=x/x_0\) the discriminant of \(f(x_0z)\) is
\[
          -s^{63}(s-1)^6(s^2+s-1)^3/(1+s)^{36}.
\]
Thus exactly the stated exclusions are needed and \(\operatorname{div}(Q\omega^2)=12P_0\), \(P_0=(x_0,0)\) in \((x,S)\).

Let \(Q_i\) be the translates of \(Q\) by \(S\mapsto S+i\), \(i\in\mathbf F_3\). Their elementary symmetric functions are
\[
  e_1=x^2,\qquad e_2=-E+B x^2-Ax^3-B x^4,\qquad
  e_3=c^6(x-x_0)^6 .
\]
Indeed the three \(T_i\) are the roots of the plane cubic over the \(x\)-line. For the product evaluate that cubic at \(\pm\sqrt{kD}\) to get \(e_3=B^2 kD^3-(B-E-Ax^3)^2\).

Each square class is nontrivial by the double test and the product is trivial. They therefore span a plane over \(\mathbf F_2\). Adjoining their roots gives a connected étale four-cover of \(C\). Cyclic permutation of the three nontrivial characters gives group \(A_4\) over \(X\). The three pairs are distinct by their different quadratic fields. This also gives transitivity on the twelve unordered cross pairs. For each internal difference \(\sqrt{Q_i}\,\omega\), pullback gives four zeros of order six.

## Counting the cross differences

The midpoints of the three pairs differ by \(\pm x\omega\). The [product across the two pairs](counting_differences_between_families_of_tango_classes_by_resultants.md#two-pairs-on-doubles) indexed by \(1,-1\) is
\[
 W=(Q^2-Q_1Q_{-1})\omega^4=(x^2Q-e_2)\omega^4.
\]
At \(x=0\) its coefficient is \(E\ne0\). At \(x=x_0\) the three \(Q_i\) take the values \(0,-w,-w\) in some order, so \(W\) is again nonzero. Thus the product count gives \(n=\#\operatorname{supp}(\operatorname{div}W)\) on \(C\), with no extra weights.

On the elliptic quotient the norm of the coefficient to the line is
\[
           \prod_i(x^2 Q_i-e_2)=x^6e_3-e_2^3=p(x)^3,\qquad
           p(x)=x^2 c^2(x-x_0)^2-e_2 .
\]
Use binary degree four for \(p\). There is exactly one \(T\) over each root giving a zero. Indeed two different finite possibilities must be opposite, so the cubic gives \(T^2=D,\ H=D\). But then \(e_2=-B D x^2\) and \(x^2 Q=B D x^2\), incompatible since \(B x T\ne0\). At infinity take \(x=1\) in homogeneous coordinates. The two conditions are \(T^3-T=A,\ T^2=1-B\), again determining \(T\).

Each such point lifts twice except at \(S=0\). Substituting \(S=0,\ f=0\) gives \(x^2Q-e_2=x^2 J\), where \(J=x^4-k x^2-B\). Thus
\[
        n=2\#\operatorname{supp}(p)-\#\operatorname{supp}\gcd(f,J).
\]
There are no branch points at infinity.

## The exceptional parameters

Denote the three polynomials in the table by \(D_6,B_6,B_8\) in order. With \(x=x_0z\) the remaining factorizations are
\[
 \begin{aligned}
  \operatorname{disc}_z p &= s^{48}(s-1)^4(s^2+s-1)^6 D_6/(s+1)^{36},\\
  \operatorname{Res}_z(J,f)&=s^{48}(B_6 B_8)^3/(s+1)^{36}.
 \end{aligned}
\]
The three factors are irreducible. Modulo \(D_6\), \(p\) retains degree four and has gcd of degree one with its derivative. Modulo either \(B_i\) the gcd of \(J,f\) has degree one. Here are reproducible SageMath calculations for these identities and the smoothness check.

```sage
R.<s> = GF(3)[]
K = R.fraction_field()
L.<z> = K[]
w = s^3
B = w^2/(1+w)
c = -s^2*(1-s)/(1+s)^3
E = B-c^3
f = w^3*z^6+w^2*z^4-c^3*w^3*z^3+B*w*z^2+E
J = w^2*z^4-(1+B)*w*z^2-B
p = c^2*w^2*z^2*(z-1)^2+E-B*w*z^2-c^3*w^3*z^3+B*w^2*z^4
for d in [f.discriminant(), p.discriminant(), J.resultant(f)]:
    print(d.factor())
for d, a, b in [(p.discriminant(),p,p.derivative()), (J.resultant(f),J,f)]:
    for m, _ in d.factor():
        if m.degree() < 6:
            continue
        F = R.quotient(m)
        U = PolynomialRing(F,'v')
        def red(g):
            return U([F(h.numerator())/F(h.denominator()) for h in g.list()])
        assert red(a).degree() == 4 and red(a).gcd(red(b)).degree() == 1
```

Finally \(g_Z-1=12\) by étaleness. Dividing the counts by twelve gives the table.

## All doubles of the exceptional sextics

Use the [Cartier quadratic map](the_cartier_quadratic_map_and_all_new_exact_classes_on_etale_doubles.md) on \(Y\). It lists the Tango classes on \(Y\) as its zeros, and exchanged pairs on doubles by the nonzero values with even divisor. We verify the assertion in the three exceptional rows with [a SageMath calculation](tetrahedral_doubles.py).

### Splitting the candidates

Use the logarithmic derivative relative to \(\omega\). Its invariant part is \(\Lambda\omega\), with the 81 choices
\[
  \Lambda=(x+g)S+r+s' x+t(S^2-x^2)
\]
of the [cyclic cubic calculation](tango_classes_on_doubles_of_cyclic_cubics_over_genus_two.md#enumerating-all-classes). Indeed one such origin is \(xS\omega\), and translations are the regular Cartier-fixed forms. The involution of \(Y/C\) splits translations into two eigenspaces.

For zero anti-invariant part use the three projections on \(C\), since evenness is unchanged by étale pullback. The program checks the fifteen representatives of that test. For a change \(x'=x+g\) use \(A'=A+g^3-g,\ E'=f(-g)\). Only \(g=r=s'=t=0\) passes up to the symmetries. Its translates have values \(Q_i\omega^2\). The first gives the old pair on \(Y\), and the other two give the same connected double \(Z\) of \(Y\) with four more classes in all.

For the other eigenspace put
\[
   L=T-\frac{k}{1-w}(1+x_0x),\qquad X'=x-x_0,\qquad
   G\in\langle Q,X'L,L^2\rangle .
\]
All anti-invariant regular differentials are \(G\omega/\sqrt Q\). Indeed divide by \(\sqrt Q\omega\). On the elliptic quotient the three ratios \(1,X'L/Q,L^2/Q\) have pole orders \(0,3,2\) at contact and no other poles. The line \(L\) has order two since the cubic agrees with the smooth conic through order five. On \(C\) the orders double, which is allowed by the zeros of \(\sqrt Q\omega\) on \(Y\). This gives three independent sections, the entire anti-invariant dimension \(7-4\).

With primes denoting \(d/dx\), Cartier fixation is exactly
\[
                         G^3=-(fQG)'' .
\]
Indeed multiply the differential by \((y\sqrt Q)^3\) and apply Cartier. The program writes the three right sides in the cubed basis by evaluation, using \(T'=x(T+k)/(T+1+x^2)\). The cubed basis suffices because Cartier preserves regularity and the sign. Over fields of degrees \(36,72,48\) over the prime field respectively, the three equations give three linearly independent fixed solutions over the coefficient field. This proves ordinarity and geometric completeness. In a fixed basis the coefficients of any further fixed solution belong to \(\mathbf F_3\). Negation by the involution leaves thirteen nonzero directions to check.

### Rejecting the remaining candidates

For each of the \(81\cdot13\) choices with nonzero anti-invariant part, let \(M\omega^4\) be the norm to \(C\) of the quadratic value. By the translation formula and \(y Q'=-x S Q\),
\[
 M=\left(B-\Lambda^2-y\Lambda'-G^2/Q\right)^2
                  -\frac{\big((\Lambda+xS)G-yG'\big)^2}{Q}.
\]
It must vanish identically or have even divisor for a pass. Project this quartic differential to the lines of \(x\) and \(x+aS\) for \(a\) a generator of the coefficient field, \(a\ne\pm1\). Each function has pole divisor equal to the six simple zeros of \(\omega\). Hence the norm of the **function** \(M\) to each line is a polynomial of degree at most 24. Its zeros have multiplicities divisible by three by the Cartier quadratic map. Write the polynomial in the cube of the line coordinate, using nine values. A pass requires both resulting octics to vanish or be squares up to scalar.

The program evaluates \(M\) at ten split \(x\)-fibres and checks the tenth norm against interpolation. For the other projection it first recovers \(M\) in the basis
\[
             x^i S^j (S^2-x^2)^k,\qquad
              j\le1,\quad k\le2,\quad i+j+k\le4
\]
with nonnegative exponents. These are 21 regular sections after multiplying by \(\omega^4\), independent by the degree-six equation in \(S\), and \(h^0(4K_C)=21\). At \(x+aS=r\) take the resultant against the monic normalization of \((S^3-S)^2-f(r-aS)\). This computes the norm also in nonreduced fibres.

The sole survivor in each row is \(\Lambda=xS,\ G=\pm Q\), with value zero, precisely the original two classes. No converse to the projected square tests is needed. The [pair correspondence](tango_pairs_and_five_term_relations_in_characteristic_three.md) now gives the last assertion. Indeed eight distinct multiple zeros of a regular fixed form in genus thirteen use all 24 degrees and give a pair of Tango classes. Seven such zeros can leave a nonzero remainder of degree three, which the Tango test does not address.
