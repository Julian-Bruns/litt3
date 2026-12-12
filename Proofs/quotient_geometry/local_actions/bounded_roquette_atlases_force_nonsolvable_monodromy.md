# Proof using linear Galois rigidity and bounded cofactors

Fix \(K\) and take \(Q=5^j\) with \(j\) even. The [linear recovery bound](../../../Theorems/quotient_geometry/low_degree_etale_levels_bound_the_number_of_roquette_fields.md) says that any intermediate atlas \(R_Q\to\mathcal T\) of degree \(d<Q/18\) is Galois on coarse fields. Its order divides \(|\operatorname{Aut}(R_Q)|=2Q(Q^2-1)\), which is coprime to \(a_Q\), so from \(d\mid ka_Q\) it follows that \(d\mid k\).

Suppose the full atlas has solvable monodromy. A maximal subgroup chain from the sheet stabilizer to the group gives an intermediate tower whose successive degrees are prime powers, using the regular elementary abelian minimal normal subgroup of each solvable primitive quotient. At the first step where the cumulative degree ceases to divide \(k\), let \(d_0\mid k\) be the preceding degree and \(\ell^e\) the step degree. Then \(\ell\mid a_Q\). Moreover
\[
Q/18\le d_0\ell^e\le k\ell^{v_\ell(a_Q)}.
\]
The second inequality follows by taking valuations, since \(d_0\mid k\) and \(d_0\ell^e\mid ka_Q\). Therefore the cofactor \(b=a_Q/\ell^{v_\ell(a_Q)}\) satisfies \(b\le9k\).

## The large prime power has exponent one

For each fixed \(b\le9K\) there are only finitely many even \(j\) with
\[
(5^{j/2})^2-3=2b\,z^t,\qquad z\ge2,\quad t\ge2.
\]
For \(t>2\) this is the finiteness corollary of Schinzel and Tijdeman for rational polynomials with two simple zeros, applied to \((x^2-3)/(2b)\). [Schinzel and Tijdeman, On the equation \(y^m=P(x)\)](https://matwbn.icm.edu.pl/ksiazki/aa/aa31/aa3129.pdf)

For \(t=2\), put \(x=5^{j/2}\). In \(\mathbf Q(\sqrt{2b})\), the two factors \(x\pm z\sqrt{2b}\) are algebraic integers with product \(3\). Dividing them by \(2x\) gives an \(S\)-unit solution of \(u+v=1\), where \(S\) consists of archimedean places and those above \(2,3,5\). There are finitely many such solutions. Each fixes \(z/x\), and then \(x^2-2bz^2=3\) fixes \(x\). [The \(S\)-unit equation theorem](https://www.cambridge.org/core/books/abs/applications-of-diophantine-approximation-to-integral-points-and-transcendence/schmidts-subspace-theorem-and-sunit-equations/16E30B62EABA9541ABF27D13BE9BE71B)

Thus for all sufficiently large even \(j\) the selected \(\ell\) has valuation one in \(a_Q\). It is at least \(a_Q/(9K)\), so it exceeds \(k\) for sufficiently large \(Q\). In particular \(\ell\nmid k\) and \(e=1\). This prime-degree step follows a first degree \(d_0\le k\). The [large prime step exclusion](../../../Theorems/quotient_geometry/local_actions/large_prime_steps_force_nonsolvable_roquette_monodromy.md) now forbids solvable monodromy of the step, using \(Q>36kd_0\). This holds uniformly over \(k\le K\) once \(Q\) is large. It contradicts solvability of the full atlas.

For the cored application take \(K=42000\) in the [coprime normalized core bound](../../../Theorems/quotient_geometry/coprime_roquette_defects_bound_cored_span_degrees.md).
