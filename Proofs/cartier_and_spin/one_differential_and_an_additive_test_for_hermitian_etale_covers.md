# Proof by quotienting the translations of a Hermitian curve

[Statement](../../Theorems/cartier_and_spin/one_differential_and_an_additive_test_for_hermitian_etale_covers.md). The homogeneous equation \(u^q t-u t^q=f^{q+1}\) is smooth, with one point at infinity and genus \(q(q-1)/2\). It is diagonalizable over the algebraic closure. Indeed choose \(i\ne0\) with \(i^q=-i\) in odd characteristic and put \(u=x+y,\ t=i(x-y)\). In characteristic two use two orthogonal nonisotropic vectors for the nonsingular Hermitian form \(u^q t+u t^q\) over \(\mathbf F_{q^2}\), obtained by choosing a vector with \(u/t\notin\mathbf F_q\) and taking its orthogonal complement.

The map \(f\) is étale off infinity and has pole order \(q\) there. Hence \(\operatorname{div}(df)=(r-1)\infty\). The parameter \(z_0=f/u\) at infinity gives \(f=z_0^{-q}-f^{1-q}z_0^{-1}\). In particular under **any** parameter change the polar part of \(f\) is a single term \(A z^{-q}\). For any prescribed \(\omega\) in the statement the normalized parameters exist, since one can subtract \(p\)-th powers locally from a primitive and extract a unit \(r\)-th root. Polar parts of any primitive have only \(p\)-divisible orders for the same reason. Two primitives differ by a \(p\)-th power, so \(\delta\) is independent of the choice.

## The global equation

For the fixed labels, the required \(J\) must be \(f_0+h^p\). Specifying its polar parts is exactly prescribing the polar parts of \(h\) by taking \(p\)-th roots of the differences. The principal-parts exact sequence gives the displayed test in \(H^1(\mathcal O_X)\). Only a constant remains free. Subtract the common value in condition 2 to make it zero.

Take a connected component of
\[
                       f^{q^2}+f=J .
\]
This is étale even above \(D\). In each completion first subtract \(A z^{-q}\) from the unknown. The remaining equation has regular right side and unit derivative, so splits there. In particular \(df=\omega\), and through order \(q^2-1\) the local expansion is
\[
 f=A z^{-q}+B+\sum_{i=1}^{q^2-1} J_i z^i+O(z^{q^2}),
            \qquad B^{q^2}+B=J_0,\quad J_r=1 .
\]

## The local equation

For such an expansion the polar part of \(f^{q+1}\) is
\[
 A^{q+1}z^{-q(q+1)}+A^qB z^{-q^2}
  +\sum_{i=1}^{q^2-1}A^q J_i z^{-q^2+i}+A B^q z^{-q}.
\]
Reduce modulo \(h^q-h\) by replacing \(c z^{-qj}\) by \(c^{1/q}z^{-j}\). A reduced negative part cannot be a nonzero difference of this form, by the leading order. A regular part always splits. For \(q<j<q^2\) not divisible by \(q\), order \(j\) receives only the contribution of \(J_{q^2-j}\) except for \(j=q+1\), which also receives the first term. In orders \(2,\dots,q-1\) we must combine the direct term and one reduction, exactly as in condition 1. Both contributions may matter for nonprime \(q\). In orders \(q+1\) and one respectively the equations are
\[
 (A^{q+1})^{1/q}+A^q=0,\qquad
 (A^qB)^{1/q^2}+(A^q J_{r+1}+A B^q)^{1/q}=0.
\]
These say precisely \(A^r=-1\) and \(J_0+A^{q^2-q}J_{r+1}^q=0\). This calculation uses divisibility by \(q\), including when \(e>1\).

A component of \(u^q-u=f^{q+1}\) therefore gives a further finite étale step, and the total degree over \(X\) is at most \(q^3\). The induced map to \(H_q\) is separable. The divisor of \(df\) is exactly the pullback of the target divisor, since the poles of \(f\) have order \(q\) above \(D\). Thus the map is étale. Conversely a finite étale map to \(H_q\) supplies \(\omega=df\) and \(J=f^{q^2}+f\) on its source. In the chosen normalized parameters the local calculation forces all conditions.

## Descent of the test

If the test succeeds on an étale pullback of the specified data, there is a unique \(J\) upstairs after imposing the zero normalization in condition 2. On a connected étale Galois closure all deck translates obey the same conditions. They agree, so \(J\) descends and gives the test downstairs. The other direction is pullback. The normalization matters since a class in \(H^1(\mathcal O_X)\) alone can die on a higher level.
