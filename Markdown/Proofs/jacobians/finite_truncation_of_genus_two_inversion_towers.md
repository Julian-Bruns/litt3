# Proof of finite truncation by universal elliptic restrictions

## The four cosets

An étale double \(W\to X\) of a genus-two hyperelliptic curve comes from partitioning its six Weierstrass points into a pair and its four-point complement. The double of the line branched at the pair is rational, the double branched at the complement is elliptic, and their fibre product is \(W\). In particular \(W\) is hyperelliptic of genus three and \(W\to E\) is ramified of degree two. With \(O\) a Weierstrass point of \(E\) put \(O\) over infinity and the two points of the pair at \(x=0,1\). This gives
\[
E:Y^2=g(x)=x^3+a x^2+b x+c,\qquad
W/E:\ z^2=t(x)=x(x-1).
\]
Here \(\Delta=\operatorname{disc}(g)\,g(0)g(1)\ne0\).

The sign-pattern argument for the [Bolza double](../../Theorems/jacobians/bolza_inversion_towers_exclude_roquette.md) applies to any such \(W\to E\). The invariant character locus consists of at most four translates of the elliptic pullback, represented by two-torsion. On each translate not through zero both eigensheaves of the coefficient line have degree \(-1\). Their Frobenius pushforwards are stable of degree \(-1\) and rank five, so the quotients by the two twisted coefficient lines are semistable of degree zero and rank four. Their degree-zero twists have generic \(H^0=0\). This proves properness of all the nonidentity restrictions, each of degree eight by the principal polarization and the degree of \(W\to E\).

## The origin coset

In the coset through zero the trivial character contributes Raynaud theta of \(E\). In the other character the coefficient line is \(\mathcal O_E(-2O)\), and relative Frobenius is followed by multiplication by \(t^2\). For the twist \(L_E=\mathcal O_{E^{(1)}}(P^{(1)}-O^{(1)})\), take \(r=x(P)\) with \(P\) finite and non-Weierstrass. A differential in the dual kernel has the form \((A+B Y)\,dx/Y\) with \(\deg A\le3,\ \deg B\le2\), vanishes to order at least five at \(P\), and is killed by Cartier after multiplication by \(t^2\). Equivalently it has the prescribed pole bound at \(O\) and zero bound at \(P\) from \(F^*L_E^{-1}(2O^{(1)})\).

With \(K=A g^2\), vanishing requires the coefficients of \(w^3,w^4\) in \(K(w+r)\) to vanish. Indeed \(Y^5\) is constant modulo \(w^5\) and \(B(w+r)\) has degree at most two. The Cartier test also forces the coefficients of \(x^4,x^9\) in \(t(x)^2K(x)\) to vanish, since the two quadratic-field components of the Cartier image are independent. If the four conditions on \(A\) are independent, then \(A=0\) and the original vanishing forces \(B=0\).

Let \(K_i=x^i g^2\) for \(0\le i\le3\), and set
\[
D(r)=\det\left(
\begin{array}{c}
[x^4]\,t^2K_i(x)\\
[x^9]\,t^2K_i(x)\\
[w^3]\,K_i(w+r)\\
[w^4]\,K_i(w+r)
\end{array}
\right)_{0\le i\le3}.
\]
The exact polynomial certificate over \(\mathbf F_5[a,b,c]\) gives
\[
D(r)=D_0+D_5r^5+D_{10}r^{10},\qquad
\Delta^2\in (D_0,D_5,D_{10}).
\]
The external replay constructs the four rows and verifies a polynomial lift of \(\Delta^2\) into the three generators. Thus \(D(r)\) is nonzero for every smooth allowed branch pair, over any algebraically closed characteristic-five field. A generic \(P\) has zero dual kernel, proving properness in the anti-invariant sector. Its divisor has degree four, since the full restriction has degree eight and the elliptic invariant sector has degree four.

## The kernel bound and finite sources

For an inversion extension of \(X\), tame character lines of \(T/W\) are in the four cosets. Wild characters come from \(E\) by norm and pullback on \(\mathbf Z/5^j\) characters. If \(E\) is ordinary the formal direction is the completion of the elliptic pullback. The [formal Cartier formula](../../Theorems/jacobians/raynaud_theta_controls_unramified_cyclic_p_towers.md) bounds the contribution from each tame character by the restricted theta multiplicity at that point, uniformly through all wild levels. The invariant sector through zero on an ordinary \(E\) misses prime-to-five torsion. Indeed Frobenius on the trivial twist is nonzero, and the other points of its degree-four divisor are nonzero points in the kernel of \(F_E^*:\operatorname{Pic}^0(E^{(1)})\to\operatorname{Pic}^0(E)\), all of order five. Its formal contribution is zero at all tame twists. This removes four from the bound \(4\cdot8\). If \(E\) is supersingular there is no wild direction and the invariant contribution is one at zero, with no others. This removes three. Pullback of regular differentials injects Cartier kernels, so the bound applies to each second endpoint.

After pulling a separating second leg \(Z\to Y\) up to \(T\), kill \(M A_{5'}\) in the tame subgroup. Every discarded character misses theta, including its whole wild filtration, so its Prym is ordinary. Then kill \(5^N A_5\) in the wild subgroup. The formal theta contact at every retained character is at most eight. The [twisted Newton slope bound](../../Theorems/jacobians/raynaud_theta_bounds_newton_slopes_in_cyclic_p_towers.md) confines the newly discarded slopes to the two boundary intervals of width \(8/\varphi(5^{N+1})\). Thus the discarded Pryms contain none of the simple isogeny classes of \(JY\). By [isogeny descent](../../Theorems/jacobians/bounded_isogeny_multiplicities_force_curve_quotients_to_descend.md) the second leg descends to the quotient by the two killed subgroups. The quotient over \(X\) is étale, and an étale second leg remains étale.

For each double \(W\to X\), take the maximal tame abelian cover of \(W\) whose character group consists of the invariant \(M\)-torsion lines, together with the maximal cyclic \(5^N\)-level pulled back from \(E\) if ordinary. The tame group has size at most \(4M^2\), by the four cosets, and the wild group has size at most \(5^N\). The compositum is Galois over \(X\) with inversion action and dominates every descended source for that double. There are finitely many doubles, giving the list. Both pullbacks and descents through étale maps of the source preserve the normalized degree. On the finite list, the possible degrees to a fixed \(Y\) are integers bounded by Riemann–Hurwitz, so any nonempty set of such values has a maximum.

For the last assertion the [slope denominator bound](raynaud_theta_bounds_newton_slopes_in_cyclic_p_towers.md#a-single-bound-for-the-target-genus) puts at least one simple factor in the chosen range. The discarded abelian subgroup has orbit size at most \(4(h-1)\) on the étale map by the mixed case of isogeny descent. Its multiple by \(Q\) therefore fixes the map, exactly the claimed modification of the exponents. The same construction now gives the list.
