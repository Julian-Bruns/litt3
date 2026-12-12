# Comparing the two flags on the same level

## Generation

The two marked sets have sizes \((q+1)n,(r+1)n'\), with the latter strictly larger by Hurwitz. A [round over the larger Roquette curve](../../Theorems/cartier_and_spin/the_flag_generated_by_conjugates_of_exact_forms_on_roquette_levels.md) on any nonzero regular exact form fills at least the middle flag space off \(W_q\), in the sense that it generates a flag bundle containing that space there. At a point above \(W_r\setminus W_q\), its span in the fibre therefore contains an order-one direction. The round over \(R_r\) gives everywhere generation. Starting with the regular exact forms of \(R_q\) needs only the last round, since those forms already generate the middle space on \(Z\).

Each refinement is made over the indicated endpoint, with the other map initially retained by composition. The conjugate forms are pulled back by changing the map to the preceding level by an automorphism on the new level. Composing gives the asserted maps to \(Z\). There is no claim of a simultaneous Galois closure over both endpoints.

## The exceptional rank

The rational span over \(R_q\) in the reverse direction is the least flag term \(\mathcal L_j(q)\) containing \(\mathcal L_m(r)\). By perpendicularity it is proper exactly if \(\mathcal L_1(q)\subset\mathcal L_m(r)\). In this case an order-one direction at a point of \(W_q\) is impossible. The other middle space has this direction away from \(W_r\), proving inclusion of marks.

Project \(\mathcal L_1(q)\) to the last line \(\mathcal L_m(r)/\mathcal L_{m-1}(r)\) of the smaller middle space. At a point of \(W_r\setminus W_q\) the first line has order zero, while \(\mathcal L_{m-1}(r)\) has only positive orders. Thus the projection is nonzero. In particular \(\mathcal L_2(q)\) cannot lie in \(\mathcal L_m(r)\). Indeed write \(df,dg\) for the two first generators. Containment of \(\mathcal L_1(q)\) means
\[
                  f=\sum_{i=0}^m c_i^p g^i,\qquad c_m\ne0,
\]
by integrating and using the nonzero projection. Containment of the second line of the flag would put \(f^2\) in the same polynomial space. This is impossible by degree \(2m=p-1<p\) over \(p\)-th powers. Perpendicularity gives \(j=2m-1\).

At each point of \(W_q\) the first line has order \(p-3\) in the fibre and hence projects to zero, since there the middle flag has its last direction of order zero. The degree difference for this projection must be at least \(\deg W_q\), giving the displayed inequality by the flag degrees.

## Characteristic five

The inequality requires \(4s/(5s-3)\le(3t-1)/(5t-3)\). The left side exceeds \(4/5\), while the right side is below \(4/5\) for \(t\ge5\).

On \(R_q\) the order of \(df\), for \(f=1/(x^q-x)\), is \(-3\) at each finite mark and \(4q-3\) at infinity. Thus the saturated first line has class \((4s-1)[\infty]-\sum_{P\in W,\ P\ne\infty}P\sim-(s+1)[\infty]\), by taking floors after division by five and using the divisor of \(y\). Its evaluation into the canonical line after Frobenius pullback has divisor \(2W\).

The Bolza middle space has frame \(du/v,u\,du/v\), with \(v^2=u^5-u\). An inclusion of the first line into this trivial plane is given by two sections \(-C,D\) of its dual without common zeros. Its evaluation is \((uD^5-C^5)du/v\), interpreted with the line factors. This has the stated divisor of coincidence with \(\phi=C/D\). Conversely such a pencil gives a line of the specified class with the same evaluation divisor. The two maps from its fifth power to the canonical line are then proportional, so the two rational lines of exact forms agree, and saturation gives the inclusion.

At every point of \(W_q\), \(u=\phi^5\) and \(u\in\mathbf P^1(\mathbf F_5)\), so \(\phi=u\) there. This is more than twice the degree \((s+1)n\), proving uniqueness. Since \(\deg u=(5s-3)n\), the distinct pencils \(u,\phi\) coincide in degree \((6s-2)n\), leaving only \((s-3)n\) beyond \(W_q\). Wherever \(\phi\) ramifies on \(W_q\) the coincidence counts at least twice, proving both remaining assertions.

## Changing the Bolza leg

Use the [cyclic étale triple](../../Theorems/cartier_and_spin/reciprocal_local_primitives_recognize_roquette_and_hermitian_covers.md#the-common-model-at-infinity) \(Y:v^3=u^5-u\to R_5\) and its translates by \(\mathrm{PSL}_2(\mathbf F_5)\). All their canonical planes contain \(du/v\), an invariant differential which descends under every cyclic group in question. Together the planes span the full canonical series. Indeed a basis is
\[
                 du/v,\quad du/v^2,\quad u\,du/v^2,\quad u^2\,du/v^2
\]
by the orders at the six marks and genus four. On the last three entries the action is the quadratic polynomial representation, by the substitution \(u\mapsto(au+b)/(cu+d),\ v\mapsto v/(cu+d)^2\) with determinant one. Any nonzero invariant subspace of these quadratics contains a constant by translation differences and then contains all three by inversion and translations.

No point maps to Weierstrass points under all these maps. Otherwise the common differential, with only simple zeros, is nonzero there since pullbacks at such points have orders zero or two. Every canonical section divided by this one would then have zero derivative there. But \(Y\) is nonhyperelliptic, since its trigonal map together with a double pencil would give genus at most two by the bidegree bound. Its canonical map is immersive.

Take any connected component after pulling the triple back to \(Z\). At a chosen point over \(W_q\), take a Bolza map from the triple missing the Weierstrass set there. The composite and the retained \(R_q\) leg meet the everywhere-generation criterion.
