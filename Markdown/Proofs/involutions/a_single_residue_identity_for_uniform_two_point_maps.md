# Proof via a primitive with prescribed values

[Statement](../../Theorems/involutions/a_single_residue_identity_for_uniform_two_point_maps.md). The line identities in every row are
\[
        K M^q=S^{q-2},\qquad S K=M^e.
\]
In particular \(K(M/S)^q=S^{-2}\). The two simple parts in the statement are \(1/(s'(P)s)\) and \(\lambda_P/s\), interpreting the former using \(K(M/S)^q=S^{-2}\). Equivalently a simple principal part for a line \(N\) has coefficient in \(N_P/K_P\). Both descriptions verify independence of frames. Serre duality and the residue formula for Cartier give the functional version.

## Jet interpolation is exact here

The identity is precisely the condition for a global \(U\in H^0(M^q)\) with local expansions
\[
                U=\lambda_P^q-c_P^{q-2} z^{q-1}+O(z^q).
\]
Indeed divide by \(s^q\) and use the principal-parts exact sequence. Necessarily
\[
                              dU=s^{q-2}.
\]
The two sections of \(K M^q\) agree modulo the \((q-1)\)-st power of the ideal of \(D\), forcing equality by degree. Conversely this derivative identity and the values give the required jets, since \(q=p\) in odd characteristic. For \(q=4\) one must impose the vanishing quadratic term as well.

The left class cannot vanish since \((M/S)^q(D)=K^{-1}S^{-1}\) is negative. Pullback is injective on cohomology of the negative line \((M/S)^q\), by uniqueness of splittings and Galois descent. Without the root constraint on \(\lambda_P\), the constructions cited in the statement give these jets. Indeed in characteristic two use the quadratic differential and its derivative. In odd characteristic \(dU\) there is a nonzero constant times \(s^{p-2}\), and a constant rescaling normalizes it. Use the unique \(q\)-th roots of the resulting values.

## Recovering the two-point maps

In characteristic two the jets are precisely those of the [quadratic differential test](one_quadratic_differential_recognizes_a_fixed_genus_two_target_in_characteristic_two.md) since \(c_P=\lambda_P^5\) and the parameter in that test is \(\lambda_P^2\). The associated two-point map is \(U^3/(dU)^2\). For the [least realizing degree](../../Theorems/involutions/one_quadratic_differential_recognizes_a_fixed_genus_two_target_in_characteristic_two.md#exact-degree-before-changing-the-source) the class \(R\) is thus the sum of the parts \(1/(\lambda_P^2z)\).

In the odd rows put \(\alpha,\beta\) as in the [two-point construction](../pencils/two_point_maps_with_uniform_indices_on_every_etale_tower.md). Thus
\[
        S=K^\alpha,\quad M=K^\beta,\quad
        \alpha(p-2)-p\beta=1,\quad e=(\alpha+1)/\beta .
\]
Take \(J=U^\alpha/s^{p\beta}\). The derivative identity and unit values give exactly the required ramification. Write \(u_0=U(P)\). For the local coefficients \(A,C\) of \(J^{1/\beta}\) in orders \(-p,-1\), the same expansion as in that construction gives
\[
            -A/C^p=(\alpha/\beta)^{-p} c_P^p u_0^{-e}.
\]
This is constant by the root condition, so the two-point criterion gives the actual common étale source.

Conversely take a uniform map with the given indices and completed extensions on \(X\). Let \(E,D\) be its reduced zero and pole divisors. We have
\[
          \operatorname{div}J=\alpha E-p\beta D,\qquad
          \operatorname{div}(dJ/J)=(p-2)D-E .
\]
The second identity uses the different exponent \(p\beta+p-2\). Eliminating \(E,D\) gives \(\mathcal O(D)=K^\alpha,\ \mathcal O(E)=K^{p\beta}\). Choose \(s,U\) with these divisors. Then \(J\) is a constant times \(U^\alpha/s^{p\beta}\), and \(dU\) has divisor \((p-2)D\). Normalize \(dU=s^{p-2}\). Uniformity gives a common nonzero value of \(c_P^p u_0^{-e}\). Replacing \((s,U)\) by \((t s,t^{p-2}U)\) multiplies it by \(t^{p-(p-2)e}\), of nonzero exponent. Make the common value one. The roots \(\lambda_P=u_0^{1/p}\) now satisfy the test. In particular the pullback of the fixed target's map to any common étale source yields the required sections.
