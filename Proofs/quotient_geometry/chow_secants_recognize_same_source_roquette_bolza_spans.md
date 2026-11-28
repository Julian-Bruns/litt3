# The norm of a hyperplane and étale equality

The [cyclic extraction](../../Theorems/quotient_geometry/one_cyclic_step_retains_both_etale_legs.md) on any unmarked span gives a connected cyclic étale degree-61 map \(\pi:C\to D\) on a Bolza level \(b:D\to B\) and a finite étale map \(f:C\to F\) whose 61 conjugates are distinct. Over the generic point of \(D\) these give a reduced degree-61 divisor on \(F\). Properness extends the family to \(D\), and the distinct embeddings recover \(C\) as the normalization of the incidence.

Write \(L=f^*\mathcal O_F(1)\). For each hyperplane its Chow equation on a cycle is the product of its linear evaluations on the sheets, with multiplicity. Consequently the resulting projective line bundle on \(D\) is \(H=\operatorname{Nm}_\pi L\): local frames change by exactly their norm. The four marked fibres of the atlas on \(C\) are the zero divisors of its four coordinate sections of this very line \(L\); taking norms gives sections of the same \(H\). This holds across coincidences of images.

Conversely take the indicated normalized cyclic incidence and its separating evaluation. Both are finite maps of smooth complete curves. Adjunction for the complete intersection of two surfaces of degree 63 gives \(K_F=122\mathcal O_F(1)\) in additive notation. Hence the degree of the different of evaluation is
\[
 61(2g(D)-2)-122\deg H .
\]
The degree condition gives zero. Composing the two legs with \(D\to B\) and \(F\to R\) produces the required maps on that same incidence curve. The same computation gives necessity.

For the stronger assertion fix \(w\), with \(K_B=2w\). Étaleness gives \(122L=K_C=\pi^*K_D\). Taking norms gives \(122H=61K_D\). As \(K_D=2b^*w\), the difference \(\delta=H-b^*w\) lies in \(JD[122]\). No Weil-pairing calculation is needed. Write it as its sum of primary parts \(\delta_2+\delta_{61}\). If \(\delta_{61}\in\langle\eta\rangle\), trivialize only \(\delta_2\); otherwise trivialize \(\delta\). The cyclic étale cover attached to the chosen line has degree dividing 122 and its character group intersects \(\langle\eta\rangle\) trivially. The pulled-back incidence stays connected, with all generic evaluations distinct, and the new norm is the pullback of \(H\). It differs from the pullback of \(w\) by at most a power of the incidence character.
