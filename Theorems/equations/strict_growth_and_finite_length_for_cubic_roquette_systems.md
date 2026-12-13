# Strict growth and finite length for cubic Roquette systems

Let \(X\) be a smooth projective connected hyperbolic curve over an algebraically closed field of odd characteristic \(p\). Put \(q=p^e\ge5,\ h=(q-3)/2\), and take a line \(L\) with \(L^h=K_X\). Write \(\ell=\deg L\). Use a local frame of \(L\) and differentiate relative to the corresponding frame of \(K_X\). Set
\[
        w=ab'-ba',\qquad T(a,b;c)=c'w-2cw'.
\]
These are sections of \(L^{(q+1)/2}\) and \(L^q\) respectively. For \(q=5\) this is the [Bolza cubic](../partners/wronskian_and_cubic_equations_recognize_bolza_maps_on_any_curve.md).

For a linear subspace \(U\subset H^0(L)\), allow the step
\[
           U\longmapsto U'=\langle T(a,b;c)^{1/q}: a,b,c\in U\rangle
\]
when all the indicated roots exist and \(U'\) generates \(L\). No exactness or isotropy hypothesis is needed.

* **Strict growth.** If \(\dim U\ge3\), then \(\dim U'>\dim U\). For \(\dim U=2\) the output again has dimension two.
* **Recognition.** A subspace of any dimension with an allowed step and \(U'\subseteq U\) is exactly a pencil defining a finite étale map to \(R_q:y^2=x^q-x\), up to changing basis. Conversely every finite étale map to \(R_q\) supplies such \(L,U\).
* **Finite length.** If \(\dim U_0\ge3\) and \(U_0\to\cdots\to U_N\) are allowed steps with \(N\ge2\), some nonconstant ratio \(z\) in \(U_1\) is a \(q^{N-1}\)-th power in \(k(X)\). In particular
\[
                     q^{N-1}\operatorname{gon}(X)\le\ell.
\]
This bound still holds on the original \(X\) if the steps are taken after pulling up that same \(U_0\) by a finite étale map. It imposes no bound on new pencils upstairs.

Thus in characteristic five a collection of canonical forms of dimension at least three cannot be closed under the actual mixed cubic operation with generation. A [linear span of outputs from separate pencils](every_differential_is_a_sum_of_six_cubic_pencil_outputs_on_an_etale_level.md) behaves differently.

[Proof](../../Proofs/equations/strict_growth_and_finite_length_for_cubic_roquette_systems.md)
