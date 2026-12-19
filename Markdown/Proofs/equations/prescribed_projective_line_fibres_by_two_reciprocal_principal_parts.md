# Proof by putting two line quotients on one bundle

[Statement](../../Theorems/equations/prescribed_projective_line_fibres_by_two_reciprocal_principal_parts.md). Adding a multiple of \(J\) to a local lift does not change either principal part. Injectivity of \(A\) follows from \(H^0(L^{-2q}(Z))=H^0(L^{1-q})=0\). Scaling \(h\) by \(c\) scales the two sides of the test by \(c,c^{-q}\), so one can impose equality. On the open set of generators, \(h\mapsto F^{a*}B(h)\) has zero derivative since the reciprocal jets are raised to the \(q\)-th power. The equation of equality has injective differential, so its scheme of solutions is zero-dimensional, reduced and finite. For reflection under étale pullback use injectivity on \(H^1(L^{-2q})\). A splitting of an extension by a negative line is unique, hence descends from a Galois closure.

## The two extensions

Use the convention that a class is represented by the local splitting minus the splitting off \(Z\). Form
\[
 0\longrightarrow L^{-q}\longrightarrow E\longrightarrow L^q\longrightarrow0
\]
of class \(A(h)\). In local line frames let \(u\) generate the kernel and \(s\) be the outside splitting evaluated on the generator of \(L^q\). Glue in the regular lift \(s_P=s+(h/j)u\) at each point of \(Z\). This is the usual principal-parts construction. On the kernel define \(\rho:E\to L\) by multiplication by \(J\) and set it zero on the outside splitting. Its local row is \((j,h)\), which generates everywhere.

With the induced determinant trivialization we have a second extension
\[
 0\longrightarrow L^{-1}\longrightarrow E\xrightarrow{\rho} L\longrightarrow0.
\]
Its kernel frame is \(h u-j s_P\). Subtracting the lifts \(s_P/h-u/j\) gives class \(-B(h)\). Thus the test says precisely that an isomorphism \(\Phi:F^{a*}E\to E\) identifies the Frobenius pullback of the second sequence with the first, allowing constants on the two outside lines.

The fixed frames of \(\Phi\) form an étale torsor under \(\mathrm{GL}_2(\mathbf F_q)\) by the Lang isogeny in local frames. The determinant action is given by a constant on the trivial determinant, so we can choose a fixed volume by solving one scalar equation in \(k^\times\). Frames with that volume give an \(\mathrm{SL}_2(\mathbf F_q)\)-torsor. On a connected component \(V\) write \(\rho=(\alpha,\beta)\) in the fixed frame. Applying \(\rho\Phi\) to the pulled-back kernel says
\[
                \alpha\beta^q-\alpha^q\beta=c\,v^*J
\]
for some nonzero constant \(c\). This proves the pencil assertion by the homogeneous equation of the marked line. The pencil is basepoint-free, and positive degree precludes constancy.

Conversely use the trivial bundle and \(\rho=(\alpha,\beta)\) from a pencil on \(X\). Its marked section is \(J\) up to scalar. Rescale the first kernel frame so that \(\rho(u)=j\), taking \(u\) proportional in local coefficients to \((\beta^q,-\alpha^q)\). Complete to determinant one by a local column \(s_P\). Its image \(h\) is a unit at \(Z\). Off \(Z\) the kernel of \(\rho\) splits this first sequence, giving exactly the two splitting differences above. The standard Frobenius identification proves the test.

## Wronskians

In the fixed frame, \(u\) has derivative zero and the derivative of \(s_P\) is a multiple of \(u\) by constant determinant. Differentiating the two entries of the row shows that \(j\,dh-h\,dj\) differs from the Wronskian times the constant determinant by a multiple of \(j^2\). This is intrinsic modulo \(j^2\) since the exponents \(q+1\) and \(1-q\) differ by \(2q\). The Wronskian is invariant under the deck action on the fixed frames, since the determinant is one. Hence it descends. Locally the linear map on jets is \(j^2d(h/j)\). Its kernel is the set of polar parts with zero derivative, spanned by the terms of pole order divisible by \(p\) up to \(n\). This gives the free coefficient count. The prescribed divisor of a nonzero global Wronskian fixes that section up to scalar.

## Passing to the cyclic target

The \(x\)-map of \(H_{q,m}\) has degree \(m\), totally and tamely ramified over exactly the \(q+1\) marked points. Thus an actual étale map gives the stated data on its source by taking the composite pencil.

Conversely a pencil supplied by the test has all indices \(m\) over the marking, so it is separable. The numerical equality and Riemann–Hurwitz leave no other ramification. Normalize its fibre product with \(H_{q,m}\) and take a connected component. The completed extensions agree by tame uniqueness at all points, hence both projections are étale. Over \(V\) the degree is at most \(m\). If \(m\mid q+1\) then the marked section, with divisor \(m v^*D\), already has an \(m\)-th root provided \(\mathcal O(v^*D)\simeq v^*L^{(q+1)/m}\). Indeed use the section with divisor \(v^*D\) and rescale by a constant. Dividing it by \(\alpha^{(q+1)/m}\) and absorbing a further constant gives the required \(y\) for \(x=\beta/\alpha\). This extra line condition holds for any map to the cyclic target since the root on that target is the section given by \(y\) times the denominator section to the power \((q+1)/m\). The marking and the Wronskian line condition there follow by the listed tame ramification.

## The least degree

The connected frame component is Galois over \(X\) with group \(G\). A deck transformation fixes the nonconstant ratio precisely when it acts by a scalar. Its field of definition over \(k(X)\) is therefore the field of the quotient by the scalar subgroup, giving \(X_0\). The pencil on \(X_0\) still has the stated ramification, since the intervening cover is étale. Adjoining the required \(m\)-th root is étale and has degree the order of \(x^q-x\) modulo \(m\)-th powers. This equals the order of \([\Delta]\), by taking divisors and extracting roots of constants. Every realization of this ratio contains the resulting field up to the choice of a conjugate. On the full frame component with the extra line condition, the formula for \(y\) above is fixed by all scalar matrices \(\lambda\) in \(G\) with \(\lambda^d=1\). This gives the second divisibility by passing to the corresponding quotient of the full special linear group.

Finally if \(m<p\), on a common étale refinement two pencils giving the same marking have identical differents \((m-1)D\), pulled back. The [pencil recovery theorem](../../Theorems/partners/ramification_and_marked_fibres_recover_a_separating_pencil.md) applied to the binary form for \(\mathbf P^1(\mathbf F_q)\) identifies them by an element of \(\operatorname{PGL}_2(\mathbf F_q)\). For \(m\mid q+1\) every such projectivity lifts to the cyclic curve. Indeed it multiplies \(x^q-x\) by the determinant divided by the \((q+1)\)-st power of the denominator. The two maps to the cyclic curve then differ only by a target automorphism, so their relative fields, and consequently the least degrees, agree.
