# Two critical pencils and Frobenius for six Tango classes

Let \(X\) be smooth projective connected of genus \(b+1\ge2\) over an algebraically closed field of characteristic three. Write \(K=K_X\). Fix a quartic differential \(Q\) with simple zeros, and an ordered partition
\[
                        \operatorname{div}Q=S+T.
\]

For [six distinct Tango classes of sum zero](six_tango_classes_on_a_quadric_and_a_cubic_in_characteristic_three.md), use the [quartic differential](a_quartic_differential_and_a_signed_residue_test_for_tango_sextics.md) of their logarithmic derivatives. When this is the pullback of \(Q\), the two rulings of the quadric give pencils
\[
        z=t+i u,\qquad v=t-i u,\qquad i^2=-1 .
\]
They have disjoint simple ramification. Its union is the full inverse image of \(S+T\). The two parts agree with the two signs of the residue test, up to simultaneous reversal.

## A test on the base

The following test is equivalent to realizing the six classes on some connected finite étale level of \(X\), with quartic \(Q\) pulled back and the two ramification divisors the pullbacks of \(S,T\) respectively. No transitivity on the six classes is required.

* Both parts must have degree \(>2b\). In any local coordinate \(x\), writing \(Q=f(dx)^4\), require \(f''=0\).
* Form the [modified planes of exact forms](../quotient_geometry/a_finite_test_for_prescribed_simple_ramification_on_the_etale_tower_in_characteristic_three.md)
\[
      E_S=\ker(B_1\longrightarrow F_*(K|_S)),\qquad
      G_S=E_S\otimes K,\qquad \det G_S=K^3(-S).
\]
Here \(F\) is absolute Frobenius. The same \(Q\) gives a nowhere vanishing section \(q_S\) of \(G_S\) and a section \(q_T\) of \(G_T\) by viewing \(f\,dx\) as an exact form in the frame \(dx\) of the twist. Write \(\mathrm{ev}_S:F^*G_S\to K^4(-S)\) for ordinary evaluation.
* In **both** orders \((S,T)\) require a bundle map
\[
 \begin{split}
 J_S:F^*G_S&\longrightarrow G_T\otimes K^{-3}(2T),\\
       q_T\wedge J_S(-)&=\mathrm{ev}_S(-)/Q\quad\text{in }\mathcal O(T),\\
       \det J_S&=Q^{-3}\quad\text{in }K^{-12}(3S+3T).
 \end{split}
\]
Use the determinant convention \([dx,x\,dx]=dx\) on \(B_1\). These are linear tests. The determinant requirement prescribes the map on the kernel of the displayed quotient. Each \(J_S\) is unique if it exists.

## Recovering the level

In a passing case the projectivizations of \(E_S,E_T\) are Frobenius pullbacks of one another. Each has a return after two steps. The least connected Galois level trivializing **either** projective bundle realizes the six classes, with group a subgroup of \(\mathrm{PSL}_2(\mathbf F_9)\) acting by even permutations. It has degree at most \(360\). For level degree \(n\),
\[
             \deg z=n(\deg S-2b)/2,\qquad
             \deg v=n(\deg T-2b)/2.
\]
If one starts with an irreducible Tango sextic of even monodromy and reduced quartic, the parts descend to the base and this least level is its Galois closure. In genus two each part has degree four. Odd monodromy interchanges the rulings and requires passing first to the sign double.

[Proof](../../Proofs/cartier_and_spin/two_critical_pencils_and_frobenius_for_six_tango_classes.md)
