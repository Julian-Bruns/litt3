# Affine Frobenius coordinates of arbitrary level from a Tango structure

Let \(X/k\) be smooth projective connected of genus \(g\ge2\) over an algebraically closed field of characteristic \(p>0\). A Tango structure here means a line \(M\) with \(M^p=K_X\) such that the \(p\)-th powers of its local frames are exact differentials. Equivalently one has a nonzero rational exact differential with divisor divisible by \(p\), taken up to multiplication by a rational \(p\)-th power. In characteristic two one can always use the canonical theta characteristic.

Fix \(q=p^e>1\) and a root \(A^{q/p}=M\). On some connected finite étale level there are local parameters \(x_i\) on an open cover and frames \(a_i\) of the pulled-back \(A\) such that
\[
        dx_i=a_i^q,\qquad
        x_i=c_{ij}^q x_j+d_{ij}^q,\qquad a_i=c_{ij}a_j
\]
with regular \(c_{ij},d_{ij}\) on overlaps. Here local parameter means an étale coordinate, which can be translated by a constant at each point. Any fixed finite level is possible. If needed, a root of any given order can first be arranged on an étale level.

Equivalently the spans of \(1,x_i\) over \(q\)-th powers define a subbundle \(\mathcal P\subset F^e_*\mathcal O\) in an exact sequence
\[
                      0\longrightarrow\mathcal O\longrightarrow
                      \mathcal P\longrightarrow A\longrightarrow0 .
\]
For any positive line \(U\) and \(t\in H^0(AU)\), after further étale pullback one can find \(w\in H^0(U^q)\) with coefficients \(w_i=s_i^q+t_i^q x_i\) in the corresponding frames. A single cover works for all \(U,t\) on the coordinate level. For any fixed \(n\), on that same final cover one can prescribe the free coefficients \(s_i\) on any subscheme of length at most \(n\), in one chosen chart per support point. If \(t\ne0\) and the prescriptions avoid common zeros with \(t\), one may arrange disjoint zero divisors of \(w,t\), and then \(w\) has only simple zeros. Both covers can be taken Galois with solvable group over the curve carrying \(A\).

[Proof](../../Proofs/primitives/affine_frobenius_coordinates_of_arbitrary_level_from_a_tango_structure.md)
