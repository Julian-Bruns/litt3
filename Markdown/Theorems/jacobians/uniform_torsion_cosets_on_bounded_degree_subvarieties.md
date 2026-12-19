# Uniform torsion cosets on varying subvarieties of bounded degree

Fix a projective embedding of an abelian variety \(A\) over an algebraically closed field, a degree bound \(D\), and a finite set of primes \(S\), possibly including the characteristic. Let \(\Gamma=A[S^\infty]\) consist of geometric torsion points whose orders use only these primes. There is an integer \(c\) and a finite list of abelian subvarieties of \(A\), including zero, with the following property. For **every** reduced closed subvariety \(V\subseteq A\) of total degree at most \(D\), \(V\cap\Gamma\) is covered by at most \(c\) translates of members of the list. Each translate is **contained in \(V\)** and is based at a point of \(V\cap\Gamma\). Total degree sums the degrees of all irreducible components, including those of lower dimension. The dimension, field of definition and translation of \(V\) are unrestricted.

One can take **all maximal abelian translates in \(V\) meeting \(\Gamma\)**, even for \(S=\{p\}\) in characteristic \(p\). The same uniform count and directions work with \(\Gamma\) replaced by any translate of any subgroup of \(\Gamma\).

* If \(V\) contains no positive-dimensional abelian translate based in \(\Gamma\), then \(|V\cap\Gamma|\le c\). In particular this bounds the torsion intersection of every integral curve of bounded degree except elliptic translates.
* On any fixed subgroup \(P\simeq\mathbf Q_\ell/\mathbf Z_\ell\) of \(\Gamma\), a varying \(V\) either contains its Zariski closure or meets \(P\) in at most a fixed number of points. This also bounds the number of orders occurring in a proper intersection, even when the orders themselves are unbounded.

**Effectivity.** Given equations over finite fields, the uniform list and a bound \(c\) can be computed. For any one \(V\) the covering cosets themselves can be computed. This includes the maximal translates for \(S\) itself.

**Frobenius orbit lemma.** For \(A/\overline{\mathbf F}_p\), take a model over a finite field on which Frobenius fixes the geometric \(\ell\)-torsion at every \(\ell\in S\), and the four-torsion if \(2\in S\). Each moved point of \(\Gamma\) has, under some power of Frobenius, an orbit equal to the translate of a group of prime order in \(S\). One may prescribe any primary component moved by Frobenius. This applies to the étale geometric points at \(\ell=p\).

**General lemma.** The same finite list and uniform count exist for all inverse images of linear subspaces under one morphism \(A\to\mathbf P^N\), over any algebraically closed field and for any subgroup \(\Gamma\subseteq A(k)\) satisfying the following torsion-coset hypothesis on powers up to \(N+1\). For each fixed closed subset of such a power its \(\Gamma\)-tuples are covered by finitely many cosets of abelian subvarieties contained in the subset. A linear system containing all defining equations of the varying family suffices. No search through its Hilbert or Chow parameters is needed.

[Proof by taking the linear span of the actual points](../../Proofs/jacobians/uniform_torsion_cosets_on_bounded_degree_subvarieties.md).
