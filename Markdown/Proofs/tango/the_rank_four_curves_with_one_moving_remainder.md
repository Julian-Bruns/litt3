# Proof by the osculating planes and a pencil of cube ratios

[Statement](../../Theorems/tango/the_rank_four_curves_with_one_moving_remainder.md)

## A second use of the alternating relation

First prove the separate criterion for \(V\). Put \(H=V^\vee\). In the frame of a separating coordinate write \(v_i\in H\) for the Hasse derivative of order \(i\) of the row of coefficients, with \(v=v_0\). Write
\[
                 L=v\wedge v_1,\qquad
                 A=\langle L\rangle=\ker(\rho:\wedge^2 H\to k).
\]
Here the common cover uses all general points. The nonzero alternating form \(\rho\) is unique up to scale by the dimension hypothesis. Since the cubes of all four sections are in the Wronskian span, there is a linear surjection
\[
                \pi:A\longrightarrow H^{(1)},\qquad \pi L=v^{[3]} .
\]
Consequently the alternating form \(\eta=\pi^*\rho^{(1)}\) on \(A\) has the rank of \(\rho\) and satisfies
\[
                  \eta(L,D^{(3)}L)=0
\]
since \(\pi D^{(3)}L=v_1^{[3]}\).

Let \(P=\langle v,v_1,v_3\rangle\). Both \(v_2,v_4\) lie in \(P\). Thus \(L,D^{(3)}L\) span \(A\cap\wedge^2 P\) at a general point. Indeed
\[
                 D^{(3)}L=v_3\wedge v_1+v\wedge v_4
\]
by the Hasse product and iteration laws. These two bivectors are independent and \(\rho|_P\ne0\) generically. If the restriction vanished, all these planes would contain the radical of a rank-two form, contradicting the quadric hypothesis.

It follows that \(\eta\) vanishes on \(A\cap\wedge^2 P\) for **every** hyperplane \(P\subset H\) with \(\rho|_P\ne0\). Indeed the condition is quadratic in the hyperplane coordinates. Wedge the three basis bivectors of \(\wedge^2 P\) together and contract with \(\rho\) to obtain the Plücker point of that two-space. This expression has degree two since \(\det(\wedge^2 P)=(\det P)^2\), with \(\det P\) the tautological line up to a constant on the dual projective space. Pair with \(\eta\) and use the quadric hypothesis.

## The relation must be decomposable

If \(\rho\) had rank four, the Plücker pairing \(B\) on \(\wedge^2 H\) given by exterior product with values in \(\det H\simeq k\) would be nondegenerate on \(A\). Indeed the dual vector to \(\rho\) would have nonzero square. For any two \(B\)-isotropic bivectors in \(A\) orthogonal to each other, the two corresponding lines meet and hence lie in a common plane. The preceding result applies to that plane since \(\rho\) has rank four. So \(\eta\) vanishes on the pair.

For every isotropic \(l\ne0\) this says \(\eta(l,-)\) is a multiple of \(B(l,-)\), since the isotropic vectors of \(l^\perp\) span it. The latter follows by passing to the nondegenerate three-dimensional quotient by \(l\). Thus the entire irreducible spanning quadric consists of eigenvectors of \(B^{-1}\eta\). It must lie in one eigenspace. A scalar multiple of \(B\) cannot be nonzero alternating, a contradiction.

Now let \(R\) be the two-dimensional radical of \(\rho\), and write \(H=M\oplus R\), with basis \(m_1,m_2\) of \(M\). Then
\[
          A=(M\wedge R)\oplus\wedge^2 R .
\]
For \(0\ne r\in R\) and arbitrary \(a,b\in R\), use \(P=\langle m_1+a,m_2+b,r\rangle\). The form \(\eta\) vanishes on the pair \((m_1+a)\wedge r,(m_2+b)\wedge r\). Varying \(a,b\) shows that \(\eta\) kills \(\wedge^2R\), and that it vanishes on \(M\wedge r\) for each \(r\).

Write \(\eta\) as the wedge of two independent linear forms on \(M\otimes R\). As maps \(R\to M^\vee\) their values are proportional at each \(r\). Neither is invertible, since that would make the other a scalar multiple. Thus both have rank one with the same image line \(k a\subset M^\vee\).

Identify \(M^\vee=R^\perp\subset V\), and choose \(b\) completing \(a\) to a basis of \(R^\perp\). The two factors of \(\eta\) span the pullbacks of \((R^\perp)^{(1)}\), since \(\rho\) is a multiple of \(a\wedge b\). Evaluated on \(L\) they therefore span \(\langle a^3,b^3\rangle\). On the other hand their common image line says this common cover is \(W(a,V)\). We have proved
\[
            W(a,b)=0,\qquad W(a,V)=\langle a^3,b^3\rangle .
\]

## Recovering the function field

Take \(c,d\in V\) with \(W(a,c)=a^3,\ W(a,d)=b^3\). These complete a basis. For rational functions \(f,t,g\) it has the form
\[
             (a,b,c,d)=a(1,f^3,t,f^9t+g^3),\qquad dt=a .
\]
Indeed \(W(a,b)=0\) gives the cube ratio, and the two other Wronskians give the stated derivatives. Now the six Wronskians divided by \(a^3\) are
\[
                       0,\ 1,\ f^9,\ f^3,\ f^{12},\ -g^3 .
\]
Thus the **cube roots** of the Wronskians divided by \(a\) span \(1,f^3,f,f^4,g\). The cube inclusion gives
\[
 t=S(f)+A_0 g,\quad f^9t+g^3=T(f)+B_0 g,\qquad
 S,T\in\langle 1,f,f^3,f^4\rangle .
\]
Since \(V\) gives a birational map, \(k(Z)=k(f,g)\). We get
\[
             g^3-(B_0-A_0 f^9)g=T(f)-f^9 S(f).
\]
The right hand side has degree at most thirteen. The coefficient \(B_0-A_0 f^9\) is nonzero, since a purely inseparable extension of a rational function field in one variable would be rational. A reducible cubic could give at most the rational quadratic resolvent \(k(f)(\sqrt{B_0-A_0 f^9})\), also impossible.

If \(A_0=0\), scaling gives the cyclic model. Otherwise write \(B_0-A_0 f^9=\kappa^2(f-f_0)^9\) and put \(f=f_0+w^{-2}\). On the quadratic extension \(y=w^9 g/\kappa\) satisfies an Artin–Schreier equation with right side
\[
           w^{27}\big(T(f)-f^9 S(f)\big)/\kappa^3 ,
\]
an odd polynomial of degree at most 27. Subtracting odd Artin–Schreier coboundaries gives degree at most 25 and preserves the action \((w,y)\mapsto(-w,-y)\). Its quotient has field \(k(f,g)\). This proves the separate criterion.

## The two spaces of the rank-four tensor

For \(X\) in the first assertion use the [tensor and rank theorem](a_moving_single_remainder_and_the_last_nonzero_cartier_power.md). Write \(q=3^e\) for the power killing Cartier for the first time, \(Z=X^{(-e)}\), and \(U,V\) for the four-spaces on \(X,Z\) in a minimal expression of the tensor. Its Wronskian identity implies that the Wronskian spans contain \(U^{[3]},V^{[3]}\). If their dimensions are \(r,s\), then \(r+s-6\le4\) by the rank inequality for a product through the exterior square. Neither dimension can be four by the [full-span theorem](generating_linear_series_closed_under_roots_of_wronskians_are_hermitian_planes.md). Thus both are five.

The image of \(U\) lies on no quadric. An irreducible quadric containing it would contain all its general tangent lines, since the four forms are exact and their coefficient vector has zero second derivative. On a smooth quadric this makes one ruling coordinate have zero derivative. In Segre coordinates it gives two independent pairs with zero Wronskian. On a cone three of the coordinates have ratios \(1,t,t^2\) and tangency forces \(dt=0\), again giving at least two relations. Both contradict rank five. Reducible quadrics are excluded by nondegeneracy.

The map given by \(U\) is birational. It is separable, and a slice in \(U\) given by a general tensor parameter has a unique point of order one modulo three. This point moves, so its general fibre is étale and avoids the fixed divisor. All points of that fibre have the same order, forcing degree one.

At a general \(z\) the hyperplane given by \(U\) at \(F^e z\) has contact at least \(q\) with the \(V\)-curve by the tensor theorem. Here \(e\ge2\). For a four-space of exact forms the generic orders begin with \(0,1\) and exclude two. The [digit property](generating_linear_series_closed_under_roots_of_wronskians_are_hermitian_planes.md) then forces orders \(0,1,3,9\) and \(q=9\). The above hyperplane is the osculating plane. These planes lie on no quadric by the result for \(U\).

Finally the \(V\)-map is separable since it has nonzero Wronskians. Its osculating planes factor rationally through its image, as one can compute them in a separating coordinate from the image. Their field is \(k(Z)^9\) by birationality for \(U\). Thus the \(V\)-map is itself birational. Apply the criterion to \(Z\) and twist back. The [digit test](a_digit_test_for_one_moving_remainder_on_artin_schreier_cubics_and_their_involution_quotients.md) at \(e=2\) now gives exactly the two rows and their converse.

In genus nine the rank theorem gives \(e\ge2\), \(3\le m\le9/e\), and excludes rank three. Hence \(m=4\), as claimed.
