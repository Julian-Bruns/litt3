# Reciprocal primitives and a uniform Galois completion

## The boundary calculation

Use the quotient in
\[
  0\longrightarrow\mathcal O(-\tau D)\xrightarrow{q\text{-th power}}
   F^e_*\mathcal O(-mD)\longrightarrow Q\longrightarrow0.
\]
Both lines before direct image have negative degree, so the boundary identifies \(H^0(Q)\) with \(V_D\). This includes any torsion of \(Q\). Differentiation gives a global regular form. If nonzero it has the claimed divisor by degree, and \(w_i\) has order \(m\) at the marks since \(p\nmid m\). The reciprocal data are independent of lifts by \(q\tau-2m=\tau\). With the displayed Frobenius convention \(R(c\alpha)=c^{-q}R(\alpha)\), so a nonzero proportionality can be normalized over the ground field. All constructions commute with étale pullback, which is [injective on first cohomology of negative lines](../../Theorems/sections/finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md).

Pair the image of \(R(\alpha)\) in \(H^1(\mathcal O_X)\) with \(\omega\). Up to the boundary sign this gives
\[
                \sum_{P\in D}\operatorname{Res}_P(dw_i/w_i)=m\deg D.
\]
For a solution \(F^eR(\alpha)=0\) in \(H^1(\mathcal O_X)\), so \(R(\alpha)\) annihilates the image of \(C^e\) by duality. Equivalently, if \(dJ=C^e\eta\) for regular \(\eta\), the \(q\)-th power of the displayed sum is
\(\sum_{P\in D}\operatorname{Res}_P(J\eta)=0\), by the local form of \(J\) and the global residue theorem. Exactness kills \(dJ\) under \(C\). On a nilpotent block of length greater than \(e\) the entire kernel lies in the image of \(C^e\).

For \(R=-\alpha\) take local lifts \(\ell_i\in\mathcal O(mD)\) of the reciprocal data modulo \(\mathcal O(-\tau D)\). Adjust by sections of the latter line so that \(\ell_j-\ell_i=-b_{ij}\), refining the cover if necessary. This adjustment is unique for fixed \(w_i\) by negativity. Then
\[
                      J=w_i+\ell_i^q
\]
glues and is independent of the lifts of \(w_i\), since adding \(a_i^q\) changes \(\ell_i\) by \(-a_i\).

At a mark write \(w=z^m u\) for a unit \(u\). Solve \(\ell=t+1/(w+t^q)\) with \(t=z^\tau v\). The equation is
\[
 v-\frac{v^q}{u(u+z^{q\tau-m}v^q)}
           =\frac{\ell-1/w}{z^\tau}.
\]
It has a simple root modulo \(z\) and hence a formal solution. Thus \(J=W+W^{-q}\) with \(W=w+t^q\) of order \(m\), an \(m\)-th power of a parameter.

Conversely use \(w=J,\ \ell=0\) off \(D\). At each mark with \(J=W+W^{-q}\) take a rational \(\ell\) equal to \(1/W\) modulo order \(\tau\), and \(w=J-\ell^q\). These have the required orders and reciprocal data on small opens. The resulting section of \(Q\) is unique. Indeed two formal choices \(W,W'\) satisfy \(W-W'=(1/W'-1/W)^q\), so any nonzero difference has order \(2mq/(q-1)=q\tau\), and the corresponding reciprocals agree modulo order \(\tau\). This proves the bijection.

When \(d=2,\ q=p\), a local representative with zero derivative is a \(p\)-th power from \(\mathcal O(-D)\). Conversely take local regular primitives of a regular exact form, subtracting constants to make them vanish at the marks, one per open. Regular primitives exist by subtracting polar \(p\)-th powers from a rational primitive. The order at each mark is at least \(m\) since \(m<p\). Differences are \(p\)-th powers as required. The dimension bound follows from the degree of \((m-1)D\).

## The marked extension

Take local lifts \(t_i\) of \(1\) in the original extension, using local splittings, so \(t_j-t_i=b_{ij}s\). Use primes for their Frobenius pullbacks and for \(s'\), with the resulting sections viewed as rational sections after twisting. The lift in the statement is
\[
                              S=t_i'-w_i s'.
\]
Before twisting, \(t_i'\) vanishes to order \(q\tau\) at each mark and \(w_i\) to order \(m\). Thus \(S\) has no zero after twisting, and uniqueness follows from \(H^0(\mathcal O(-mD))=0\). The new determinant is \(\mathcal O((q\tau-2m)D)=\mathcal O(\tau D)\). Use \(s'\) as complementary lift away from \(D\). Near the marks use
\[
                 s'+S/w_i=t_i'/w_i,
\]
which vanishes to order \(q\tau-2m=\tau\) after twisting and hence comes from a local splitting. These lifts use the same identification of the quotient, since their difference lies in the section line. The class of this extension is \(R(\alpha)\), up to a common sign. Isomorphism of the marked bundles is precisely proportionality by a nonzero constant.

If \(P^2=\mathcal O(\tau D)\), then \(P^{q-1}=\mathcal O(mD)\). Thus a solution fixes \(E_\alpha P^{-1}\) under Frobenius to power \(e\). Local frames fixed by the resulting semilinear isomorphism form a finite étale torsor under \(\operatorname{GL}_2(\mathbf F_q)\) by Lang's theorem. This gives strong semistability, also before any étale pullback. Square roots exist in even degree by divisibility of the Jacobian. Odd degree here requires odd characteristic, when a nontrivial degree 2 cover is available.

## The common model at infinity

Use the smooth plane curve \(H:h k^q-k h^q=1\) with affine column \(v=(h,k)^{\mathsf t}\). Set
\[
 J=\det(v,v^{[q^2]}),\qquad v^{[q^2]}=Jv^{[q]}-v.
\]
The second equality follows by determinants. The action of \(\mathrm{SL}_2(\mathbf F_q)\) fixes \(J\) and is free on the affine part since \(v,v^{[q]}\) are independent. Quotient by the central scalars of order dividing \(d\) gives \(Y_d\) via \(x=h^{-d},\ y=k/h\). At each of the \(q+1\) points at infinity one coordinate, say \(h\), has a simple pole. Downstairs \(h^{-d}=z\) is a parameter and \(J=z^m+z^{-qm}\) by the vector equality. The same holds with \(k\) in place of \(h\). The degree \(qm(q+1)\) proves this is the quotient by the remaining group, of order \(q(q^2-1)/d\). In particular all completions at infinity are the **same Galois extension** over \(J\).

For \(d=\gcd(2,q-1)\) there is a smaller target. Write
\[
 h=v_1+v_2,\qquad k=\lambda v_1+\lambda^q v_2,\qquad
 \Delta=\lambda^q-\lambda\ne0,\quad\lambda\in\mathbf F_{q^2}.
\]
The equation becomes \(\Delta(v_1^{q+1}-v_2^{q+1})=1\). Inverse scalings of the two coordinates by \(\mu_{q+1}\) form a subgroup of \(\mathrm{SL}_2(\mathbf F_q)\), by conjugating back to \(h,k\). They act freely on the affine curve and have just the central scalars as stabilizers at infinity, since both coordinates there are nonzero. The quotient is therefore étale under \(Y_d\) of degree \((q+1)/d\). Its equation and invariant are, with \(a=\Delta^{-1},\ b=v_1^{q+1},\ x=v_1v_2\),
\[
 x^{q+1}=b(b-a),\qquad
 J=\Delta x\big((b-a)^{q-1}-b^{q-1}\big).
\]
These invariants generate the quotient field by the degree bound from adjoining \(v_1\). For odd \(q\) the double line in \(x\) has branch set a multiple of \(\mu_{q+1}\), projectively equivalent to \(\mathbf P^1(\mathbf F_q)\) by \(t\mapsto(t-\lambda)/(t-\lambda^q)\) and scaling. It is \(R_q\). For even \(q\) take \(\Delta=1\). This gives \(S\) with \(J=x^{-q}(b^q+b)=\sum_{i=0}^{e-1}x^{(q+1)2^i-q}\). In either case the descended \(J\) has degree \(q(q-1)\) with unchanged completions.

## The two maps

Pulling back a model function along an étale map gives the specified local forms. In the other direction take any connected component of the normalized fibre product of \(X\) with the chosen model over \(J\). At infinity the identical Galois completions tensor to a product of copies of either one. Away from infinity both maps to the line are étale. Both projections from the smooth projective component are therefore finite étale. Over \(X\) this pullback for \(Y_d\) is a \(G\)-torsor. Its connected degrees and those for the torus quotient are precisely the lengths of the \(H\)-orbits on \(G\) and \(G/T\) respectively. Any lift from a smooth connected curve factors through a component by normalization, so the minimum is exact.

In the coordinates above \(T\) fixes the point \(\lambda\) of the abscissa line. A matrix over \(\mathbf F_q\) fixing that line in the two-dimensional vector space must also fix its conjugate, hence is diagonal in this basis. Determinant one gives exactly the inverse scalings used above. Thus \(G/T\) identifies with the nonrational quadratic points by counting \(q(q-1)\) of them. Each stabilizer is cyclic, so the largest stabilizer in \(H\) is generated by a single element of the indicated kind. For a solution on a level over the original curve compose the first projection with that level map.
