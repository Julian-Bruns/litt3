# Proof of limitations from characteristic zero and from cores

## Characteristic zero

For commensurable subgroups \(P,Q\) in an abstract group put
\[
 b(P,Q)=c(Q,L)-c(P,L),\qquad L\le P\cap Q
\]
where \(L\) has finite index in both and \(c(P,L)\) is the Jordan–Hölder sum of the permutation group on \(P/L\) minus that of a point stabilizer. Taking normal cores and telescoping as in the [composition proof](composition_factors_give_an_etale_commensurability_invariant.md) gives independence of \(L\), additivity across three groups, and simultaneous conjugacy invariance. Consequently \(g\mapsto b(P,gPg^{-1})\) is a homomorphism on the full commensurator with values in a torsion-free abelian group. It vanishes on \(P\).

### Uniformization

By descent to a finitely generated field and extension to \(\mathbf C\) it suffices to consider complex curves. Connected finite covers and their geometric permutation actions are unchanged under algebraically closed field extension, as can be checked on the Galois closure. Write \(X=\Gamma\backslash\mathfrak H\). Lifting both maps of a self-span to universal covers identifies the source group with a common finite-index subgroup of \(\Gamma\) and \(g\Gamma g^{-1}\) for some \(g\in\operatorname{PSL}_2(\mathbf R)\). The coset actions are the geometric monodromy actions. It suffices to kill the above homomorphism for \(P=\Gamma\).

For a nonarithmetic lattice the orientation-preserving commensurator contains \(\Gamma\) with finite index by [Margulis's criterion, Chapter 8, Theorem 3.1 and Lemma 3.2](https://flab.perso.math.cnrs.fr/preprints/HypGeom.pdf). This gives vanishing.

In the arithmetic case we can replace \(\Gamma\) by a commensurable subgroup without changing the homomorphism, by additivity and conjugacy invariance. Use the [quaternion description of arithmetic Fuchsian groups](https://www.math.fsu.edu/~hironaka/papers/IML.pdf), so \(\Gamma\) is the image of the norm-one group of an order \(\mathcal O\) in a quaternion algebra \(D/F\), split at the distinguished real place. Since the lattice is cocompact, \(D\) is a division algebra.

Inside \(\operatorname{PGL}_2(\mathbf R)\) the full commensurator is the projective image of \(D^\times\). Indeed conjugate orders have commensurable norm-one groups, by passing to a principal congruence subgroup of each contained in the other. Conversely a commensurating matrix conjugates finite-index subgroups into one another. Norm-one representatives differ on projectivization only by sign. Each such subgroup spans \(D\) over \(F\), since a proper division subalgebra containing \(F\) is commutative and the group is not virtually abelian. Thus conjugation preserves \(D\), and Skolem–Noether followed by the scalar centralizer of \(M_2(\mathbf R)\) gives the assertion.

Every projective element represented by \(x\in D^\times\) is a product of two involutions. Choose nonzero \(y\in D\) satisfying \(\operatorname{trd}(y)=\operatorname{trd}(xy)=0\), two linear equations in dimension four. Both \(y\) and \(xy\) are invertible with scalar square. The factorization \(x=(xy)y^{-1}\) works in the full group, even when the factors reverse orientation. Thus the homomorphism vanishes.

### Specialization

Pass to a strictly henselian valuation ring with algebraically closed residue field. For a finite étale leg of degree \(d\), take the finite étale scheme of ordered enumerations of all \(d\) sheets. It is the complement of the partial diagonals in the \(d\)-fold fibre power, open and closed. It is smooth proper over the valuation ring. The geometric connected components of its two fibres identify equivariantly for \(S_d\) by proper smooth base change in degree zero. The stabilizer of one component is the monodromy subgroup up to conjugacy, so both signed vectors specialize unchanged. The last assertions follow from componentwise additivity.

[Statement](../../../Theorems/quotient_geometry/local_actions/genus_two_cored_spans_miss_large_roquette_coordinates.md#characteristic-zero)

## The degree fifty quotient

The two marks must map to their respective types by injectivity of inertia. The index at infinity is \(1000/20=50\), so the coarse map is a polynomial. At zero its fibre consists of a simple zero and seven points of index seven. Thus after scaling it has the form \(f=tH(t)^7\) with \(H\) monic of degree seven, squarefree and nonzero at zero. Since \(f'=H^6(H+7tH')\) and there is no further finite ramification, \(H+7tH'\) is a nonzero constant. Hence
\[
 H=t^7+a t^2+b,\qquad b\ne0 .
\]

### Expanding from the smaller inertia

On the disc uniformizing the wild point of \(\mathcal U\), choose a parameter \(z\) and scale \(t\) so that
\[
 h=1/t=z^{20}(1-z^4)^{-4}+O(z^{40}).
\]
Indeed the tame intermediate parameter is a fourth root of \(h\). The cyclic five extension above it has break one, so its reduced Artin–Schreier equation has just a single simple pole. Scaling that parameter and taking \(1/z\) for the Artin–Schreier generator gives the formula. Target scaling keeps the polynomial monic.

The target parameter on this disc is
\[
 1/f=h^{50}(1+a h^5+b h^7)^{-7}
      =z^{1000}\left(1+\sum_{j\ge1}c_j z^j\right).
\]
Through \(j=149\) the only possible nonzero coefficients are
\[
 c_{100}=8-7a,\quad c_{120}=-28a,\quad
 c_{140}=-7b,\quad c_{144}=-196b,\quad c_{148}=-7\binom{29}2 b .
\]
Indeed the factors after removing the leading power use \((1-z^{100})^{-8}\), \(z^{100}(1-z^{20})^{-4}\), and \(z^{140}(1-z^4)^{-28}\). The \(O(z^{40})\) error contributes only beyond the required range.

### Comparing with the larger inertia

By [Hermitian local rigidity](hermitian_local_normality.md), in the model coordinate the target series has a leading term of order \(1000\) and the next two terms of orders \(1120,1144\). Through \(1149\) there are no others. Indeed the full order-24 diagonal action scales the model series, so the increments are multiples of 24. Our series agrees up to scalar with a substitution \(z\mapsto lz(1+\sum_{i\ge1}u_i z^i)\), \(l\ne0\).

The gap forces \(c_{100}=0\), hence \(a=4\), \(c_{120}=3\). Orders \(1145,1146,1147\) force \(u_1=u_2=u_3=0\) successively, since the first two powers contribute only at multiples of five. Order \(1148\) gives \(u_4=c_{148}/(4c_{144})=3\). At order \(1140\) the leading power contributes nothing and the second power gives
\[
 c_{140}=224\,c_{120}u_4^5=1.
\]
Thus \(b=2\).

### Realization

Take the Hermitian sextic \(S\) and \(A_7\subset\operatorname{PSU}_3(5)\) as in the [wild models](coprime_wild_roquette_cores_lie_in_the_bolza_class.md). The quotient by \(A_7\) has the first signature. For the second, the unitary group of order \(126000\) acts transitively on the 126 rational points over \(\mathbf F_{25}\), with stabilizer of order \(1000\) and the displayed filtration from the Hermitian model. An order-seven stabilizer occurs by the first signature. Hurwitz leaves exactly \(18+2\cdot126000-126\cdot1143=108000\) for that tame orbit, precisely \(126000(1-1/7)\). This forces a rational quotient and no further marks. The quotient map between the two stacks realizes the polynomial. Simplicity gives faithful action on the fifty cosets. Since the generic stabilizers are trivial the coarse and orbifold monodromy groups agree.

[Statement](../../../Theorems/quotient_geometry/local_actions/genus_two_cored_spans_miss_large_roquette_coordinates.md#the-degree-fifty-quotient)

## Permutation group bound

We have \(d\ge j\) and \(|P|\ge49!/2>42000^{13}\). Use the primitive group alternatives and minimum degrees in [Maróti, §2, steps 1–4](https://www.renyi.hu/~maroti/primitive.pdf). The degree excludes affine, product and twisted wreath types. The diagonal type has order less than \(d^{3+\log\log d}\). Thus \(P\) is almost simple with socle \(T\). By the solvability of outer automorphism groups, \(A_j\) is already a section of \(T\). In particular
\[
 47\mid |T|,\qquad |T|\ge49!/2.
\]
The sporadic and exceptional Lie types are excluded by the \(d^9\) bound in step 2 there, with the small Mathieu cases immediate.

For a classical socle write \(l\) for the natural dimension and \(s\) for the field parameter, so a unitary group uses the field of size \(s^2\). The minimum degrees in steps 2 and 4 give \(s^{l-2}\le d\), and \(s\le d\) in dimension two. The small exceptions listed there (\(\mathrm{PSU}_3(5)\), the five exceptional linear parameters and the small nonsimple or alternating cases) have orders below \(49!/2\). For \(\mathrm{PSp}_{2m}(2)\) use \(2^{m-1}(2^m-1)\ge2^{2m-2}\).

The order formulas give \(|T|\le 2s^{l^2}\), including the unitary case since \(\prod_{i\ge2}(1+s^{-i})<2\). For \(l\le11\) this is at most \(2\cdot42000^{121/9}<49!/2\), using \(l^2/(l-2)\le121/9\) for \(3\le l\le11\). Otherwise \(s=2,\ l\le17\). These groups are sections of \(\mathrm{GL}_{l}(4)\) or \(\mathrm{GL}_{l}(2)\). Neither order is divisible by 47, since 2 and 4 have order 23 modulo 47.

Finally \(T=A_h,\ h\ge j\), so \(P=A_h\) or \(S_h\). If its point stabilizer is primitive on the \(h\) letters, the Bochert estimate in step 3 gives \(|P|\le d^4\). An imprimitive stabilizer gives degree at least the number of partitions into equal blocks, which is at least \(2^{\lfloor(h+1)/2\rfloor}\) by the proof of Lemma 2.1 there. Both are impossible. An intransitive maximal subgroup is a subset stabilizer. Replace by the complement to get \(k\le h/2\), and use \(\binom{49}{4}>42000\).

[Statement](../../../Theorems/quotient_geometry/local_actions/genus_two_cored_spans_miss_large_roquette_coordinates.md#permutation-group-bound)

## Genus two cores

Let \(K\) be the pointwise stabilizer of the intersection field in the common maximal étale field. It is compact open and contains both endpoint deck groups \(U_X,U_Y\), as in the [composition proof](composition_factors_give_an_etale_commensurability_invariant.md). Writing \(c(K,U)\) for the signed permutation vector of \(K/U\), cancellation using a common open normal subgroup gives
\[
 \delta=c(K,U_X)-c(K,U_Y).
\]
In particular we need to analyze the two point stabilizers inside \(K\), without classifying the cover above their intersection.

### Degrees and primitive steps

For either \(U\), take a saturated chain of compact open subgroups from \(U\) to \(K\). For each intermediate \(V\), the index \([V:U]\) belongs to
\[
 \mathcal D=\{1,2,3,4,5,6,8,9,10,12,16,18,24,36,40,48,60,80,84,120,240,280,14000,42000\}.
\]
Indeed a normal open subgroup of \(K\) inside \(U\) presents the corresponding quotient stacks on a connected smooth level. Each \(V\) thus gives a representable finite étale atlas from the same genus-two endpoint. Apply the [full tame and wild list](genus_two_orbifold_bound_characteristic_five.md), including the identity. By telescoping, \(c(K,U)\) is a sum over primitive steps of degrees \(d\) in
\[
 \mathcal D'=\{a/b:a,b\in\mathcal D,\ b\mid a,\ a>b\}.
\]

### Large alternating factors

Let \(P\) be the primitive group at one step. If \(A_j\), \(j\ge49\), occurs in \(P\) or its point stabilizer then \(d\ge j\) by order. Every such candidate degree is composite and is not a perfect power. By the [large section lemma](#permutation-group-bound), \(P=A_h\) or \(S_h\) acting on \(k\)-subsets, \(h\ge j\) and \(k\le3\). If \(k\ge2\) then \(h\le290\) and none of these degrees occurs.

The sole step of degree fifty would have to go from the degree-280 to the degree-14000 orbicurve. The atlas list specifies both signatures uniquely. The [local expansion calculation](#the-degree-fifty-quotient) gives monodromy \(\mathrm{PSU}_3(5)\), too small. Here is the full arithmetic check.

```python
from math import comb
D = {1,2,3,4,5,6,8,9,10,12,16,18,20,24,36,40,48,60,80,84,120,240,280,14000,42000}
steps = {a//b for a in D for b in D if a>b and a%b==0}
large = {d for d in steps if d>=49}
assert all(any(d%i==0 for i in range(2,205) if i<d) for d in large)
assert not large & {t**r for t in range(2,205) for r in range(2,16)}
assert comb(291,2)>42000
assert not large & {comb(h,k) for h in range(49,291) for k in (2,3)}
assert {(a,b) for a in D for b in D if a==50*b} == {(14000,280)}
assert min(large-{50})==56
assert not (large-{50}) & {2*5**a+i for a in range(2,7) for i in (-1,0,1)}
```

Only natural actions in degrees at least 56 can contribute. Both \(A_d\) and \(S_d\) give the same difference \([A_d]-[A_{d-1}]\), since the extra signs cancel. The last check excludes the three neighboring degrees for every relevant power of five, as \(2\cdot5^7-1>42000\). Additivity on each connected component, [vanishing for common-target lifts](#characteristic-zero) and the [explicit transported returns](alternating_reverse_monodromy_of_roquette_self_covers.md#independent-coordinates) finish the proof.

[Statement](../../../Theorems/quotient_geometry/local_actions/genus_two_cored_spans_miss_large_roquette_coordinates.md#genus-two-cores)
