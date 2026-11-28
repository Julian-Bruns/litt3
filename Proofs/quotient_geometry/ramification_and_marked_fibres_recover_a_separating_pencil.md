# Recovering the pencil from two sections of powers of its line bundle

[Statement](../../Theorems/quotient_geometry/ramification_and_marked_fibres_recover_a_separating_pencil.md). The two projective pencils may have different line bundles and the marks need not be labelled.

## Passing to one line bundle

Take basepoint-free frames \(s_i,t_i\) of the two pencils in \(H^0(C,L_i)\). Their Wronskians \(W_i=s_i\,dt_i-t_i\,ds_i\) are nonzero sections of \(L_i^2\otimes\omega_C\). In a chart where \(s_i\) is nonzero, \(W_i=s_i^2d(t_i/s_i)\), so the zero divisor is precisely the different, also at wild points. Equality gives \(L_1^2\simeq L_2^2\). The two sections \(P_i(s_i,t_i)\) of \(L_i^N\) have the same divisor, giving \(L_1^N\simeq L_2^N\). Therefore the quotient line bundle has order dividing \(\gcd(2,N)\), prime to \(p\). Pull back along its connected Kummer cover if necessary. Both pencils now lie in the same bundle on \(T\), their Wronskians are proportional, and their marked sections are proportional. We work on \(T\) in the next calculation.

## The two rational derivatives

Choose \(x=t_1/s_1,\ y=t_2/s_2,\ u=s_2/s_1\), and \(P(X)=P_1(1,X), Q(X)=P_2(1,X)\). Differentiate in the separating coordinate \(x\), writing primes on univariate polynomials for formal derivatives. By hypothesis \(P''=Q''=0\) and \(P',Q'\) are \(p\)-th powers. For nonzero constants \(\gamma,\delta\), the two identities give
\[
y'=\gamma/u^2,\qquad u^N Q(y)=\delta P(x),\qquad
P(x)u'=uP'(x)-(\gamma/\delta)u^{N-1}Q'(y).
\]
Differentiating the last identity cancels the \(P'u'\) terms. Since \(N-1\) is divisible by \(p\), it gives \(u''=0\). Also \((uy)''=0\) by \(y'=\gamma/u^2\). In \(K=k(T)\) the kernel of the second derivative in \(x\) is exactly \(K^p+K^p x\), as is seen in the basis \(1,x,\ldots,x^{p-1}\). Thus \(s_2,t_2\) are obtained from \(s_1,t_1\) by a matrix with entries in \(K^p\); its determinant is \(\gamma\). This conclusion includes characteristic two.

## Where a change of frame can have a pole

At each point choose constant changes of target coordinates making the two denominator sections units in local frames. Binary forms of the displayed shape retain their shape under these changes. In these coordinates \(x,y,u\) are regular, \(u\) is a unit, and the identity for \(P u'\) bounds the pole of \(u'\) by \(\operatorname{ord}(P(x))=\operatorname{mult}(D_T)\). The two coefficients of \(s_2\) in the first frame are \(u-xu'\) and \(u'\). The same bound applies to the coefficients of the other numerator section: choose two independent second-frame sections both nonzero at the point and apply the same identity to each as denominator. Constant basis changes on either side preserve the bound on every matrix entry. This works at ramified points outside the marking as well, because there \(P(x)\) is a unit.

The unique \(p\)-th roots of the four matrix entries are consequently global sections of \(\mathcal O_T(\lfloor D_T/p\rfloor)\). If that space contains only constants, the pencils differ by a constant projectivity on \(T\), and thus already on \(C\) by injectivity of pullback on function fields. Conversely any nonconstant entry gives a nonconstant rational function of pole degree at most \(\deg\lfloor D_T/p\rfloor\). Surjectivity of \(f_1\) shows that the projectivity identifies the marked divisors on the targets, and also proves uniqueness.


## The hyperelliptic consequence

For an étale map to a hyperelliptic double, the composite pencil has index two exactly above the target branch set. Its different is the reduced inverse image of the Weierstrass divisor, and its pulled-back marking is twice that reduced divisor. Thus equal reduced inverse images give both hypotheses of the pencil theorem, with coefficients two in odd characteristic. The projectivity identifies the two branch divisors. Their quadratic extensions become the same extension of the rational function field, since a rational function of even divisor on the projective line is a square up to a scalar. Choose the sign of the resulting target isomorphism to agree with the two maps on the source. Surjectivity makes this choice unique. For the projective subline the stabilizer is \(\mathrm{PGL}_2(\mathbf F_q)\), since a projectivity is determined by its effect on three points. Each projectivity has two lifts.
