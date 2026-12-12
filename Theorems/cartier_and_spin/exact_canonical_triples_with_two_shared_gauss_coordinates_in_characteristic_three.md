# Exact canonical triples with two shared Gauss coordinates in characteristic three

Let \(X\) be a smooth projective connected hyperbolic curve over an algebraically closed field of characteristic three. For regular exact forms define the bracket by
\[
 [a\,dz,b\,dz]=(ab'-a'b)^{1/3}dz .
\]
It is a regular differential, possibly nonexact.

On some connected finite étale level \(Y\to X\) there are **four regular exact forms** \(\omega,\eta,\xi,\psi\) such that
\[
        [\omega,\eta]=\omega,\qquad
        [\omega,\xi]=-\eta,\qquad
        [\eta,\xi]=-\psi .
\]
Both triples \((\omega,\eta,\xi)\), \((\omega,\eta,\psi)\) are linearly independent and generate \(K_Y\). They define immersed plane maps. In projective coordinates the tangent line to the first map has coefficients \((-\psi^3,\eta^3,\omega^3)\). Thus after removing the cube and a fixed change of coordinates the Gauss map shares its first two entries with the original map.

More precisely \(f=\eta/\omega\) has \(df=\omega\), \(\operatorname{div}\omega=4D\) with \(D\) reduced, and poles exactly \(3D\). Every completion at a pole has equation
\[
                 v^3-v=a_P f^4+b_P f,\qquad a_P\ne0.
\]
The quadratic coefficient vanishes **at all poles**. In particular each local equation can be brought to the Fermat equation by an affine change of \(f\) depending on the pole.

## The remaining equality

There is a common étale cover of \(X\) and the Fermat quartic precisely when on some such level the two planes of sections can be made equal,
\[
                      \psi\in\langle\omega,\eta,\xi\rangle .
\]
In this case the level itself maps étale to the quartic. Equivalently one can require \(\psi=\xi\) when choosing the forms. The construction with only two shared entries leaves the two local coefficients to be synchronized.

[Proof](../../Proofs/cartier_and_spin/exact_canonical_triples_with_two_shared_gauss_coordinates_in_characteristic_three.md)
