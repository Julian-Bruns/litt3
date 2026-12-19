# Common quotients of fundamental groups and the self-intersection of a comparison

Work over an algebraically closed field with finite separable maps \(f:D\to X,\ g:D\to Y\) of smooth projective connected hyperbolic curves, of degrees \(d,e\). Use the [joint normalization](../../Definitions/correspondences.md) as \(D\), then lift to the largest étale intermediate targets on both sides. All notation refers to this diagram, so \(f_*,g_*\) on fundamental groups are surjective. Put
\[
  Q=\Pi_D/(\ker f_*\,\ker g_*),\qquad \Pi_T=\pi_1(T).
\]
The joint image is \(\Pi_X\times_Q\Pi_Y\), of index \(|Q|\) when finite. Every open \(U\le Q\) gives connected étale covers of the same degree on all three curves, with
\(D_U=D\times_X X_U=D\times_Y Y_U\). These are exactly the pointed simultaneous covers obtained by pulling the **same cover of \(D\)** from either side. The two maps out of \(D_U\) still have degrees \(d,e\), and the new common quotient is \(U\).

## Bounds on every cover

If \(k(X)\cap k(Y)=k\), this remains true after **any** simultaneous finite étale changes, including further étale lifts of the endpoints on a common refinement. In this case every open \(U\le Q\) has finite abelianization with
\[
                |U^{\rm ab}|\le (de)^{1+[Q:U]\min(b_X,b_Y)},
                \qquad b_T=g_T-1 .
\]
This includes the characteristic part.

Let \(W\subset X\times Y\) be the joint image. At a singular point count separately the colengths of each completed branch in its normalization, with sum \(c\) over all branches. For each unordered pair \(i\) of distinct branches at the same point let \(m_i\) be their intersection multiplicity. Set
\[
    A=b_D+c-d b_X-e b_Y,\qquad
    w=W^2=2A+2\sum_i m_i\ \le 2de .
\]
The following bounds hold without any assumption on the intersection field.

| Condition | Conclusion |
| --- | --- |
| \(A>0\) | \(\#Q\le w/(2A)\) |
| \(A=0,\ w>0\) | Either some branch element \(z_i\) is trivial in \(Q\) and \(\#Q\le w/2\), or \(Q\) is virtually abelian and infinite exactly when some simultaneous finite étale lift has an elliptic common quotient. |
| \(A=w=0\) | \(Q\) is abelian. It is infinite exactly for an elliptic common quotient. Otherwise \(\#Q\le (de)^{\min(g_X,g_Y)}\). |

In particular if there is no core and \(Q\) is infinite, then \(A<0\). (The bound \(w/(2A)\) for \(A>0\) is sharp, and \(A=0,\ w>0\) allows infinite virtually abelian \(Q\), e.g. from a rational orbifold quotient of Euler characteristic zero.) For a [Frobenius match](../sections/frobenius_algebras_and_the_degree_cost_of_matched_ramification.md) at \(q=p^a>1\) this forces
\[
      \frac{\deg\operatorname{Diff}(f)}{2d b_X}<\frac1q .
\]
The criterion leaves open whether an infinite \(Q\) occurs for a coreless comparison after the initial lifts.

## What every representation of the shared quotient must satisfy

Each branch pair gives a conjugacy class \(z_i\in Q\) up to inversion. It measures the difference between identifying the two lifts via \(X\) and via \(Y\). For every finite quotient \(G\) of \(Q\), write \(W_G\) for the corresponding lifted joint image. On rational first étale cohomology in characteristic zero at an invertible prime take \(T=g_{G*}f_G^*\) and adjoint \(T^\dagger\) by trace duality.

For an irreducible representation \(\rho\) of \(G\) over algebraically closed coefficients, take the trace of \(T^\dagger T\) on the multiplicity space of \(\rho\) in \(H^1(X_G)\). After embedding character values in \(\mathbf C\), this trace is
\[
       2de\,\mathbf 1_{\rho=1}
                -2 A\dim\rho-2\sum_i m_i\Re\chi_\rho(z_i)
          \ \ge 0 .
\]
In particular when \(w>0\) the branch elements normally generate \(Q\).

There is one open normal \(U_0\le Q\) separating all nontrivial branch elements. If \(Q\) is infinite and there is no core, then \(W_{U_0}^2<0\), and on **every** finite quotient of \(U_0\) the corresponding trace for each nontrivial \(\rho\) is exactly \(-W_{U_0}^2\dim\rho\). The rank of the mixed map on that multiplicity space is at least \((-W_{U_0}^2/de)\dim\rho\).

[Proof](../../Proofs/recognition/common_quotients_of_fundamental_groups_and_the_self_intersection_of_a_comparison.md) · [Recovering an actual étale span](recovering_etale_maps_from_the_common_part_of_first_cohomology.md) · [Finite characters](finite_character_agreement_and_the_degree_of_a_separable_comparison.md)
