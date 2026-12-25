# A shared wild fibre on ordinary genus-two curves in characteristic two

Over an algebraically closed field of characteristic two write
\[
       X=X(a;b,c):\quad y^2+y=a t+b/t+c/(t+1),\qquad abc\ne0 .
\]
Mark the unique point over infinity. Use primes for a second such curve. Let \(D\) have two finite étale maps to \(X,X'\) with **equal inverse images of the marks**, with \(D\) smooth projective connected. There is no degree or monodromy hypothesis.

* The two curves have **the same marked index**
  \[
                      (1+a)^3/a^2=(1+a')^3/(a')^2 .
  \]
  In particular \(a=1\) if and only if \(a'=1\).
* If \(a\ne1\), the following list is exhaustive. Every common cover factors through one of these common covers by finite étale pullback.
  1. A marked isomorphism. Here \(a'=a\) and \(\{b,c\}=\{b',c'\}\) as multisets.
  2. A common genus-three degree 2 cover. For some \(\lambda^2+\lambda=a\),
     \[
       b=c,\qquad a'=a/\lambda^3,\qquad b'=c'=\lambda^2 b,\qquad
                       t'^2+t'=\lambda^2(t^2+t).
     \]
     This case always occurs for the indicated coefficients.

In particular, in the second range the marked spans all have a core. The result strengthens the [one-sided monodromy test](ordinary_genus_two_prime_moves_have_components_of_size_at_most_nine.md#a-shared-fibre). The classification in the list does not address \(a=a'=1\) or spans with different marked sets.

## A differential identity including coefficient one

Write \(S(u,v)\) for the square root of the quadratic differential
\[
        \left(\left(\frac{D_v^2 u}{D_v^1 u}\right)^2+
                        \frac{D_v^3 u}{D_v^1 u}\right)(dv)^2
\]
for separating functions, with Hasse derivatives. Put
\[
       \alpha=a\,dt+b\,d(1/t)+c\,d(1/(t+1)).
\]
In all cases on the actual source
\[
           \frac{dt}{t(t+1)}=\frac{dt'}{t'(t'+1)},\qquad
                       S(t,t')=\alpha+\alpha'.
\]
The second identity expresses equality of the level-two projective structures obtained by correcting the two line coordinates by \(\alpha,\alpha'\).

[Proof](../../Proofs/involutions/a_shared_wild_fibre_forces_a_projective_structure_and_classifies_ordinary_genus_two_spans_off_coefficient_one.md)
