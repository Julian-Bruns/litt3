# A bound on a union of curves in a ruled surface

[Statement](../../Theorems/curve_arithmetic/zero_trace_in_degree_three_and_the_flexes_of_a_plane_quartic.md).

## From trace to complete pencils

If \(g\) factors through \(f\), the trace is the pullback on regular forms from \(Y\) to \(X\) multiplied by \(\deg f\), impossible. Primality therefore makes \(W\) the normalization of the joint image. At a general \(x\) the divisor \(D_x=g_*f^*x\) has distinct points moving with nonzero velocities. The derivative of \(x\mapsto[D_x]\) is dual to the trace, by summing on these sheets. Thus the class map factors through Frobenius. If it is constant use [zero mixed norm](zero_mixed_norm_reconstructs_etale_spans_over_pencils.md).

Otherwise \(h^0(D_x)\ge2\) by the nonzero tangent along a fibre of the Abel map, and equality holds everywhere by Clifford and Riemann–Roch. Degree two is impossible since the hyperelliptic pencil is unique. In degree three this gives a complete curve of basepoint-free pencils. Indeed the family of lines with its two-dimensional space of sections is pulled back through Frobenius, up to a line from \(X\), by base change. At a base point \(y\) on a special fibre both sections in such a frame would evaluate at \(y\) to order at least \(p\) on \(X\). The section defining the incidence has order at most three there, since every branch is étale over \(Y\).

By the [classification of varying trigonal pencils](../jacobians/curves_of_pencils_and_their_first_unstable_frobenius_pullback.md#evaluation-degree-three) the only possibility is a plane quartic \(Y\) with pencils \(K_Y(-P)\). The point \(P\) is recovered from the class by the Abel embedding. Hyperelliptic \(X\) cannot map nontrivially to this \(Y\), since pushing forward the hyperelliptic fibres would give a moving system of degree two on \(Y\).

## The incidence on its own parameter curve

The map \(X\to T\) is separable by the velocities of the general divisor. On \(T\) write the point map as \(F^n v\) for \(v:T\to Y^{(-n)}\) separable of degree \(d\) and \(q=p^n>1\). The family of divisors pulls back to the original incidence. Thus its normalization \(W_T\) is connected and \(W\to W_T\to Y\) consists of étale maps, since their composite is étale. Over a point of \(T\), every pair of points on \(X,W_T\) occurs on the normalized product. Its projections are étale, so the two local indices are equal for every pair. They are all one or all three. Conversely the matching tame local extensions coincide. Riemann–Hurwitz gives \(2e=3c+t\).

Set
\[
  E=\ker(H^0(K_Y)\otimes\mathcal O_Y\to K_Y),\qquad
  S=\mathbf P((F^n)^*E)\longrightarrow Y^{(-n)}
\]
using lines. The chosen line through \(P\) gives a curve \(D\subset S\) normalized by \(T\). Indeed the data recover the residual divisor, which already generates \(k(T)\). The tautological subline has degree \(-e-qd\), since evaluation at a general point of \(Y\) counts the \(e\) residual points and the degree-\(qd\) point map. Write
\[
                 k_D=\deg_T T_{S/Y^{(-n)}}=2e-2qd
\]
using \(\deg E=-4\).

In a frame pulled back through Frobenius the fibre coordinate of the line has a derivative independent of the frame as a vertical tangent vector. Its zero divisor has degree \(2c+k_D\). First work at an unramified fibre of \(W_T\to T\), around a residual point of multiplicity \(j\). Choose a generator of the pencil nonzero there as the second generator. The local incidence equation has the form
\[
                  s_0(u,z)+\tau(u)s_1(u,z)=0
\]
with \(\tau(0)=0\), \(s_1\) a unit and the dependence of both generators on the parameter \(u\) through \(u^q\). These are sections of the **residual** pencil, including when the point equals \(P\). Since the normalization is étale over \(Y\), evaluation at \(z=0\) has order \(j\). Hence \(\tau\) has order \(j\) and the derivative has order \(j-1\). All multiplicities in the fibre agree. If \(j=3\), the initial form is a sum of nonzero multiples of \(u^3,z^3\). There are three distinct tangents, and this is an unramified fibre of \(W_T\to T\). At a ramified fibre there is just one branch, étale over \(Y\). The incidence there is smooth, since the projection to \(Y\) on the normalization is a local coordinate. The same equation now has order one on \(z=0\), so the derivative is a unit.

Consequently
\[
            2a=2c+k_D=5c+t-2qd .
\]
Each of these \(a+t\) special values gives a line of section \(3Q+P\) on \(Y\), hence a flex. There are at most 24 flexes. Indeed the canonical Wronskian of order two has degree 24, and is nonzero since the vanishing orders \(0,1,j\) at any point have \(2\le j\le4<p\).

## Adding every distinct curve at once

Fix \(q\) and take any finite union of distinct such curves in \(S\). Use \(d,c,e,t,a,k\) for the corresponding sums. For each of the at most 24 flexes write \(a_i,m_i\) for the counts of colliding fibres and of all special fibres there, padding with zeros. Write \(m=a+t\).

The reduced union has self-intersection \(dk\). Indeed in the numerical group of a ruled surface the relative tangent class has square zero and degree two on a fibre. Pair with it and a fibre to see the formula. Its canonical intersection is \(4d-k\). Thus twice the total singularity defect is
\[
                 dk+4d-k-2c=d(k+4)-2a .
\]
All branches for one flex meet at the same point of the surface, since \(3Q+P\) determines the projected point and the line. Two of them meet with multiplicity at least one, or at least three if both are collision branches. In the latter case each has order three in the same vertical coordinate. After taking cube roots of that coordinate as local parameters on the branches, the three differences of base coordinates, one for each choice of a cube root of unity, vanish at least once. Their orders add to the intersection multiplicity by factoring the equation of the second branch over the common tame cubic extension.

Hence
\[
       d(k+4)\ \ge\ \sum_{i=1}^{24}\big(m_i(m_i-1)+2a_i^2\big),
       \qquad 5k=4a+2m-4qd .
\]
Bounding both square sums by Cauchy–Schwarz gives
\[
  (m-24d/5-12)^2+2(a-24d/5)^2
    \le R=\tfrac{96}5\big((18/5-q)d^2+11d+15/2\big).
\]
In particular \(q\le22\), hence \(n=1\). For \(p\ge11\) one has \(d=1\), so \(c=2\), \(e=p-2+a\) and \(3a+2p-10=m\le24\). This gives all the last three rows.

For the other two rows use \(e=(2a+m+3pd)/5\), whence
\[
      5e\le (72/5+3p)d+12+\sqrt{3R}.
\]
This suffices at \(p=5,\ d\le6\) and \(p=7,\ d\le2\). For the three remaining possibilities use the integral bound
\[
       d(4pd-20)\le\sum_i
             \big(4d a_i-10a_i^2+2d m_i-5m_i(m_i-1)\big).
\]
At \(p=5,d=8\) the right side is at most \(24\cdot46<1120\). At \(p=5,d=7\) each summand is at most \(36\), attained at \((1,2)\). The loss is at least \(2a_i+m_i-4\), by the two integer quadratics. Total loss at most 24 gives \(2a+m\le120\), hence \(e\le45\). At \(p=7,d=3\) equality at \(24\cdot8\) forces \((a_i,m_i)=(1,1)\) everywhere and \(e=27\). As the sums hold for every finite subcollection, they also prove finiteness.
