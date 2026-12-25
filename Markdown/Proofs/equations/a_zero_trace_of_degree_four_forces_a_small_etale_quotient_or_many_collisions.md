# Osculating pencils and the collision divisor

[Statement](../../Theorems/equations/a_zero_trace_of_degree_four_forces_a_small_etale_quotient_or_many_collisions.md). Include characteristic three only for \(\delta=0\). Write \(R_x\) for the degree-four divisor on \(Y\) over \(x\) and \(P:X\times Y\to X\) for projection. Since \(f,g\) are étale, locally \(R\) is the union of graphs of invertible power series in a parameter on \(X\). The series through a given point are distinct by the joint-image assumption. The local delta invariant of a union of smooth branches is the sum of their pairwise intersection numbers.

## A rank-three bundle

The derivative of \(x\mapsto [R_x]\in\operatorname{Pic}^4Y\) is dual to the given trace, by summing the derivatives on the four sheets. Thus the map factors through relative Frobenius \(F:X\to X^{(1)}\). With the Poincaré line normalized at a Weierstrass point of \(Y\), write
\[
 \mathcal O(R)=(F\times1)^*\mathcal L\otimes P^*L,\qquad
 \deg L=4b,\qquad V=P_*\mathcal O(R)=F^*V_0\otimes L
\]
where \(V_0\) is the direct image of \(\mathcal L\). All degree-four lines on \(Y\) are nonspecial, so \(V\) has rank three. By adjunction \(R^2=2\delta-8b\). Riemann–Roch on the product gives \(\chi(\mathcal O(R))=\delta-11b\), hence
\[
        \deg V=\delta-8b,\qquad p\deg V_0=\delta-20b.
\]

The defining section \(s\) gives a subbundle \(\mathcal O_X\subset V\). Differentiate in pulled-back frames, taking the result modulo \(s\) to remove the choice of frame of \(L\). The map \(T_X\to V/\mathcal O_X\) is generically nonzero since each simple point of the general fibre moves with nonzero velocity. Let \(B\) be its zero divisor, \(l=\deg B\), and let \(U\subset V\) be the saturated span of \(s\) and its derivative. Thus \(U/\mathcal O_X=T_X(B)\).

At \(x\) let the distinct points of \(R_x\) have multiplicities \(m_i\). Evaluation at the fixed point \(y_i\) on \(Y\) gives a section vanishing to order exactly \(m_i\) at \(x\), by the graph description. Its derivative has order \(m_i-1\) since \(m_i<p\) (in the smooth case all \(m_i=1\)). Subtracting a regular multiple of \(s\) does not change this order. Thus \(\operatorname{ord}_x B\le\min_i(m_i-1)\). The local contribution to \(\delta\) is at least \(\sum_i\binom{m_i}{2}\), proving \(2l\le\delta\).

## Descent of the whole pencil

The second fundamental map for \(U\) kills \(s\), so is a map
\[
            T_X(B)\longrightarrow (V/U)\otimes K_X .
\]
This map is independent of the frame of \(L\). The degree of the target minus that of the source is \(\delta-2b-2l\). If this map is nonzero, the three derivatives of orders zero through two are generically independent and \(\delta-2l\ge2b\). Otherwise \(U=F^*E_X\otimes L\) for a rank-two subbundle \(E_X\subset V_0\). Indeed the projective coordinates of the annihilator of \(U\) have ratios with zero derivative, hence are \(p\)-th powers, and the resulting subbundle extends by saturation.

The pencils are basepoint free. If the two generators vanish at some fixed \(y\) on a fibre, both evaluations in pulled-back frames vanish to order at least \(p\) in the \(X\)-variable there. This is impossible for \(s\). After removing the local factor of the derivative defining \(B\), the second generator at a zero of \(s\) therefore evaluates to a unit. The order calculation above gives \(m_i=1+\operatorname{ord}_x B\) for **every** \(i\).

In fact \(\delta=2l\). Locally expand \(s\) in the two pulled-back generators as \(s_0+\tau(u)s_1\) up to a unit, with \(u\) a parameter at \(x\) and \(\tau(0)=0\). At the point in question \(s_1\) is a unit. For \(m=m_i\) the first terms of total degree \(m\) in local coordinates \(u,v\) are nonzero multiples of \(u^m\) and \(v^m\) alone, since the variations of the generators start at order \(p\) and \(\operatorname{ord}_x\tau=m\). The \(m\) tangents are distinct. Summing \(\binom m2\) over the \(4/m\) clusters gives \(2(m-1)\).

## A curve of pencils

All remaining arguments assume that the second fundamental map vanishes. If the pencil is constant, apply the [fixed pencil theorem](../towers/zero_mixed_norm_reconstructs_etale_spans_over_pencils.md). Every ramified fibre has type \(22\) or \(4\). By Hurwitz their counts solve \(2n_2+3n_4=10\), so there are at most two four-cycles. Modulo the normal Klein group in \(S_4\), only these four-cycles can give inertia and their images have order two. A Galois approximate cover (not unramified, tame) of the line with at most two branch points is cyclic by Hurwitz. Thus the group has order dividing eight and is imprimitive. The degree is four also after base change so the blocks persist.

Otherwise let \(D\) normalize the curve of pencils. The map from \(X\) to \(D\) factors as a separable map to \(D^{(-n)}\) followed by Frobenius of degree \(q=p^n\), with \(n\ge1\). Use the [quartic pencil theorem](../tango/complete_curves_of_quartic_pencils_on_a_genus_two_curve.md), with \(Z\to D\) étale of degree \(k_0\) and \(a=\deg_Z\Theta\). Pass to one connected component \(X'\) of the pullback by \(Z^{(-n)}\to D^{(-n)}\). Write \(b'=g_{X'}-1\), let \(d=\deg(X'\to Z^{(-n)})\), and write \(l'\) for the pulled-back degree of \(B\).

In the pencil normalized on \(Y\), pulled to \(X'\), the incidence selects a line of degree \(-4b'\), by removing \(L\). The pencil has degree \(-2aqd\). Put
\[
           J=4b'-aqd,\qquad l'=2b'+2J .
\]
The second equation follows either by taking degrees of \(U\), or from the vertical derivative of the selected line, in the vertical tangent bundle of degree \(2J\).

Let \(s_0\) count the nodes of the determinant divisor. A collision now requires an even fibre. If \(s_0=0\) there is none, hence \(l'=0\). The vertical derivative is an isomorphism. The [first unstable step argument](../tango/curves_of_pencils_and_their_first_unstable_frobenius_pullback.md#a-maximal-step-forces-étaleness) makes the separable map \(X\to D^{(-n)}\) étale and the selected line the pullback of the unique maximal line on that twist. Thus \(b'=4d\) and \(0=10b'-8qd\) force \(q=5\). Evaluating this maximal line gives a divisor on \(D^{(-1)}\times Y\) whose pullback is \(R\). It is connected, smooth and étale over both factors by étale descent over the first and composition over the second. Its degrees follow from Hurwitz.

## The node sections

Suppose \(s_0>0\). For each of the [node sections](../tango/complete_curves_of_quartic_pencils_on_a_genus_two_curve.md#even-fibres), the selected line meets its pullback with total multiplicity \(J\), by the determinant of the two lines. They differ generically since \(R_x\) is generally reduced. At every such meeting the order is \(m=2\) or \(4\), since the node section is constant to order \(q-1\) and the local coordinate \(\tau\) has order \(m\). The same order rule applies for a meeting with the extra direction over a node, using a local Frobenius frame. The contribution to \(l'\) is \(m-1\) in each case.

Thus \(J\ge0\), so \(\delta\ge4b\). Let \(M\) count the points of \(X'\) using extra directions, without multiplicities. In the integral case
\[
   2qd+\tfrac52J=l'\ \le\ \tfrac34s_0 J+3M,\qquad M\le 2s_0d .
\]
This excludes one node.

### Two nodes

The inequalities give \(q=5,\ J\le2d,\ M\ge10d/3\). Compare the selected lines on the \(d\) sheets over \(Z^{(-1)}\). Suppose there are \(r\) identical copies of each as rational lines on a Galois closure. Let \(M_z\) count the points using the extra direction above each of the four marked parameters \(z\). Then
\[
                 \sum_z M_z(M_z-r)\ \le\ J(d-r).
\]
Indeed on a Galois closure of degree \(N\) each ordered pair of distinct lines meets with total degree \(2JN/d\). Above \(z\) with index \(h\) on the closure a point of index \(i\) on \(X'\) gives \(i\) sheets meeting the extra direction to order at least \(2h/i\). Weight each of these sheets by \(1/i\). A pair of distinct lines contributes at least \(2h\) times the product of the weights. The weights sum to \(M_z\) and at most \(r\) is lost per first sheet from identical lines. Sum over the \(N/h\) points and divide by \(2N\).

If \(r/d\le1/2\), Cauchy–Schwarz would give
\[
 (10/3)(5/6-r/d)\le 2(1-r/d),
\]
which fails throughout that interval. Hence the selected line descends to \(Z^{(-1)}\) and \(j=J/d\le2\). Its vertical derivative has degree \(4+2j\) and is nonzero. At a marked parameter where the extra direction is used, let \(v\) be the local order of contact downstairs. Then \(v\mid m\), all indices there are \(m/v\), and the derivative downstairs spends \(v-1\) zeros there. Thus the sum of these \(v\)'s is at most \(8+2j\). The total contribution upstairs from the extra directions divided by \(d\) is at most three quarters of this sum. Consequently
\[
          10+\tfrac52 j\le\tfrac32 j+\tfrac34(8+2j),
\]
impossible for \(j\le2\).

### Three nodes

Here \(k_0=1\) by the genus formula, and \(J>0\) because in the trivial projective pencil the selected line is a separable function of degree \(J\). If at most two extra directions are quadruple fibres, the extra contribution is at most \(10d\). This contradicts \(2qd+J/4\le10d\). Thus the [three-node calculation](../tango/complete_curves_of_quartic_pencils_on_a_genus_two_curve.md#three-nodes) applies, giving the asserted \(Y\) and six extra quadruple directions. In particular \(q\le 9\), hence \(p=5\) or \(7\).

Let \(K\) count quadruple meetings on the three sections. They occur only over the six marked parameters, so
\[
       2qd+J=K+3M,\qquad K+M\le6d,\qquad 4M\le3J .
\]
Indeed the three sections contribute \(3J/2+K\) to the derivative. The last inequality counts the three extra values of the function, each used with order four. Thus
\[
            (4q-12)d\le J\le(18-2q)d.
\]
Only \(q=5,\ J=8d,\ b=7d\) is possible. It forces \(M=6d,\ K=0\). In particular all six marked fibres on \(X\) over \(Z^{(-1)}\) are unramified. This map to a genus-two curve is impossible for hyperelliptic \(X\). The hyperelliptic fibres would push to hyperelliptic fibres and all \(2b+4\) Weierstrass points would lie over six points of a degree-\(d\) map.

### Four nodes

All the pencils factor through one elliptic double \(\pi:Y\to E\) with branch values \(P,Q\). The normalization \(T\) of the joint image over \(X,E\) is an intermediate degree 2 cover of \(X\) since the general fibre on \(Y\) consists of two fibres of \(\pi\). Write \(\tau\) for the deck involution on \(T\) and \(a:T\to E\) for its other map. Then \(W\) is the normalized pullback of \(\pi\) since \(W\) is jointly minimal. Both projections from \(W\) are étale, so \(a\) has exactly the indices prescribed by \(\pi\), and \(\deg a=4b\).

Let \(\mu(u)=P+Q-u\). The two maps \(a,a'=\mu\circ a\circ\tau\) pull back the same differential. Indeed the trace hypothesis applied to a form from \(E\) gives twice the sum of the differential pullbacks by \(a\) and \(a\circ\tau\) equal to zero. The difference \(a-a'\) is nonconstant since otherwise all degree-two divisors on \(E\) so obtained lie in a fixed pencil and hence so do their pullbacks to \(Y\).

Apply the [elliptic pair theorem](../../Theorems/equations/two_elliptic_maps_with_two_double_fibres_and_the_same_differential.md). The map \(\gamma:X\to E\) summing the two points has degree \(\deg(a-a')/2=5n\) with inseparable degree five. This gives exactly the degrees and divisibilities stated. The Abel map of the four points is the composite of \(\gamma\) with \(\pi^*:J_E\to J_Y\) up to translation. The latter pulls the principal polarization back in degree two by the norm identity. Thus the theta degree is \(10n\). On the other hand this degree is \(20b-\delta\) by the formula for the normalized direct image at the start of the proof and the [Poincaré calculation](../tango/complete_curves_of_quartic_pencils_on_a_genus_two_curve.md#constancy-along-a-complete-curve).

Finally write \(J:E\to\mathbf P^1\) for the degree-ten function in the proof of the elliptic pair theorem, with \(J\circ a=J\circ a'\). The hyperelliptic involution of \(Y\) induces \(\mu\), since hyperelliptic pairs have constant sum and the two ramification points form one such pair. It negates the normalized wild coordinate, so \(J\circ\mu=-J\). Hence \((J\circ a)^2\) comes from \(X\) and gives the same function on \(W\) as \((J\circ\pi)^2\) from \(Y\).
