# A digit test for one moving remainder on Artin–Schreier cubics and their involution quotients

Work over an algebraically closed field of characteristic three. Let
\[
           Y:\quad y^3-y=F(x)=\sum_{3\nmid n}c_n x^n,\qquad d=\deg F .
\]
Use smooth projective models. Consider either of the following curves \(X\) of genus at least two.

| \(k\) | \(X\) | Extra condition | Genus |
|---|---|---|---|
| 1 | \(Y\) | | \(d-1\) |
| 2 | \(Y/\langle(x,y)\mapsto(-x,-y)\rangle\) | \(F\) odd | \((d-1)/2\) |

Then \(X\) has [one moving remainder](a_moving_single_remainder_and_the_last_nonzero_cartier_power.md), meaning every point \(P\) occurs in \(\operatorname{div}\alpha=3D+P\) for a rational exact differential, **if and only if** every exponent with \(c_n\ne0\) has the form
\[
                       \boxed{n=1+k\sum_{i\in S}3^i,\qquad S\subset\mathbf Z_{>0}.}
\]
Thus for \(k=1\) the ternary digits avoid two. For \(k=2\) only the units digit is one, with all higher digits zero or two. Coefficients on the allowed support are arbitrary.

This includes all cyclic trigonal curves with the condition and all non-Galois trigonal ones for which the quadratic resolvent has genus zero.

## Cartier rank from the coefficients

Suppose the test passes. Write \(e=\lfloor\log_3 d\rfloor\). Then \(e\) is the nilpotence index of Cartier on regular forms of \(X\). The rank \(m\) of its last nonzero power is
\[
         m=3+\operatorname{rank}
          \left(c_{3^v a+r}^{\,1/3^v}\right)_{
               \substack{a>k\\ (v,r):\ 1\le v<e,\ 0<r<3^v}}
           \ \ge\ e+2 .
\]
Use zero for missing coefficients and omit zero rows. Equality holds for monomials. In particular for \(e=2\) the rank is always four. Conversely [rank four forces one of these models](the_rank_four_curves_with_one_moving_remainder.md) even without a trigonal assumption.

These curves supply [complete families of cost one](../jacobians/a_gap_for_complete_families_of_saturated_sublines_of_frobenius_pencils.md). The degree-three projection to the line and the projection \(Y\to X\) for \(k=2\) are ramified.

[Proof](../../Proofs/cartier_and_spin/a_digit_test_for_one_moving_remainder_on_artin_schreier_cubics_and_their_involution_quotients.md)
