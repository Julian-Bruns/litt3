# Proof by marking a zero of a line map

[Statement](../../Theorems/jacobians/dimensions_and_maximal_lines_for_vector_bundles_on_curves.md). For context, [Popa and Roth, Theorem 4.1](https://people.math.harvard.edu/~mpopa/papers/quot.pdf#page=12) bound dimensions of Quot schemes of arbitrary quotient rank. We treat line kernels, keeping the contribution of the mixed first Chern class at a jump of maximal size.

A sufficiently positive twist gives sections, and embedding \(G\) in a sum of sufficiently positive lines bounds \(t\) above. All lines at \(T\) are saturated. For \(t<T\), adding a zero gives a finite map \(C\times I_{t+1}\to I_t\) onto the nonsaturated locus. Indeed the map is proper and there are only finitely many choices of a zero to remove.

## The incidence cycle

Write \(w=\dim I_t\) and take a reduced irreducible component \(Z\) of dimension \(w\). Suppose \(w\ge r\) and either \(t=T\) or \(w\ge\dim I_{t+1}+r\). The general line on \(Z\) is saturated. On \(C\times Z\) use the universal map \(\mathcal M\to G\), and write in rational \(\ell\)-adic cohomology with \(\ell\) invertible
\[
   c_1(\mathcal M)=t x-h+\gamma.
\]
Here \(x\) is the class of a point on \(C\), \(h\) is pulled back from the negative of the restriction of \(c_1(\mathcal M)\) at a point of \(C\), and \(\gamma\) has bidegree \((1,1)\).

One has \(a=\int_Z h^w>0\). First, \(h\) is nef. On any curve in \(Z\), evaluation at a suitable point of \(C\) gives a nonzero section of the corresponding dual line. Second, evaluation at sufficiently many distinct points maps the saturated locus generically finitely into a product of projective spaces. Indeed the wedge of two maps with the same lines there vanishes identically, by embedding \(\bigwedge^2 G\) into a sum of fixed lines and taking more points than their degrees minus \(2t\). Equal generic lines determine equal saturated subsheaves. The Segre linear system thus gives a big multiple of \(h\).

The zero scheme \(\Sigma\) of the universal map is supported on the image of
\[
  C\times I_{t+1}\longrightarrow C\times I_t,\qquad
               (P,N)\longmapsto(P,N(-P)),
\]
or empty for \(t=T\). The top Chern class of \(G\mathcal M^{-1}\), capped with the fundamental cycle, is supported on \(\Sigma\) by localization. Its cohomological expression is
\[
  c_r=h^r-r h^{r-1}\gamma+\binom r2 h^{r-2}\gamma^2+(d-rt)x h^{r-1}.
\]
Since \(\int_{C\times Z} c_r x h^{w-r}=a\), the support must have dimension at least \(w-r+1\). This excludes \(t=T\) and forces \(w=\dim I_{t+1}+r\). Every component supporting this cycle is the image of a whole product \(C\times Z'\), with \(Z'\) a component of dimension \(w-r\) in \(I_{t+1}\). Thus the cycle is a rational linear combination of pushforwards from those products. This requires no smoothness assumption on \(Z\).

On \(C\times Z'\), write primes for the corresponding classes. The pullbacks of \(x,h,\gamma\) are
\[
                     x,\qquad h'+x,\qquad \gamma'+2g x .
\]
Indeed the new universal line is obtained by tensoring with \(\mathcal O(-\Delta)\) for the moving point. Restriction to a fixed point gives the second identity. Restriction to the moving point contributes the conormal line of the diagonal, of degree \(2g-2\). The degree change from \(t+1\) to \(t\) and the extra \(x\) in the second identity contribute two more.

Put \(c=\int_{C\times Z}\gamma^2 h^{w-1}\). Pair the cycle with \(\gamma h^{w-r}\) and \(h^{w-r+1}\), respectively. The expression for \(c_r\) and the product description give
\[
                  -r c=2g a,\qquad
       (d-rt)a+\binom r2 c=(w-r+1)a .
\]
In fact the integral against \(x h^{w-r}\) on each product is \(\int_{Z'}(h')^{w-r}\), and the other two tests multiply this number by \(2g\) and \(w-r+1\). Substitution gives \(w=e_t\). The upper bound follows by induction from the jump rule.

## Expected dimension and image

On \(\operatorname{Pic}^t C\) represent the cohomology of \(G M^{-1}\) by bundles \(A\to B\), using a sufficiently large auxiliary divisor and restriction to it. Then \(I_t\) is the zero scheme on the projective bundle of lines in \(A\) of the universal section of \(B(1)\). Each component has dimension at least
\[
           g+\operatorname{rk} A-1-\operatorname{rk} B=e_t .
\]
This gives the other lower bound besides addition of points.

By Grothendieck–Riemann–Roch in rational cohomology
\[
             \operatorname{ch}(B-A)=b-e_t+r\Theta,
               \qquad c(B-A)=\exp(r\Theta)
\]
for the principal theta class \(\Theta\). Indeed for a normalized Poincaré line on the degree-zero Jacobian, the pushforward of half the square of its mixed first Chern class is \(-\Theta\), and higher powers vanish by curve degree. Tensor with a fixed bundle of rank \(r\) and degree \(d-rt\) and negate the pushforward. If \(e_t\ge0\), emptiness would give a bundle \(B/A\) of rank \(b-e_t\). Negative rank is impossible, and otherwise \(c_{g-e_t}\ne0\) contradicts this rank.

At expected dimension the zero scheme has the expected codimension in its smooth ambient space, so is a pure local complete intersection. For \(e_t<g\), pushing the fundamental cycle to the Picard variety by the projective bundle formula gives
\[
             c_{g-e_t}(B-A)=r^{g-e_t}\Theta^{g-e_t}/(g-e_t)! .
\]
In particular the image has dimension \(e_t\). For \(e_t\ge g\) every line works by Riemann–Roch.

In rank two the two dimension bounds agree. For \(t<d-b-T-\epsilon\) the nonsaturated locus has dimension at most \(e_t-1\), by the addition map and the formula at \(t+1\) if \(t<T\). Such \(t\) are at most \(T\), since \(e_T\le\epsilon\). The fibre over a maximal line is a projective space. Two independent maps from the same maximal line \(M\) are independent at every point, since a linear combination vanishing somewhere could be saturated to higher degree. Thus such a pencil forces \(G=M\oplus M\), for which \(W_t\) is a translate of the negative effective locus in degree \(T-t\). In all other cases \(\nu=\epsilon\). The image of \(W_T\) under subtraction of effective divisors of degree \(T-t\) has dimension \(\min(g,\nu+T-t)\). Indeed adding one Abel curve increases the dimension of any proper irreducible locus by one, since its differences generate the Jacobian. Together with the expected-dimension case this proves the formula for \(W_t\).

## Multiplicity of the components coming from maximal lines

Assume rank two and the hypotheses of the count. The dimension bounds give \(s\le b\). Put \(l=b-s\) and \(t=T-l\), so \(e_t=l=\dim I_t\). Every maximal \(M\) gives a different component of \(I_t\) by taking \(N=M(-D)\) for effective \(D\) of degree \(l\). Saturation recovers \(M\). This component maps birationally to a translate of the negative effective locus. Indeed a general \(D\) has \(h^0(\mathcal O(D))=1\) by imposing independent conditions on canonical sections. Abel inversion there recovers \(D\) in families. The class of this image is \(\Theta^{g-l}/(g-l)!\) by the Poincaré formula.

Write \(H=(\det G) M^{-2}\), of degree \(s\). The tangent space at \(N\to G\) is \(\operatorname{Hom}(N,G/N)\) by the Quot description. The target after tensoring by \(N^{-1}\) is an extension of \(H(D)\) by \(\mathcal O_D(D)\). For general \(D\),
\[
         h^0(H(D))=h^0(H),
\]
since \(h^0(K_C H^{-1})=l+h^0(H)\) and \(D\) imposes \(l\) independent conditions. The tangent dimension along this component is therefore generically \(l+h^0(H)\).

At its generic point the Artinian local complete intersection has embedding dimension \(a=h^0(H)\). Indeed at general smooth points of the reduced component the equations have zero linear part along the component, and the rank of their normal linear parts is the generic one. After eliminating independent linear parts in the regular local ambient ring one has a regular sequence ideal \(J\subset\mathfrak m^2\) in dimension \(a\). Its colength is at least \(2^a\). To see this compare lengths modulo \(J^n\) and \(\mathfrak m^{2n}\). They are \(\operatorname{length}(R/J)\binom{n+a-1}{a}\) and \(\binom{2n+a-1}{a}\), respectively, by the regular sequence formula. For \(a=0\) the bound is immediate.

Finally pair the pushed cycle with \(\Theta^l\). The total coefficient in units of the effective locus is \(2^{g-l}=2^{s+1}\), and every component contributes nonnegatively. This gives the weighted bound.
