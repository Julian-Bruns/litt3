# Proof of the sharp genus-two atlas bound

[Statement](../../Theorems/towers/genus_two_orbifold_bound_characteristic_five.md).

Write \(B\) for the coarse curve and \(e_i,\delta_i\) for inertia orders and different exponents. The canonical degree formula gives
\[
             2=n\left(2g(B)-2+\sum_i\delta_i/e_i\right).
\]
Indeed in a local disc chart the pullback of a coarse differential acquires the different and the central point has weight \(1/e_i\). For atlases with coprime genus defects the degrees are \(a_i(2/\deg\omega_{\mathcal S})\). Each is divisible by every inertia order since inertia acts freely on the sheets. Taking a Bézout combination proves the two numerical hypotheses.

If \(g(B)\ge2\) this gives \(n=1\). If \(g(B)=1\), some stacky point contributes at least \(1/2\), so \(n\le4\). Assume \(B=\mathbf P^1\).

## The tame numerical list

A tame hyperbolic signature has positive orbifold canonical degree at least \(1/42\) by the triangle-signature inequality, so \(n\le84\). There are at least three marks by positivity. Seven or more would contribute at least \(7/2\) before subtracting the coarse canonical term two, giving \(2\ge3n/2\) and contradicting \(n\ge2\). For each \(2\le n\le84\), take the sorted tuples of length three through six from the divisors \(e\ge2\) of \(n\) with \(5\nmid e\). Keeping precisely the solutions of
\[
\sum_i(n-n/e_i)=2n+2
\]
gives the eight signatures with four or more marks and the sixteen triangles in the statement.

## The wild numerical list

At a wild point put \(Q=|I_1|\), \(m=e/Q\), and \(\epsilon=\sum_{j\ge1}(|I_j|-1)\). Then \(\delta=e-1+\epsilon\), \(4\mid\epsilon\), and \(m\mid\epsilon\) by the [tame-character and Swan lemma](../../Theorems/towers/ramification_constraints.md). In particular \(\delta-e\ge3\). Two wild values would contribute at least \(2n+6\) after multiplication by \(n\). One wild and two tame values already contribute at least \(2n+3\). Both exceed \(2n+2\).

## A single calculation for one or two marks

Write \(e=QT\), with \(5\nmid T\), and let \(m\) be the other tame order or one if absent. Put \(x=n/e,\ y=n/m\). Then
\[
             xQT=ym,\qquad x(\epsilon-1)-y=2 .
\]
Divide by \(d=\gcd(x,y)\mid2\), writing \(D=2/d\). Since \(Q\mid y\), write \(x=da,\ y=dQc\). Coprimality gives \(T=ct,\ m=at\). Using \(T\mid\epsilon\) gives
\[
 \epsilon=cL,\quad t\mid L,\quad
 h=(a+D)/c\in\mathbf Z_{>0},\qquad aL=Q+h .
\]
In particular \(\epsilon=1+(Qc+D)/a\le 3(Q+1)\).

**Suppose \(Q>5\).** If \(\epsilon=Q-1\), put \(j=a-c\). Then \(Qj=2a+D\), so \(j>0\) and \(c\mid j+D\). Hence \((Q-2)j=2c+D\le2j+3D\), impossible for \(Q\ge25\).

Thus \(\epsilon\ge Q+3\) and \(Q(c-a)\ge2a-D\ge0\). Equality \(c=a\) forces \(a=c=1,\ D=2,\ \epsilon=Q+3\). The first break \(b\) would be one by \(b(Q-1)\le\epsilon\), contrary to \(5\mid\epsilon+b\). Hence \(c>a\), and \(c\mid a+D\) gives \(c=a+D\). Now \(aL=Q+1\equiv2\bmod4\) and \(4\mid cL\). Since \(a,c\) are coprime, \(a\) is odd, \(c\) even and \(D=1\). If \(a=1\) then \(\epsilon=2(Q+1)\) forces \(b\le2\) while \(b\equiv3\bmod5\). For \(a\ge3\) the same inequality gives \(b=1\).

Write \(5^s=[I_1:I_2]\), \(H=5^{\lceil s/2\rceil}\) and \(\kappa=H^2/5^s\in\{1,5\}\). Tame action and Swan divisibility give
\[
 c\mid 5^s-1,\qquad H\mid 2c-1
\]
since \(a(\epsilon+1)=cQ+2c-1\). Write \(2c=Hj+1\), so \(j\equiv3\bmod4\). Then
\[
 v=\frac{\kappa j^2-1}{c}=\frac{2(\kappa j^2-1)}{Hj+1}
\]
is a positive integer since \(H^2\equiv\kappa\bmod c\) and \(Hj\equiv-1\bmod c\). It is less than four since \(j<2H/\kappa\). Reducing modulo \(j\) gives \(j\mid v+2\), forcing \(j=3,v=1\). Thus \(H=6\kappa-1\). Only \(H=5\) is a power of five, so \(s=2, c=8,a=7\).

The next break is at least six by the break congruence. Therefore
\[
 (Q+15)/7=\epsilon-(Q-1)\ge5(Q/25-1),
\]
so \(Q\le125\). Since \(7\mid Q+1\), we get \(Q=125\) and equality. This fixes the filtration. The conditions \(8t\mid24\) and \(t\mid18\) give \(t=1,3\).

**Suppose \(Q=5\).** Now \(\epsilon=4b\le18\). For \(b=1,2,3,4\) and \(T\mid4b\), take the integers \(1\le m\le5T/(4b-3)\) prime to five. Keep exactly those with
\[
 x=\frac{2m}{m(4b-1)-5T}\in\mathbf Z_{>0},\qquad m\mid 5Tx.
\]
These bounds and tests are the two starting equations with \(x\ge1\). They give respectively four, six, four and zero rows with \(n=5Tx\).

## Attainment and the cored consequences

The [Hermitian sextic quotient](../../Theorems/towers/hermitian_genus_two_test.md) realizes degree \(42000\) on Bolza.

The largest lower break in the census is six. Lower numbering on an actual subgroup is obtained by intersection, giving the bound on individual elements. On the Hermitian curve in affine coordinates \(v^5+v=u^6\), translation \(v\mapsto v+c\) for nonzero \(c^5+c=0\) lies in the projective unitary group. At infinity \(u/v\) is a uniformizer, with \(v_\infty(u)=-5,\ v_\infty(v)=-6\). The change in this uniformizer has valuation seven, giving break six.

Use the [cored-span bridge](../../Theorems/towers/cored_orbifold_bridge.md) only for a common cover with a core. It supplies a common effective orbifold. If the other endpoint \(T\) has genus \(h\), equality of the orbifold canonical degree gives \(\deg(T/\mathcal S)=(h-1)\deg(X/\mathcal S)\). With either endpoint fixed, apply [bounded-atlas partner finiteness](../../Theorems/towers/bounded_atlas_partner_finiteness.md) to the resulting uniform bound for its own atlas degree.

## Detecting the full common field

Two independent shared tensors give a nonconstant common ratio. Conversely take the full orbifold of a cored common cover. Its canonical degree is \(2/n\). If \(n\le14000\), the [recovery bound](cored_ring_and_marking_spectrum.md) applies since \(20999\cdot 2/n>2\). The only larger case has \(n=42000\) and orders \(3000,21\), both dividing \(21000\). Thus at weight \(21000\) no rounding occurs on the coarse line and the divisor has degree one. Its ratios generate that line.
