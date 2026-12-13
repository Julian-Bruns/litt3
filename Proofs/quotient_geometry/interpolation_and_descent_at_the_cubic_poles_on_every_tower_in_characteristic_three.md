# Interpolation and descent at the cubic poles on every tower in characteristic three

[Statement](../../Theorems/quotient_geometry/interpolation_and_descent_at_the_cubic_poles_on_every_tower_in_characteristic_three.md)

At a pole the different exponent is \(2(j_P+1)\), so \(df\) has order \(2j_P-4\) there and is nonvanishing elsewhere. This gives the formula for \(b\).

If \(P\) is missed, a descended Cartier-fixed differential is still Cartier-fixed on \(W\) by separability. Its order downstairs is at least \(-1\), giving order at least \(2j_P-1\) on \(Z\). This costs at least \(2(j_P-2)\) in the difference between \(2b\) and three times the number of distinct multiple zeros. Indeed a regular Cartier-fixed form cannot have order two. For a descended exact class the order modulo three is forced to be \(2(j_P+1)\equiv1\) when \(j_P\equiv1\bmod3\). If no point is missed all the local fields agree since the local degree is prime. Away from the poles the composite is already étale.

By [the projective parameter of an exact class](../cartier_and_spin/critical_value_interpolation_and_the_degree_spectrum_of_exact_forms_in_characteristic_three.md#testing-arbitrary-parameters), use \(df\) or \((f-u^3)df\). The former has remainder \(D\). For the latter, at a pole we need the order of \(f-u^3\) to be two modulo three. The first exponent of \(f\) not divisible by three is \(k_P+1\), itself two modulo three. Thus the jet is forced and the inequality there is equality. All zeros away from \(D\) would be simple since the derivative is \(df\). This excludes them for Tango. The only possible poles are exactly \(3V_u\). Taking degrees proves the bound and the characterization of equality.

Finally the logarithmic difference is
\[
                 \frac{(u-v)^3df}{(f-u^3)(f-v^3)} .
\]
Use \(\operatorname{div}(u-v)=\Gamma(u,v)-2D-V_u-V_v\) to obtain the stated divisor. The [pair correspondence](../cartier_and_spin/tango_pairs_and_five_term_relations_in_characteristic_three.md) gives the converse.
