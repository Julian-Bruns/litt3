# Proof by comparing third coefficients at the common fibre

[Statement](../../Theorems/involutions/a_shared_wild_fibre_forces_a_projective_structure_and_classifies_ordinary_genus_two_spans_off_coefficient_one.md). The differential \(h=dt/(t(t+1))\) is logarithmic and has divisor twice the mark by the different formula. Hence \(h=h'\) on \(D\) by proportionality and Cartier fixedness. Denote the reduced common fibre by \(A\).

## The coordinate correction

The chain rule for third-order expansions gives \(S(u,w)=S(u,v)+S(v,w)\). Indeed for a series with linear coefficient \(l\), quadratic \(m\), cubic \(n\), the expression \((m/l)^2+n/l\) under composition is the inner expression plus the outer one times the square of the inner linear coefficient. In particular \(S\) is symmetric and constant projectivities have zero correction.

The square root in the definition is an exact differential. Write \(u=A_0^4+B^4v+C^4v^2+E^4v^3\). The expression multiplying \((dv)^2\) is
\[
                       \frac{C^8+B^4 E^4}{(B^4+E^4 v^2)^2}.
\]
It is a fourth power, and it vanishes precisely for a projective change over fourth powers, by multiplying the expansion by a suitable linear denominator. More explicitly when \(E\ne0\) and \(C^2=BE\), multiplying by \(v+(C/E)^4\) leaves only degrees zero, one and four. For \(E=0\) the expression already forces \(C=0\).

At each point choose a parameter \(z\). The correction \(S(t,z)+\alpha\) is regular. Only the three ramification points on \(X\) need checking. Use \(u=t,1/t,1/(t+1)\) at infinity, zero, one respectively, and \(m=a,b,c\) correspondingly. There is a parameter with
\[
                       m\,u=z^{-2}+z^{-1}
\]
since the remaining regular term of the Artin–Schreier equation can be removed in the completion and the resulting root has a simple pole. Then \(S(u,z)=z^{-2}dz\), exactly the corresponding term of \(\alpha\), and the other two terms vanish there. Thus the corrected value in this parameter is zero. A change of parameter adds a regular exact form. These calculations persist under étale pullback.

For the projective interpretation one can realize \(S(u,t)=\alpha\) by the same fourth-power formula. The equation \(C^2+BE=\sqrt{\alpha/dt}\,(B^2+E^2t)\) is a conic over the function field, soluble by Tsen. A nonzero solution has \(B^2+E^2t\ne0\). Locally the correction relative to any parameter \(z\) is regular exact, say \(r^2 dz\). Taking \(B=1,C=0\) solves \(E=r(1+E^2 z)\) in the completion by Hensel, giving a uniformizer in that orbit. One may approximate the projectivity coefficients by fourth powers in the function field to keep order one.

Consequently
\[
                  e=S(t,t')+\alpha+\alpha'
\]
is globally regular and exact. In particular its coefficient has only even powers in any parameter.

## Separating exact forms from squares times a logarithmic form

At a point of \(A\) use the above parameters for the two infinity points and write \(z'=\lambda z+\mu z^2+\nu z^3+\cdots\). Here \(\lambda\) can initially vary with the point. We have
\[
 h=\frac{a z^2\,dz}{1+(1+a)z^2+a z^3}.
\]
Comparison through degree four gives
\[
 a=a'\lambda^3,\qquad
             (e/dz)(P)^2=(\mu/\lambda)^2+\nu/\lambda
                            =1+a+(1+a')\lambda^2 .
\]

Pass temporarily to one connected component adjoining \(s^2+s=at\) and \(s'^2+s'=a't'\). Both steps are étale since the equations are regular off \(A\) and split there in the completed fields. At the marks \(s=z^{-1}+O(1)\) and likewise for \(s'\). The regular differential
\[
                  h\left(\frac{\sqrt{1+a}}a s^2+
                            \frac{\sqrt{1+a'}}{a'}s'^2\right)
\]
has exactly the values of \(e\) there. Both have zero linear term there, so their difference is a constant times \(h\) by its divisor. Hence \(e\) is a square times \(h\). Such a differential is exact only if zero, by Cartier. This gives \(e=0\) already on \(D\), and proves the index equality by cubing \(1+a=(1+a')\lambda^2\).

## The forced core when \(a\ne1\)

Now \(\lambda\) is constant and
\[
                         (\lambda+1)(\lambda^2+\lambda+a)=0 .
\]
Put \(F=t^2+t\), and similarly \(F'\). In the first parameter the principal part of \(t'\) is \((\lambda z^{-2}+\lambda^2 z^{-1})/a\). Substituting gives identical principal parts for \(F'\) and \(\lambda^2F\), using the last factorization for the coefficient of \(z^{-2}\). Their difference is constant, and is zero since both satisfy \(df=f h\).

For \(\lambda=1\) interchange zero and one if necessary to get \(t'=t\). At zero and one the completed quadratic fields are equal in the common completion since both legs are étale. Equality of simple-pole Artin–Schreier classes forces \(b=b', c=c'\). The two \(y\)-coordinates then differ by a prime-field constant.

For \(\lambda\ne1\), the classes \(F,\lambda^2F\) over the \(F\)-line are independent by their simple poles. Thus all four pairs \(t,t'\in\{0,1\}\) occur over zero on \(D\), since \(D\) dominates their compositum. The completed quadratic classes there have simple-pole coefficients \(b,c\) on the first side and \(b'/\lambda^2,c'/\lambda^2\) on the second. Equality for all pairs gives exactly the stated conditions.

Conversely under those conditions the two function fields over the \(F\)-line have Artin–Schreier character planes
\[
       \langle F,\lambda^2F+b/F\rangle,\qquad
       \langle \lambda^2F,F+b/F\rangle .
\]
Indeed use \(y+\lambda t\) and \(y'+t'/\lambda\) as second generators. Their sum has dimension three by the simple poles. The two planes restrict to the same local space at each point, so their genus-three compositum is étale of degree two over each. Every given common cover with this relation contains this compositum, and its map to it is étale by transitivity.
