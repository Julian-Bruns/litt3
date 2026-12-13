# A quartic differential and a signed residue test for Tango sextics

Work over an algebraically closed field of characteristic three. Let \(X\) be smooth projective connected of genus \(g\ge2\). Consider a degree-six [Tango class](tango_classes_in_finite_etale_extensions_by_translation_of_a_polynomial.md) over \(X\) with trace zero. In a separating coordinate \(y\) this means that the six conjugates are represented by \([dy/u_i]\), where \(\sum u_i=0\). Put \(\partial=d/dy\).

Their monic polynomial and two intrinsic differentials have the form
\[
  A(U)=U^6+P U^3+q U^2+rU+H^3,\qquad
  q=-\partial P,\quad r=\partial q,\qquad
  Q=q(dy)^4,\quad N^3=-\operatorname{disc}(A)(dy)^{30}.
\]
Here \(Q,N\) are nonzero and regular. The orders of \(N\) are even. For
\(D=\tfrac12\operatorname{div}N\), each point contributes the sum of the vanishing orders of all fifteen unordered differences of classes divided by three, computed over any one lift to the Galois closure.

* Every multiple zero of \(Q\) has order at least six. There either all six values in a local parameter coincide, or they separate into two triples. In the first case the order is at least twelve.
* Elsewhere at most one pair coincides, and none coincides at a simple zero of \(Q\).
* For primitive monodromy each pair therefore witnesses
\[
             \tau(X)\ \ge\ \frac{|\operatorname{supp}D|}{15(g-1)}
\]
on the Galois closure. When \(Q\) is reduced this is the exact normalized count for **each** difference, and it attains \(2/3\) iff \(D\) is reduced.

## Constructing all cases with reduced quartic divisor

Start with any \(P\) such that at every point with parameter \(z\),
\[
 P_z=(P-\beta^3)(dy/dz)^3\quad\text{is regular},\qquad
               \beta=\partial\log(dz/dy).
\]
Here \(\partial\log f=\partial(f)/f\). Require \(Q\ne0\) with simple zeros. For a fixed \(Q\) the freedom in \(P\) consists of adding \((\omega/dy)^3\) for any regular differential \(\omega\).

Choose \(T\in\operatorname{Pic}^0(X)[2]\) with an identification \(T^2=\mathcal O\). Seek a meromorphic differential \(\ell\) twisted by \(T\), up to overall sign, with no poles off \(Q\). At every zero of \(Q\) impose
\[
             \ell=\epsilon\left(\frac1z-P_z(0)^{1/3}+O(z)\right)dz,
             \qquad\epsilon\in\{1,-1\}
\]
in a local frame whose square is one. These are **linear** conditions on \(\ell,\omega\) for prescribed signs.

For each choice of signs there is at most one solution. When \(T\) is trivial, each sign set must span the canonical space in the sense that no nonzero regular differential vanishes on the whole set.

Recover the polynomial by
\[
 H=(\ell/dy)^2-\frac{r^2}{q^2}
                   -\frac{\big(r^2(rP-q^2)\big)^{1/3}}q .
\]
Then \(A\) is separable, splits over every completion, and its roots yield Tango classes on the corresponding connected finite étale covers. Retain the irreducible polynomials for degree six. Conversely every degree-six trace-zero class with reduced quartic divisor occurs this way, with \(T\) the sign character and \(N=Q^2\ell^2\).

[Proof](../../Proofs/cartier_and_spin/a_quartic_differential_and_a_signed_residue_test_for_tango_sextics.md)
