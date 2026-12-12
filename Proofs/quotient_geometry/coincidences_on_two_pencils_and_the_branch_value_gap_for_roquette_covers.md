# Counting equal values on pairs of sheets

## The inequality

Pass to the Galois closure of \(x\), of degree \(N\) over its line. The \(D\) sheets give distinct functions \(y_i\) since the two functions generate. Each has degree \(NE/D\). Thus the sum of the degrees of the coincidence divisors of all unordered pairs is \(NE(D-1)\).

Over \(a\) let the common index of the closure be \(h\). At each point of the closure the sheets specialize above \(a\), each point of \(C\) occurring exactly its index many times, by the inertia orbits. A sheet of index \(i\) specializing to \(b_a\) approaches that value to order at least \(h/i\), in a parameter there. Two such sheets of indices \(i,j\) therefore contribute at least \(h/\max(i,j)\) to their coincidence divisor. Sum over the \(N/h\) points and divide by \(N\). This gives both estimates.

## The joint curve

At a coincidence on \(Z\), if \(x\) has index \(e\) prime to the characteristic and \(e<q\), the order of coincidence is \(e\). To see directly that only \(e=2\) occurs, use a local parameter at the common value, with its coefficients untwisted on the \(y\)-line. The difference has derivative of order the different exponent \(d\), so its order is at most \(d+1\). Since its order is \(2d>0\), this forces \(d=1\), hence \(e=2\). There is no other ramification of \(x\).

The map \(Z\to C\) is separable. Index multiplication gives the asserted description of this map and of \(x\) on \(C\). In particular the \(x\)-branch values on \(Z\) are the values of **all** coincidences on \(C\), each with uniquely determined \(y\)-value. On \(C\) the divisor of coincidences has degree \((q+1)D\), each point contributing its index for \(x\). Hurwitz counts \(2D+2g_C-2\) ramification points there. Subtract twice this number to get the residual count.

A double branched at the residual set exists when it is nonempty, by the even count and divisibility of the Jacobian. Multiplying indices gives the converse. Any connected component of the normalized fibre product with \(Z\) has both projections étale by equality of the tame local extensions, including when both are trivial.

At \(D=1\), \(y\) is projectively linear in \(x\), so the coincidences are the fixed points of a projectivity composed with \(q\)-Frobenius. There are \(q+1\) distinct ones. Move three to \(0,1,\infty\), after which the semilinear map is just Frobenius. The indicated double is \(R_q\). Conversely take \(x=y=u\) on \(R_q\). Any particular pair persists after an étale pullback, including its set of branch values. Taking normalized fibre products along the étale legs proves invariance of the minimum.

## The gap

Apply the sheet bound with \(E=D\) to \(b_a=a^{1/q}\). Since \(\sum k_a=(q+1)D\), Cauchy–Schwarz gives the rational bound. For \(D=2\), at most four values can use both sheets, giving \(t\ge2q-2\). Equality uses four ramified pairs and no two unramified sheets at the same pair, hence \(g_C=1\) by Hurwitz. For \(D\ge3\) the rational bound increases with \(D\), and at three is \(3(q+1)^2/(q+9)\). This exceeds \(2q-2\) for \(q\ge9\), equals it for seven, and exceeds seven for five. Equality at \(q=7,D=3\) uses two sheets per value with no unramified pair, so Hurwitz gives \(g_C=4\).

## Uniqueness and descent

If \(\deg x=d\), the \((q+1)d/2>2d\) ramification points prescribe \(y\) there. Two different functions of degree \(d\) cannot agree on that many points. A solution on an étale level is therefore invariant upon passage to the Galois closure, hence descends. For the next pencil use the Galois closure of \(Z\to C\). It is étale over \(Z\) since all completions above a given point coincide as tame extensions. The same uniqueness descends the next function to \(C\) and thus gives the field inclusions. In a cycle they are equalities and the residual set is the branch locus of \(Z\to C\). Over a finite field closure use a finite field of definition of the starting curve and function. Uniqueness keeps every later function over that same field, with fixed degree, so there are only finitely many.

Taking divisor classes on \(Z\) gives \(L_{i+1}^q=K_Z^2L_i^3\). Thus the classes \(P_i=L_i^{(q-3)/2}K_Z^{-1}\) satisfy \(P_{i+1}^q=P_i^3\). On a cycle of length \(n\), \(P_i^{q^n-3^n}=1\).

For characteristic different from three, both \(q^n-3^n\) and \((q-3)/2\) are prime to the characteristic. The \(P_i\) and the differences between the \(L_i\) can thus be killed by a common finite étale cover. At \(q=5\) take canonical pairs \((\alpha,\beta),(\gamma,\delta)\) giving \(x=\beta/\alpha,y=\delta/\gamma\). Their Wronskian \(w=\alpha^2 dx\) satisfies \(w^2=\alpha\delta^5-\beta\gamma^5\) after rescaling, by divisors. With \(v=dx/\alpha\) this gives \(v^2=(\delta/\alpha)^5-x(\gamma/\alpha)^5\). Thus \(\alpha=(v^4/v^5)dx\) has degree at most two in \(x\) over fifth powers as a coefficient of \(dx\), and \(\beta\) at most three. Both are exact. The vanishing pairing follows from the [isotropic cubic test](../../Theorems/cartier_and_spin/wronskian_and_cubic_equations_recognize_bolza_maps_on_any_curve.md), since differentiating the displayed identity in a frame gives \(T(\alpha,\beta;\alpha)=\gamma^5\).

## Sharpness

Use an elliptic curve with quotient \(x\) by negation, with the four points of order dividing two labelled \(P_i\). Choose its ordered branch cross-ratio \(\lambda\notin\mathbf F_q\). There exists \(T\) such that the four \(x(P_i+T)\) have ordered cross-ratio \(\lambda^{1/q}\). Indeed translations by two-torsion act on the line as a Klein four group, conjugate to the group with orbit \(z,-z,1/z,-1/z\) by diagonalizing one involution. Its orbit cross-ratio is nonconstant, a permutation of \(((z^2-1)/(z^2+1))^2\), and each degenerate orbit maps into \(0,1,\infty\). Thus the prescribed cross-ratio occurs with distinct entries. In particular \(2T\ne0\).

Choose a projectivity of \(x(P+T)\) giving \(y(P_i)=x(P_i)^{1/q}\) for all four points. Its involution differs from negation, so the two functions generate the elliptic field. The smooth joint curve in the product has bidegree \((2,2)\), since the arithmetic and geometric genera are both one. All four ramification points of \(x\) are coincidences and each other coincidence is unramified. No two share a value since the joint map is an embedding. This realizes \(t=2q-2\) after taking the indicated double.
