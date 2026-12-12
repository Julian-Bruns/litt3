# Proof by changing the distinguished pair on five points

[Statement](../../Theorems/quotient_geometry/genus_two_primary_moves_in_characteristic_three_have_components_of_size_at_most_forty.md). We use [primary confluence](../../Theorems/quotient_geometry/confluent_terminal_primary_orbicurves_shimura_mod_five_marks_and_adjoint_trace_invariance.md). Two endpoints admit a common source with both monodromies primary for \(\ell\) precisely when their terminal \(\ell\)-orbicurves agree. One can choose any sequence of cyclic order-\(\ell\) stack quotients to reach the terminal object. In a tame line quotient double the weights at fixed points, taking an unmarked point to have weight one. Keep the weight on pairs. Equivalences that use several common sources give a single common source by taking connected components of successive étale fibre products.

## Odd primes

Every automorphism acts on the branch line of the hyperelliptic double, with kernel the hyperelliptic involution. An automorphism of prime order greater than three must have order five, since at most two of the six marks are fixed. Its branch set is projectively unique, one orbit and one fixed point. Thus there are no moves to a different curve for these primes.

For order three the action on the line is conjugate to translation by one. The branch points are two entire orbits. Translating the coordinate gives
\[
 y^2=(w^3-w)^2-\lambda ,
\]
which is \(H_\lambda\) by the discriminant of the quadratic for \(x\). The two standard forms \(dw/y,w\,dw/y\) are Cartier fixed, and their [quadratic differential](../../Theorems/cartier_and_spin/one_quadratic_differential_of_a_cartier_fixed_plane_in_characteristic_three.md) is \(c(dw/y)^2\) with \(c^3=-1-\lambda\). This follows from the sextic formula or directly by Cartier. Thus these curves are ordinary and the parameter is unique. Indeed a nonzero such square determines its prime-field line, whose two generators have the same square.

Quotient by translation on \(H_\lambda\). The marked line has the two local Artin–Schreier classes of \(x+\lambda/x\) up to prime-field scaling. There is no further order-three quotient, since an order-three projectivity cannot preserve two points. A genus-two partner has degree three over this stack by canonical degrees. It too must be a cyclic cubic. With the quotient lines identified, its completed fields at zero and infinity must be the same. Reducing the Artin–Schreier equation leaves just the two simple polar terms, each up to independent signs, since the base is rational and the constant is removable. These give exactly \(H_{\pm\lambda}\). The [sign change](fermat_quartic_and_quintic_in_characteristic_three_with_dense_jet_orbits.md) realizes the move.

## Powers of two

First quotient by the hyperelliptic involution. On the resulting six points of weight two, either no involution acts, in which case the class is a singleton, or one acts freely on the marks. Indeed if it fixes two, put its fixed pair at \(0,\infty\) and the other marks at \(\pm u,\pm v\). The involution \(z\mapsto uv/z\) acts freely on the six.

Quotient by a free action on the marks. The result is a set \(S\) of five points of weight two, with two distinguished as the branch values of this quotient. Reverse by placing the distinguished pair at \(0,\infty\) and taking the square roots of the remaining three points. Call this the pair construction.

* If \(S\) has no involution, it is terminal and all ten pair choices give distinct classes. Its automorphism group is trivial. An order-three element cannot preserve five points and an order-five orbit also admits a reflection. For any pair construction the involution of the six points giving \(S\) has normalizer of order two, since the normalizer descends to \(S\). It is therefore Sylow by the normalizer condition in a finite 2-group. So any isomorphism can be adjusted to respect these involutions, and must respect the distinguished pairs downstairs.
* Otherwise an involution fixes one mark and exchanges two pairs. Its other fixed point is unmarked. The quotient \(T\) has one point of weight four at infinity and three finite points of weight two. It is terminal unless these three form an arithmetic progression, by the description of affine involutions. In the terminal case there are at most three possible sets \(S\), by ramifying the reverse double at infinity and one of the three finite marks. Each \(S\) has at most six pair orbits under its involution. This gives the bound 18.
* In the progression case put the three finite points at \(0,1,-1\). Negation gives the triangle \((2,4,8)\), which is terminal. All three choices in the reverse double are equivalent by translations. They give \(S=\{\infty,1,-1,i,-i\}\), \(i^2=-1\).

These lists are exhaustive. Each nonsingleton candidate may itself be reduced by the free involution procedure, and the terminal lines at the different stopping steps have distinct signatures.

For the triangle case, rotations of the four finite points reduce the distinguished pairs to \(\{1,-1\},\{1,\infty\},\{1,i\}\). Apply respectively \((z-1)/(z+1),z-1,(z-1)/(z-i)\) before taking square roots. The resulting sextics are, up to scaling the coordinate, the three in the statement starting with \(H_{-1}\). They are distinct. The middle curve has three-rank one by Cartier. The last, after \(t=\sqrt i\,w\), has sextic \(-i w^6+w^4+w^2+i\). Its two standard forms are fixed and its quadratic differential has rank two, whereas that for \(H_{-1}\) is zero.

All three distinguished pairs contain \(1\). Over the five-point line, the composite degree-four cover for a pair \(\{1,v\}\) is biquadratic. It is the compositum of the quadratic covers branched at \(\{1,v\}\) and at \(S\setminus\{1\}\), as seen by pulling the second one up to the first. For two distinct choices the common quadratic factor gives compositum degree eight. The induced doubles are étale since the ramification sets and tame indices agree.

## Which five-point sets allow a cubic move?

For \(H_\lambda\) negate \(w\) on the branch line. This gives
\[
 S(a)=\{\infty,0,a^2,(a-1)^2,(a+1)^2\},\qquad \lambda=(a^3-a)^2 .
\]
We give the small exceptional-parameter calculation in detail. Define
\[
 A(L)=L^3+L^2-L+1,\quad B(L)=L^2-L-1,\quad C(L)=L^3+L^2+L-1.
\]
Use the labels \(I,O,P,Q,R\) in the displayed order for \(S(a)\). Replacing \(a\) by \(\pm a+j\), \(j\in\mathbf F_3\), permutes the last three arbitrarily.

To distinguish a new ordered pair send its entries to zero and infinity. For the other three coordinates \(s_1,s_2,s_3\) the condition to have this same presentation is \(e_1^2=e_2\), using elementary symmetric functions. Indeed the three original squares have sum \(-1\), second elementary function \(1\) and product \(\lambda\). If the condition holds then \(e_1\ne0\) by separability, so rescale to sum \(-1\) and recover the new parameter \(-e_3/e_1^3\). The resulting cubic is \(s^3+s^2+s-\lambda_{\rm new}\).

The tables give the vanishing tests up to factors invertible for \(a\notin\mathbf F_3\). In the first table use \((z-u)/(z-v)\) for the ordered pair \((u,v)\), dropping a factor involving infinity. In the second, put the fixed point at infinity by inversion after translation, or keep it there. Test equality of the two pair sums. Write \(r=a^4+a^2-1,\ s=a^3-a^2+1,\ t=a^3+a^2-a+1,\ u=a^6-a^2+1\).

| Ordered pair | Numerator of \(e_1^2-e_2\) |
|---|---|
| \(O,I\) | zero |
| \(I,O\) | \(\prod_{j\in\mathbf F_3}((a+j)^2+1)\) |
| \(I,P\) or \(P,O\) | \(u\) |
| \(P,I\) | unit |
| \(O,P\) | \(r\) |
| \(P,Q\) | \(((a+1)^2+1)t\) |

| Fixed point | Exchanged pairs | Difference of sums |
|---|---|---|
| \(I\) | \(OP,QR\) | unit |
| \(O\) | \(IP,QR\) | \(r\) |
| \(P\) | \(IO,QR\) | \(a^2+1\) |
| \(P\) | \(IQ,OR\) | \(s\) |

For example the last row compares \(1/(1+a)\) with \(-1/a^2+1/(1-a)\). The rows exhaust the possibilities by permutation of \(P,Q,R\). Multiplying each test factor over \(\pm a+j\) gives, up to sign, respectively
\[
\begin{array}{c|ccccc}
 \text{factor}&a^2+1&r&s&t&u\\ \hline
 \text{product}&(\lambda+1)^2&B(\lambda)^2&C(\lambda)&C(\lambda)&A(\lambda)^2 .
\end{array}
\]
These identities follow by substitution of \(a^6+a^4+a^2\) for \(\lambda\).

Consequently outside \(-1\) and the roots of \(A,B,C\), the class has ten members and only one parameter permitting a cubic move. This also applies at \(\lambda=1\), proving the claim about the thirteen members, since only \(H_{-1}\) in the triangle list has quadratic differential of rank at most one on an ordinary curve.

## Bounding whole components

The roots of \(A,B,C\) are distinct from each other, from their negatives and from \(\pm1\), by the three irreducible polynomials over \(\mathbf F_3\) and their negatives. For a root of \(A\) the set \(S\) is terminal. Choose the parameter \(a\) with \(u=0\). The ordered pair \(I,P\) gives \(-a^2\lambda=\lambda^3\) by \(a^6=a^2-1\). Thus the three conjugate parameters are all in this same ten-member class. No other parameter can occur in it, since \(B,C,-1\) give nonterminal sets and the nonexceptional parameters have unique presentations. Each of the three negatives has its own ten-member class. This gives exactly forty.

For completeness the remaining exceptional classes cannot merge three cubic moves. At a root of \(B\) take \(r=0\) and use the involution fixing \(O\). At a root of \(C\) take \(s=0\) and use the involution fixing \(P\). The triples of finite points of \(T\), up to affine transformation, are \(\{0,1,\tau\}\) where respectively
\[
 \tau=\left(1+\frac{a^2}{(a-1)^2}\right)^2=-a^2-1,\qquad
 \tau=\left(1-\frac{a+1}{a^2}\right)^2=a^2-a-1.
\]
Indeed in the inverted coordinate square the distances from the common midpoint of the two pairs. Neither triple is a progression. The first parameter lies in \(\mathbf F_9\setminus\mathbf F_3\), the second in \(\mathbf F_{27}\setminus\mathbf F_3\), so their six possible reorderings cannot coincide across types. In the latter case \(\tau^3=\tau+1\) and \(\tau^9=\tau-1\). Neither is among \(\tau,1-\tau,1/\tau,1/(1-\tau),1-1/\tau,\tau/(\tau-1)\), since any such equality would give a nonzero polynomial of degree at most two. Hence the three classes for \(C\) are separate. A terminal \(T\) thus has at most two parameters for cubic moves. Including the ten-member classes for their negatives gives at most \(18+20\) members.

All other components either have no cubic move or consist of two ten-member classes joined by one such move. This proves sharpness and the generic count.
