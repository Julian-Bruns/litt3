# Proof by reconstructing the square of the derivative from three Cartier values

[Statement](../../Theorems/tango/one_quadratic_differential_of_a_cartier_fixed_plane_in_characteristic_three.md). In a local frame the twisted Cartier operator satisfies \(\mathcal C_2(a^3 b)=a\,\mathcal C(b)\) for rational forms. Thus changing \(w\) to \(w+h\) leaves \(J\) unchanged. The same holds for exchange and signs, which completes basis independence.

## Zeros and residues

For any basis \(a,b\) one has
\[
                J/a=(\mathcal C-1)(b^2/a)-a .
\]
At a zero of \(a\) of order \(m\), the form \(b^2/a\) has a pole of order \(m\). Cartier strictly reduces this order when \(m>1\), and takes the cube root of the residue for a simple pole. Hence the condition at that line means precisely that \(J\) vanishes on the entire divisor of \(a\). The four divisors are pairwise disjoint. Two complete lines already account for the degree of \(K^2\), so they force \(J=Bhw\). One more zero anywhere outside them forces \(J=0\).

## Arbitrary genus-two targets and the gap

Apply the [Cartier moment theorem](cartier_moments_and_a_ramification_gap_for_tame_cyclic_targets.md) to a sextic with \(e_a=2,\ q=3,\ s=1\). If infinity is a branch point, make a projectivity to put it off the branch set. The matched columns simply prescribe the Cartier operator on the chosen pair in the basis coming from the target. Semilinearity preserves this prescription under any common change of basis. The corresponding change of projective coordinate carries both the ratio and the branch set, preserving the count. Thus the theorem gives the full gap, including the assertion that **every** ramification point over a branch value is simple.

To identify the missing condition in any coordinates, use \(t=w/h,\ z=dt/h\). The three-term expansion in the moment theorem gives
\[
 W^2=\mathcal C_2(h^2w^2)^3+h^2w(\mathcal C w)^3+hw^2(\mathcal C h)^3
      =F(h,w)+D_F^3
\]
since \(h\mathcal C(t^2 h)=\mathcal C_2(h^2w^2)\). The column equations follow on the target by applying Cartier to \(F(t)dt/z^3\) and \(tF(t)dt/z^3\). A zero \(D_F\) gives the map \(t=w/h,\ z=W/h^3\) with the exact ordered pullback. Conversely such a map with at most a prime-field scalar on the two forms can absorb the sign by the hyperelliptic involution. This proves the equivalences.

## One divisor for both tests

At a finite value of \(t\), put \(z=dt/h=W/h^3\). A point passes precisely if \(z(P)^2=F(t(P))\). Indeed \(z(P)=0\) means ramification, and at a simple point over \(c\) the residue of \(h/(t-c)\) is \(1/z(P)\). At infinity use \(d(1/t)/w=-z/t^3\). The Wronskian identity identifies the passing set with the zeros of \(D_F\). Unless \(D_F=0\) its zero divisor has degree \(4g_X-4\). On a hyperelliptic source \(D_F\) is invariant by the identity and the sign action on \(h,w\), so its orders are even at the fixed points. This proves the weighted test.

## Cartier-fixed coordinates

For a fixed pair the column equations require \(f_2=f_4=1,\ f_1=f_5=0\). Thus the displayed form of the target equation is forced and \(D_F=J-Q\). In particular putting \(F=(t^2+1)(t^4+1)\) proves the stated Wronskian identity for a generating pair. The identity also holds without generation, since the expansion uses only the function field. In the fixed case a nonconstant ratio must separate, for a cube ratio \(t\) would give \(w=t^{1/3}h\) by Cartier and hence prime-field dependence.

The derivative of the right side is \(t^3-t\). For \(A=C=0\) the leading coefficient is one and the three finite critical values are \(1,1+B^3,1-B^3\), proving the squarefreeness test. At \(J=0\) the substitution \(x=z-(t^3-t)\) gives the stated Artin–Schreier equation with \(z=-(x+1/x)\). The six roots are \(\mathbf F_9\setminus\mathbf F_3\), invariant under \(\operatorname{PGL}_2(\mathbf F_3)\). Every ordinary genus-two curve admits a Cartier-fixed basis. The ratio has degree two and the three quadratic monomials form a basis of \(H^0(K^2)\) by Riemann–Roch. Thus the Wronskian identity exhibits its equation, necessarily squarefree by the genus.
