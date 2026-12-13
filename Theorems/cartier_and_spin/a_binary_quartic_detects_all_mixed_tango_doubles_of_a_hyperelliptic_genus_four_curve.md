# A binary quartic detects all mixed Tango doubles of a hyperelliptic genus-four curve

Let \(C:y^2=F(x)\) be hyperelliptic of genus four over an algebraically closed field of characteristic three. Use a squarefree binary decic \(F\), including infinity. A connected étale double is given by an even split \(F=A B\), with source \(z^2=A,\ w^2=B,\ y=zw\). We call a differential **mixed** if it is the sum of nonzero pullbacks from both of the double lines \(z^2=A,\ w^2=B\).

## The test on the base

Put \(\omega=dx/y\). For each regular Cartier-fixed \(P\omega\) up to sign, \(P\) a binary cubic with \(P'\ne0\), form the binary quartic \(M\) by
\[
        M(x^3)=(F''+P^2)^2-F(P')^2 .
\]
The right side only involves powers divisible by three. Then

* \(M\) is a square precisely when the line gives a mixed pair of anti-invariant fixed directions with triple divisors on a connected étale double. Such a line specifies the double uniquely, and each successful double occurs once.
* Both directions have four distinct triple zeros precisely when also \(M_2\ne0\), where \(M_2\) is the middle coefficient. This proves \(\tau(C)=2/3\).
* Every successful double has a \(4+6\) split and exactly **four** new Tango classes, two pairs exchanged by the deck involution. They are in addition to the classes pulled back from \(C\). All other first appearances are covered by the [invariant binary test](a_cartier_divisor_for_fixed_forms_on_etale_levels_and_all_hyperelliptic_sources.md#binary-test-for-zero-remainder).

The square test compares each new class with its conjugate. The [remaining differences](#all-six-differences-on-a-mixed-double) admit two further quadratic tests.

## Equations for a prescribed split

Write \(A\) for the quartic and \(B\) for the sextic. One needs \(a^2=A_2\ne0\). There must be a nonzero binary linear form \(b\) and a binary quadratic \(L\) with
\[
                  a^2 B-b^2 A=L^3 .
\]
Then the directions are
\[
             a\,dx/z\ \pm\ b\,dx/w .
\]
All zeros are triple exactly for reduced \(L\). The input line is represented by \(P=(b'A-bA')/a\). To find \(b^2\), solve the linear equations on coefficients \(1,2,4,5\) of the sextic, and test the resulting binary quadratic for being a square. There is at most one solution for \(b^2\).

## All six differences on a mixed double

For the data above, put
\[
           U=P^2-b^2 A,\qquad V=P^2-a^2B .
\]
They are nonzero cubes of binary quadratics. Write \(s(Q)\) for the number of distinct geometric roots of a binary form, including infinity. The other four differences between the four new classes are, up to signs,
\[
           (P\pm b z)\omega,\qquad (P\pm a w)\omega .
\]
Their distinct zero counts on the double are respectively
\[
             2s(U)-s(\gcd(U,B)),\qquad
             2s(V)-s(\gcd(V,A)).
\]
In particular a repeated root of \(L\) need not prevent attainment of the distinct maximum. These tests use just \(b^2\) since
\[
  a^2 P^2=[x^2](b^2)\, A^2-(b^2)'AA'+b^2(A')^2.
\]

## Computation over finite fields

The [implementation](../../Proofs/cartier_and_spin/genus_four_mixed_doubles.py) uses a [single polynomial for all geometric fixed lines](../../Proofs/cartier_and_spin/cartier_line_algebra.py) of degree \((3^{f_C}-1)/2\le40\). This avoids a splitting field for the fixed forms or for the branch divisor. The function `mixed_doubles(f)` returns the number of successful partitions and the number attaining the distinct maximum by these directions.

[Proof](../../Proofs/cartier_and_spin/a_binary_quartic_detects_all_mixed_tango_doubles_of_a_hyperelliptic_genus_four_curve.md)
