# Proof by formal power series and the ordinary Tate-linear theorem

## Conjugacy of formal multiplicative powers

Write \([b](t)=(1+t)^b-1\) for \(b\in\mathbf Z_p^\times\). Suppose a formal disc automorphism \(h\) conjugates \([u]\) to \([v]\), where \(u,v\) have infinite order. After the same finite power on both sides, the units belong to \(1+p\mathbf Z_p\). For \(b\ne1\) in that group the first degree of \([b](t)-t\) is \(p^{v_p(b-1)}\). This degree is invariant under formal conjugation, so the closures of the two cyclic groups are the same open subgroup of the standard \(1+p\mathbf Z_p\) action. Conjugation is continuous for the formal topology and induces \(b\mapsto b^a\) there for some \(a\in\mathbf Z_p^\times\).

Put \(F(t)=1+h(t)\). For all sufficiently large \(n\), use \(b=1+p^n\) and \(Q=p^n\) in the identity
\[
 F(t+(1+t)t^Q)=F(t)^{b^a}.
\]
The coefficient at \(t^Q\) after canceling \(F(t)\) gives \(F'(0)=\bar a F'(0)^Q\). Taking \(n\) through multiples of the finite field degree of \(F'(0)\) shows \(a\equiv1\pmod p\). Comparing the series in degrees below \(2Q\), then taking \(n\) arbitrarily large, gives
\[
 (1+t)F'(t)=d_0 F(t),\qquad d_0=F'(0)\in\mathbf F_p^\times.
\]
Thus \(F(t)=(1+t)^{d_0}F_1(t^p)\), using the integer digit \(d_0\) and the fact that a power series with zero derivative is a series in \(t^p\).

If \(a\ne1\), put \(e=v_p(a-1)\ge1\). After extracting \(j\) digits, write \(F(t)=(1+t)^{B_j}F_j(t^{p^j})\), with \(B_j\not\equiv0\pmod p\). The induced equation is
\[
 F_j([b](t))=F_j(t)^{b^a}(1+t)^{B_j(b^a-b)/p^j}.
\]
For \(j<e\), the last factor differs from one only in degree at least \(pQ\), and the same derivative comparison extracts the next digit \(F_j'(0)\in\mathbf F_p\). At \(j=e\), the coefficient at degree \(Q\) of the last factor is \(d_0\overline{(a-1)/p^e}\ne0\), because \(b^a-b\equiv (a-1)p^n\bmod p^{n+e+1}\) for large \(n\). The degree-\(Q\) comparison now gives \(F_e'(0)=F_e'(0)^Q+d_0\overline{(a-1)/p^e}\), impossible for \(n\) divisible by the field degree of \(F_e'(0)\). Hence \(a=1\). Repeated digit extraction with no error term gives \(F(t)=(1+t)^\beta\) with \(\beta\in\mathbf Z_p^\times\). In particular \(h\) commutes with every formal multiplicative power and \(u=v\). This proves the claimed finite-intersection alternative and the coordinate criterion, using that the torsion of \(\mathbf Z_p^\times\) has order \(p-1\).

## From a formal subtorus to special correspondences

The one-dimensional Serre–Tate deformation spaces used here are the multiplicative deformation tori of the ordinary rank-two Morita factors. They agree with the canonical formal subtori in the GSpin model, since imposing the quaternionic endomorphisms gives the same one-dimensional deformation problem. The GSpin description for a rational indefinite quaternion algebra \(D\) uses the trace-zero ternary space with even Clifford algebra \(D\). At a good prime \(p>2\) it admits the local self-dual lattice and hyperspecial model. Fine level may be taken by representable finite étale base change before forming the product. [Katz, Serre–Tate local moduli](https://web.math.princeton.edu/~nmk/old/serretatelocmod.pdf) · [Jiang, ordinary integral GSpin models](https://arxiv.org/abs/2308.06854)

On the open subset of \(C\) ordinary for all the maps, apply Jiang's mod-\(p\) Ax–Schanuel theorem to the joint map and the point \(c\). The smallest formal subtorus \(T\) containing the branch is an irreducible component of the formal germ of a special subvariety through which the joint map factors. This use of the theorem takes a smooth pointed source and hence allows several branches on the joint image. The special subvariety is a reduction of a characteristic-zero special subvariety of the same dimension as \(T\). [Jiang, Theorem 1.11 and Theorem 5.21](https://arxiv.org/abs/2308.06854)

All the projections are dominant. In characteristic zero, the adjoint group of a special subvariety with these dominant projections is a subdirect product of the simple adjoint quaternion groups. Algebraic Goursat partitions the factors into diagonal blocks. Each block contributes one complex dimension. Two factors in the same block have isomorphic rational adjoint forms, hence the same quaternion discriminant, and their special curve is a Hecke correspondence by the inner description of the adjoint isomorphism. The factors' levels affect the components and preserve this description.

In each block the projection of \(T\) to two coordinates is one-dimensional and contains the germ of both étale legs. The character relation of this formal subtorus is primitive over \(\mathbf Z_p\). Both coefficients must be units, because \(q_i-1\) and \(q_j-1\) both have order one on the source, and powering by a coefficient of valuation \(a\) multiplies the first order by \(p^a\). Thus the coordinates differ by an invertible formal power on each block. The product of these block subtori already has dimension equal to the number of blocks, which is \(\dim T\). Therefore it is \(T\), and there are no relations between blocks. In particular equality of two pulled-back power subgroups gives a same-block Hecke curve of which their given image correspondence is a reduction.

For the Bolza assertion use the [actual étale access to the two quaternionic stacks](../../Theorems/deformations/characteristic_five_collapse_of_shimura_curve_fourteen_into_bolza_class.md), passing to fine levels along the given maps. On the shared tower any two presentations can be compared on the finite join of their fields, with the pointed completed rings identified by étaleness. Applying the two-coordinate result there gives a unique discriminant for each present subgroup. A tower automorphism transports the finite fields and the formal coordinate together, preserving that discriminant.

## The arithmetic restriction on the centralizer

For a pointed tower automorphism \(h\) commuting with an infinite-order power, take the two actual finite étale maps from the join of the level field and its translate. Both send the chosen branch to \(x\). The formal calculation makes the branch a power graph, so the two-coordinate result places it on the reduction of a Hecke curve with its quaternion-linear isogeny.

The characteristic-zero Hecke isogeny specializes on that relation. One may take the closure of its finite-degree isogeny diagram in the space of finite locally free subgroups of the source abelian scheme. This space is proper for the given subgroup order by the subgroup condition on the finite flat Hilbert scheme of the torsion group scheme. Equivalently, on traits through the closure, extension of homomorphisms of abelian schemes gives the specialization. It gives an isogeny on the chosen ordinary branch after a finite extension of its completed function field. The special fiber of that isogeny is quaternion-linear from \(A_x\) to \(A_x\). Its class \(\alpha\) lies in the imaginary quadratic commutant, split at \(p\). On the ordinary Morita factor its two scalar actions are the images of \(\alpha\) at the two primes over \(p\). The condition for lifting this isogeny is the Serre–Tate relation \(q_2^{\alpha_{\rm et}}=q_1^{\alpha_{\rm mult}}\), after clearing denominators if needed. Since \(q_2=q_1^a\) and formal powering in the parameter \(q_1-1\) is faithful, \(a=\alpha_{\rm mult}/\alpha_{\rm et}\). The equality holds already on the original formal branch because pullback to the finite extension is injective.
