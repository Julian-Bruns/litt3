# Least genus and the order of common covers

Work with smooth projective connected hyperbolic curves over an algebraically closed field. All common covers here have two finite étale legs. Write \(b_X=g_X-1\) and put
\[
 M(X,Y)=\min_{X\leftarrow C\to Y} b_C,\qquad
 m_X(Y)=M(X,Y)/b_X,
\]
with value \(+\infty\) when there is no span. Thus \(m_X(Y)\) is the smallest possible degree over \(X\).

## Three comparisons

* Refinement orders isomorphism classes of spans with the endpoints and both maps fixed. Two common covers have a simultaneous refinement exactly when they have the same joint image. Each such family has a unique least member, the normalization of that image.
* Ordering by genus allows ties. A global minimum is jointly minimal. A jointly minimal common cover need not have globally least genus, and the least degree need not divide all the others. In fact [arbitrary lists closed under multiples occur through any finite cutoff](prescribing_the_degrees_of_common_etale_covers_up_to_any_finite_bound.md).
* Give the undirected edge for a degree-\(d\) étale map length \(\log d\). The shortest path distance on isomorphism classes is
  \[
                 \log\big(m_X(Y)m_Y(X)\big).
  \]
  Closed balls of finite radius are finite. A shortest path can always be taken through one common cover when the distance is finite.

## Strict descent

For any intermediate curve \(T\),
\[
                 M(X,Y)\,b_T\le M(X,T) M(T,Y) .
\]
When equality is finite, **every** pair of minimizing spans through \(T\) has connected fibre product over \(T\), already jointly minimal over \(X,Y\). Along any shortest path every subpath is shortest and this conclusion applies at every cut. Thus splitting of one such product, or any loss of joint degree, gives strict descent.

In particular let \(C\) have least genus for \(X,Y\). For any intermediate covers \(C\to A\to X\) and \(C\to B\to Y\), the minimum \(M(A,B)\) equals \(b_C\). All common covers attaining it remain jointly minimal over \(X,Y\), even under **any** choices of étale maps \(A\to X,\ B\to Y\). The [finite character bound](finite_character_agreement_and_the_degree_of_a_separable_comparison.md) can test for forbidden factorizations.

## The entire tower

Write \(\Pi=\pi_1(X)\). For each jointly minimal common cover with first endpoint \(X\) and second endpoint \(Y\), take the corresponding transitive \(\Pi\)-set of sheets of the first map. For **every** open \(U\le\Pi\), the minimum size of a \(U\)-orbit among all these sets is \(m_{X_U}(Y)\), where \(X_U\) is the connected cover for \(U\). In particular
\[
        m_X(Y)\le [\Pi:U]\, m_{X_U}(Y)
                  \le [\Pi:U]\, m_X(Y).
\]
The first inequality is equality, when finite, exactly when some minimizing span over \(X\) factors on that side through \(X_U\).

For a property \(\mathcal P\) preserved by every connected finite étale pullback, let \(a_X(\mathcal P)\) be the least degree over \(X\) at which it holds. Every actual span of first degree \(d\) forces
\[
                     a_X(\mathcal P)\le d\,a_Y(\mathcal P)
\]
for **all** such properties at once. In particular unbounded ratios on any family with finite denominators rule out every common cover. This requires a genuine lower bound on the costs over \(X\). The comparison alone supplies no separating property.

[Proof](../../Proofs/recognition/least_genus_and_the_order_of_common_etale_covers.md)
