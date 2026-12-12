# Proof by stabilizing the components of division covers

[Statement](../../../Theorems/jacobians/torsion/prescribing_primary_components_on_subvarieties_of_abelian_varieties.md). The case of avoiding \(p\) on a subvariety generating by differences is the Anderson–Indik density theorem, as stated in [Yang, Proposition 2.3](https://www.kurims.kyoto-u.ac.jp/preprint/file/RIMS1844.pdf#page=6). We give the finite-set argument.

First suppose \(B=A,\ t=0\). Work on the smooth locus \(U\) of \(Z\), taking \(Z\) reduced. There are finitely many maps of smooth curves to \(U\) such that the induced homomorphism
\[
                       \Phi:\prod_i J(C_i)\longrightarrow A
\]
from the Jacobians of their smooth completions is surjective. Indeed fix a base point in \(U\). As long as the images generate a proper abelian subvariety, join the base point to a point outside its translate by an irreducible curve in \(U\), using Bertini through two points. Normalize and extend the map to \(A\) by properness. This increases the dimension of the generated subgroup. The case of a point with \(B=A\) is trivial.

Put \(N=\prod_{\ell\in S}\ell\). The numbers of geometric components of \([N^j]^{-1}U\) are bounded independently of \(j\). Factor the multiplication map as a radicial isogeny followed by an étale isogeny \(A'\to A\). The first does not affect the components. The second pulls back to a torsor under its finite abelian kernel. If the monodromy subgroup is \(H\), the number of components is the degree of \(A'/H\to A\), and \(U\to A\) lifts to \(A'/H\) since the quotient torsor is trivial. Thus \(\Phi\) factors through this isogeny. By complete reducibility, \(\Phi\) has a right inverse up to a fixed nonzero multiplication on \(A\). That multiplication therefore factors through the same isogeny, proving the bound.

Under multiplication by \(N\) the component maps are surjective on component sets. Indeed the étale pullbacks of the smooth \(U\) have disjoint irreducible components, and the radicial factors preserve the topology. Hence the numbers stabilize and subsequent component maps are bijective. Choose \(\mathbf F_Q\) defining the data and the components at stabilization, and containing the fields of definition of all geometric \(A[\ell]\) for \(\ell\in S\). Then all later reduced components are geometrically irreducible over this same field, by Frobenius equivariance.

Take \(j\) large enough to kill \(A(\mathbf F_Q)_S\) by \([N^j]\). For \(n\) prime to \(N\), the \(S\)-part of \(A(\mathbf F_{Q^n})\) is unchanged. For each indicated prime, Frobenius is trivial modulo \(\ell\) on the geometric Tate module, using the étale part at \(p\). Its action modulo every higher power has \(\ell\)-power order. Thus a point of \(\ell\)-power order fixed by the \(n\)-th iterate is fixed already. By Lang–Weil the chosen division cover has points over all sufficiently large such extensions, also after restricting to the inverse image of any prescribed nonempty open defined over the base field. For a smaller open one may first enlarge the field and then choose \(j\). The images under \([N^j]\) have the desired orders.

For general \(t\) translate by \(-t\). If the quotient condition holds, the new constant image in \(A/B\) has order prime to \(S\). It lifts to such a point of \(A\), by taking the prime-to-\(S\) part of any lift. Subtract this lift and apply the result inside \(B\). Necessity follows by projection.

For \(y\) enlarge \(S\) by the primes in its order and in \(m\), and prescribe \(x_S=y\) with the enlarged set. Take \(M\) equal to one modulo \(m\), the order of \(y\) and the original primes, and zero modulo the order of \(x-y\). For the last assertion enlarge the excluded set at each step by the primes already used.
