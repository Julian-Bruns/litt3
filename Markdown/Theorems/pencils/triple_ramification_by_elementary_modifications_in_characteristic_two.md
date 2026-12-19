# Triple ramification by elementary modifications in characteristic two

Let \(C\) be a smooth projective connected curve of genus \(g\) over an algebraically closed field of characteristic two. Write \(a(C)\) for the nullity of Cartier on regular differentials.

**For every sufficiently large \(d\) there is a degree-\(d\) separable map to the projective line with all indices one or three if and only if**
\[
 d\equiv a(C)+g-1\pmod 2 .
\]
The parity condition is [necessary in every degree](parity_of_the_a_number_under_tame_maps_in_characteristic_two.md). In the existence assertion all ramification points can be made to have distinct images. The monodromy is then the full alternating group. Without prescribed points, \(d\ge21g+29\) suffices.

More generally prescribe finitely many distinct source points, their images, and an odd positive index \(m_P\) at each. All remaining ramification can be made triple, with distinct images avoiding any given finite set and the prescribed images. We can use any sufficiently large degree satisfying
\[
 d+g-1-\sum_P (m_P-1)/2
 \equiv a(C)+\sum_P (m_P^2-1)/8\pmod2 .
\]
The maps can be taken in the orbit \(\mathrm{PGL}_2(k(C)^4)f\) of any given tame separating function \(f\).

This answers [Schröer's triple ramification question](https://arxiv.org/abs/math/0206091) in characteristic two. For the common-cover problem it allows [one elliptic cover of index three](universality_is_closure_under_small_cyclic_quotients_of_one_tower.md) to absorb all the ramification after an isogeny over \(\overline{\mathbf F}_2\). The projection to the original curve in that construction is still ramified.

## The construction at higher Frobenius levels

Let \(k\) be algebraically closed, \(q=p^e\ge3\), \(K=k(C)\). Take a separating function \(f\) whose orbit under \(\mathrm{PGL}_2(K^q)\) contains a uniformizer at each point, allowing a different transformation at each point. This is the rational description of a level-\(e\) Frobenius-projective structure. For instance, it suffices that all indices of \(f\) be \(\pm1\bmod q\). Such orbits exist for every odd \(p\) and \(g\ge2\) by results of Wakabayashi, and for \(q=4\) by the tame existence theorem. For \(q\) divisible by eight their existence forces \(a(C)\) even.

**Every such orbit has a representative with all nontrivial indices \(q-1\) and distinct branch values.** Conversely this type of pencil always gives such an orbit. More precisely, prescribe any finite list as above with \(m_P\equiv\pm1\bmod q\). The number \(n\) of additional ramification points of index \(q-1\), with distinct images and the same avoidance as above, can be any sufficiently large integer satisfying
\[
 n\equiv\deg E-\sum_P\lfloor(m_P+1)/q\rfloor\pmod 2,\qquad
 2d+2g-2=(q-2)n+\sum_P(m_P-1).
\]
Here \(E\) is the rank-two bundle on \(C^{(e)}\) in \(K^q+K^q f\) given by local frames \(b,bt\) for uniformizers \(t\). Its degree modulo two depends only on the orbit and is zero for odd \(q\).

Without prescribed points one may take **every admissible \(n\ge22g+28\)**. In this range the monodromy is \(S_d\) for odd \(q\) and \(A_d\) for even \(q\). With prescribed points the construction even allows arbitrary finite jets of the local expressions
\[
              M_P(t^q)\cdot t^{m_P},\qquad
              M_P\in\operatorname{GL}_2(k[[t^q]]),
\]
using fractional linear action and a local uniformizer \(t\) in the orbit. An [explicit sufficient size](../../Proofs/pencils/triple_ramification_by_elementary_modifications_in_characteristic_two.md#an-effective-starting-degree) depends only on these orders, the jet lengths, \(g\) and \(q\).

Consequently, given two curves with such structures at the same level, one can match the orbits on a single smooth connected source with **disjoint** ramification divisors, all indices \(1,q-1\). This uses the same rational function on the source in both pulled-back orbits. It does not give [matching Frobenius algebras](../sections/frobenius_algebras_and_the_degree_cost_of_matched_ramification.md), which would force equality of the differents.

[Proof](../../Proofs/pencils/triple_ramification_by_elementary_modifications_in_characteristic_two.md)
