# Totally split levels have unit Frobenius traces

Let \(X/\mathbf F_s\) be a smooth projective geometrically connected curve in characteristic \(p\), with \(N=|X(\mathbf F_s)|\). Let \(W\to X\) be a geometrically connected finite étale Galois cover with constant deck group \(G\). Suppose every rational point of \(X\) splits completely. On the \(\rho\)-multiplicity space in \(H^1(W)\), for a nontrivial absolute irreducible representation \(\rho\) of \(G\) in characteristic zero, the \(s\)-power Frobenius has trace
\[
-N\dim\rho .
\]
If \(p\nmid N\dim\rho\), this space has a slope-zero summand, even if \(p\mid |G|\). For **every** subgroup \(H\le G\) the \(p\)-rank satisfies
\[
       \gamma_{W/H}\ \ge\ \gamma_X+
           \sum_{\rho\ne1,\ p\nmid N\dim\rho}\dim\rho^H .
\]

## Roquette levels

Let \(Q\ge5\) be an odd prime power. Use the model of \(R_Q\) over \(\mathbf F_{Q^2}\) with just the \(Q+1\) Weierstrass points rational. It is \(y^2=x^Q-x\) for \(Q\equiv1\bmod4\) and its quadratic twist otherwise. Its Jacobian Frobenius is **\([Q]\)**. In particular every geometric homomorphism between Jacobians with this same scalar Frobenius is defined over this field.

The maximal abelian connected étale cover with constant deck group splitting all rational points is the Abel–Jacobi pullback of multiplication by \((Q-1)/2\). Every geometric abelian cover of exponent dividing \((Q-1)/2\) has such a model. Each nontrivial character has trace \(-Q-1\), and every such cover of degree \(D\) has \(p\)-rank at least \(D-1\). This includes all étale doubles when \(Q\equiv1\bmod4\).

For the opposite twist **no nontrivial geometrically connected étale cover** splits all rational points.

[Proof using twisted Frobenius fixed points and the Jacobian Lang cover](../../Proofs/monodromy/totally_split_levels_have_unit_frobenius_traces.md)
