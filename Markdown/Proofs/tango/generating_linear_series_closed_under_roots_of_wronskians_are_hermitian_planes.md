# Proof by the generic orders and the tangent lines

[Statement](../../Theorems/tango/generating_linear_series_closed_under_roots_of_wronskians_are_hermitian_planes.md). Let \(A\) be the generic vanishing sequence. It contains zero and one since one Wronskian is nonzero. Recall the digit property. If \(n\in A\) and \(\binom nj\ne0\) in \(k\), then \(j\in A\). Indeed trivialize rationally and use a separating coordinate. The generic orders are the indices at which the rows of Hasse derivatives of a basis increase the rank, by Taylor expansion at a general point. A linear dependence expressing row \(j\) in earlier rows, differentiated in Hasse order \(n-j\), would express \(\binom nj\) times row \(n\) in earlier rows by the product and iteration formulas.

For distinct orders \(i,j\) incongruent modulo \(p\), the Wronskian has order \(i+j-1\). Thus \((i+j-1)/q\in A\). In particular
\[
          p\mid n\ \Rightarrow\ n/q\in A,\qquad
          p\nmid n\ \Rightarrow\ (n-1)/q\in A
\]
for \(n>1\), using order one or zero respectively. This excludes order two since \(q>2\). Iterating, each \(n\) has only digits zero and one in base \(q\). If it has two ones, by the digit property and division we get \(1+q^j\) and \(q^j\) in \(A\) for some \(j>0\). Pairing these two orders gives \(2q^{j-1}\), forcing two, impossible. All orders other than zero are therefore powers of \(q\), with none skipped. Pairwise sums including repetitions are distinct, proving the assertion about quadrics by an adapted basis at a general point.

## The tangent lines

After removing the fixed divisor the series defines a generically immersive map. Its tangent line at a general point has Plücker coordinates given by the Wronskians. By closure these are linear forms in the \(q\)-th powers of the projective coordinates of the point. The Plücker quadrics therefore vanish on the entire projective linear image of that linear map. Indeed after substitution and extraction of \(q\)-th roots they give quadrics on the original image, all identically zero by the preceding calculation.

Consequently the tangent lines meet pairwise. Two skew lines would give two bivectors whose sum is not decomposable. A pairwise intersecting family is coplanar or concurrent. For two distinct members, every other line lies in their plane or passes through their intersection, and a line outside that plane rules out lines in it missing the intersection.

Write \(n=\dim U\). For concurrent tangents, including a constant tangent line, the hyperplane \(V\subset U\) of forms through the center has \(W(V,V)=0\). With \(s\in U\setminus V\), the map \(v\mapsto W(s,v)\) on \(V\) is injective. Indeed all ratios of members of \(V\) have zero derivative, and one further such ratio would kill every Wronskian. Thus \(\dim U'=n-1\). The moving degree of this Plücker series is at most \(\deg L\) minus the fixed degree of \(U\), since a general tangent joins the center to the moving point. This also covers a constant line. It cannot generate \(L^q\).

If \(n\ge3\), \(U'\) contains sections of generic orders zero and one by applying the Wronskian to orders \(0,1\) and \(1,q\). In particular \(U'\ne V\). It is closed, and \(V\cap U'\) again has codimension one with pairwise zero Wronskians. This proves the flag assertion by iteration, ending with a one-dimensional space whose Wronskians vanish.

Write this flag as \(U_n\supset\cdots\supset U_1=ka\). The two-space \(U_2\) is not contained in \(V\), since it has a nonzero bracket. Choose \(b\in U_2\) independent of \(a\), in \(V\) if \(a\notin V\), and rescale it so \(W(a,b)=a^q\). Put \(t=b/a\), so \(dt=a^{q-2}\). For \(2\le i\le n\), all Wronskians on \(U_i\) are spanned by pairing a single vector outside \(V\) against \(V\cap U_i\). Since ratios in \(V\) have zero derivative, we have
\[
 \begin{array}{lll}
 a\in V: & W(v,b)=(v/a)a^q,& U_i/a=kt+(U_{i-1}/a)^{[q]},\\
 a\notin V: & W(a,v)=(v/b)a^q,& U_i/a=k+t(U_{i-1}/a)^{[q]}
 \end{array}
\]
for \(v\in V\cap U_i\). These recurrences give both lists, and the same differentiations prove their converses. The constant and the highest power give the fixed divisor by taking the minimum order at each point.

## The full plane

In the nonconcurrent case the tangents are coplanar and nonconcurrent. The image lies in that plane by incidence, hence \(n=3\) by nondegeneracy. Nonconcurrence also gives \(U'=U\).

In plane coordinates the tangent coefficients are \(A x^{[q]}\) with \(A\) an invertible matrix, since otherwise the lines would be concurrent. Incidence gives \(x^{\mathsf t}A x^{[q]}=0\). All invertible matrices are congruent in this sense over \(k\). Indeed the action \(A\mapsto M^{\mathsf t}A M^{[q]}\) has surjective differential in \(M\) at the identity, so every orbit is open in the irreducible variety of invertible matrices. This gives the smooth Fermat curve. The map is separable since a Wronskian is nonzero. Its different \(R\) satisfies \(2D+R=qD\). Indeed the common divisor of the Wronskians is \(qD\) by full span. Removing the fixed divisor removes \(2D\), and the residual common divisor measures the differential of the map since the target plane series is immersive.

## Converse and the canonical theta characteristic

On the affine Fermat curve \(x^{q+1}+y^{q+1}+1=0\) use \(dx/y^q\) as the canonical form corresponding to the \((q-2)\)-nd power of the homogenizing coordinate by adjunction. The Wronskians of \(1,x,y\) in the affine frame are up to signs \(y^q,x^q,1\) in the resulting frame, proving full span. For a map with different \((q-2)D\), take the pullback of the hyperplane line tensored with \(\mathcal O_X(D)\). Its \((q-2)\)-nd power is \(K_X\). Multiply the pulled-back sections by the canonical section of \(D\). This contributes twice \(D\) to each Wronskian and differentiation contributes the different, giving the \(q\)-th powers of the resulting sections up to the same signs and a common nonzero scalar.

For \(q=4\) the displayed canonical form is exact, so the hyperplane line is the canonical \(\theta\). In a frame squaring to \(dz\) the Wronskian of two theta sections is \(C(ab)^2\) by the local Cartier formula. Finally \(v^5+w^5=1\) maps to \(y^2+y=x^5\) by \(x=vw,\ y=v^5\). This is the quotient by the free action \((v,w)\mapsto(\zeta v,\zeta^{-1}w)\) for \(\zeta^5=1\). The only projective fixed points of a nonidentity element are the coordinate vertices, all off the curve.
