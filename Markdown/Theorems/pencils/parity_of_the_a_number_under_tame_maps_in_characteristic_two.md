# Parity of the a-number under tame maps in characteristic two

Let \(C\to D\) be a finite separable tame map of degree \(d\) between smooth projective connected curves over an algebraically closed field of characteristic two. Write \(e_P\) for its ramification indices and \(a(C)\) for the nullity of Cartier on regular differentials. Then
\[
 a(C)\equiv d\,a(D)+\sum_{P\in C}\frac{e_P^2-1}{8}\pmod 2 .
\]

The underlying parity identity applies independently to **any** rank-two bundle \(E\) on \(C\). With \(F\) absolute Frobenius and \(\theta=F_*\mathcal O_C/\mathcal O_C\),
\[
 h^0\big(\theta\otimes F^*E\otimes(\det E)^{-1}\big)
            \equiv\deg E\pmod2.
\]
It also detects [trivial-determinant Frobenius descent](projective_frobenius_descent_of_every_even_degree_rank_two_bundle_in_characteristic_two.md).

In particular a common étale source of degrees \(m,n\) over \(X,Y\) requires \(m a(X)\equiv n a(Y)\pmod 2\). For endpoints of the same genus with opposite parities, both degrees must be even.

For a map \(C\to\mathbf P^1\) with only triple ramification, the number of ramification points is \(d+g(C)-1\). Hence \(d\equiv a(C)+g(C)-1\pmod2\). This restriction is sharp in [all sufficiently large degrees](triple_ramification_by_elementary_modifications_in_characteristic_two.md).

[Proof](../../Proofs/pencils/parity_of_the_a_number_under_tame_maps_in_characteristic_two.md)
