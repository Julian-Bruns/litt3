# Proof by taking the elliptic quotient of a cubic level

[Statement](../../Theorems/quotient_geometry/all_cubic_levels_of_supersingular_genus_two_curves_and_two_elliptic_quotients.md). The quintic models and their isomorphism criterion are recalled in the [two-rank-zero calculation](local_actions/only_finitely_many_supersingular_genus_two_partners_with_a_core_in_characteristic_two.md). Write \(\wp(t)=t^2+t\).

## From a cubic to an ordinary elliptic curve

There is no connected étale double of \(S_c\), so the degree-three monodromy is alternating. The hyperelliptic involution acts by inversion on the Jacobian. By Kummer theory it lifts to the cyclic triple, inverting its deck group. Any lift squares to one since its square is in that group and fixed by inversion. We obtain an \(S_3\)-cover of the hyperelliptic line, ramified only over infinity with transposition inertia of jump five.

The quotient by a transposition is a cubic over the line with a ramified point \(P\) of index two and an unramified point \(Q\) there. It has genus one by the different exponent six. The differential of the line coordinate has divisor \(2P-2Q\), so with origin \(P\) this elliptic curve is ordinary with \(Q\) its other two-torsion point.

Quotient by negation and put \(P,Q\) over infinity and zero respectively. The two jumps are one by Riemann–Hurwitz. Artin–Schreier reduction and scaling give \(E_d\), with \(d\) unique since the ordered points fix the scaling after normalization. The space with poles bounded by \(2P+Q\) has basis \(1,z,h\). The differential of a cubic coordinate must vanish at \(P\), so up to affine change it is the differential of \(x=h+z\), since \(dh=(1+d/z^2)dz\) and \(dz\) is a unit at \(P\). Thus the coordinate itself is \(x\) up to affine change.

## Reconstruction and counting

We have \(z^3+\wp(x)z+d=0\). Dividing the other two roots by \(z\) gives the equation \(\wp(s)=d/z^3\). The Galois closure is \(T_d\). Indeed at \(Q\) the class equals that of \(\wp(x)^3/d^2\), since
\[
          \wp(x)^3/d^2=z^6/d^2+z^3/d+1+d/z^3.
\]
Here \(x\) has a simple pole so the reduced order is five. Hence this is a genuine double, unramified off \(Q\). The quadratic resolvent has equation \(\wp(y)=\wp(x)^3/d^2\). The right hand side reduces to
\[
       d^{-2}x^5+(d^{-1}+d^{-2})x^3+d^{-1/2}x .
\]
Normalizing gives precisely the stated \(c^5\). The cover to this resolvent is étale since \(E_d\to\mathbf P^1_x\) has no other branching and the split sheet at infinity leaves just quadratic inertia. The ordered elliptic quotient recovers \(d\), and conversely its normalized cubic recovers the entire cover up to base isomorphism.

For the counts, the subgroup of \(\operatorname{Aut}(S_c)\) on the line consists of sixteen translations and, for \(c=0\), additionally the five scalings. Indeed the translation parameter \(b\) must satisfy
\(b^4+b^{1/4}+c b^2+(cb)^{1/2}=0\), with sixteen distinct roots after fourth powering. The scaling condition follows by degrees five and three. The stabilizer of a triple on the line has order two. Every stabilizer lifts to the closure and can be adjusted by a deck transformation to preserve the chosen transposition quotient. It then induces an automorphism of the elliptic quotient fixing \(P,Q\), necessarily \(h\mapsto h\) or \(h+1\) by the normalized equation. Conversely the shift by one lifts by fixing \(s\). This proves the orbit sizes, consistent with the forty lines of three-torsion.

## The double

Adjoin \(t\) with \(\wp(t)=z\) on \(T_d\). This is nontrivial since \(z\) is outside the span of \(z+d/z,d/z^3\) in the Artin–Schreier quotient of \(k(z)\). It is étale since the pole class is already absorbed by \(h\). Setting
\[
              r=t/(t+1),\qquad a=h+t,\qquad b=s+a
\]
gives the two stated equations for \(Y_d\). By Deuring–Shafarevich the two-rank of \(T_d\) is two, so there are three nonzero double characters. The cubic deck group acts transitively on them since an invariant would descend by prime-to-two transfer. The compositum of the three doubles has group \(V_4\) over \(T_d\), extended by the cyclic permutation, giving \(A_4\). Any degree-six block system has an intermediate triple since an intermediate double of \(S_c\) is impossible.

## The local tests

On the line with coordinate \(u\), adjoining \(\wp(w)=u^3\) and \(\wp(x)=\alpha^2 u\) gives exactly the quadratic resolvent above. On the elliptic subfield the remaining extension has jump one by the genera and the single point over infinity. This gives the first and third tests. The second and fourth follow from \(T_d,Y_d\) respectively. For each test normalize the fibre product of the given level with the corresponding model over the stated target. Matching completed fields make both projections étale on every connected component. Composition with the actual maps above gives the two required legs. Conversely refine a common source along the appropriate étale cover of \(S_c\) and use the displayed quotient.
