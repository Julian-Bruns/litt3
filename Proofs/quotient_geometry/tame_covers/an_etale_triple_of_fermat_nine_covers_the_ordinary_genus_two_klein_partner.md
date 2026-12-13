# Proof by passing from three ninth-root fibres to four cubic fibres

[Statement](../../../Theorems/quotient_geometry/tame_covers/an_etale_triple_of_fermat_nine_covers_the_ordinary_genus_two_klein_partner.md). Use \(\omega^2+\omega+1=0\). On Fermat nine take
\[
       x=X^9,\qquad u=(x+\omega)/(x+\omega^2),\qquad
       v=(x+\omega)/(X^3Y^3).
\]
The map to the \(u\)-line has degree 81 and all indices nine at the three cube roots of unity. Hence
\[
                      v^3=u^3/(u^3+1)
\]
has uniform indices \(3,3,9\) over \(0,1,\infty\). This follows by composition with the degree-three rational function on the right. Cancelling the last cube on the left proves the four-point signature of \(v\). The Galois closure over \(k(v)\) is a \(3\)-group since over \(k(v^3)\) we have a tower of a cyclic cubic followed by a Galois cover of group \((\mathbf Z/9)^2\).

On the same line take the cyclic triple
\[
                      T^3=(v^2+v+1)/(v+1).
\]
It has exactly the four marked fibres. The equation is quadratic in \(v\), with \(w=v/(1+T^3)\) satisfying \(w^2+w=1/(1+T^3)\). Set \(T=(t+\omega)/(t+\omega^2)\). The right side becomes \(t+1/t+1/(t+1)\) up to a constant, proving the model \(C\).

Normalize the fibre product over \(v\). Every component is étale over both factors by tame uniqueness. It is connected since otherwise the cubic lies in the Fermat field. This is impossible as \(C\) has nonzero regular Cartier-fixed forms, whereas Fermat nine has two-rank zero. Indeed the latter is the Hermitian curve \(y^8+y=x^9\), by diagonalizing the nondegenerate Hermitian form in the homogeneous equation over \(\mathbf F_{64}\). The degree-eight additive cover of the \(x\)-line has just one totally ramified point and gives two-rank zero by Deuring–Shafarevich. The genus and degrees follow, and base change preserves the monodromy bound.

For the genus-four assertion, the cyclic ninth-root curve \(r^9=x(x+1)\) is a subcover of Fermat nine over the three-marked line by Kummer theory, étale from the Fermat side. For the elliptic assertion normalize the pullback of the \(3,3,9\) line by \(z^3=w(w+1)\), with \(w=v^3\). This cubic elliptic curve is supersingular by its additive model. All indices cancel except three over the unique point above infinity. Conversely any such elliptic map composes to the indicated three-point map. All signature equivalences now follow by normalized fibre product with the respective examples, using [the common Klein source](a_common_wild_quotient_for_the_klein_quartic_fermat_seven_and_an_ordinary_genus_two_curve.md) for the first signature.
