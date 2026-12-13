# Detecting supersingular factors by one trace

Let a finite abelian group act over \(\mathbf F_{q^2}\) on an abelian variety, where \(q\) is a power of \(p\). Suppose a character \(\chi\) of order \(m\) occurs with multiplicity two in first étale cohomology. Assume some power of \(p\) acts by inversion modulo \(m\). Then its Frobenius trace \(s_\chi\) determines whether the character space contributes to a geometric supersingular factor:
\[
    \text{one eigenvalue is }q\text{ times a root of unity}
    \quad\Longleftrightarrow\quad
    s_\chi\in q\mathbf Z[\zeta_m]
    \quad\Longleftrightarrow\quad
    \text{both are}.
\]
This applies in particular to the Jacobian of a curve with the given action.

## Four rational branch points

Let \(q=p^n\) with \(p\) odd, \(n\ge2\) and \(\ell=(q+1)/2\) prime. Take a cyclic Kummer curve \(v^\ell=f(u)\) over \(\mathbf F_p\) with exactly four branch points, all rational. Place one at infinity and remove zeros and poles away from the branch set by changing the Kummer generator.

The Jacobian has a supersingular factor over the algebraic closure exactly when the curve is maximal over \(\mathbf F_{q^2}\). Equivalently \(f\) takes an \(\ell\)-th power value at exactly \(4q-6\) nonbranch inputs in that field.

[Proof](../../../Proofs/jacobians/isogeny_sieves/two_dimensional_character_traces_detect_supersingular_factors.md)
