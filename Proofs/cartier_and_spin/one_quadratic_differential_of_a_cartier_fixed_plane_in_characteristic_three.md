# Proof by reconstructing the square of the derivative from three Cartier values

[Statement](../../Theorems/cartier_and_spin/one_quadratic_differential_of_a_cartier_fixed_plane_in_characteristic_three.md). In a local frame the twisted Cartier operator satisfies \(\mathcal C_2(a^3 b)=a\,\mathcal C(b)\) for rational forms. Thus changing \(w\) to \(w+h\) leaves \(J\) unchanged. The same holds for exchange and signs, which completes basis independence.

Set \(t=w/h\). It is separating, since a cube \(t\) would give \(w=t^{1/3}h\) by Cartier fixedness, forcing \(\mathbf F_3\)-dependence. Write \(z=dt/h=W/h^3\). In the basis \(1,t,t^2\) over the cubes write \(z^2=a_0^3+t a_1^3+t^2a_2^3\). Then \(h=z^{-3}z^2 dt\) gives
\[
       a_{2-i}=\mathcal C(t^i h)/h\quad (0\le i\le2).
\]
Consequently \(a_2=1,\ a_1=t,\ a_0=J/h^2+1+t^2\). Cubing and substituting proves the Wronskian identity.

## Zeros and residues

For any basis \(a,b\) one has
\[
                J/a=(\mathcal C-1)(b^2/a)-a .
\]
At a zero of \(a\) of order \(m\), the form \(b^2/a\) has a pole of order \(m\). Cartier strictly reduces this order when \(m>1\), and takes the cube root of the residue for a simple pole. Hence the condition at that line means precisely that \(J\) vanishes on the entire divisor of \(a\). The four divisors are pairwise disjoint. Two already account for the degree of \(K^2\), proving both local assertions.

## The target

If \(J=Ah^2+Bhw+Cw^2\), the identity gives the claimed equation. The derivative of its right side is \(t^3-t\). For \(A=C=0\) the leading coefficient is one and the three finite critical values are \(1,1+B^3,1-B^3\), proving the squarefreeness test. At \(J=0\) the substitution \(x=z-(t^3-t)\) gives the stated Artin–Schreier equation with \(z=-(x+1/x)\).

When the sextic is squarefree its smooth completion has genus two. Its regular basis \(dt/z,t\,dt/z\) is Cartier fixed by the same calculation, hence it is ordinary. The map is separable by the choice of \(t\). The pullback basis generates \(K_X\), so the different vanishes. Conversely choose a Cartier-fixed basis on any ordinary genus-two target. It generates the canonical line and the three quadratic monomials form a basis of its square by Riemann–Roch. The calculation then exhibits the hyperelliptic equation, necessarily squarefree since \(t\) has degree two and the genus is two. All these identities pull back along étale maps.
