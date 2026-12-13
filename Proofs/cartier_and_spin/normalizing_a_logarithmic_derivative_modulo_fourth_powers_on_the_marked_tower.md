# Proof by a translation class and the quadratic character of the two choices

[Statement](../../Theorems/cartier_and_spin/normalizing_a_logarithmic_derivative_modulo_fourth_powers_on_the_marked_tower.md). Write \(h=d\log u\). Its regularity implies \(\operatorname{div}u=2M\). Choose a half of the class of \(M\) in the Jacobian. Multiplying \(u\) by a square now gives the required \(x_0\). Its local shape follows by differentiation. The missing quadratic term in the normalized condition is unchanged under a parameter change, since \(z^{4n}\) contributes only fourth powers.

For two functions satisfying the first two requirements, the ratio is \(r^2\) with \(\operatorname{div}r\) even. Thus \(w=d\log r\) is regular Cartier-fixed, and the change to \(\beta_P\) is \((w/dz)(P)^2\). Conversely every such form occurs. If it vanishes on \(A\), its zeros there have order at least two by fixedness. Consequently it is zero or \(h\). This proves uniqueness up to fourth powers and inversion, since \(d\log r=h\) makes \(r/x\) a square. The two classes stay distinct because \(h\ne0\). Also \(dx\) is exact with divisor \(4N+2A\), giving \(\mathcal O(2N+A)=\theta\). The class of \(2N\) is nontrivial since \(x\) is not a square.

If the correcting \(w\) exists on a level then all its conjugates have the prescribed values at \(A\). Their differences are therefore multiples of \(h\) over the prime field. This is precisely the [translation test](residues_pair_cartier_fixed_forms_modulo_a_line_with_their_etale_lifts.md#residue-pairing). Its character acts on the two normalized classes by interchange. These constructions commute with étale pullback. In particular the double, interpreted also as a possibly split torsor, pulls back to the double of the pulled-back marking.

## Calculation on the genus-two curve

Write \(F=t^2+t\) and \(B=b+c\). On the connected étale double \(s^2+s=at\) put \(Y=y+s\), take \(u^2+u=B\), and set
\[
                   x_0=F(Y+u)^2 .
\]
The double is étale by local splitting at infinity and regularity elsewhere. It is connected since on the \(t\)-line the two Artin–Schreier classes are independent by the poles at zero and infinity. We have
\[
              F\big((Y+u)^2+(Y+u)\big)=b+B t^2 .
\]
At zero and one the simple poles of \(Y\) cancel the double zeros of \(F\) in \(x_0\). At other finite points the identity makes every zero of \(Y+u\) even. Above infinity use \(at=z^{-2}+z^{-1}\). The function \(Y+u\) has nonzero constant term and no linear term, except when \(B=0\) on the branch where it vanishes. There it is \(b/F+O(F^{-2})\). Thus \(\operatorname{div}x_0\) is divisible by four, and at both marks its relative quadratic coefficient in \(z\) is \(1+a\) by the expansion of \(F\) or \(1/F\).

If \(a=1\), the function is normalized. The deck involution sends it to \(F(Y+u+1)^2\), whose product with it is the fourth power \((\sqrt b+\sqrt B\,t)^4\), confirming the character.

For necessity one must account for possible corrections on further levels. Use the [coordinate correction](a_shared_wild_fibre_forces_a_projective_structure_and_classifies_ordinary_genus_two_spans_off_coefficient_one.md) \(S\) and \(\alpha\) from the marked span proof. For a normalized \(x\), on any level,
\[
                          e=S(x,t)+\alpha
\]
is regular exact. Indeed off the marks, locally remove the fourth power from \(x\). The remaining unit has nonzero derivative since \(h\) does. At a mark the unit is \(d_P(1+c_3 z^3+O(z^4))\), \(c_3\ne0\). Inverting its difference from its constant and multiplying by \(z^4\) gives a parameter in the same fourth-power projective orbit. This proves regularity in combination with the regularity of \(S(t,z)+\alpha\).

Take the parameter \(v=z^4/(\text{unit}-d_P)\) above. Then
\[
           h=d\log(d_P+z^4/v),\qquad dv/h=v+(d_P/z^4)v^2 .
\]
Its coefficient of \(v^0\) in the Laurent series is zero. Thus \(h\) has zero quartic term in \(v\). In \(z\) its quartic term divided by its quadratic one is \(1+a\). Comparing the two expansions as in the marked span proof gives \((e/dz)(P)^2=1+a\). After adjoining \(s\), the regular form \(\sqrt{1+a}\, h s^2/a\) has exactly those same values and no linear term at the marks. Their difference is a constant multiple of \(h\) by degree. Exactness then gives \(e=0\) by Cartier, forcing \(a=1\).
