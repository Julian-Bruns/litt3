# The two permutation representations of the wild quotient

[Statement](../../Theorems/quotient_geometry/two_elliptic_maps_with_two_double_fibres_and_the_same_differential.md). Choose any elliptic double \(Y\to E\) branched at \(P,Q\), using a square root of \(\mathcal O(P+Q)\). Its genus is two. Pulling it back by both maps and taking a common connected component after normalization gives an étale level over \(T\) with two étale maps to \(Y\). The invariant differential on \(E\) pulls to a regular form on \(Y\) with two simple zeros. The two maps agree after composing with its [full preserving quotient](matching_a_reduced_canonical_divisor_on_genus_two_curves.md). That quotient factors through \(E\) since the deck involution preserves the form. If the coarse quotient were elliptic, a nonzero isogeny would kill \(a-b\), which is impossible. The genus-two classification therefore gives exactly the two branch configurations in the statement.

## Two elliptic quotients of one curve

Write \(C:v^3=u^5-u\) with its [\(A_5\) action](local_actions/one_mark_wild_roquette_cores_reduce_to_the_genus_four_a5_atlas.md). Use its five-letter action. For each letter \(i\) let \(l_i:C\to E_1\) be the quotient by its \(A_4\) stabilizer. For each two-element subset \(I\) let \(h_I:C\to E_2\) be the quotient by its \(S_3\) stabilizer. Choose each family by translating one map by the group, so the labels are permuted without changing target coordinates.

Both targets are supersingular elliptic curves. Each involution fixes two points and all stabilizers on \(C\) in these subgroups are trivial or of order two. Thus \(l_i\) has one double fibre and \(h_I\) has two. The quotient by a \(C_3\) is [Bolza](../cartier_and_spin/reciprocal_local_primitives_recognize_roquette_and_hermitian_covers.md#the-common-model-at-infinity), giving intermediate maps of degrees four and two respectively. The two marks on \(E_2\) have difference fixed by the order-three rotation, by the elliptic-double calculation in the genus-two classification.

If the branch difference has order three, identify our marked curve with \(E_2\). If it has order two, quotient by its translation, obtaining a degree-two isogeny \(\eta:E\to E_1\) after identifying the once-marked targets. The latter identification exists since supersingularity is preserved by isogeny. In both cases the two resulting maps from \(T\) agree after passage to \(C/A_5\). Indeed the indicated maps from the marked elliptic curve to the rational quotient have degree ten, and preserve the differential up to a common scalar. Composed with \(Y\to E\) they give degree-twenty atlases, hence the full preserving quotient. The two maps before this last passage are distinct, since \(a-b\) is nonconstant.

Thus the pair factors through the normalized joint image of two different label maps. Over a general point of \(C/A_5\) this just says that every pair lies in a single orbit of ordered pairs of cosets. The normalization is \(C\) modulo the intersection of the two stabilizers. All degree comparisons below are on these actual curves.

## Degrees of differences

On Jacobians \(l_{i*}l_i^*=[12]\) and the off-diagonal \(l_{i*}l_j^*\) are all equal by double transitivity. The sum of the five maps is constant since it factors through a rational curve. Hence the off-diagonal endomorphism is \([-3]\). In particular
\[
          \deg\left(\sum c_i l_i\right)
             =15\sum c_i^2-3\left(\sum c_i\right)^2
\]
for integer coefficients and nonconstant sum, by composing the induced homomorphism with its dual.

The sum \(l_i+l_j\) has degree 18 and factors through \(h_{\{i,j\}}\) of degree six. The resulting map \(E_2\to E_1\) is the same for every pair and has degree three. Therefore the difference of two \(h\)'s has degree ten for meeting pairs and twenty for disjoint pairs. The ratios to six are as stated. A difference of two \(l\)'s has degree thirty, giving the ratio \(30/12\), unchanged by applying \(\eta\) to both original maps. The differences on \(C\) have zero derivative, since translates pull the same differential back from the common rational quotient. Their degrees are divisible by five only once. All base changes on the normalized joint images are separable, giving the asserted inseparable degree. Using \(C\) itself gives both ratios in the first row.

## The two-torsion case

Two different letter stabilizers intersect in \(C_3\). Thus the pair \((\eta a,\eta b)\) gives a map \(T\to B=C/C_3\) of degree \(N/2\), étale by matching the full branch profile over \(E_1\). Write \(L_i,L_j:B\to E_1\) for the two degree-four maps. Then
\[
                   L_{i*}L_j^*=[-1],\qquad L_{i*}L_i^*=[4]
\]
by passing down the degree-three quotient. For the nonzero two-torsion class of \(\eta\), the two pullbacks to \(B\) are independent, as applying either norm shows. Both die on \(T\). The simultaneous pullback \(H\to B\) is therefore a connected étale Klein four cover and \(T\to H\) has degree \(N/8\). The two maps of \(H\) to \(E\) realize the remaining ratio.

Finally translate so \(P=0\) and the common mark of \(E_1\) is zero. Under the extra symmetry the involution descends to \(B\) by \((L_i,L_j)\mapsto(-L_j,-L_i)\). It is nontrivial since \(L_i+L_j\) is nonconstant. It has a fixed point by Hurwitz in genus two. Over any fixed point, a choice of first lift \(u\) and second lift \(Q-u\) gives a fixed point of the induced involution on \(H\). The free involution on \(T\) acts without fixed points on that étale fibre. Hence \(N/8\) is even.
