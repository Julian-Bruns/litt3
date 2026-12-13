# Proof by evaluating a projective structure on a subline

[Statement](../../../Theorems/quotient_geometry/tame_covers/two_point_maps_with_uniform_indices_on_every_etale_tower.md). Use absolute Frobenius \(F\) and a theta characteristic \(\theta\). Use a level-\(j\) projective structure on an étale level, as in the [projective incidence construction](../cubic_degree_bound_for_frobenius_matching_via_projective_structures.md), with defining bundle normalized to trivial determinant. This gives a stable rank-two bundle \(V_j\) with a quotient \(F^{j*}V_j\to\theta^{-1}\) whose projective derivative is everywhere nonzero. For \(p=2\) one can use the [projective descent theorem](../../cartier_and_spin/projective_frobenius_descent_of_every_even_degree_rank_two_bundle_in_characteristic_two.md), including the extra doubling for the determinant. For \(j=1,\ p=2\) take \(V_1=F_*\theta^{-1}\) with \(\theta\) the canonical theta characteristic. Its determinant is trivial by [the direct image formula](../../cartier_and_spin/parity_of_the_a_number_under_tame_maps_in_characteristic_two.md), and evaluation in a local basis \(1,z\) times a frame gives the quotient. For the row \(p=2,\ q=4\), the construction also follows directly with this canonical \(\theta\) by [eliminating the quadratic term](../../cartier_and_spin/eliminating_the_quadratic_term_at_all_critical_points_in_characteristic_two.md), taking \(J=U^3/(dU)^2\).

## Descending with a chosen subline

On an étale level take \(A^N=\theta\). Degrees can first be made divisible by \(N\) as in [filtered Frobenius descent](../../jacobians/frobenius_descent_of_filtered_bundles_and_the_exact_threshold_for_extensions.md). Put \(L=A^h\), of degree \(tb\). The hypothesis says that \(L^{q/r}\) has degree strictly above \(b/2\), and for \(q>r\) strictly below half the threshold for descent. Apply the rank-two assertion there with Frobenius power \(q/r\). After further étale pullback we obtain
\[
 F^{(a-j)*}V=V_j,\qquad 0\longrightarrow L^{-1}\longrightarrow V
          \longrightarrow L\longrightarrow0.
\]
For \(q=r\) only the generation argument of that assertion is needed. Write
\[
  S=L^q\theta^{-1}=A^{2\alpha},\quad M=S L^{-2}=A^{2\beta},\quad
  E=V L^{-1}.
\]
Thus \(M^\alpha=S^\beta\), \(K_X M^q=S^{q-2}\), and \(\deg S,\deg M\) are the pole count and the strict interpolation threshold. We have a quotient \(a_0:E\to\mathcal O\) with kernel \(L^{-2}\) and an induced projection \(\rho:F^{a*}E\to S L^{-2q}\).

## The two sections

Restricting \(\rho\) to the Frobenius pullback of the kernel gives \(s\in H^0(S)\) with simple zeros, since the projective derivative is a unit in any local frame adapted to \(a_0\). Read \(s\) also as a map \(L^{-2}\to M\). Extend it to \(l:E\to M\) on an étale level by [annihilating the obstruction in \(H^1(M)\)](../../jacobians/finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md). Both \(F^{a*}l\) and \(s^{q-1}\rho\) restrict to \(s^q\). Write
\[
            F^{a*}l-s^{q-1}\rho=U F^{a*}a_0,\qquad U\in H^0(M^q).
\]
Locally \(U=v^q-s^{q-1}r\), where \(v,r\) are the coefficients of \(l,\rho\) on a lift of one and its Frobenius pullback. At every zero of \(s\) the coefficient \(r\) is a unit. Changing \(l\) by a section of \(M\) times \(a_0\) adds the corresponding \(q\)-th power to \(U\). After étale pullback make \(M\) globally generated and avoid zero values of \(U\) on the finite zero set of \(s\).

The differential of \(U\) in the pulled-back frames is a section of \(K_X M^q=S^{q-2}\) with order precisely \(q-2\) at every zero of \(s\), exhausting its degree. Thus \(J=U^\alpha/s^{q\beta}\) has the claimed zeros and poles, with derivative a unit elsewhere.

## Local extensions and interpolation

At a pole use a parameter \(z\) and compatible frames from \(A\). Take the root \(T=U^{\alpha/\beta}/s^q\) in the completed field. Its polar part is
\[
                       B z^{-q}+C z^{-1},\qquad BC\ne0.
\]
Indeed \(U=u_0+u_1 z^{q-1}+O(z^q)\) with \(u_0u_1\ne0\). If \(s\) starts with \(s_1 z\) then
\[
             B=u_0^{\alpha/\beta}/s_1^q,\qquad
             C=B\,(\alpha/\beta)u_1/u_0 .
\]
For \(c^{q-1}=-B/C^q\), the polar part of \(cT\) is that of \((-cC/z)^q-(-cC/z)\). All regular terms can be removed by Hensel's lemma. Over \(k((1/T))\) this additive extension has degree \(q\) by the valuation of a root, and all nontrivial translations have break one by using the reciprocal root as a uniformizer. Together with the tame step this accounts for the whole local degree \(q\beta\). The different exponent is \(2(q-1)+q(\beta-1)\).

The degree-\(p\) characters over the tame field are the Artin–Schreier classes of \(\lambda c T\), \(\lambda\in\mathbf F_q\), by the trace pairing. Simple poles are already reduced. Changing \(T\) multiplies the coefficient by a \(\beta\)-th root of unity. This proves classification and the Galois assertion. With \(s_1,u_1\) fixed, \(c^{q-1}\) is proportional to \(u_0^{q-(q-1)\alpha/\beta}\) up to the root choice. The exponent is \(-(N+\alpha)/\beta\), nonzero as a rational number. Thus any class is obtained by varying \(u_0\). Lift the required corrections by sections of \(M\) after étale change using the positive line theorem on \(M\) minus the chosen points. As before make the kernel globally generated and avoid zero values at all other poles.

## Fixed targets

For the smaller model in characteristic two use
\[
             J_H=\frac{(x^2+x+1)^3}{x^2(x+1)^2}.
\]
It is invariant under \(\mathrm{PGL}_2(\mathbf F_2)\). The generators \(x\mapsto x+1,1/x\) change the Artin–Schreier right hand side by constants and lift to the curve. Thus the degree-twelve map is Galois. Its local data have \(c_P^3=1\) by the [quadratic differential on this curve](../../cartier_and_spin/one_quadratic_differential_recognizes_a_fixed_genus_two_target_in_characteristic_two.md). Indeed \(U=(A+Cz^3+\cdots)(dz)^2\) gives \(J=U^3/(dU)^2=(A^3/C^2)z^{-4}+(A^2/C)z^{-1}+O(1)\), hence \(c_P^3=C^2/A^5\). The Galois degree gives the bound on the final step.

For \(\beta=1\) map the Kummer model to the line by \(J=u^q-u\). The Kummer group over \(u\) is \((\mathbf Z/\alpha)^{q-1}\) by the independent valuations at \(i\ne0\). Its inertia has order \(\alpha\) at every element of \(\mathbf F_q\) and it is unramified elsewhere. Translations preserve the field since ratios of any two factors are allowed, so the composite is Galois. This has precisely the required local extensions. For \(q=3,\alpha=4\) the two fourth powers satisfy a linear relation with nonzero constant and coefficients, giving the Fermat quartic.

For the rational map in the third construction the \(\ell\) zeros have index \(\alpha\) and the poles have orders \(q\) at zero and \(j\) at infinity. There is no other ramification by differentiation. At zero set \(x=z^\beta\). In this tame extension
\[
                    T=J^{1/\beta}=z^{-q}(z^{q-1}-1)^{\alpha/\beta}
\]
has both required polar coefficients nonzero. By the local calculation \(k((z))\) is Galois of degree \(q\beta\) over the completed base. The subgroup fixing \(x\) has trivial core. Indeed it scales \(z\) by \(\mu_\beta\), so scales \(T\) by the inverse of that scalar since \(q\equiv1\bmod\beta\). In the equation \(u^q-u=cT\) this acts faithfully on the translations. A normal subgroup contained in the tame subgroup would commute with those translations, as the intersection is trivial. Thus the local closure already has degree \(q\beta\) and contains the other pole's tame extension by \(j\mid\beta\). In the global Galois closure the completions are the composita of these local closures, as claimed.

All models are hyperbolic by Riemann–Hurwitz, since the normalized sum of differents is \((1-1/\alpha)+(q\beta+q-2)/(q\beta)>2\). A common étale source therefore supplies the required uniform map by composition. Conversely rescale \(J\) to identify its common local class with that of the fixed target. The last degree divides the model degree by Galois base change. At zero the local fields agree by tame uniqueness. A connected component of the normalized fibre product over the line is étale over both curves, giving the claimed source.
