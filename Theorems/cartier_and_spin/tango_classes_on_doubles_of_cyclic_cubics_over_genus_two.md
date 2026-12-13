# Tango classes on doubles of cyclic cubics over genus two

Work in characteristic three over an algebraically closed field. Let \(X\) have genus two. A [Tango class](tango_triples_in_characteristic_three_give_artin_schreier_coordinates.md) has a rational exact representative of triple divisor, modulo cubes.

**Three-rank one.** On some connected étale double of the unique connected cyclic étale cubic over \(X\) there is a Tango class exactly when
\[
                        \boxed{J=-I^2}
\]
in the [rank-one parameters](../quotient_geometry/four_critical_values_classify_genus_two_curves_in_characteristic_three.md#degenerate-critical-sets). In that case a pair on such a sextic has a difference with four distinct triple zeros, so the [distinct score](multiple_zeros_of_cartier_fixed_differentials_escaping_finite_sets.md) satisfies \(\tau(X)=2/3\). Three-rank zero has no cyclic cubic.

## All ranks and the ordinary test

Mark a **simple** critical argument of the branch sextic and move it to infinity. The resulting models
\[
 X:y^2=x^6+x^4+A x^3+B x^2+E,\qquad
 C\longrightarrow X:\quad S^3-S=y
\]
give all connected cyclic étale cubics, once per marked argument. For a fixed marking the remaining choices are a finite critical argument as zero and signs. For ordinary \(X\), the four [critical values](../quotient_geometry/four_critical_values_classify_genus_two_curves_in_characteristic_three.md) in this chart are
\[
           B,\quad E/B^2,\quad B-1+E/B^2\pm A/\sqrt B .
\]
When \(B=-1\) the [cubic itself attains the maximum](six_tango_classes_on_a_quadric_and_a_cubic_in_characteristic_three.md#cyclic-cubics-over-genus-two). Suppose henceforth \(B\ne-1\).

Write \(u=S^2-x^2,\ \omega=dx/y\). Use the following triples \((r,s,t)\).

* For each choice of finite critical origin take \(t=s=0\) and \(r=0\) or \(\sqrt B\).
* For **one** choice of origin, if \(B\ne0\), take \(t=\sqrt B\) and all nine choices
  \[
               s^3-s=-(B+1)A t,\qquad r^3-B r=-(B+1)E t .
  \]

On \(C\) form
\[
 \Phi=\big[B+(1+B)x^2+u-u^2-(r+sx+tu)^2
            +S\{s+(r+(1-B)t)x-su\}\big]\omega^2 .
\]
For each of \(z=S+x,\ v=S-x,\ x\), push the zero divisor of \(\Phi\) to its line and divide by three. Each result is a binary **quartic** divisor. Its coefficients can be found by a resultant, as in the proof.

There is a Tango class on a connected étale double of \(C\) iff for some candidate **all three quartics are squares**. Adjoining \(\sqrt{\Phi}\) then gives the double, with an exchanged pair whose difference is this square root. It has four distinct triple zeros iff at least one of the first two quartics has nonzero middle coefficient. For \(B\ne-1\) this checks every pair exchanged by the last involution up to the stated symmetries of \(C\).

## Two direct tests

For \(r=s=t=0\), put \(T=u+1\). Intersect
\[
     T^2=(1+B)(1+x^2),\qquad \frac{B}{1+B}T^3-Ax^3+B-E=0
\]
as a conic and the **reduced line** given by the second equation. Count infinity. The test passes exactly for a tangency or for two distinct points both satisfying \(T=1-x^2\) in the affine chart. The maximum occurs except for tangency at such a branch point. The tangency condition alone is
\[
                    A^2+(B-E)^2=B^2(1+B).
\]

For \(s=t=0,\ r^2=B\ne0\) the test passes exactly when \(B\ne1\) and
\[
 \begin{aligned}
      A(1-B+B E)&=0,\\
      A^2+B(1-B)^2-B^2(1-B)E+E^2&=0 .
 \end{aligned}
\]
Every such pass attains the distinct maximum.

## Comparing a successful pair with its translate

A pair whose own difference loses distinct zeros has a further test. Write \(\Phi=Q\omega^2\). Use
\[
     \sigma:(S,u)\mapsto(S+1,u-S+1),\qquad
     d=x+t(1-S),\qquad
     D=(d^2-Q-\sigma Q)^2-Q\,\sigma Q.
\]
Count the distinct zeros on \(C\) of the quartic differential \(D\omega^4\), giving a point weight two if any of \(d\omega,\Phi,\sigma\Phi\) vanish there, four if all three vanish, one otherwise. If the total is \(n\), then
\[
                              \tau(X)\ge n/12 .
\]
When \(n=8\) every difference between the two pairs has only triple zeros. Use a connected component of the fibre product of the two doubles over \(C\), of degree at most twelve over \(X\).

For the conic test this calculation gives [exactly three exceptional orbits](three_exceptional_parameters_for_tango_differences_on_tetrahedral_covers.md) where none of the fifteen differences on the Galois closure attains the distinct maximum.

These are results on the indicated levels. A failure says nothing about unrelated sextics or unbounded towers.

[Proof](../../Proofs/cartier_and_spin/tango_classes_on_doubles_of_cyclic_cubics_over_genus_two.md) · [SageMath test](../../Proofs/cartier_and_spin/cyclic_cubic_doubles.py)
