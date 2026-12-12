# The normalized atlas degree for coprime genus defects

For \(n=2m\), reducing \(5^n-3\) modulo \(5^m-3\) gives eight. Since \(a_m,a_n\) are odd, they are coprime. On a given span with a core take its [common effective orbicurve](../../Theorems/quotient_geometry/cored_orbifold_bridge.md). Equality of the atlas canonical degree ratios and coprimality give \(d_j=k a_j\) at each endpoint, with \(\deg\omega_{\mathcal S}=2/k\). An inertia order divides both \(d_j\) by uniformity of atlas fibres, hence divides \(k\).

For a tame core the [Dieudonné period obstruction](../../Theorems/cartier_and_spin/roquette_p_torsion_periods_separate_tame_common_quotients.md) gives a rational coarse curve. The tame hyperbolic area bound \(1/42\) gives \(k\le84\), and the tame equation \(k(-2+\sum(1-1/e_i))=2\), with \(e_i\mid k\), is exactly the [genus-two numerical test](../../Theorems/quotient_geometry/local_actions/genus_two_orbifold_bound_characteristic_five.md). If \(k=1\), there would be no marks, incompatible with positive area.

## Wild inertia after dividing the fibre counts

Write \(e=Qm_0\) at a wild mark, with \(Q=5^s>1\) and \(5\nmid m_0\). Its different is \(e-1+\epsilon\), where \(4\mid\epsilon\) and \(m_0\mid\epsilon\) by the [local inertia constraints](../../Theorems/quotient_geometry/local_actions/ramification_constraints.md). Thus its normalized contribution is \(1+(\epsilon-1)/e>1\). If the coarse genus were positive, \(2/k>1\) would contradict \(e\mid k\).

If there were two wild marks on the rational coarse curve, place them at zero and infinity and pull back \(dt/t\) to \(R_{5^j}\). It is regular, and at each point above either wild mark its order is \(\epsilon-1\ge3\). There are \(k a_j/e\ge a_j\) such points in each fibre, contradicting canonical degree \(2a_j\). Hence there is exactly one wild mark. If its normalized contribution is at least two, even one tame mark would give \(2/k\ge1/2\), incompatible with \(5\mid k\). Otherwise three tame marks would give \(2/k>1/2\). Two tame marks of orders other than \((2,2)\) would give \(2/k>1/6\), forcing \(k=5\) or \(10\). Neither admits the required tame divisors. With two marks of order two, the degree equation would be \(2=(k/e)(\epsilon-1)\), again impossible.

For one wild mark alone, set \(x=k/e\). The equation is \(2=x(\epsilon-1-e)\), so \(x=1\) or \(2\). Writing \(u=2/x\), the congruences \(m_0\mid u+1\) and \(m_0+u+1\equiv0\bmod4\) come from \(\epsilon=m_0 Q+u+1\). If \(x=1\), this gives \(m_0=1,\epsilon=Q+3\). If \(x=2\), it gives \(m_0=2,\epsilon=2Q+2\). For \(Q>5\), the first break would be at most one and two, respectively, by \(b(Q-1)\le\epsilon\). In the two cases the first-break Swan congruence requires \(b\equiv2\) and \(3\bmod5\), respectively. Thus \(Q=5\), leaving the profiles \((k,e,b)=(5,5,2)\) and \((20,10,3)\).

When there is one further tame mark of order \(N\), the normalized fibre counts \(x=k/(Qm_0)\), \(y=k/N\) give the integer equations
\[
 k=xQm_0=yN,\qquad 2=x(\epsilon-1)-y.
\]
All local bounds can now use \(2\) as the Euler number, since these are the actual normalized integers and the inertia is unchanged. For weak inertia the [two-point numerical reduction](../../Proofs/quotient_geometry/local_actions/support/weak_two_point_orbifolds_power_of_two_euler.md) gives \(Q\le7\), hence \(Q=5\), with \(k\le280\). Its argument uses just these two equations, \(\epsilon=Q-1\) and the tame character divisibility.

For nonweak inertia use the [two-point normalization and local reduction, §§2–3](../../Proofs/quotient_geometry/local_actions/support/two_point_nonweak_orbifold_local_reduction.md), replacing \(16\) by \(2\) in the normalization. With \(d=\gcd(x,y)\) and \(D=2/d\), the reduced integers satisfy
\[
x=da,\quad y=dQc,\quad m_0=ct,\quad N=at,\quad
\epsilon=cL,\quad ch=a+D,\quad Q+h=aL,\quad Q(c-a)\ge2a-D .
\]
Here \(D\in\{1,2\}\). If \(h=1\), the local reduction in §3 uses only these equations and the condition that \(D\) is a power of two. It gives \(D=1\) and the three rows \((a,Q,c)=(1,5,2),(3,5,4),(7,125,8)\), with \(t\le6,2,3\) respectively. Here \(d=2\), so \(k=daQct\le42000\). For \(h>1\) one has \(a<D\) by the displayed inequality and \(ch=a+D\). Hence \(D=2,a=1,h=3,c=1,\epsilon=Q+3\), and the same first-break argument forces \(Q=5\). Now \(t\mid L=8\) and \(k=5t\le40\).

## Removing cyclic wild quotients of larger break

A quotient of the full inertia at the unique wild mark onto \(C_5\) gives a cyclic extension of the completed coarse field. Put the wild mark at \(t=\infty\). An Artin–Schreier representative of this extension is a polynomial \(P(t)\) with exponents prime to five, by removing regular terms and fifth powers locally. If its break is \(b\), the global curve \(D:u^5-u=P(t)\) is a cyclic cover of the coarse line of genus \(2(b-1)\), unramified away from that mark and with exactly the chosen local extension there.

The normalization \(\mathcal S'\) of \(\mathcal S\) in \(k(D)\) is finite étale over \(\mathcal S\). Over the wild point the extension is already contained in the completed atlas disc, and away from it the extension is unramified. Pullback to either Roquette endpoint is a trivial \(C_5\)-torsor since the endpoint has five-rank zero. Choosing a component over each endpoint gives both endpoints as actual finite étale atlases of \(\mathcal S'\), whose coarse curve is \(D\). The same coprimality argument and coarse-genus obstruction apply to this new common orbicurve. Hence \(D\) is rational and \(b=1\). This discards the profile \(k=e=5,\ b=2\) from the one-mark case.

In the remaining one-mark profile the tame group of order two acts on the wild group \(C_5\) by inversion, since the break is three. The full inertia thus has no quotient of order five. A cyclic prime-degree quotient of the orbifold fundamental group of order different from five would give a tame cyclic cover of a rational line ramified at at most one point, impossible by Riemann–Hurwitz. A quotient of order five would be unramified since the inertia cannot surject onto it, also impossible. Therefore every finite quotient of this orbifold fundamental group is perfect.

The connected components of the fibre product of the two scheme atlases over \(\mathcal S\) are smooth projective curves with both projections finite étale. Over \(R_{5^n}\) each has degree at most the full fibre product degree \(k a_m\). This construction may replace the given shared source.

[Statement](../../Theorems/quotient_geometry/coprime_roquette_defects_bound_cored_span_degrees.md)
