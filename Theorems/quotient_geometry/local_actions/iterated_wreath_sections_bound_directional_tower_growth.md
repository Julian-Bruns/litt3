# Transport and growth of iterated wreath sections

## Transport

Let \(T\) be a doubly transitive nonabelian simple group in degree \(n\), with least proper subgroup index \(n\). Write \(W_j=W_j(T)\) for its [iterated wreath groups](switching_branch_points_gives_full_wreath_monodromy.md#two-level-test). A section means a quotient of a subgroup.

Consider jointly minimal finite étale spans of smooth projective connected hyperbolic curves
\[
 X\leftarrow C_m\to X
\]
having solvable monodromy on the left and \(W_m\) in its tree action on the right. Suppose \(Y\xleftarrow{d} Z\xrightarrow{e}X\) is any one common finite étale cover. Compose it with the displayed span and its reverse connecting span, in the order \(Y,X,X,Y\). Take **any** connected component and normalize its outer joint image. Denote the two new geometric monodromy groups by \(P_L,P_R\).

Put \(l=\lfloor\log_n e\rfloor,\ r=\lfloor\log_n d\rfloor,\ I=d n^l\) and \(h=\max(0,m-l-r)\).

* A subgroup of \(P_R\) of index at most \(I\) maps onto \(W_h\). In particular \(P_R\) itself has at least \((n^h-1)/(n-1)-\log_{|T|}(I!)\) composition factors \(T\).
* Every section \(W_j\) of \(P_L\) has \(j\le b(d)+b(e)\), where \(b(u)\) is the largest \(i\ge0\) with \(|W_i|\le u!\). If \(d!,e!<|T|\), even \(T\) is absent as a section of \(P_L\).

For [Roquette returns with switched points](switching_branch_points_gives_full_wreath_monodromy.md#switched-chains), \(q=p^a,\ p\ge5,\ a\ge2\), use \(X=R_q,\ T=A_{2q},\ n=2q\). In particular on Bolza the [positive span](../etale_bolza_maps_on_quadratic_fibre_products_of_roquette_curves.md) gives \(d=22,\ e=2,\ h=m\) for \(q=25\). All \((50^m-1)/49\) factors \(A_{50}\) survive as a lower bound in \(P_R\) and none occur in \(P_L\). For \(q=125\) a proposed connection of degrees \(61e,e\) would give \(h=m-O_e(1)\). These conclusions use actual changes of both endpoints.

[Proof](../../../Proofs/quotient_geometry/local_actions/iterated_wreath_sections_bound_directional_tower_growth.md#transport)

## Directional growth

Let \(T\) be a doubly transitive nonabelian finite simple group acting in its minimum degree \(n\), and use the [tree groups](switching_branch_points_gives_full_wreath_monodromy.md#two-level-test) \(W_j(T)\). Put
\[
 b_T(P)=\max\{j: W_j(T)\text{ is a quotient of a subgroup of }P\}.
\]
For \(P\le S_d\), its number of composition factors \(T\) is at most \((d-1)/(n-1)\), and \(b_T(P)\le\lfloor\log_n d\rfloor\). The latter holds even though the section need not act on the original letters. Both bounds are sharp for \(W_m(T)\) acting on \(n^m\) letters.

In a finite étale span of smooth connected projective curves, apply \(b_T\) to each leg's monodromy after joint normalization. Each of the two numbers is subadditive under composition on **every component**, in the order of the legs. They are interchanged by reversal. Changing either endpoint by a fixed connecting span changes each number by a bounded amount, uniformly over the middle span and all choices of components.

For \(G=\operatorname{Aut}_k(M)\) on a hyperbolic maximal étale field, fix an endpoint field \(F\). Use \(b_{T,F}(s)\) on the leg over \(F\) of the pair \(F,sF\). Then
\[
 L_T(s)=\lim_{m\to\infty} b_{T,F}(s^m)/m
\]
is independent of the endpoint on a common tower, invariant under conjugacy, homogeneous under positive powers and zero on compact subgroups. The two orientations can have different limits.

Specifically, for \(q=p^a,\ p\ge5,\ a\ge2\), the tower of \(R_q\) admits one element \(s\) for which, simultaneously for all \(t\ge5\),
\[
 L_{A_t}(s)=\lfloor\log_t(2q)\rfloor,\qquad L_{A_t}(s^{-1})=0.
\]
These values are necessary on any tower sharing a common finite étale cover with \(R_q\).

[Proof](../../../Proofs/quotient_geometry/local_actions/iterated_wreath_sections_bound_directional_tower_growth.md#directional-growth)
