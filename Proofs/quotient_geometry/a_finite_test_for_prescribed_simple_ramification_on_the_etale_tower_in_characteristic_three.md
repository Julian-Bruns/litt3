# Proof by modifying the plane of exact forms

[Statement](../../Theorems/quotient_geometry/a_finite_test_for_prescribed_simple_ramification_on_the_etale_tower_in_characteristic_three.md).

## The local frame

In a parameter \(z\), exact differentials have exponents zero and one modulo three. A basis of \(E_S\) over cubes is
\[
  (dz,z\,dz)\quad\text{off }S,\qquad
  (z\,dz,z^3dz)\quad\text{on }S .
\]
Thus \(E_S\) is an elementary modification of \(B_1\) at \(S\), of determinant \(K_X(-S)\), and commutes with étale pullback. The determinant of \(B_1\) is \(K_X\), for example by the alternating pairing \((df,dg)\mapsto \mathcal C(f\,dg)\).

Work now on the proposed level. If a simple pencil \(t\) exists, \(dt,t\,dt\) give local bases everywhere away from poles. Indeed subtract the value from \(t\) at the point. In the two cases these forms have leading orders \(0,1\) or \(1,3\), respectively. At poles replace \(t\) by \(1/t\), which exchanges the columns up to a common cube and a sign. This gives a projective trivialization.

Conversely take the ratio of the two columns in such a trivialization, viewed as ordinary rational differentials. Their common local scaling cancels. In the displayed frames this is a projective transformation of \(z\) or \(z^2\) by a matrix of regular cubes with unit determinant. Its index is therefore one or two respectively. Any two projective trivializations differ by a constant projectivity because the source is projective and \(\mathrm{PGL}_2\) affine. This proves uniqueness. Riemann–Hurwitz gives the degree.

## Periodicity and termination

If the projective bundle becomes trivial on a finite étale level, take a connected Galois refinement. Each deck transformation then acts by a constant projectivity on the second factor. All matrices are defined over one finite field. Pulling back by the corresponding Frobenius power preserves this descent datum. Hence for some \(i>0\) the normalized iterate
\[
           E_i'=(F^i)^*E_S\otimes H^{(1-3^i)/2}
\]
is isomorphic to \(E_S\otimes T\) for a line \(T\). The determinants give \(T^2=1\), so \(E_{2i}'\simeq E_S\).

Conversely a return gives a self-map over \(X\) of the projective bundle, fibrewise the \(q=3^i\) power map followed by a projectivity. Its fixed points form a finite étale cover of degree \(q+1\). Indeed the homogeneous coincidence equation has this degree, and its roots are simple since the fibre derivative is zero. Ordering any three distinct fixed points trivializes the projective bundle. Take a connected component.

For an explicit stopping rule fix a twist \(A\) of degree \(>2b+1-\deg H/2\). At every iterate require \(E_i'\otimes A\) generated with \(H^1=0\). A return forces every iterate to split into equal lines after étale pullback, hence to be semistable. It passes both tests by duality, including after subtracting one point for generation. Thus a failure rejects. All data descend to a fixed finite field, which may be enlarged at the start. Only finitely many bundles can pass there. Their number of sections is fixed by Riemann–Roch and their evaluation quotients are parametrized by a Quot scheme of finite type. Equivalently use maps to a Grassmannian of bounded Plücker degree. Check geometric isomorphism by testing for an invertible member of the finite-dimensional Hom space. A repetition with no return to the initial bundle rejects, since the iteration on isomorphism classes is deterministic.

## Involution and sublines

In the double write \(w\) for the function given by a local generator of \(L^{-1}\). The two maps to \(\pi_*B_{1,Y}\) are pullback and
\[
             \alpha\otimes w^{-1}\longmapsto \pi^*\alpha/w^3 .
\]
They glue because of the cubic scalar action. At \(z=w^2\) the invariant exact forms have basis \(w\,dw,w^3dw\) over \(k[[z^3]]\), the anti-invariant ones \(dw,w^4dw\), exactly the images of the indicated frames up to constants. Away from the branch set use étale pullback. This proves the decomposition. The [universality assertion](the_common_cover_problem_for_cyclic_covers_branched_at_the_critical_points_of_a_pencil.md) follows since every tested critical double has projectively trivial \(E_S\) already on the base.

On the line \(B_1\simeq\mathcal O(-1)^2\) by the frames at zero and infinity. A section after twisting by \(\mathcal O(1+d)\) is given by \((A^3+x B^3)dx\) for polynomials of degree at most \(d\). Thus the least twist giving a section of \(E_S\) is \(1+d(S)\), and its determinant gives the other summand. Projective triviality is balanced splitting. Equivalently \(E_S\otimes L\) has degree \(-2\) and no section, which by the decomposition means precisely that \(Y\) has no regular exact differential.

By the [line description](../cartier_and_spin/critical_value_interpolation_and_the_degree_spectrum_of_exact_forms_in_characteristic_three.md), the class has saturated degree \((2b_Z-|R|)/3\) in the unmodified plane. At a mark outside \(R\) its local generator must be multiplied by \(z^3\) to enter the modified plane. At a mark in \(R\) it stays primitive there. Subtracting \(|S\setminus R|\) gives the formula. Semistability is preserved by finite étale pullback, since a unique maximal destabilizing line on a Galois refinement would descend.

In the frame \(dt,t\,dt\) the subline is the tautological line for the projective coordinate \((-u:1)\), tensored with a line of degree \(-\deg t\). Its degree is \(-\deg t-\deg u\), giving the final count. Alternatively the divisor with multiplicities one on \(R\setminus S\) and two on \(S\setminus R\) is the coincidence divisor of \(t\) and \(u^3\), since the indices are one or two. In particular at the minimum these weighted divisors are exactly the fibres of \(t\).
