# Proof using twisted Frobenius fixed points and the Jacobian Lang cover

Let \(F\) be the \(s\)-power Frobenius. A fixed point of \(gF\) lies over an \(\mathbf F_s\)-point of \(X\). On each such fibre, \(F\) is the identity by splitting and \(G\) acts simply transitively. Thus \(gF\) has \(N|G|\) fixed points for \(g=1\) and zero otherwise. The fixed points are reduced since the differential of \(F\) is zero. The Lefschetz trace formula on the curve gives
\[
\operatorname{Tr}(gF\mid H^1(W))=1+s-N|G|\mathbf 1_{g=1}.
\]
As a class function of \(g\), this is \((1+s)\) times the trivial character minus \(N\) times the regular character. The coefficient of \(\rho\) is the trace on its Frobenius multiplicity space because \(F\) commutes with the constant deck group.

The same Lefschetz calculation applies to crystalline cohomology after inverting \(p\) and extending scalars to split \(G\). Its Frobenius eigenvalues have nonnegative valuations. A unit trace forces at least one unit eigenvalue in the multiplicity space. The cohomology of \(W/H\) is the space of \(H\)-invariants by pullback and norm with rational coefficients, including when \(p\mid |H|\). Hence this unit contributes \(\dim\rho^H\) to its slope-zero dimension. The trivial multiplicity space is \(H^1(X)\), and slope-zero dimension on curves is \(p\)-rank.

## The two twists

For \(x\in\mathbf F_{Q^2}\setminus\mathbf F_Q\), the \((Q-1)\)-st power of \(x^Q-x\) is \(-1\), so its quadratic character is \((-1)^{(Q+1)/2}\). The indicated model therefore attains the lower Weil bound with \(Q+1\) points. Frobenius equals \([Q]\) by semisimplicity. A geometric homomorphism between two Jacobians with this scalar commutes with Frobenius, hence equals its conjugate by surjectivity of Frobenius. The other twist attains the upper bound. On a degree-\(d\) étale cover, complete splitting there would exceed the upper bound by \((d-1)(Q+1)^2\) by Hurwitz.

Fix a Weierstrass origin \(P_0\) for the Abel–Jacobi map \(j\). The maximal abelian cover with constant deck group splitting \(P_0\) is the pullback of \(F-1=[Q-1]\) on the Jacobian. Indeed, the Abel–Jacobi map identifies the geometric abelian fundamental group with that of the Jacobian, and splitting \(P_0\) gives the arithmetic abelian quotient by Frobenius minus one. [Abelian covers from the Jacobian](https://www.jmilne.org/math/CourseNotes/AV.pdf)

In the pullback, any lift \(z\) of \(P\in R_Q(\mathbf F_{Q^2})\) satisfies \(F(z)-z=j(P)\), so the Frobenius class is \(j(P)\) in \(JR_Q[Q-1]\). The classes of the Weierstrass points relative to \(P_0\) generate \(JR_Q[2]\). Quotienting the Lang cover by exactly that subgroup forces all rational points to split. On the Jacobian this is the factorization of \([Q-1]\) as \([(Q-1)/2]\circ[2]\). Hence the resulting maximal cover has the claimed form, and its geometric quotients are exactly the abelian covers of exponent dividing \((Q-1)/2\). Apply the trace formula with \(N=Q+1\) and \(G\) abelian.
