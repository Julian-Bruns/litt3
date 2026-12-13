# Three exceptional parameters for Tango differences on tetrahedral covers

Work over an algebraically closed field of characteristic three. Consider the [cyclic cubic and conic test](tango_classes_on_doubles_of_cyclic_cubics_over_genus_two.md#two-direct-tests)
\[
 \begin{aligned}
 X:\quad &y^2=f(x)=x^6+x^4+A x^3+B x^2+E,\qquad C:\quad S^3-S=y,\\
 &T=1+S^2-x^2,\quad Q=(1+B)(1+x^2)-T^2,\quad \omega=dx/y.
 \end{aligned}
\]
Suppose the conic gives a pair of Tango classes on the étale double \(Y=C(\sqrt Q)\), but their difference has repeated triple zeros. These cases are parametrized by
\[
  w=x_0^2=s^3,\quad B=\frac{w^2}{1+w},\quad
  c=-\frac{s^2(1-s)}{(1+s)^3},\quad
  E=B-c^3,\quad A=-c^3x_0^3,
\]
where \(s\ne0,1,-1\) and \(s^2+s-1\ne0\).

The Galois closure \(Z\to X\) is étale with group \(A_4\). It carries **six conjugate Tango classes** in three pairs. On \(Z\) each within-pair difference has four distinct zeros, all of order six. All twelve differences between pairs have the same number \(n\) of distinct zeros.

| Condition on \(s\) | \(n\) | Best [distinct score](multiple_zeros_of_cartier_fixed_differentials_escaping_finite_sets.md) from the six classes |
|---|---:|---:|
| \(s^6-s^5+s^4-s^3-s-1=0\) | 6 | \(1/2\) |
| \(s^6+s^5-s^4+s^3+s^2-s-1=0\) | 7 | \(7/12\) |
| \(s^8-s^6+s^5-s^3-s^2-1=0\) | 7 | \(7/12\) |
| All other allowed parameters | 8 | \(2/3\) |

Each exceptional row gives one Frobenius orbit of parameters. The first is a collision on the \(x\)-line, the other two arise at branch points. The table gives lower bounds on the full tower. In particular, even using all conjugates of a solvable sextic class need not give the distinct maximum.

## Every next double in the three exceptional rows

In each exceptional row, \(Y\) is ordinary of genus seven. The following stronger statements are by **exact finite-field calculation**.

* On \(Y\) there are exactly two Tango classes.
* Of the \(2^{14}-1\) connected étale doubles of \(Y\), only \(Z\) acquires any more. On \(Z\) there are exactly six.
* No regular nonzero Cartier-fixed form on any of these doubles attains \(2/3\). Among forms whose zero divisors are multiples of three, the table is sharp there. The unrestricted best count on these doubles is seven in the second and third rows and either six or seven in the first.

[Verification program](../../Proofs/cartier_and_spin/tetrahedral_doubles.py) · [Proof](../../Proofs/cartier_and_spin/three_exceptional_parameters_for_tango_differences_on_tetrahedral_covers.md)
