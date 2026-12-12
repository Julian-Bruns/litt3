# Proof by the generic orders and the tangent lines

[Statement](../../Theorems/cartier_and_spin/generating_linear_series_closed_under_roots_of_wronskians_are_hermitian_planes.md). Let \(A\) be the generic vanishing sequence. It contains zero and one since one Wronskian is nonzero. Recall the digit property. If \(n\in A\) and \(\binom nj\ne0\) in \(k\), then \(j\in A\). Indeed trivialize rationally and use a separating coordinate. The generic orders are the indices at which the rows of Hasse derivatives of a basis increase the rank, by Taylor expansion at a general point. A linear dependence expressing row \(j\) in earlier rows, differentiated in Hasse order \(n-j\), would express \(\binom nj\) times row \(n\) in earlier rows by the product and iteration formulas.

For distinct orders \(i,j\) incongruent modulo \(p\), the Wronskian has order \(i+j-1\). Thus \((i+j-1)/q\in A\). In particular
\[
          p\mid n\ \Rightarrow\ n/q\in A,\qquad
          p\nmid n\ \Rightarrow\ (n-1)/q\in A
\]
for \(n>1\), using order one or zero respectively. This excludes order two since \(q>2\). Iterating, each \(n\) has only digits zero and one in base \(q\). If it has two ones, by the digit property and division we get \(1+q^j\) and \(q^j\) in \(A\) for some \(j>0\). Pairing these two orders gives \(2q^{j-1}\), forcing two, impossible. All orders other than zero are therefore powers of \(q\), with none skipped. Pairwise sums including repetitions are distinct, proving the assertion about quadrics by an adapted basis at a general point.

## The tangent lines

Now assume generation by the Wronskians. The series has no base point and is immersive. Its tangent line at a point has Plücker coordinates given by the Wronskians. By closure these are linear forms in the \(q\)-th powers of the projective coordinates of the point. The Plücker quadrics therefore vanish on the entire projective linear image of that linear map. Indeed after substitution and extraction of \(q\)-th roots they give quadrics on the original image, all identically zero by the preceding calculation.

Consequently the tangent lines meet pairwise. Two skew lines would give two bivectors whose sum is not decomposable. A pairwise intersecting family is coplanar or concurrent. For two distinct members, every other line lies in their plane or passes through their intersection, and a line outside that plane rules out lines in it missing the intersection.

The Plücker series generates \(L^q\) of positive degree, excluding a constant tangent line. If all tangents passed through a fixed point they would be given generically by joining that point to the moving point. These Plücker coordinates are linear in the moving point, so would have degree at most \(\deg L\), impossible. Thus the image lies in a plane and, by nondegeneracy and nonconstancy of the tangent, \(\dim U=3\).

In plane coordinates the tangent coefficients are \(A x^{[q]}\) with \(A\) an invertible matrix, since otherwise the lines would be concurrent. Incidence gives \(x^{\mathsf t}A x^{[q]}=0\). All invertible matrices are congruent in this sense over \(k\). Indeed the action \(A\mapsto M^{\mathsf t}A M^{[q]}\) has surjective differential in \(M\) at the identity, so every orbit is open in the irreducible variety of invertible matrices. This gives the smooth Fermat curve. The map to it is étale by immersivity and properness.

## Converse and the canonical theta characteristic

On the affine Fermat curve \(x^{q+1}+y^{q+1}+1=0\) use \(dx/y^q\) as the canonical form corresponding to the \((q-2)\)-nd power of the homogenizing coordinate by adjunction. The Wronskians of \(1,x,y\) in the affine frame are up to signs \(y^q,x^q,1\) in the resulting frame, proving closure and generation also after étale pullback.

For \(q=4\) the displayed canonical form is exact, so the hyperplane line is the canonical \(\theta\). In a frame squaring to \(dz\) the Wronskian of two theta sections is \(C(ab)^2\) by the local Cartier formula. Finally \(v^5+w^5=1\) maps to \(y^2+y=x^5\) by \(x=vw,\ y=v^5\). This is the quotient by the free action \((v,w)\mapsto(\zeta v,\zeta^{-1}w)\) for \(\zeta^5=1\). The only projective fixed points of a nonidentity element are the coordinate vertices, all off the curve.
