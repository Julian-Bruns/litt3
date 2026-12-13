# Osculating pencils and the collision divisor

[Statement](../../Theorems/jacobians/a_zero_trace_of_degree_four_forces_a_small_etale_quotient_or_many_collisions.md). Include characteristic three only for \(\delta=0\). Write \(R_x\) for the degree-four divisor on \(Y\) over \(x\) and \(P:X\times Y\to X\) for projection. Since \(f,g\) are étale, locally \(R\) is the union of graphs of invertible power series in a parameter on \(X\). The series through a given point are distinct by the joint-image assumption. The local delta invariant of a union of smooth branches is the sum of their pairwise intersection numbers.

## A rank-three bundle

The derivative of \(x\mapsto [R_x]\in\operatorname{Pic}^4Y\) is dual to the given trace, by summing the derivatives on the four sheets. Thus the map factors through relative Frobenius \(F:X\to X^{(1)}\). With the Poincaré line normalized at a Weierstrass point of \(Y\), write
\[
 \mathcal O(R)=(F\times1)^*\mathcal L\otimes P^*L,\qquad
 \deg L=4b,\qquad V=P_*\mathcal O(R)=F^*V_0\otimes L
\]
where \(V_0\) is the direct image of \(\mathcal L\). All degree-four lines on \(Y\) are nonspecial, so \(V\) has rank three. By adjunction \(R^2=2\delta-8b\). Riemann–Roch on the product gives \(\chi(\mathcal O(R))=\delta-11b\), hence
\[
        \deg V=\delta-8b,\qquad p\deg V_0=\delta-20b.
\]

The defining section \(s\) gives a subbundle \(\mathcal O_X\subset V\). Differentiate in pulled-back frames, taking the result modulo \(s\) to remove the choice of frame of \(L\). The map \(T_X\to V/\mathcal O_X\) is generically nonzero since each simple point of the general fibre moves with nonzero velocity. Let \(B\) be its zero divisor, \(l=\deg B\), and let \(U\subset V\) be the saturated span of \(s\) and its derivative. Thus \(U/\mathcal O_X=T_X(B)\).

At \(x\) let the distinct points of \(R_x\) have multiplicities \(m_i\). Evaluation at the fixed point \(y_i\) on \(Y\) gives a section vanishing to order exactly \(m_i\) at \(x\), by the graph description. Its derivative has order \(m_i-1\) since \(m_i<p\) (in the smooth case all \(m_i=1\)). Subtracting a regular multiple of \(s\) does not change this order. Thus \(\operatorname{ord}_x B\le\min_i(m_i-1)\). The local contribution to \(\delta\) is at least \(\sum_i\binom{m_i}{2}\), proving \(2l\le\delta\).

## Descent of the whole pencil

The second fundamental map for \(U\) kills \(s\), so is a map
\[
            T_X(B)\longrightarrow (V/U)\otimes K_X .
\]
This map is independent of the frame of \(L\). The degree of the target minus that of the source is \(\delta-2b-2l\). Since this number is negative for \(\delta<2b\), the map vanishes. Hence \(U=F^*E_X\otimes L\) for a rank-two subbundle \(E_X\subset V_0\). Indeed the projective coordinates of the annihilator of \(U\) have ratios with zero derivative, hence are \(p\)-th powers, and the resulting subbundle extends by saturation.

The pencils are basepoint free. If the two generators vanish at some fixed \(y\) on a fibre, both evaluations in pulled-back frames vanish to order at least \(p\) in the \(X\)-variable there. This is impossible for \(s\). After removing the local factor of the derivative defining \(B\), the second generator at a zero of \(s\) therefore evaluates to a unit. The order calculation above gives \(m_i=1+\operatorname{ord}_x B\) for **every** \(i\).

In fact \(\delta=2l\). Locally expand \(s\) in the two pulled-back generators as \(s_0+\tau(u)s_1\) up to a unit, with \(u\) a parameter at \(x\) and \(\tau(0)=0\). At the point in question \(s_1\) is a unit. For \(m=m_i\) the first terms of total degree \(m\) in local coordinates \(u,v\) are nonzero multiples of \(u^m\) and \(v^m\) alone, since the variations of the generators start at order \(p\) and \(\operatorname{ord}_x\tau=m\). The \(m\) tangents are distinct. Summing \(\binom m2\) over the \(4/m\) clusters gives \(2(m-1)\).

## The degree equations

The map from \(X^{(1)}\) to the space of pencils is nonconstant since \(\deg V_0<0\) and the underlying universal line is normalized. Let \(D\) normalize the image and let \(E\) be its tautological pencil. Factor the map, including the first Frobenius, as a separable map from \(X\) to \(D^{(-n)}\) followed by Frobenius of degree \(q=p^n,\ n\ge1\). In \(U\) the distinguished line \(\mathcal O_X\) has degree strictly larger than its quotient because \(l<b\). This is the unique maximal line, with slope difference \(2b-l\). It is not horizontal at the generic point. Thus the first unstable pullback of \(E\) is its \(n\)-th and \(g_D\ge2\), by the [connection argument](curves_of_pencils_and_their_first_unstable_frobenius_pullback.md#a-maximal-step-forces-étaleness). Explicitly, separable pullback preserves semistability and scales unstable gaps. An earlier instability would make the maximal line horizontal at the last step. Its nonzero second fundamental map bounds the last gap by \(2g_D-2\).

Use the [fixed bundle for quartic pencils](complete_curves_of_quartic_pencils_on_a_genus_two_curve.md). Pull back by the étale quotient \(Z^{(-n)}\to D^{(-n)}\) of degree \(k_0\mid4\) and take a connected component \(X'\). Put \(z=g_Z-1\le4\), \(b'=g_{X'}-1\), and \(d=\deg(X'\to Z^{(-n)})\). The latter map is separable. On \(Z\) the normalized pencil has degree \(-8\), so on \(Z^{(-n)}\) its \(n\)-th pullback has slope difference \(2j\) with \(1\le j\le z\). Its maximal line has degree \(-4q+j\). Pullback of this line is the line of \(s\) after removing \(L\). Hence
\[
             M=4q-j=\frac{4b'}{d},\qquad
             2dj=(2b-l)\frac{b'}b .
\]
In particular \(4z\le M<8j\), using Hurwitz and \(l<b\). The incidence already descends to \(Z_0=Z^{(-n)}\) by evaluating the maximal line in the pencils. Its divisor has degree \(M\) over \(Y\), and no fibre over \(Y\) is contained in it since the same holds after pullback.

Now \(4q<9j\le36\). When \(\delta=0\) the equations force \(M=4j\), hence \(4q=5j\), excluding characteristic three. For \(p\ge5\) the possibilities \((q,j,M,z)\) are
\[
          (5,4,16,4),\qquad (5,3,17,3\text{ or }4),\qquad (7,4,24,4).
\]

## The odd degree cannot occur

Inversion on \(Z\) acts on its pencils by the hyperelliptic involution of \(Y\). Thus the descended divisor is invariant under the two involutions together, since the maximal line is unique. For \(z=4\) inversion is free. The divisor over any Weierstrass point therefore has even degree.

For \(z=3\) an involution cannot act freely by Hurwitz. At any fixed point inversion acts trivially on the projective pencil. But \(j=z\) makes the second fundamental map of the maximal line an isomorphism by degree. It identifies the tangent line of \(Z_0\) there with the tangent line of the projective pencil at the selected point. These have opposite characters, a contradiction. This identification is equivariant since the pencil action before Frobenius preserves its pulled-back projective connection.

## Conclusion

In both remaining cases \(j=z=4,\ n=1\). The second fundamental map is everywhere an isomorphism. The descended divisor is therefore smooth and étale over \(Y\), since at any zero the derivative in the \(Z_0\) direction is nonzero by basepoint freeness. The same construction before passing to \(Z\) gives the divisor \(W_0\) on \(D_0=D^{(-1)}\), pulling back to the one on \(Z_0\). It is connected since its pullback by \(X\to D_0\) is \(R\), and its étale degree over \(Y\) is \(M/k_0\).

The map \(W\to W_0\) is étale since the composite to \(Y\) is étale. At any pair of points over \(D_0\) the common normalization is étale over both curves, so the two local indices coincide. Each fibre thus has one index dividing four. Substituting in \(\delta=2l\) gives the two asserted values. For \(p=5\), \(4b'/d=16=4z\) forces étaleness. Already \(X\to D^{(-1)}\) is étale, with genus \(1+4/k_0\) on the target. For \(R_{125}\), \(2b=122\) and divisibility by five raises the bound to 125.
