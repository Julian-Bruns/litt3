# From one matched divisor to a lifting test

[Statement](../../Theorems/actions/witt_two_liftable_coreless_spans_have_one_clump_and_no_tangent.md). Use \(W_b\) for the [compatible cohomology classes](first_frobenius_instability_bounds_deformations_of_coreless_spans.md) of \(T^b\). By the [Cartier extension calculation](one_cartier_defect_on_the_joint_trace_kernel_of_a_clumpless_span.md#the-lifting-class), a simultaneous lift gives a pair \(\delta\in W_p\) outside the Frobenius image on either endpoint. Conversely a pair mapping to the Cartier class gives a simultaneous lift.

## Necessity

Apply first instability to \(\delta\). It forces the unique clump. Write \(m-1\) for the first unstable step, \(q=p^m\), and \(nS_Z\) for the pole divisor of the normalized splitting. For \(m>1\) the [first instability argument](first_frobenius_instability_bounds_deformations_of_coreless_spans.md#the-first-instability-produces-a-matched-divisor) gives exactly the displayed conditions and tensor. For \(m=1\) the splitting is a rational point of the Frobenius lifting torsor. Use its divided differential in place of its derivative. It is matched by formal étaleness and nonzero since twisted Cartier sends it to \(1\). Against a regular local lift it changes by the derivative of the polar correction. Thus the same pole bound \(n+1\) and the same degree argument apply, giving all three cases. In each case the principal parts of the splitting agree on \(C\). Their boundary is \(F^{(m-1)*}\delta\) up to sign.

Now assume the stated divisor data. Rescale the tensors to agree on \(C\). For \(n<p\), the terms of orders \(2,\ldots,n+1\) determine matched polar primitives of orders at most \(n\) by the diagonal entries \(-1,\ldots,-n\) of differentiation in horizontal frames. This is intrinsic modulo simple poles. Their boundary pair \(\beta\in W_q\) is nonzero by negativity of \(T^q(nS)\).

## Higher Frobenius powers

Let \(m>1\), so \(n=1\) and \(s=|S_X|=(q-1)(g(X)-1)\). First instability gives \(\dim W_q\le1\) since the already unstable classes have at most simple poles and no later instability is possible at this size. Thus \(\beta\) spans it. A lift forces the stated nonmembership by Frobenius injectivity. A nonzero tangent forces membership, since pulling the tangent back \(m\) times also spans \(W_q\).

It remains to show that zero tangent suffices. For \(1\le b<q\), already unstable classes are impossible since \(s\ge b(g(X)-1)\). Any nonzero \(W_b\) must therefore have \(bp^e=q\) for some \(e\ge1\), again by the size formula. For \(d=p^{m-1},p^{m-2},\ldots,p\) this rules out every \(W_b\) with \(pd-p<b<pd\). The [finite range criterion](one_cartier_defect_on_the_joint_trace_kernel_of_a_clumpless_span.md) descends the nonzero class successively to \(W_p\). Finally \(W_1=0\) by assumption and \(W_2,\ldots,W_{p-1}\) vanish by the same size test when in range. The criterion at \(d=1\) gives the lift.

## The first power

Let \(m=1\). Twisted Cartier gives a common rational function, hence a constant by corelessness. The principal part of \(\alpha\) is therefore locally exact, since all terms of pole order \(1\bmod p\) vanish. Suppose for now that matched polar primitives of order \(n\) exist. This is automatic for \(n<p\). Subtracting their derivatives from \(\alpha\) gives regular local sections of \(F_*\omega\otimes T\) lifting this constant. On overlaps their differences show that the image of \(\beta\) in \(H^1(B^1\otimes T)\) is the boundary of the constant, up to sign.

For a nonzero constant, rescale to get a simultaneous lift. For zero, exactness gives \(\beta=F^*v\) on each endpoint. The two classes \(v\) agree on \(C\) by Frobenius injectivity, yielding a tangent. Conversely any tangent outside the already unstable part has to destabilize at exponent one by the size formula. Its matched derivative is proportional to \(\alpha\) and is killed by Cartier. Thus in the lift case all tangents are already unstable. By the principal-part bound none exist unless \(q=2,\ j>1\).

## The extra jet condition in characteristic two

Here \(n=2j-1\). At one mark take the group of return substitutions modulo \(t^{n+1}\). It is finite since the finite graph of identifications uses finitely many jet coefficients in \(\overline{\mathbf F}_2\). The graph is connected by clump uniqueness. A fixed polar primitive at one mark transports to a matched pair. If the group has odd order, average a local primitive to obtain one, since the prescribed polar derivative is invariant.

Conversely, an invariant primitive can be written \(t^{-n}(\partial_t)^2\) modulo regular terms in a suitable parameter. Indeed after retaining its leading scalar one adjusts the successive coefficients by \(t\mapsto t(1+c t^i)\), \(1\le i<n\). The factor from the squared derivative has no term of degree \(i\), and the polar factor changes that coefficient by \(-nc\). In this parameter a preserving substitution has linear coefficient \(\lambda\) with \(\lambda^{n+2}=1\), and by the same triangular calculation has no higher term through degree \(n\). This proves necessity and \(d\mid n+2\).

In the lift case the remaining tangents are precisely the matched vector-field parts of orders at most \(j-1\). The invariant monomials \(t^{-i}\partial_t\) are those with \(d\mid i+1\), as claimed.

## Completed rings

The marked formal deformation space of the diagram is the fibre product of the endpoint deformation spaces over the source deformation space. The maps of deformation spaces are induced by unique étale lifting over nilpotent thickenings. Hyperbolicity gives zero infinitesimal automorphisms, so the common source identification extending its marking is unique if it exists. These smooth projective curve deformation spaces have complete Noetherian local rings over \(W(k)\), hence the marked diagram does too. If the relative tangent space is zero, the map from \(W(k)\) onto its ring is surjective by completeness and Nakayama's lemma. It is then \(W(k)\) or \(W(k)/(p^l)\), giving uniqueness over every Witt length. In the clumpless case the tangent theorem gives zero tangent, and the clump necessity excludes \(W_2\). The ring is therefore \(k\).

Given any common cover with Bolza, the [clumpless construction](../../Theorems/partners/clumpless_correspondences_throughout_the_bolza_common_cover_class.md) gives infinitely many jointly minimal clumpless common covers between the same endpoints. They are coreless and hence have ring \(k\). The reverse implication uses the two maps of the stated witness itself.
