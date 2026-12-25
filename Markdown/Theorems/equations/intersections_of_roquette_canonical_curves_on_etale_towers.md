# Intersections of Roquette canonical curves on étale towers

Let \(q=p^e\ge5\) be odd, \(m=(q-1)/2\), and \(R=R_q:y^2=t^q-t\) over an algebraically closed field of characteristic \(p\). Work with finite étale maps \(f:Z\to R\) from a smooth projective connected curve. Identify maps up to target automorphism, i.e. count embedded fields. Write \(D_a\) for the reduced fibre of \(t\) at \(a\).

For each such field take the image of the canonical rational normal curve of \(R\) under
\[
  \mathbf P H^1(R,\mathcal O)\longrightarrow
       \mathbf P\ker(F^e:H^1(Z,\mathcal O)\to H^1(Z,\mathcal O)).
\]
This linear inclusion is defined even for degrees divisible by \(p\). Label the curve by \(a\in\mathbf P^1\), taking the canonical point over \(a^{1/q}\). This convention makes its associated exact differential vanish on \(f^*D_a\).

**Two distinct fields have at most one common point on their canonical curves.** Any common point has labels in \(\mathbf P^1(\mathbf F_{q^2})\) on both, either both branch labels or both nonbranch. All conclusions persist in the directed union over connected pointed covers.

* At a **nonbranch** point, the number of fields through it on \(Z\) is either one or exactly \(q(q-1)/2\). In the latter case any two generate the same field of the curve \(Y:v^{(q+1)/2}=u^q-u\), and \(Z\to Y\) is finite étale. At a label in \(\mathbf F_{q^2}\setminus\mathbf F_q\) all \(q(q-1)/2\) occur after at most one cyclic étale step of degree dividing \((q+1)/2\). They occur on \(Y\) itself.
* A branch intersection identifies a single Weierstrass fibre. The nonbranch count makes no assertion there. [A degree-twelve example](../bolza/one_weierstrass_fibre_on_abelian_roquette_covers.md) shows that distinct fields can meet there too.

## A single two-point fibre when \(q=p\)

For prime \(q\), equality of the two pulled-back reduced fibres is already equivalent to equality of the corresponding canonical points, for fibres of the same type. Thus the statements above count fields identifying one unramified hyperelliptic fibre. For **Bolza** the curves are projective lines in the Cartier kernel via the semilinear identification. A shared direction outside the six branch labels must be one of the twenty quadratic labels, and gives exactly ten fields if there is more than one.

For an arbitrary other endpoint \(X\) and a common cover \(X\leftarrow Z\to R_p\), suppose the inverse image of **one** nonbranch fibre \(D_a\) comes from a divisor on \(X\). Then the common cover has a common quotient. Its degree from \(R_p\) can be taken at most two for \(a\notin\mathbf F_{p^2}\), and at most \(p(p^2-1)\) otherwise. For any odd \(q\ge5\) the same bounds with \(q\) hold if the projective canonical point is invariant under the deck group on the Galois closure over \(X\).

[Proof by the action of reciprocal primitives on canonical points](../../Proofs/equations/intersections_of_roquette_canonical_curves_on_etale_towers.md)
