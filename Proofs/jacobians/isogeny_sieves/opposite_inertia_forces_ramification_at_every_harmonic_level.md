# Primitive characters at composite harmonic orders

Put \(q=5^n\) and \(h=(q+1)/2\). The harmonic change of coordinate \(z\mapsto(z-1)/(z+1)\) exchanges the two opposite pairs if needed. After taking a unit power of the Kummer generator, a curve with four nonzero inertia exponents and a unit exponent on one pair has the equation
\[
v^h=z^b(z-1)^a(z+1)^{h-a},\qquad a=1,\quad 0<b<h.
\]
Here a constant coefficient over \(\mathbf F_5\) can be absorbed into the generator since \(h\) is odd. Over the algebraic closure the same normal form defines a model over \(\mathbf F_5\).

For a unit \(j\bmod h\) in \(1,\ldots,h-1\), a basis of the regular differentials of weight \(v^{-j}\) is
\[
 v^{-j}z^{\lfloor jb/h\rfloor}(z-1)^{\lfloor ja/h\rfloor}
         (z+1)^{\lfloor j(h-a)/h\rfloor}\,dz .
\]
These are the smallest allowed exponents at the three finite marks. At infinity the order is \(jb-h\lfloor jb/h\rfloor-1<h\), leaving no room for another polynomial factor.

For each \(j'\) on the orbit of \(1\) under multiplication by five, the arrow from \(5j'\) to \(j'\) on the one-dimensional eigenspaces is zero precisely when
\[
[z^{4-s}](z-1)^t(z+1)^{4-t}=0,\qquad
t=\lfloor5\{j'a/h\}\rfloor,\quad s=\lfloor5\{j'b/h\}\rfloor .
\]
To see this, remove fifth powers from the displayed form of weight \(5j'\). What remains is \(z^s(z-1)^t(z+1)^{4-t}\,dz\). Its degree is at most eight, so only the degree-four coefficient enters Cartier.

If \(b\equiv4\bmod5\), double both exponents modulo \(h\). This is a unit scaling and gives \(a=2\) and \(b\equiv3\) or \(0\bmod5\), since \(h\equiv3\bmod5\). Thus \(a\in\{1,2\}\) and \(b\not\equiv4\bmod5\). The digits \(t\) along \(1,5,\ldots,5^{n-1}\) are the base-five digits of \(2a-1\), padded to length \(n\), since \(q a/h=2a-a/h\). The next \(n\) digits complement them to four because \(q\equiv-1\bmod h\). The same description holds for \(s\) with \(2b-1\). Hence \(t=0,4\) except at the two units-digit positions, where \(t\) is odd and \(s\ne2\). For \(t=0,4\) all coefficients in the displayed degree-four polynomial are nonzero. For \(t=1,3\) only its middle coefficient vanishes. The entire primitive cycle is invertible.

Over \(\mathbf F_{q^2}\) the deck group is constant. The exact-order-\(h\) characters are Galois conjugate, and each has \(H^1\)-dimension two. Since \(q\equiv-1\bmod h\), the [two-dimensional inversion test](../../../Theorems/jacobians/isogeny_sieves/two_dimensional_character_traces_detect_supersingular_factors.md) forces both eigenvalues of any summand with one supersingular eigenvalue to be \(q\) times roots of unity. By conjugacy the entire rational exact-order-\(h\) part would then be supersingular. Its invertible Cartier cycle precludes this. The rational character projector has denominator prime to five, so its projected differentials are the differentials of the corresponding abelian summand up to a prime-to-five isogeny.

## Both legs from the specified source

The full source \(Z_{h,h}\) is the smooth normalization of the compositum
\[
w^h=z,\qquad v^h=\frac{z-1}{z+1}.
\]
The classes are independent by their valuations at \(0\) and \(1\). The group is \(\mu_h^2\), with the \(w\)-factor as inertia at \(0,\infty\) and the \(v\)-factor as inertia at \(1,-1\). The subgroup fixing \(x=wv\) meets both inertia groups trivially. Its quotient is \(O_h\) since \(x^h=z(z-1)/(z+1)\) is equivalent to the claimed equation via \(z=2(y-x^h-3)-1\). This proves connectedness and étaleness of the degree-\(h\) first leg and of the intermediate first legs obtained by adjoining \(w^{h/d}\).

The first endpoint \(O_h\) is in the class of \(R_q\) by the [ordinary companion construction](../../../Theorems/quotient_geometry/tame_covers/ordinary_hyperelliptic_companions_and_minimal_four_point_atlases.md). The hyperelliptic branch sets for \(R_q\) and \(y^2=x^{2h}-1\) are identified by \(x\mapsto(x-\lambda)/(x-\lambda^q)\) for \(\lambda\in\mathbf F_{q^2}\setminus\mathbf F_q\), sending \(\mathbf P^1(\mathbf F_q)\) onto \(\mu_{q+1}\).

At any of the four marks, a deck character primitive on inertia has a unit exponent on that pair and exact order \(h\). If its exponent on the other pair vanishes, its cyclic quotient is rational. Otherwise the proof above excludes supersingular eigenvalues. The primitive summand for either inertia group therefore contains no supersingular factor. The [leading differential coefficient criterion](../../../Theorems/jacobians/isogeny_sieves/tame_inertia_selects_jacobian_factors_for_separating_maps.md) now gives \(\gcd(h,\delta+1)>1\) for every separating map with supersingular target Jacobian. On each intermediate \(Z_{h,d}\), pull the proposed map back along the étale projection \(Z_{h,h}\to Z_{h,d}\); this preserves its different exponent at every lift. This tests an actual second map from the very same source as the prescribed first map.

[Statement](../../../Theorems/jacobians/isogeny_sieves/opposite_inertia_forces_ramification_at_every_harmonic_level.md)
