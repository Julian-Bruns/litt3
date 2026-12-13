# Proof by affine independence with multiplicities

[Statement](../../Theorems/bolza/irreducible_phase_cyclotomy_controls_multiplicities_modulo_p.md). Let \(\zeta\) be a primitive \(\ell\)-th root of unity. By the Frobenius order, its minimal polynomial over \(\mathbf F_p\) is \(1+X+\cdots+X^{\ell-1}\). Any polynomial of degree at most \(\ell-1\) vanishing at \(\zeta\) and at \(1\) is zero since \(p\nmid\ell\).

Take the polynomial whose coefficient at \(X^i\) is the multiplicity of \(\zeta^i\). For \(p\mid n\) it vanishes at both points by [trace vanishing](one_marked_roquette_fibre_and_the_monodromy_of_the_ordinate.md). For \(p\nmid n\) and \(Y\) not pointed isomorphic to \(R_q\), the mean phase is a root \(\zeta^j\) by the same theorem. Subtract \(n X^j\) to get the same two vanishings. This proves both multiplicity assertions.

With all multiplicities less than \(p\) only one phase can occur, since the total is positive. Transitivity then gives equality of the phases of all conjugates at every lift of the marked point. Hence all conjugates agree. The nonisomorphism application follows from [hyperelliptic recovery](../partners/hyperelliptic_etale_covers_recover_their_roquette_endpoint.md) using the identity and the smaller Roquette map on the same curve.

For \(p=5\) and exponent fourteen, \(\ell=6103515623\). Then \(\ell-1=2\cdot1033\cdot1439\cdot2053\), a product of primes. The residue of \(5^{\ell-1}\) modulo \(\ell\) is one. The residues of \(5^{(\ell-1)/r}\) for \(r=2,1033,1439,2053\), respectively, are \(6103515622,2594582914,2004523732,3187046089\). The order is therefore \(\ell-1\), which also certifies primality.
