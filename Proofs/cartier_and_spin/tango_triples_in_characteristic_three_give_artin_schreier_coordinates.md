# Proof of tango classes and étale cubics in characteristic three

## Triple construction

Use the [triple coordinate and pair count](tango_pairs_and_five_term_relations_in_characteristic_three.md). The construction is preserved by étale pullback. Invariant classes descend through any finite étale Galois cover since they are points of the exact projective line over cubes in a separating coordinate from the base. Divisor orders are unchanged.

### Cubic descent

Pull a class on \(Y\) up to the Galois closure \(D\) over \(X\), of group \(C_3\) or \(S_3\). Its orbit has size three, since size one would give a class on \(X\) contrary to \(3\nmid 2g(X)-2\). The triple therefore realizes the sheet action. The even subgroup fixes \(f=t^3-t\), and odd elements negate it. Its quotient gives \(X'\), and \(D\to X'\) is the indicated cyclic cubic. The form \(h\) descends to a nonzero regular logarithmic form on \(X\) since \(f^2\) is invariant and \(2\) invertible.

The poles of \(f\) downstairs have orders \(3r\) because the cover is étale. Since \(dt=-df\) and all finite zeros of \(t\) have triple orders, the divisor condition on \(t\,dt\) is exactly the displayed congruence for \(df\). Conversely in the double case lift its involution by \(t\mapsto-t\). This is free, and conjugates the translations by inversion. Quotienting by it gives a connected étale cubic over \(X\), carrying the invariant form \(t\,dt\). In the cyclic case use the Artin–Schreier cover itself.

### Arbitrary degrees

On a connected Galois refinement \(D\) choose a Sylow 3-subgroup \(P\). Its fixed-field curve has degree prime to three over \(X\), so the stabilizer \(H\) in \(P\) of a pulled-back Tango class is proper. Choose \(H'\) in its normalizer with \([H':H]=3\), by the normalizer condition for finite 3-groups. Then \(D/H\to D/H'\) gives the claimed moving triple. Its existence forces 3-rank at least two on \(D/H\). Indeed the three classes inject by \(\alpha\mapsto[\operatorname{div}(\alpha)/3]\) into a torsor under the geometric 3-torsion. Three elements on an affine line over \(\mathbf F_3\) would give \(h=0\) by the logarithmic difference description. For 3-group closure the Deuring–Shafarevich formula gives 3-rank at most one on every intermediate level if it is at most one on \(X\).

[Statement](../../Theorems/cartier_and_spin/tango_triples_in_characteristic_three_give_artin_schreier_coordinates.md#triple-construction)

## Genus two

A nonzero Cartier-fixed differential has only simple zeros in genus two. Indeed at a double zero its Cartier image has order zero by the local formula. Its two zeros form a hyperelliptic fibre. Move that fibre to infinity and normalize \(y\) by \(h=dx/y\). Applying Cartier to \(F\,dx/y^3\) gives \(F_2=1,F_5=0\). The dimension over \(\mathbf F_3\) of the Cartier-fixed space is the 3-rank. Regular logarithmic forms are Cartier-fixed.

Use the [cubic criterion](#triple-construction) over \(X'=X\) or a connected étale double. At a pole of \(f=t^3-t\) of order \(3s\) the order of \(df=-dt\) is at least \(-s-1\) by étaleness, so \(h=df/f\) has order at least \(2s-1\). Thus poles occur only over infinity with \(s=1\). Every point over infinity must be a pole. Otherwise the order of \(f\) there is divisible by three by regularity of \(h\), and the order of \(df\) is one modulo three, contradicting the criterion.

### Solving \(df=f h\)

For \(X'=X\) we have \(f=P(x)+l y\), \(\deg P\le3\), from the affine coordinate ring and the pole bound on both eigenspaces. Equating coefficients gives
\[
 P'=l,\qquad P=-l F'=l(x-F_4x^3-F_1),\qquad l\ne0.
\]

The fifteen branch pairs give all nontrivial doubles. Indeed differences of ramification points give distinct nonzero two-torsion classes indexed by unordered pairs. Equality for different pairs would give distinct linearly equivalent effective divisors of degree two, hence two hyperelliptic fibres, which forces the pairs to coincide. The classes exhaust the two-torsion by its order.

Translate the chosen pair to \(\pm a\), so \(a^2=(\alpha-\beta)^2\). Translation preserves \(F_4,F_5,F_2\) under our conditions. Write
\[
 A=x^2-a^2,\qquad B=F/A=F_6x^4+B_2x^2+B_1x+B_0,\qquad
 B_2=F_4+a^2F_6,\quad B_0-a^2B_2=1 .
\]
The double has \(z^2=A,w^2=B,y=zw\) and involution negating both \(z,w\). The affine ring is smooth since the branch sets are disjoint and simple. Projection onto the two anti-invariant characters preserves the common pole bound at infinity, so \(f=P z+Q w\), \(\deg P\le2,\deg Q\le1\). The equations become
\[
 Q=A P'-A'P,\qquad P=B Q'-B'Q .
\]
The cubic coefficient in the second forces \(Q=l x\), whence \(P=l(B_0-B_2x^2)\), \(l\ne0\). The first now holds by \(B_0-a^2B_2=1\).

### Étaleness and connectedness

Put \(u=F_4\) in the cyclic case and \(u=B_2\) in the double case. For a point over infinity let \(R\) be the leading coefficient of \(y/x^3\), so \(R^2=F_6\). Put \(\epsilon=1\) in the cyclic case and let \(\epsilon\) be the limiting sign of \(z/x\) in the double case. At every such point the two formulas give
\[
 f/(\epsilon l)=(R-u)x^3+(1-u/R)x+O(1).
\]
Indeed \(y=Rx^3-F_4x/R+O(1)\) and in the double case \(z=\epsilon(x+a^2/x+O(x^{-3}))\), \(w=\epsilon(Rx^2-B_2/R+O(x^{-1}))\).

We need \(R\ne u\). Over the completed local field the polar part must be \(c^3 x^3-c x\), which also suffices since the residue field is algebraically closed. This requires \(l^2=-R^3/(R-u)^2\). The two signs of \(R\) give the same nonzero value exactly when \(u^2=-F_6\). Choose either square root for \(l\). The divisor congruence for \(df\) holds at the poles by the simple zeros of \(h\) and elsewhere by regularity of \(df/f\) and the absence of further zeros of \(h\).

If a root \(t\) were already on \(X'\), it would have only simple poles over infinity. In the cyclic case it lies in the span of \(1,x\), impossible because of the term \(l y\). In the double case its anti-invariant part is still a root and lies in the span of \(z\), impossible because of \(l x w\). This proves connectedness. In the double case take the quotient by the lift negating \(t\) to obtain the desired cubic.

### Examples

Both sextics are squarefree by the derivative test. Cartier fixes \(dx/y\) and sends \(x\,dx/y\) to \(F_1^{1/3}dx/y\), so only \(h=\pm dx/y\) need be tested. Neither admits the cyclic case. For \(X_+\) take \(A=x^2-i\), \(B=x^4+i x^2+x\), so \(B_2=i\).

For \(X_-\) the factorization is \((x^2-1)(x^4+x^2+2)\). For any root \(b\) of the quartic, \(b^2\in\mathbf F_9\) has norm \(-1\) to \(\mathbf F_3\), hence \(b^9=-b\). A difference whose fourth power is \(-1\) belongs to \(\mathbf F_9\). This excludes any pair involving a quartic root, and the difference of \(1,-1\) has fourth power one. Finally \(g(T)=4\). Pullback of its Tango class along a second étale leg, Riemann–Hurwitz and the 3-group exclusion in the cubic criterion give the last assertion.

[Statement](../../Theorems/cartier_and_spin/tango_triples_in_characteristic_three_give_artin_schreier_coordinates.md#genus-two)
