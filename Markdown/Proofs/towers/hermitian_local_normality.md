# The translation group forces the Hermitian equation

[Statement](../../Theorems/towers/hermitian_local_normality.md). Realize the action on a pointed Harbater–Katz–Gabber curve \((H,Q)\). Its restriction to \(P\) is again such an action, free off \(Q\), with rational quotient. [Bleher–Chinburg–Poonen–Symonds, Proposition 4.8 and Theorem 4.9](https://math.mit.edu/~poonen/papers/AutK.pdf)

## The pointed action

The different for \(P\) is \(2(p^3-1)+p(p-1)\), so \(g(H)=p(p-1)/2\). For \(N=I_2\) the different is \((p+2)(p-1)\), giving \(H/N=\mathbf P^1\). Write its one-pole Artin–Schreier equation as
\[
 y^p-y=f(x),\qquad \deg f=p+1 .
\]
The pole orders \(p,p+1\) generate a semigroup with exactly \(g(H)\) gaps. Thus \(L(pQ)=\langle1,x\rangle\) and \(L((p+1)Q)=\langle1,x,y\rangle\).

The group \(P/N\) acts faithfully by translations of \(x\), and each lift takes \(y\) to \(y+cx+d\), by the pole spaces and its \(p\)-power order. Hence for a nonzero translation \(b\), \(f(x+b)-f(x)\) has only degrees \(p,1,0\). This excludes every term of \(f\) of degree \(3,\ldots,p-1\), by taking the highest such term. The leading monomial of degree \(p+1\) contributes only degrees \(p,1,0\).

Center \(x\) at the finite fixed point of the tame generator, so it acts by \(\alpha x\) for \(\alpha\) of order \(t\). Diagonalize on the second pole space by replacing \(y\) by \(y+cx+d\). Neither change reintroduces an excluded degree. Comparing the equation shows that the multiplier of \(y\) is \(\alpha^{p+1}\in\mathbf F_p^\times\), so \(t\mid p^2-1\). Among degrees \(1,2,p\) none has that character since \(t\nmid p-1\). Remove a possible constant by translation of \(y\) when the multiplier is one. Scaling now gives \(y^p+y=x^{p+1}\).

Substitution of the pole-space transformations gives the full pointed group
\[
 x\mapsto ax+b,\quad y\mapsto a^{p+1}y+ab^p x+c,\qquad
 a^{p^2-1}=1,\quad b^{p^2}=b,\quad c^p+c=b^{p+1}.
\]
The \(a=1\) group has order \(p^3\), hence is \(P\). For \(z=x/y\) a translation with \(b\ne0\) changes \(z\) in order two by the leading term \(-b^p x^2\) in the difference numerator. A nontrivial central translation changes it in order \(p+2\), and a diagonal element acts by \(a^{-p}\). This verifies the filtration. The \(P\)-invariant \(x^{p^2}-x\) has pole order \(p^3\) and scales by \(a\), proving the quotient formula.

## The scalar and the finite test

For \(w=1/x\) one has \(w+z^{p-1}w^p=z^p\), so \(w=z^p(1-z^{p^2-1}+\cdots)\). Consequently
\[
 F_t=\frac{w^{p^2t}}{(1-w^{p^2-1})^t}
       =z^E+t z^{E+A}+t z^{E+B}+O(z^{E+B+1}).
\]
Indeed numerator corrections and the square of the first denominator correction start at increments \(p^2(p^2-1)\) and \(2A\), both greater than \(B\).

Apply the [finite jet criterion](finite_jet_local_normality.md) with \(q=p+2\). Under \(z\mapsto z+cz^q\) the first three monomials change in degrees at least
\[
 E+p^3(q-1),\qquad E+A+p(q-1),\qquad E+B+q-1.
\]
The last two equal \(\delta+q=D+1\), the first exceeds it, and later terms change still later. These estimates hold coefficientwise in \(c\), proving the requisite Hasse inequalities. They also hold at any larger correction order. Since \(t\ge3\), \(2E\ge D+1\). Thus any quotient parameter \(aF_t+O(F_t^2)\) is equivalent to \(aF_t\) by a source change, and the indicated truncation suffices.

Under a source change of linear coefficient \(\lambda\), the three coefficients become \(a\lambda^E,at\lambda^{E+A},at\lambda^{E+B}\). The first possible increment from the leading term is \(p^3>A\), and neither of the first two exponents, divisible by \(p\), can contribute to the third. Hence \(\rho=\lambda^{p^2-1}\) and \(J=a^r\). Diagonal automorphisms of \(H\) realize all \((p^2-1)\)-st roots as linear substitutions of \(z\), multiplying \(F_t\) by all of \(\mu_r\). This both proves the scalar classification and permits any choice of the indicated root for the test.
