# Proof by a subline at the slope bound and local Artin–Schreier reduction

[Statement](../../Theorems/primitives/one_branch_maps_of_break_four_or_two_from_exact_powers.md). Use absolute Frobenius, write \(K\) for the canonical bundle, and take \(b=g-1\).

## Fourth powers in characteristic three

For \(M^4=K\), adjunction identifies maps \(M\to F_*K\) with sections of \(K M^{-3}=M\). The image is in \(B_1=\ker C\) exactly when the coefficient form in a pulled-back frame of \(M^3\) is Cartier killed. For a nonzero section \(s\) this is equivalent to \(C(s^4)=0\), since the additional factor \(s^3\) pulls out as \(s\). Thus this is a linear kernel. In a local frame the coefficient differential has order equal to \(\operatorname{ord}s\), so that order cannot be two modulo three. The inclusion in \(B_1\) is a subbundle exactly when the order is everywhere less than three, by the local basis \(dz,z\,dz\) over cubes. This proves the saturation criterion. Conversely an exact form with divisor \(4D\) gives \(M=\mathcal O(D)\) and the corresponding section by using the form to identify \(M^4\) with \(K\).

By the [strict subline bound](../sections/an_ordinary_prym_character_without_a_maximal_subline_hypothesis_in_characteristic_three.md#sections-and-improvement), on some level \(B_1\) has a subline of degree \(>b/2\), necessarily \(\le 2b/3\) by adjunction into \(F_*K\). Thus \(B_1M^{-1}\) has two positive line factors. The [uniform generation theorem](../sections/a_sharp_slope_bound_for_killing_cohomology_and_interpolating_on_etale_levels.md) applies, and a general section of the generated plane is nowhere zero.

## A primitive with exactly the prescribed poles

At a cyclic pole of degree \(p\) and break \(r\) the different exponent is \((p-1)(r+1)\), so the differential has order \((p-1)(r+1)-2p\). Equality with \(r\) amounts to \((p-2)(r-1)=3\), giving exactly the two cases. At finite values unramifiedness means that the differential is a unit.

## Local calculation

Choose \(z\) so that a local regular primitive after subtracting a constant and \(p\)-th powers is \(z^{r+1}\). This is possible by its leading order and \(p\nmid r+1\). Then
\[
         f=A z^{-p}+B+C z^p+D_2 z^{2p}+\cdots+z^{r+1},
\]
where the series before the last term uses only multiples of \(p\) and \(A\ne0\).

In characteristic five the reduced coefficients of \(a f^2+b_1 f\) in pole orders two and one are
\[
       (a A^2)^{1/5}+2a A,\qquad
       (2a A B+b_1 A)^{1/5}.
\]
In characteristic three those of \(a f^4+b_2 f^2+b_1 f\) in orders four, two and one are
\[
 \begin{aligned}
 &(a A^4)^{1/3}+a A^3,\\
 &(a A^3 C+b_2 A^2)^{1/3},\\
 &(a A^3 B)^{1/9}
      +\big(a(A^3 D_2+B^3 A)+2b_2 A B+b_1 A\big)^{1/3}.
 \end{aligned}
\]
These follow by expanding, using \(f^4=f^3 f\) in characteristic three and replacing \(c z^{-pj}\) by \(c^{1/p}z^{-j}\). No other polar orders survive. Choose \(a\ne0\) to kill the first expression and then the remaining coefficients successively. This polynomial in \(f\) defines an Artin–Schreier extension of break \(r\) over the completed line, since its leading order is prime to \(p\). It splits in the completed source, hence accounts for the entire local degree \(p\).

Conversely fix the local class, so \(a\ne0\) and the \(b_i\) are given. In characteristic five take \(A^3=-1/(2a^4)\) and \(B=-b_1/(2a)\). In characteristic three take
\[
 A^5=-a^{-2},\qquad B=0,\qquad C=-b_2/(aA),\qquad D_2=-b_1/(aA^2).
\]
These choices annihilate the displayed coefficients. Only \(A\) is needed to fix \(a\) up to \(\mathbf F_p^\times\).

## Imposing the data on one cover

Local primitives with poles bounded by \(pD\) exist by removing polar \(p\)-th powers. Their differences are \(p\)-th powers of local sections of \(\mathcal O(D)\). The prescriptions above fix the first \(r\) coefficients of this correction at each fully prescribed point, or just the first at a leading prescription. They are locally soluble. Thus if \(Z\) records these lengths, the remaining primitives form a torsor under \(\mathcal O(D-Z)\) acting by addition of \(p\)-th powers. The degree is positive by hypothesis.

Apply [uniform interpolation](../sections/a_sharp_slope_bound_for_killing_cohomology_and_interpolating_on_etale_levels.md) with length \(rn+1\). This kills the torsor class, permits independent corrections at the extra poles upstairs and still allows the leading coefficient to vary at any other unprescribed point of the pulled-back \(D\). Avoid finitely many proper affine hyperplanes so all poles have order \(p\). In particular the empty prescription constructs the initial map.

For the specified target the test is that the same expressions vanish with \(a=1\) and all \(b_i=0\) at every pole. Its necessity follows by pulling the target coordinate up an étale cover, and sufficiency by taking a component of the normalized fibre product. Both maps are étale by the equality of completed fields, using Galoisness. For \(p=3\) the projective quartic \(u^3 v-u v^3=f^4\) is Fermat over the algebraic closure. For instance substituting \(u=x+y,\ v=i(x-y)\) with \(i^2=-1\) gives a constant times \(x^4-y^4\).
