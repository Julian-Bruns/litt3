# Proof by generating a subbundle from the constant term

[Statement](../../Theorems/actions/simple_bundles_on_clumpless_spans_from_the_minimum_frobenius_slope.md). The [quotient and adjoint argument](simple_compatible_bundles_on_jet_dense_etale_spans.md#a-quotient-and-its-adjoint-map) works for a clumpless span in every characteristic. In particular ranks of compatible morphisms are constant and Harder–Narasimhan flags are compatible. This gives semistability for simple objects. We supply the steps which now use the smaller jet groups.

## The monomial space

Use the [canonical reduction and algebra frames](clumpless_jet_orbits_and_compatible_frobenius_roots_of_the_canonical_line.md#algebra-frames-and-descent) at \(n=p^m-1\), \(m>0\), pulled back to the chosen level. Trivializing \(L^N=\omega^b\) on the disc by \(dz\) gives, up to scalar, the action
\[
 P(z)\longmapsto P(f(z))f'(z)^{b/N}.
\]
The [minimal derivative span](clumpless_jet_orbits_and_compatible_frobenius_roots_of_the_canonical_line.md#roots-and-the-first-derivative-coefficient) is monomial and is contained in every nonzero stable subspace, even with this scalar ambiguity. Thus it descends canonically.

The diagonal ideal filtration after Frobenius pullback has precisely the graded lines \(L\omega^i,\ i\in I\), by the calculation in frames centred at each point. Higher weights are subbundles. Thus this is the Harder–Narasimhan filtration. It persists under further Frobenius pullback and its lowest index is zero. This proves both slope formulas. Changing the root \(L\) costs only a cyclic étale cover. The reduction is independent of every frame choice by the [canonical quotient](clumpless_jet_orbits_and_compatible_frobenius_roots_of_the_canonical_line.md#canonical-quotient).

In these arguments one can also use an unreduced expression \(b/(p^m N)\), including \(p\mid b\). With \(c=\min(m,v_p(b))\), \(v_p(0)=\infty\), write \(L=F^{c*}L_0\), where \(L_0^N=\omega^{b/p^c}\). This follows by Bézout from the given root data since \(N\) is prime to \(p\). The construction is just the one for the reduced expression inside \(F_*^{m-c}L_0\hookrightarrow F_*^mL\). In frames the embedding uses the powers of \(z^{p^c}\). On these the action uses the substitution with coefficients raised to \(p^c\) and derivative exponent \((b/p^c)/N\). The group is correspondingly Frobenius twisted, with the same monomial indices before multiplication by \(p^c\). This also covers the case \(m=c\).

## Simplicity and stability of the constructed factor

Pull the span back on both ends to any connected finite étale levels carrying the lines. Such levels exist by taking cyclic covers to clear the degree denominator and using divisibility of the Jacobian. Keep **all components**. On each component we may further refine the source by a connected finite étale cover so the two lines are identified compatibly with their \(N\)-th powers, since the discrepancy is \(N\)-torsion. We get actual identifications of the two constructed subbundles.

With all components retained, the [Grassmannian argument](simple_compatible_bundles_on_jet_dense_etale_spans.md#why-the-fibre-subspace-is-constant) makes any compatible subbundle constant in the pulled-back reducing frames, with fibre stable under the full group scheme. Further source refinements lift all the same paths. Hence \(M\) is simple by the preceding minimality. For \(m=0\) this is immediate. This proves semistability throughout.

Here is why stability, even on further levels, follows. On each side choose an étale level maximizing the Jordan–Hölder length of \(M\), bounded by its rank. At and above these levels all stable factors stay stable under further étale pullback, by maximality. If needed, increase the levels once more to maximize the rank of the socle, the sum of all stable subbundles of the same slope. This sum is polystable since a stable summand meeting a previous sum nontrivially lies in it, by semistability. The socle now commutes with every further étale pullback by the two maxima. It is therefore compatible on all components of the refined span. By simplicity it is the entire bundle.

A direct sum decomposition of \(M\) is impossible. After Frobenius pullback the lowest Harder–Narasimhan piece is a single line, so all except one summand would map to zero under evaluation to \(L\). This contradicts the adjoint inclusion into \(F_*^m L\). Thus \(M\) is stable on these levels and every further étale pullback. Common refinements give stability on every étale level. This extends to finite separable pullbacks by [inertia descent](../sections/slopes_and_subbundles_of_frobenius_algebra_representations_are_universal.md#separable-descent-facts).

## Exhaustion

For simple \(E\) choose a strongly semistable compatible quotient \(Q\) of \(F^{j*}E\). As in the [adjoint argument](simple_compatible_bundles_on_jet_dense_etale_spans.md#a-quotient-and-its-adjoint-map), increasing \(j\) if necessary, on connected étale levels one has \(Q=L^{\oplus r}\) with \(L^N=\omega^b,\ p\nmid N\). The adjoint map \(E\to F_*^j Q\) is injective by simplicity. For strongly semistable \(E\) take instead \(Q=F^{j*}E\), which gives injectivity directly.

By the same [Grassmannian argument](simple_compatible_bundles_on_jet_dense_etale_spans.md#why-the-fibre-subspace-is-constant) the image is constant in the reducing frames on each level. The subspace contains all constant vectors by evaluation onto \(Q\) and scaling. Thus it contains all \(r\) copies of the subbundle constructed above for \(\alpha=b/(p^j N)\). These copies descend together to the original span since their construction commutes with the line identifications and constant matrices. Simplicity forces equality. For strongly semistable \(E\) the available rank is only \(r\), so the same equality holds and the constructed factor has rank one. A factor of rank one is strongly semistable, while any larger one has at least two different Frobenius slopes. In degree zero a rank-one factor here is killed by an étale cover since its \(N\)-th power is trivial.

## Computing the exponents

Use the reduced fraction with \(m>0\). The derivative criterion in the [orbit theorem](clumpless_jet_orbits_and_compatible_frobenius_roots_of_the_canonical_line.md#roots-and-the-first-derivative-coefficient) proves the rank-one assertion in all characteristics, since \(\lambda\) is a unit modulo \(p\).

For \(h>0\) outside the stated exception, the [smallest-subspace calculation](clumpless_jet_orbits_and_compatible_frobenius_roots_of_the_canonical_line.md#the-smallest-compatible-subbundle) with exponent \(b/N\) gives precisely the multiples of \(p^s\), where \(s=\min(m,h)\). To identify the bundle, choose \(u,v\) with \(Nu+p^s v=1\). Then \(L_s=A_s^{bu}(L^{(s)})^v\) has the required two powers, where \(L^{(s)}\) denotes the scalar twist. Thus the unit of adjunction gives
\[
 F_*^{m-s} L_s\hookrightarrow F_*^m L.
\]
It is a subbundle, locally by the inclusion of powers of \(z^{p^s}\) in a pulled-back trivialization. The construction respects all line identifications on the refined span. Its fibres in the reducing frames are therefore stable by the Grassmannian argument. They contain the smallest stable subspace, and have the same dimension \(p^{m-s}\), proving equality. The slope formula follows by summing the exponents. For \(m=0\) the formulas hold directly.

Now suppose \(p\) odd and \(h=0\). For full jet groups use the [derivative calculation](simple_compatible_bundles_on_jet_dense_etale_spans.md#the-subspace-generated-by-the-constants), valid also at \(p=3\). In the last case work in [projective charts](the_first_free_jet_determines_all_orbit_closures_without_an_affine_connection.md#all-higher-coefficients), writing \(q=p^e\). The derivative factor is a unit series in \(z^q\) times \((1+D(z^q)z)^{-2\lambda}\). The binomial theorem in characteristic \(p\) gives precisely the digit upper bounds, by reducing the exponent modulo \(p^m\) on principal units. Every \(z^{jq}\) in range belongs to the span, by acting successively with \(z(1+t z^q)\), whose derivative is \(1+t z^q\). The coefficient at the next multiple is \(\lambda t\). Finally \(z/(1-tz)\) acting on \(z^{jq}\) gives the stated digits in that block, since the additional exponent \(-jq\) does not change the low digits. This proves the table.
