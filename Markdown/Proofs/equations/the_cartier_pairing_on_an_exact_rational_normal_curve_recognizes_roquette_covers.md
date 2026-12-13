# Pairing powers in the input parameter

If the ratio \(x\) is inseparable, all input forms are multiples of one by \(p\)-th powers, so \(V=0\). Otherwise expand \(a^{p-3}/dx\) in \(1,x,\ldots,x^{p-1}\) over \(k(Z)^p\). Exactness after multiplication by each of \(1,\ldots,x^{p-3}\) removes exactly the coefficients in degrees two through \(p-1\). Thus
\[
                         a^{p-3}=(A^p+B^p x)\,dx .
\]
Integrate the \(i\)-th form using \(A^p x^{i+1}/(i+1)+B^p x^{i+2}/(i+2)\). In the product with the \(j\)-th form, Cartier uses only degree \(p-1\). Consequently
\[
                       V=\langle A^2,AB,B^2\rangle_k\,dx .
\]
Indeed \(i+j=p-2,p-3,p-4\), respectively, give the three terms. One can take \((i,j)=(1,p-3),(0,p-3),(0,p-4)\), with nonzero coefficients. This proves the alternatives. In dimension three take \(y=-A/B\). A projective change of \(x\) changes \(y\) by its coefficientwise \(p\)-th root. To see it substitute into the expansion, using the factor of degree \(p-3\) for the frame and the derivative of the projectivity. The two linear coefficients transform contragrediently up to a common \(p\)-th power.

## Local calculation

Work where \(x\) is finite and \(a\) a unit. Set \(j=-\min(\operatorname{ord}A,\operatorname{ord}B)\). Then
\[
                  0=-pj+k+\delta,\qquad r=\delta-2j .
\]
At a contact, differentiation of \(x-y^p\) gives \(\delta\ge k\) when \(p\mid k\). Otherwise \(\delta=k-1\) and \(2k\equiv1\bmod p\), so \(k\ge h\). This proves the local estimates. Equality in the last one occurs only for \((\delta,k)=(0,0),(m,h)\). Conversely if the local index of \(x\) is less than \(p\), a contact has \(k\) equal to that index, and a noncontact has \(\delta=0\) by divisibility. This gives exactly the equality cases.

Now
\[
      (p-1)n=\deg\operatorname{Diff}(x)\ge (m/h)(n+p\deg y),
\]
which gives the degree bound and equality statement. At equality the fixed orders give the displayed fixed divisor. Put \(J=y^*\mathcal O(1)\), \(T=\mathcal O(D)H^{-2}\) and \(R=JH^{-1}\). The Wronskian, contact and fixed divisors respectively give
\[
                 T^m=1,\qquad R^p=T^h,\qquad R^2=T^{2-m}.
\]
Thus \(R=T\), proving the claim about lines.

## Recognition on the same level

If \(k(y)\subseteq k(x)\), the bound gives a projectivity. Choose coordinates by Lang's theorem so that \(y=x\), with the compatible coordinate convention above. Then \(x\) has full fibres of index \(h\) above the \(p+1\) rational points and no other ramification. Since \(J=H\), the preceding identity gives \(\mathcal O(D)=H^2\). In particular
\[
                          b^p a-b a^p=\sigma^h
\]
for a section of \(H^2\) with divisor \(D\), after scaling. This gives \(t=x,\ v=\sigma/a^2\) on \(Z\). Local tame indices, or Hurwitz, show that the resulting map to \(Y\) is étale.

Conversely on \(Y\) take \(t^i dt/v^{h-1}\) for \(0\le i\le p-3\). They are regular and generate by the index \(h\) at all rational values, with \(v\) of pole order \(p\) and \(dt\) of pole order \(h+1\) at infinity. Here
\[
                      1/v^{h-1}=(t^p-t)/v^p .
\]
The first calculation proves exactness and gives the output \(y=t\). All formulas persist under étale pullback.

If equality of degrees holds, there are \(2n\) ramification points, at most \(n/h\) per fibre. At exactly \(p+1\) values all these fibres are full. Let \(\Delta\) be the binary form of degree \(p+1\) cutting out those values. Pass to the indicated étale cover to identify \(J\) and \(H\). Write \(y=d/c\) in the common line. The contact section and \(\Delta(a,b)\) have the same divisor, so on this level
\[
                  \Delta(1,x)=\text{constant}\cdot(x(c/a)^p-(d/a)^p).
\]
The basis over \(p\)-th powers forces \(\Delta(1,x)\) to use only exponents \(0,1,p,p+1\). Its two coefficients over \(p\)-th powers now give \(y\) as a projectivity of \(x\), already on \(Z\).

Finally in characteristic five a generating \(V\) has dimension three and \(\deg y=n\) by the fixed-divisor formula, or by the degree of the conic. Two common independent forms give a common ratio of degree at most two on each line. Thus the joint field \(k(x,y)\) has degree at most two over \(k(x)\). At degree two its map to the \(x\)-line would have a ramification point by Hurwitz. Its index two cannot divide the index three on \(Z\). This proves the intersection criterion. If the pencils agree projectively, the two complete conic systems agree, since neither has a base point.
