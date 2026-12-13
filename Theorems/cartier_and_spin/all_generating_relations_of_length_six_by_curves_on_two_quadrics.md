# All generating relations of length six by curves on two quadrics

Work over an algebraically closed field of characteristic three. Consider six distinct [Tango classes](tango_triples_in_characteristic_three_give_artin_schreier_coordinates.md) whose differences generate the canonical line and which admit an affine relation involving all six. Split them into two ordered triples with traces \(h,\epsilon h\), where trace means the sum of logarithmic derivatives in any common frame. Here \(\epsilon=-1\) for six equal signs and \(+1\) for three signs of each kind.

## Classification by the image

Take the quadric \(Q=\mathbf P^1_z\times\mathbf P^1_v\). Write \(i^2=-1\). Use the following coordinates and derivation \(\partial\) on its affine chart.

| \(\epsilon\) | \((z,v)\) | \((\partial z,\partial v)\) |
|---|---|---|
| \(-1\) | \((t+i u,t-i u)\) | \((v-z^3,z-v^3)\) |
| \(+1\) | \((t+u,t-u)\) | \((z-z^3,v-v^3)\) |

Take an integral curve \(D\subset Q\) of bidegree \((a,b)\), contained in no hyperplane under the Segre embedding. Require its affine equation \(F\) to divide \(\partial F\). On its normalization \(Y\) use
\[
            h=\frac{dz}{\partial z}=\frac{dv}{\partial v}.
\]
Let \(P\) be the reduced divisor where any of \(h,zh,vh,zvh\) has a pole. These poles are simple and lie over the nine finite zeros of \(\partial\) or the corner \((\infty,\infty)\).

The complete numerical test for such an image is
\[
                      2g_Y-2+\deg P=a+b .
\]
For a passing image, the sources are exactly the connected smooth projective curves \(X\) with a finite separable map to \(Y\), étale off \(P\) and with **different equal to index** over \(P\). There is always such a source. The two triples on it are \([(t-j)dt]\) and \([(u-j)du]\) for \(j\in\mathbf F_3\), using the pulled back functions.

## Images missing all ten points

Then \(\partial F=0\), both \(a,b\) are positive multiples of three, and the test reduces to immersion of \(Y\to Q\) at every point. The sources are precisely the connected étale covers of \(Y\).

For six equal signs every such equation, up to scalar, is
\[
 F=A^3+G B^3+G^2 C^3,\qquad
 G=zv^3-vz^3+(v^2-z^2)/2 .
\]
With \((a,b)=(3m,3n)\), the three coefficients have bidegrees \((m-j,n-j)\) for \(j=0,1,2\) respectively, using homogeneous sections and zero for negative degrees. On the [surface](six_tango_classes_on_a_quadric_and_a_cubic_in_characteristic_three.md) written \(E^3=G\), the lifted image has equation \(A+EB+E^2C=0\). For a passing image,
\[
          g_Y=1+3(m+n)/2,\qquad
          p_a(\text{lifted image})=1+3mn .
\]
The lift is smooth only for \(m=n=1\). Every passing image with these degrees gives a smooth hyperplane section.

The criterion classifies possible images. It does not put a specified curve on a prescribed tower.

[Proof](../../Proofs/cartier_and_spin/all_generating_relations_of_length_six_by_curves_on_two_quadrics.md)
