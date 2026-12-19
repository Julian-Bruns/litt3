# Least simultaneous ramification of lifts of a prescribed correspondence

Version 5. Fix finite separating maps \(v_i:L\to T_i\) on the **same** smooth connected projective curve and finite separating covers \(a_i:V_i\to T_i\), for any finite nonempty list over an algebraically closed field. The covers can have arbitrary wild, nonuniform or non-Galois ramification. Form the normalized simultaneous pullback over \(L\). Write \(\chi(X)=2g(X)-2,\ k_i=\deg v_i/\deg a_i\), and let
\[
 b=\min_{W}\frac{\deg\operatorname{Diff}(W/L)}{\deg(W/L)}
\]
over its connected components. Among all actual connected simultaneous lifts \(\rho:C\to L,\ h_i:C\to V_i\), the minimum on each leg is
\[
 \min\frac{\deg\operatorname{Diff}(h_i)}{\deg\rho}
       =\chi(L)+b-k_i\chi(V_i).
\]
**The same component realizes every minimum.** Every simultaneous lift adds the same nonnegative excess to all these numbers. Equality holds exactly for étale refinements of minimizing components. All legs can be étale precisely when every \(k_i\chi(V_i)=\chi(L)+b\). This decides lifts over the prescribed correspondence; the unmarked problem still ranges over possible \(L,v_i\).

**Computing \(b\) with nonuniform sheets.** Use the finite Galois closure over \(k(L)\) of the specified pulled-back algebras. Its group acts on the product of their sheet sets. For each global orbit \(\Omega\), let \(I_{Q,r}\) be the lower ramification groups at \(Q\in L\) in this closure, \(I_{Q,0}\) the inertia. Then \(b\) is the least of
\[
 \sum_{Q,r\ge0}\frac{|I_{Q,r}|}{|I_{Q,0}|}
 \left(1-\frac{\#(I_{Q,r}\backslash\Omega)}{|\Omega|}\right)
\]
over those orbits. Only finitely many terms are nonzero. Tame inertia requires only cycle counts. For a zero-cost test on the target legs one need not compute the breaks. Choose one global orbit \(\Omega\). At every \(Q\), for each sheet tuple in that orbit, compare the embedded completed fields of the \(V_i\) in the chosen local closure. All legs can be étale on this component precisely when, for **every** such tuple, the fields coincide and contain the completed field of \(L\).

**Divisible fibres and the orbifold canonical degree.** Let \(V\to T\) be a finite separable map of smooth projective connected curves over an algebraically closed field. Assume all points above each \(t\) have the same tame index \(m_t\), including \(m_t=1\) at unmarked points. Given any finite separable \(h:C\to T\), choose **any one connected component** \(W\) of the normalized fibre product. Write \(u:W\to C,\ v:W\to V\). At \(P\in C\) put \(e=e_P(h),\,m=m_{h(P)},\,d=\gcd(e,m)\), and \(w_P=\delta_P(h)-e+1\) for the wild excess of the different. Then
\[
 \frac{\deg\operatorname{Diff}(u)}{\deg u}
 =\sum_{P\in C}(1-d/m),\qquad
 \frac{\deg\operatorname{Diff}(v)}{\deg u}
 =\sum_{P\in C}\bigl(w_P+(e-d)/m\bigr).
\]
In particular \(u\) is étale exactly when \(m\mid e\) everywhere. The other leg \(v\) is étale exactly when \(h\) is tame and \(e\mid m\) everywhere. Both are étale exactly when \(h\) is tame and \(e=m\) everywhere. These tests are independent of the component; étale refinement of \(C\) multiplies each displayed sum by the refinement degree.

The [weighted canonical-degree criterion](../towers/divisible_fibres_and_orbifold_canonical_degree_certify_etale_common_lifts.md) allows markings of the source as well. For a hyperbolic endpoint \(Y\), an actual common étale span with \(V\) exists exactly when some étale cover \(C\to Y\) carries such a separating \(h\) with \(m\mid e\) everywhere and
\[
 2g(C)-2=(\deg h)\left(2g(T)-2+\sum_{t\in T}(1-1/m_t)\right).
\]
Thus the degree equality and the divisibilities give a test on the coarse curve for any prescribed tame atlas, including one with several branch orders.

**Uniform tame atlases.** For each \(i\) let \(V_i\to T_i\) be uniform tame atlases as above. Prescribe finite separating maps \(v_i:L\to T_i\) from one smooth connected curve. At \(Q\in L\) write \(s_i=e_Q(v_i)\), \(m_i=m_{v_i(Q)}\), \(w_i=\delta_Q(v_i)-s_i+1\), and
\[
 b_Q=\operatorname{lcm}_{i}\frac{m_i}{\gcd(m_i,s_i)}.
\]
Among connected finite separating maps \(\rho:C\to L\) with actual simultaneous lifts \(h_i:C\to V_i\), the minimum of each normalized different is
\[
 \min\frac{\deg\operatorname{Diff}(h_i)}{\deg\rho}
 =\sum_{Q\in L}\left(w_i+\frac{s_i}{m_i}-\frac1{b_Q}\right).
\]
**Every component** of the normalized simultaneous pullback realizes all minima. For any other simultaneous lift all normalized differents exceed their respective minima by the same nonnegative number. All legs can be étale exactly when the \(v_i\) are tame, \(s_i\mid m_i\), and \(m_i/s_i\) is independent of \(i\) at every point. In an unrestricted span one can take \(L\) to be the normalization of the joint image in \(T_1\times T_2\). For a fixed such \(L\) no further search through covers of it is needed.

**Wild atlases.** Allow each atlas \(V_i\to T_i\) to have, at every base point, a single prescribed completed local extension which is Galois, possibly wildly ramified. At \(Q\in L\) embed the fields \(J_i\) in a separable closure of \(K_Q=\operatorname{Frac}\widehat{\mathcal O}_{L,Q}\) using \(v_i\). Put \(F_Q=K_Q\prod_iJ_i\). The same simultaneous minimum for leg \(i\) is now
\[
 \sum_Q\frac{\delta(F_Q/J_i)}{[F_Q:K_Q]} .
\]
Each component attains all minima and every further lift adds the same normalized excess. All maps can be étale above this correspondence exactly when all \(J_i\) coincide and contain \(K_Q\) at every \(Q\). Equal ramification breaks and equal different exponents on the two sides can still give a positive cost. [Proof](../../Proofs/partners/minimum_ramification_on_both_legs_of_a_fixed_correspondence.md).
