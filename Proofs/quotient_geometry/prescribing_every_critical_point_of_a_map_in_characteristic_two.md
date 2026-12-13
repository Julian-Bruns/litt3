# Proof using the determinant on the Frobenius twist

[Statement](../../Theorems/quotient_geometry/prescribing_every_critical_point_of_a_map_in_characteristic_two.md).

## The differential of the determinant

At the pair \(\phi\), the derivative of the determinant gives an exact sequence of sheaves
\[
    0\longrightarrow G\longrightarrow E^{\oplus2}
           \longrightarrow\det E\longrightarrow0 .
\]
Surjectivity holds since \(\phi\) has rank at least one everywhere. Write a variation in the kernel as \(\phi M\) with \(M\) rational trace zero. The bundle \(G\) allows simple poles in \(M\) at \(D\) and nowhere else. At each such point the residue matrix must have image in \(v_P\), which is the only further condition by simplicity of the determinant zeros. For \(v_P=(x:y)\) the allowed matrices are spanned by
\[
                    \binom{x}{y}(-y,\ x).
\]
Thus linear functionals on trace-zero matrices evaluate on these generators as **all** binary quadratics, also in characteristic two. By duality the stated hypothesis is precisely \(H^1(G(-J-U))=0\).

It follows that \(H^1(G(-J))=0\), so on variations vanishing along \(J\) the derivative surjects onto \(H^0((\det E)(-J))\). This proves smoothness. The tangent space \(H^0(G(-J))\) surjects onto the fibres of \(G\) at \(U\). At a rank-one matrix these variations move the kernel freely, as is already seen by varying the source basis. This proves the criterion.

## Two columns with the prescribed determinant

Now let \(F:X\to Z=X^{(1)}\) be relative Frobenius in characteristic two. Use the same letters for point sets on \(X,Z\). There is a line \(L\) of degree \(d-g+1\) with
\[
                    E=F_*L,\qquad \det E\simeq\mathcal O_Z(D).
\]
Indeed \(\det F_*L=(\det F_*\mathcal O_X)\operatorname{Nm}_F L\), by modifying one point at a time, and the norm sends a point to the corresponding point on \(Z\). The first factor has degree \(g-1\) by Riemann–Roch.

Use \(u=z^2\) as parameter downstairs. A column with local coordinates \(A(u),B(u)\) is a section \(A(z^2)+zB(z^2)\) on \(X\) in a local frame of \(L\). For two columns \(h_0,h_1\) without common zero on \(X\),
\[
             \frac{d}{dz}(h_1/h_0)=\frac{\det(h_0,h_1)(z^2)}{h_0^2}
\]
in this frame wherever \(h_0\ne0\). Thus a simple determinant zero gives different exponent two. Its kernel direction determines the value of the pencil. The ratio \(a/b\) in the statement scales as the linear change in the source parameter, and changing the target parameter multiplies both coefficients by the same scalar.

Set
\[
         a_0=4g+4s+1,\qquad m=2g+2s+1 .
\]
Choose disjoint subsets \(A,B,C\) of \(D\setminus T\) of sizes \(a_0,m,m\). The degree bound permits this. Choose \(h_0\) on \(X\) vanishing exactly twice at \(A\), avoiding \(D\setminus A\), and having only simple zeros elsewhere. Indeed \(L(-2A)\) has degree at least \(2g+1\), so separates first jets. As a column of \(E\) it vanishes simply at \(A\) and nowhere else. Saturating gives
\[
  0\longrightarrow\mathcal O_Z(A)\longrightarrow E
    \longrightarrow\mathcal O_Z(D-A)\longrightarrow0 .
\]
Lift the section vanishing on \(D-A\) to \(h_1\), possible since \(H^1(\mathcal O_Z(A))=0\). This fixes the determinant with simple zeros exactly \(D\). All lifts differ by \(r h_0\) for \(r\in H^0(Z,\mathcal O_Z(A))\). Thus on \(X\) the ratio changes by \(r(z^2)\).

## Local conditions and separation

Take a target chart in which all prescribed values are finite. On \(T\) the cubic coefficient in the ratio is already fixed and nonzero by the derivative formula. The value and quadratic coefficient are freely prescribed by the first jet of \(r\) on \(Z\). Even with these jets fixed, a general lift avoids base points at \(A\) by varying the simple polar coefficients of \(r\). Elsewhere a common zero would force vanishing of the determinant, and \(h_0\) is nonzero on \(D\setminus A\). A general lift also gives nonzero quadratic coefficients on \(D\setminus(A\cup T)\) by varying one further first jet. These evaluations are surjective since \(\deg(A-2T)\ge2g+1\). At \(A\) the first section already has order exactly two.

On the same affine space of lifts, for each pair of distinct points \(P,Q\in D\setminus T\) apply the criterion with \(J=2T,\ U=P+Q\). Its vanishing condition is open and nonempty. To see the latter, make the values on \(B\) all zero and on \(C\) all finite nonzero. Evaluation on \(B\) after fixing the jets is onto since \(\deg(A-2T-B)=2g\). One more evaluation is still onto, so the finitely many inequalities at \(C\) can be imposed. The kernel directions at \(A\) are constant, corresponding to infinity. Thus three successive coefficients of a quadratic must vanish. Its leading one vanishes at \(A\), its constant one at \(B\), then the remaining one at \(C\), since each set has more points than \(\deg K_Z(2T+P+Q)=2g+2s\). Here directions use the value coordinate on the projective line of kernels.

Take a lift satisfying all the open conditions. Deform the **pair** at fixed determinant keeping the columns fixed modulo \(2T\) on \(Z\), hence through cubic order upstairs. In the smooth germ, equality of any two unmarked critical values, or any forbidden value at one of them, is a proper closed condition by independent motion. All can be avoided together while retaining base point freeness and the required indices. Finally with only simple wild ramification and distinct branch values, each inertia acts by a transposition. The normal subgroup they generate gives an unramified quotient of the line, hence is the whole monodromy. Transitivity then gives the full symmetric group.
