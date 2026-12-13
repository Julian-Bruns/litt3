# Proof by taking roots of a canonical linear functional

[Statement](../../../Theorems/quotient_geometry/local_actions/one_point_detects_the_monodromy_of_every_finite_torsor.md)

Assume the étale test passes. The pointed reduction of the component torsor to \(\pi_0H\) is unique by connectedness. Restrict \(G,T\) to its inverse image, so \(G\) and \(H\) have the same component group. This operation preserves the reduction question both globally and on the indicated local components.

Write \(f:T/H\to X\) and \(E=f_*\mathcal O_{T/H}\). A reduction is a section of \(f\). The fibre \(G/H=G^\circ/(G^\circ\cap H)\) is finite local of height at most \(a\). Hence taking \(q=p^a\)-th powers on \(E\) lands in \(\mathcal O_X\). This can be checked after trivializing the torsor by faithfully flat base change. Using absolute Frobenius, it gives an algebra homomorphism
\[
                s:F^{a*}E\longrightarrow\mathcal O_X.
\]
A section amounts to writing \(s=F^{a*}s_0\) for a linear functional \(s_0:E\to\mathcal O_X\). Indeed the algebra identities then descend by faithful flatness of Frobenius, and taking \(q\)-th roots is unique on \(X\).

All Frobenius pullbacks of \(E^\vee\) are semistable of degree zero. The bundle comes from a finite representation and becomes trivial over \(T\). One may pull back to the normalization of a reduced component dominating \(X\) to test the degree and to contradict any positive-degree subbundle.

Suppose \(s=F^{j*}v\) with \(0\le j<a\), starting with \(j=0\). In local frames pulled back from \(E^\vee\), differentiation of the coordinates of \(v\) defines a global section
\[
                 \nabla v\in H^0(X,F^{(a-j)*}E^\vee\otimes\omega_X)
\]
because the transition matrices are \(p\)-th powers. A local reduction on \(m_i x_i\) makes the coordinates of \(s\) congruent to \(q\)-th powers modulo \(\mathfrak m_{x_i}^{m_i}\). Therefore the coordinates of \(v\) are congruent to \(p^{a-j}\)-th powers modulo \(\mathfrak m_{x_i}^{\lceil m_i/p^j\rceil}\). The derivative vanishes to order at least \(\lfloor(m_i-1)/p^j\rfloor\). The total exceeds \(2g-2\). Semistability forces \(\nabla v=0\), since a nonzero section would give a subline of degree exceeding the slope. The kernel of differentiation on a smooth curve over \(k\) consists of local \(p\)-th powers. The roots glue uniquely, giving \(v=F^*v'\). Iterating yields \(s_0\).

Conversely a global section gives both tests. Its value at \(x\) is the prescribed one since we fixed the component and the remaining fibre has just one geometric point. For a finite local algebra over \(k\) the section test modulo a fixed power of the parameter is a finite list of polynomial equations on the images of a basis. For varying subgroups one can parameterize Hopf ideals in Grassmannians and impose the same equations on the universal quotient. Only finitely many ranks occur.

Pointed reductions correspond to factorization of the homomorphism from Nori's fundamental group scheme. Reduction of a product of two \(G\)-torsors to the diagonal identifies the two pointed torsors. For the last claim realize both connected quotients on a common pointed étale level, using their images if necessary. Étale pullback identifies completed local rings. Apply the pointed test there and restrict to the connected kernel.
