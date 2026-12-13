# Proof by evaluating a projective structure on a subline

[Statement](../../../Theorems/quotient_geometry/tame_covers/two_point_maps_with_uniform_indices_on_every_etale_tower.md). Write \(F\) for Frobenius. We need only the following rank-two argument.

## Descending with a chosen subline

For a semistable plane \(E\) of trivial determinant and a line \(P\) of degree \(>b/2\), the [strict quotient bound](../../jacobians/a_sharp_slope_bound_for_killing_cohomology_and_interpolating_on_etale_levels.md) generates \(EP\) on an étale level. A general section is nowhere zero, exhibiting \(E\) as an extension of \(P\) by \(P^{-1}\).

If \(2\deg P<\lambda_X\), this extension descends through any prescribed Frobenius root of \(P\) after further étale pullback. Indeed for \(Q^p=P\) the obstruction lies in \(H^1(B_1 Q^{-2})\) by the projection formula. It dies by the same bound for positive filtrations, since \(2\deg Q<\lambda_X/p\). Iterate with \(Q\). Finally \(B_1\) is [semistable of slope \(b\)](../../cartier_and_spin/cartier_and_frobenius_are_surjective_on_the_etale_tower.md#semistability-with-coefficients) and rank \(p-1\). After twisting down by any normalized degree \(<b/(p-1)\), the strict quotient proof gives a positive filtration. This proves the claimed lower bound.

Start with a stable plane \(V_1\) of trivial determinant and a quotient \(F^*V_1\to\theta^{-1}\) with nowhere vanishing projective derivative, \(\theta^2=K_X\). In odd characteristic use the [dormant oper](triple_ramification_by_elementary_modifications_in_characteristic_two.md#starting-orbit). In characteristic two take \(\theta=B_1,\ V_1=F_*\theta^{-1}\). Evaluation in the basis \(1,z\) times a local frame gives the quotient. The determinant is \(\det(F_*\mathcal O)\theta^{-1}=\mathcal O\) by the norm formula. Stability follows in both cases since a subline of nonnegative degree would pull back to the kernel, contradicting the derivative.

Choose \(b/2<\deg P<\lambda_X/2\) divisible by \(p^{j-1}\) on a large étale level. Descending \(V_1\) as above gives \(V_j\) with \(F^{(j-1)*}V_j=V_1\), hence stable, and the same quotient at height \(j\). Choose \(A^N=\theta\) by divisibility of the Jacobian after clearing degrees by [cyclic steps](../../jacobians/finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md#trivializing-infinitesimal-prym-classes). For \(L=A^h\), use \(P=L^{q/r}\) in the argument on \(V_j\). The hypotheses give precisely the needed inequalities, with no descent needed if \(r=q\). We obtain
\[
 F^{(a-j)*}V=V_j,\qquad 0\longrightarrow L^{-1}\longrightarrow V
          \longrightarrow L\longrightarrow0.
\]
Write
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
It is invariant under \(\mathrm{PGL}_2(\mathbf F_2)\). The generators \(x\mapsto x+1,1/x\) change the Artin–Schreier right hand side by constants and lift to the curve. Thus the degree-twelve map is Galois. Writing \(w=x^2+x\), we have \(y^2+y=x+1/w\), hence
\[
 y^4+y=w+1/w+1/w^2=J_H+1.
\]
Thus every pole carries the same degree-four completion. The zeros have index three since the quadratic maps to \(w\) are étale there.

For \(\beta=1\) map the Kummer model to the line by \(J=u^q-u\). The Kummer group over \(u\) is \((\mathbf Z/\alpha)^{q-1}\) by the independent valuations at \(i\ne0\). Its inertia has order \(\alpha\) at every element of \(\mathbf F_q\) and it is unramified elsewhere. Translations preserve the field since ratios of any two factors are allowed, so the composite is Galois. This has precisely the required local extensions. For \(q=3,\alpha=4\) the two fourth powers satisfy a linear relation with nonzero constant and coefficients, giving the Fermat quartic.

For the rational map in the third construction the \(\ell\) zeros have index \(\alpha\) and the poles have orders \(q\) at zero and \(j\) at infinity. There is no other ramification by differentiation. At zero set \(x=z^\beta\). In this tame extension
\[
                    T=J^{1/\beta}=z^{-q}(z^{q-1}-1)^{\alpha/\beta}
\]
has both required polar coefficients nonzero. By the local calculation \(k((z))\) is Galois of degree \(q\beta\) over the completed base. The subgroup fixing \(x\) has trivial core. Indeed it scales \(z\) by \(\mu_\beta\), so scales \(T\) by the inverse of that scalar since \(q\equiv1\bmod\beta\). In the equation \(u^q-u=cT\) this acts faithfully on the translations. A normal subgroup contained in the tame subgroup would commute with those translations, as the intersection is trivial. Thus the local closure already has degree \(q\beta\) and contains the other pole's tame extension by \(j\mid\beta\). In the global Galois closure the completions are the composita of these local closures, as claimed.

All models are hyperbolic by Riemann–Hurwitz, since the normalized sum of differents is \((1-1/\alpha)+(q\beta+q-2)/(q\beta)>2\). A common étale source therefore supplies the required uniform map by composition. Conversely rescale \(J\) to identify its common local class with that of the fixed target. The last degree divides the model degree by Galois base change. At zero the local fields agree by tame uniqueness. A connected component of the normalized fibre product over the line is étale over both curves, giving the claimed source.
