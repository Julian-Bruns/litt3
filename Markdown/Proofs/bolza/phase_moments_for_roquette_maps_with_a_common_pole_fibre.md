# Two abscissae supply shifted moment equations

Use coordinates \((x,y),(X,Y)\), put \(s=q/p\), \(m=q-2\), and use the parameter \(t\) of the first map with \(x=t^{-2}\), \(y=t^{-q}(1-t^{2q-2})^{1/2}\). The [local interpolation calculation](finite_phase_residue_criterion_for_roquette_covers.md) gives
\[
 X=c A_P t^{-2}+O(1),\qquad Y-cy=v^p,\qquad
 v=(A_P-c)^{1/p}t^{-s}+O(t^s).
\]
Indeed the first two differential coefficients for \(Y\) are \(c,0\), so its square-root parameter is \(b/t+O(t)\) with \(b^{2-q}=c,\ b^q=A_P\). Thus \(b^2=cA_P\) and \(Y-cy=(A_P-c)t^{-q}+O(t^q)\). The differential of this difference vanishes.

Write \(J=(m-s)/2\). For \(0\le j\le J\), the differential \(x^{J-j}X^j v\,dy\) is regular outside \(D\) and has at worst a simple pole at each point of \(D\). The exponent there is \(-2J-s+q-3=-1\); the leading coefficient of \(dy\) is the same at every point. Taking the \(p\)-th power of the residue sum and cancelling common nonzero factors gives \(\sum A_P^{pj}(A_P-c)=0\). Put \(M_i=\sum z_P^i\) and \(\lambda=c/a\). Thus \(M_{pj+1}=\lambda M_{pj}\). These equations hold even when \(p\mid n\).

For every integer \(0\le k<m\) whose residue modulo \(p\) is one of \(0,2,\ldots,p-3\), one has \(M_{k+1}=\lambda M_k\). Indeed write that residue as \(2l\) and take \(j=(k+lm)/p\). This is an integer since \(m\equiv-2\pmod p\); it is nonnegative and strictly smaller than \((p-1)q/(2p)\), hence at most \(J\).

If \(p\nmid n\), the differential \(x^{(m-3s)/2}v^3dy\) likewise has only simple poles. Its exponent is a nonnegative integer since \((p-3)s\ge2\). The residue identity raised to the \(p\)-th power gives \(\sum(z_P-\lambda)^3=0\). The unit steps at zero and two give \(M_1=n\lambda\) and \(M_3=\lambda M_2\). Substitution into the cubic gives \(M_2=n\lambda^2\). But \(q\equiv2\pmod m\), so \(M_2=M_1^q=n\lambda^q\). We obtain \(\lambda^m=1\), equivalently \(c^{2q-2}=1\).

We now show \(M_k=n\lambda^k\) for \(0\le k<m\), interpreting the right side as zero throughout when \(p\mid n\). Call this assertion at \(k\) the moment identity. It is periodic in either case. It passes from \(k\) to \(2k\) by the \(q\)-th power and from \(k\) to \(pk\) by the \(p\)-th power. It passes both ways across any of the unit steps just proved and their doubles. Induct starting at zero. For an even positive index or a multiple of \(p\), divide by two or by \(p\). For an odd index \(k\) with odd least base-\(p\) digit, use the unit step from the even index \(k-1\). For an odd index with even digit smaller than \(p-1\), use the step to \(k+1\), whose identity follows by doubling \((k+1)/2\) (the base case \(k=1\) is already covered).

The remaining odd indices have digit \(p-1\). If \(p\equiv1\pmod4\), the integer \((k-2+m)/2\) has even digit \((p-5)/2\) and lies in \([0,m)\). Doubling its unit step links \(k-2\) and \(k\). If \(p\equiv3\pmod4\), the integer \((k+m)/2\) has even digit \((p-3)/2\). Doubling its step links \(k\) and \(k+2\). The latter is joined by a unit step to \(k+1\), already known by halving. These indices are in range since the exceptional digit never occurs in the final incomplete block. This proves all moments.

Fourier inversion on \(\mu_m\) is valid since \(p\nmid m\). The multiplicities modulo \(p\) therefore vanish everywhere if \(p\mid n\); otherwise they are concentrated at \(\lambda\) with total \(n\). Scaling \(Y\) by \(c^{-1}\) and \(X\) by \(c^{-2}\) in the latter case is a target automorphism since \(c^{-2}\in\mathbf F_q^\times\).
