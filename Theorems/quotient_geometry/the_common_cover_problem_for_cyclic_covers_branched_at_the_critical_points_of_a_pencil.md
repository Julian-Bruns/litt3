# The common-cover problem for cyclic covers branched at the critical points of a pencil

Over an algebraically closed field write \(X\sim Y\) if one smooth projective connected curve has **two finite étale maps** to \(X,Y\). Take all curves smooth projective connected of genus at least two.

Fix any integer \(N\ge1\). Take \(m=2\) in characteristic different from two and \(m=3\) in characteristic two. Then universality of \(\sim\) is equivalent to the following test.

> For every \(X\) and separable \(t:X\to\mathbf P^1\) with **only simple ramification**, compare \(X\) with one cyclic degree-\(m\) cover \(Y\to X\) branched at exactly the critical points of \(t\). Require \(X\sim Y\).

Here simple means index two with smallest possible different exponent, one in odd or zero characteristic and two in characteristic two. In characteristic two one can require pairwise distinct branch values. In other characteristics repeated branch values are allowed. The cyclic cover is tame and ramified. Its choice does not affect the answer.

One may restrict the test to
\[
                  N\mid g_X-1,\qquad N\mid\deg t .
\]
In particular, in characteristic three one may impose \(3\mid\deg t\). On these doubles [every Tango class supplies a conjugate pair](ordinary_quotients_and_tame_pencils_from_hyperelliptic_exact_classes.md#when-the-double-produces-a-pair). The test requires an actual common cover.

Equivalently, **any** function constant under finite étale pullback is constant on all curves if and only if it agrees across these tests.

[Proof](../../Proofs/quotient_geometry/the_common_cover_problem_for_cyclic_covers_branched_at_the_critical_points_of_a_pencil.md) · [A different test with bounded branch set](a_bounded_branch_double_cover_test_for_the_full_common_cover_problem.md)
