# Proof by counting the seven sections and pairing them

[Statement](../../Theorems/cartier_and_spin/three_binary_sections_of_a_theta_cube_and_the_fourth_root_of_the_dickson_quartic.md). Use local frames of \(\theta\) squaring to parameter differentials. The expression \(s\,dt+t\,ds\) transforms as a section of \(\theta^{12}\) since both weights are odd. At a mark it equals \(t^4\) by the binary condition. The coefficient of the difference has zero derivative, so vanishes at least twice at every mark. Since \(14b>12b\), this proves the equation.

## The bound and the blocks

In a prime-field subspace of dimension \(r\ge1\) at least \(2^{r-1}-1\) nonzero sections vanish at each mark. Thus
\[
                 7b(2^{r-1}-1)\le3b(2^r-1),
\]
forcing \(r\le3\). This bound holds on every étale level and hence on the union by common refinement.

Equality forces the seven sections to have simple zeros supported on \(D\), with exactly three vanishing at each mark. Evaluation divided by \(\lambda_P\) is a nonzero prime-field functional. For any one functional, add the degrees of the three sections in its kernel. The points in its block count three times and all others once. Thus each block has degree \(b\).

## The fixed forms

Write \(W=W(s,\lambda)\) and \(\prod_{0\ne t\in W}t=\kappa s^3\). Scale by \(c^2=\kappa\) to make the constant one. For independent \(t,u\) the section
\[
                        h_{tu}=tu(t+u)/s
\]
is regular with divisor twice the block where both vanish. By the equation proved above, the logarithmic derivative of its local coefficient is
\[
                    \frac{t^3+u^3+(t+u)^3}{s}=h_{tu}.
\]
This is precisely Cartier fixedness. The formula is alternating bilinear over \(\mathbf F_2\). The seven planes give seven distinct forms by their blocks, hence an isomorphism from \(\bigwedge^2 W\) to a three-dimensional space \(V\).

Taking products shows that the seven forms multiply to \(s^2\). For a basis \(t,u,v\) of \(W\) put \(h=h_{tu},\ k=h_{tv}\). Then \(h k(h+k)=t^2\) by the normalized product. With \(M=h^2+hk+k^2\), the degree-eight polynomial in the [sextic proof](a_sextic_differential_and_the_dickson_quartic_in_characteristic_two.md#the-plane-curve) gives
\[
                   D_4(V)=M^2+(s/t)^2.
\]
Indeed the product of the four forms outside the plane \(\langle h,k\rangle\) is \(s^2/t^2\). Now \(dM=h k(h+k)=t^2=d(s/t)\), so the regular quadratic differential \(M+s/t\) has zero derivative and is the square of a regular differential \(\ell\).

## Reconstruction

Start with \(V\) as in the statement. For any independent \(h,k\) the product \(h k(h+k)\) has zero coefficient derivative by fixedness, so has a unique square root \(t\) in \(\theta^3\). This is again alternating bilinear over the prime field, and gives seven distinct nonzero sections by disjointness. Their product squared is the cube of the product of the seven forms. The latter has zero coefficient derivative since it is \(t^2(D_4+M^2)\), so its square root \(s\) is a section of \(\theta^7\) with simple zeros. We have \(s/t=\ell^2+M\), whence \(s\,dt+t\,ds=t^4\).

At a zero of a single nonzero form, evaluation of \(V\) has rank two over the prime field. The planes avoiding that form all have the same three nonzero values in the fibre. Thus the nonzero values of \(t\) coincide, and their cube is \(s'\) by the equation. This supplies the labels and the full space by the dimension bound. To check the inverse formula, choose \(h,k,l\) a basis and \(t^2=h k(h+k),\ u^2=h l(h+l)\). Multiplying gives \(t^2u^2(t+u)^2=h^2s^2\), as required.

The partial derivatives of \(D_4\) are the three pair products \(XY(X+Y)\) and their analogues. They vanish simultaneously exactly at the prime-field projective points, where \(D_4=1\) on prime-field representatives. Hence the stated condition on \(L\) gives smoothness. The separating-ratio and canonical-degree argument in the sextic proof applies unchanged. Conversely the affine adjunction forms there remain fixed on \(D_4=L^4\), since fourth powers do not affect the partial derivatives. On any prime-field line the quartic restricts to the square of a quadratic with nonzero mixed term in binary line coordinates, as seen on \(Z=0\) by prime-field invariance. Thus each line cuts two double points, disjoint across lines. In genus three independent fixed forms span the canonical space by semilinear independence. The image avoids all prime-field points by the disjoint zeros, so the linear form then satisfies the smoothness condition.

## The labels

If the sextic exists, split its additive polynomial étale locally as in the [sextic theorem](a_sextic_differential_and_the_dickson_quartic_in_characteristic_two.md). At a mark precisely one nonzero root vanishes, to order two by the product. Hence the resulting \(V\) has the required properties and \(D_4=0\). Its normalized \(s\) is the original one. For any plane avoiding the vanishing root, the coefficient of \(S^2\) in the root polynomial at that mark is \((hk(h+k))^2=t^4\). This recovers exactly the chosen labels.

Conversely at dimension three with the normalized product and \(\ell=0\), the polynomial of \(V\) gives such a sextic upstairs by the same formulas. It is unique since the difference of two solutions is a square of a section of \(K^3\) vanishing on \(D\), of degree \(7b>6b\). On a Galois refinement it is therefore invariant under the deck group and descends. All local requirements descend by étaleness.
