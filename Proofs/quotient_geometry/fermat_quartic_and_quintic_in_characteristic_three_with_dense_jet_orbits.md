# Proof by changing the sign at one wild pole

[Statement](../../Theorems/quotient_geometry/fermat_quartic_and_quintic_in_characteristic_three_with_dense_jet_orbits.md). The compositum of the Artin–Schreier covers with parameters \(x+\lambda/x\) and \(x-\lambda/x\) has equations \(u^3-u=x,\ v^3-v=\lambda/x\). These two classes are independent by their distinct simple poles. At each point at most one ramifies, and both original covers have the same completed field there. Thus the normalized compositum is connected and étale of degree three over both. The curves \(H_\lambda\) are ordinary of genus two by Riemann–Hurwitz and Deuring–Shafarevich.

Use the [degree-five triangle](tame_covers/hyperelliptic_curves_with_three_totally_ramified_fibres_at_the_minimal_degree.md) with \(r=-1\). Write
\[
         ab=-t^5,\qquad (1-a)(1-b)=-(1-t)^5.
\]
In \(z=t+1\) the branch polynomial of the double is \(z^2(z^2+1)^2-(1-z^2)\). Substitution \(w=1/z\) and multiplication by \(-w^6\) gives \((w^3-w)^2-1\), the discriminant for \(x\) on \(H_1\). Thus the triangle result gives the two étale legs to \(H_1,C_5\) and also a span with Fermat of degree five. The [cubic differential criterion](../cartier_and_spin/the_critical_values_of_one_cubic_differential_in_characteristic_three.md) identifies \(H_{-1}\), whose discriminant is \((w^2+1)(w^4+1)\), with the Fermat quartic up to common cover. Compose by choosing connected components of étale fibre products.

## Two rotations

Use on \(H_1\) the point \(P\) with \(t=0,a=0,b=-1\). Here \(w=1\) and \(x=x_0\) with \(x_0^2=-1\). The self-product over \(a\) gives order-five rotations at \(P\) in the parameter \(a^{1/5}\), using normalization and any component through a chosen local branch. In \(\delta=w-1\), up to constant,
\[
 a^{1/5}\sim t\, b^{-1/5}\sim\delta+\delta^3+O(\delta^4).
\]
Indeed \(b=1+(1-t)^5+O(t^5)\), \(t=-\delta/(1+\delta)\), and the normalized factor from \(b\) is \(1-t-t^2+O(t^3)\).

Use the span over \(x\) to reach \(H_{-1}\) at \(x=x_0\), with its other coordinate \(v=-x_0=v_0\) satisfying \(v^3-v=x-1/x\). The double over \(v\) branches at the six points of \(\mathbf F_9\setminus\mathbf F_3\). Multiplication of \((v-v_0)/(v+v_0)\) by a primitive fourth root preserves this set, since it is a projectivity over \(\mathbf F_3\) by Frobenius conjugation. It lifts to an order-eight rotation in \(\rho=\sqrt{(v-v_0)/(v+v_0)}\) on the disc. In \(s=(x-x_0)/x_0\) one has
\[
 v-v_0=-(x-x_0)^2/x+O(s^6),\quad
 \rho\sim s+s^2-s^3+O(s^4),\qquad
 \delta^3-\delta=-x_0(s+s^2-s^3)+O(s^4).
\]
The middle expansion follows by extracting the inverse square root of \(1+s-s^2+O(s^3)\). Thus \(\rho\sim\delta-\delta^3+O(\delta^4)\). The projective classes differ, though the quadratic coefficients agree.

Finally the self-product over \(b\) links \(P\) to a point at \(w=\infty\), since \(t=-1\) gives \(a=b=-1\) and \(b\) is unramified there. The automorphism \(w\mapsto w+1\) fixes this point, as it lies over \(x=0\) or \(\infty\), and acts in \(1/w\) by a fractional linear substitution tangent to the identity with nonzero quadratic coefficient. Transport it back to \(P\). Conjugation preserves these two properties and the vanishing of \(B-A^2\) for a normalized jet \(\delta+A\delta^2+B\delta^3+\cdots\), since \(A\) and \(B-A^2\) add under composition and rescale under linear changes. Conjugate just the second rotation by this return. Its coordinate now differs from the first in both tests. The two-rotation theorem applies.
