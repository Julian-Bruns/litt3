# Hermitian local actions and the fixed-base scalar

Over an algebraically closed field of characteristic \(p>0\), let \(I=P\rtimes C_t\) act faithfully on \(k[[z]]\), with lower groups
\[
 |I_1|=|P|=p^3,\quad |I_2|=\cdots=|I_{p+1}|=p,\quad I_{p+2}=1.
\]
Assume \(p\nmid t\) and \(t\nmid p-1\). Then \(t\mid p^2-1\). Up to unlabelled source conjugacy the group is the subgroup \(P\rtimes C_t\) fixing infinity on
\[
 H:\ y^p+y=x^{p+1}.
\]
Put \(z=x/y\), \(F_t=(x^{p^2}-x)^{-t}\), and
\[
 \begin{gathered}
 E=p^3t,\quad A=p^3-p,\quad B=(p+1)(p^2-1),\\
 \delta=E+B-1,\qquad r=(p^2-1)/t,\qquad D=\delta+p+1 .
 \end{gathered}
\]
Every quotient parameter is equivalent by source substitution to \(aF_t\), \(a\in k^\times\). Two such extensions over the **fixed** target are isomorphic exactly when the scalars have equal \(r\)-th powers.

For \(f=\sum c_j z^j\) in any source coordinate, the three coefficients at \(E,E+A,E+B\) are nonzero and \(c_j=0\) for \(E<j<E+A\). They give
\[
 J(f)=c_E^r(c_{E+A}/c_{E+B})^{p^3}=a^r .
\]
To test an arbitrary series, first require the displayed nonvanishings. Set \(\rho=c_{E+B}/c_{E+A}\), choose **any** \(\lambda^{p^2-1}=\rho\), and set \(a=c_E/\lambda^E\). It has the indicated Galois type exactly when
\[
 f\equiv aF_t(\lambda z+b_2 z^2+\cdots+b_{p+1}z^{p+1})
                       \pmod{z^{D+1}}
\]
for some \(b_2,\ldots,b_{p+1}\). Thus only \(p\) coefficients remain to be tested. For several completions over the same base one must also compare \(J\). The test is local and presupposes no global atlas.

For \(p=5\), \(t=8,24\) respectively give \((E,\delta,D)=(1000,1143,1149),(3000,3143,3149)\), with scalar ambiguity \(\mu_3\) and \(1\).

[Proof](../../Proofs/towers/hermitian_local_normality.md)
