# Proof by simultaneous base change of two pencils

[Statement](../../../Theorems/quotient_geometry/tame_covers/coprime_maps_with_disjoint_ramification_from_one_etale_level.md). We use the [two projection constructions on the line](universality_is_closure_under_small_cyclic_quotients_of_one_tower.md). Choose a smooth connected divisor \(H\subset\mathbf P^1_u\times\mathbf P^1_v\) with the following properties.

* The projection to \(u\) has degree \(a\) a power of two. Above five prescribed values in odd characteristic or three in characteristic two all its sheets have the prescribed quadratic completed extension, weak in characteristic two.
* The projection to \(v\) has degree \(b\) a power of three. All sheets over four prescribed values outside characteristic three have index three. In characteristic three use three values with prescribed cyclic cubic local extensions of jumps \(2,2,1\), respectively.

We are free to choose the values and local data once for \(H\). In both cases smoothness inside the product ensures the two critical loci on \(H\) are disjoint.

## The two maps

Take maps \(X\to\mathbf P^1_u\), \(Y\to\mathbf P^1_v\) ramifying only with the respective completed extensions. Write \(m,n\) for their degrees. Choose \(m\) odd and \(n\) prime to \(3m\), both arbitrarily large. These choices use prime avoidance in the cited theorem, which allows a factor two on the cubic side.

Normalize the two pullbacks to \(H\). They are connected by coprimality of \(m,a\) and \(n,b\), and finite étale since the completed extensions on \(H\) absorb all the ramification. Their fibre product \(W\) over \(H\) is again connected by \(\gcd(m,n)=1\). Its degrees over \(X,Y\) are \(an,bm\), coprime by construction. Either projection can ramify only over the critical locus on \(H\) of the corresponding pencil. Thus the differents have disjoint support. The degree over the joint image divides both degrees, so is one.

Outside characteristic three use the two pencils of degrees \(2,3\) on the simultaneous genus-two example in the cited theorem. Their image has arithmetic genus \((2-1)(3-1)=2\) and is birational to the curve by coprimality, hence smooth.

In all characteristics the joint image cycle is the pullback of \(H\) by the product of the two maps to the lines. Indeed this holds over the unramified locus by the construction, and the product morphism is finite. Hence the line bundle of the correspondence is external, so the mixed norm vanishes in both directions. When \(X=Y\), choose the second map to the line sending the finite branch locus of the first projection to \(X\) outside **all** critical values of \(H\to\mathbf P^1_v\). This finite avoidance follows from the [interpolation step](universality_is_closure_under_small_cyclic_quotients_of_one_tower.md#controlling-the-branch-values), including in characteristic three. The later refinements are étale. Finally \(f^*+g^*:JX\to JW\) has left inverse \(r f_*+s g_*\) for \(r\deg f+s\deg g=1\), by the vanishing of the mixed norms.

## A simultaneous choice in characteristic three

Take \(a=32,b=9\). We construct a section of \(\mathcal O(9,32)\) by rectangular interpolation. Choose distinct finite \(v_j\) for \(1\le j\le3\), and put \(w=v-v_j\) near \(v_j\). Choose the desired local Artin–Schreier extension there. Let \(P_j(t,w)\) be the monic minimal polynomial of a uniformizer, Eisenstein of degree three in \(t\) over \(k[[w]]\). Write \(B(u)=u^3-u\). Prescribe the section modulo each \(w^5\) by
\[
 P_j(B(u),w)\pmod{w^5}.
\]
On \(v=v_j\) there are exactly three points \(B(u)=0\). The curve is smooth at these points by the Eisenstein condition and \(B\) is a local coordinate. Every such completed extension is the prescribed one. Indeed in that extension a uniformizer solves the perturbed equation in the coordinate \(t=B(u)\) up to valuation at least \(15\), with derivative valuation the different exponent, at most six. Hensel's lemma gives a root still of valuation one. The local degree is three, so the fields agree.

Choose five distinct finite \(u_i\) off the roots of \(B\). On each line \(u=u_i\) prescribe the section to be \(A_i(v)^2\), where \(A_i\) has degree sixteen with simple roots off all \(v_j\). To meet the preceding conditions, choose square roots of the units \(P_j(B(u_i),w)\) modulo \(w^5\) and interpolate them. The fifteen conditions leave freedom to add \(\prod_j(v-v_j)^5\) times a linear polynomial. A general choice has degree sixteen and simple roots, by independent values and first derivatives off the marked points.

These compatible conditions extend to a global section. First interpolate the three jets in \(v\) coefficient by coefficient in \(u\). The remaining differences at \(u_i\) are divisible by \(\prod_j(v-v_j)^5\) and can be interpolated in \(u\). The remaining freedom is the product of \(\prod_i(u-u_i)\prod_j(v-v_j)^5\) with all sections of \(\mathcal O(4,17)\), using homogeneous forms. Off the marked lines it allows arbitrary first jets, so a general section is smooth there by incidence dimension. At the roots of \(A_i\) one may ensure the \(u\)-derivative is nonzero, giving exactly index two. This accounts for the whole divisor on the marked lines. A smooth divisor of positive bidegree on this product is connected by the intersection pairing. Its genus is \(8\cdot31\), as asserted.
