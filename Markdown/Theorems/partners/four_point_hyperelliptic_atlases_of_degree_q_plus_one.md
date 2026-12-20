# Minimal hyperelliptic four-point atlases of degree \(q+1\)

Work over an algebraically closed field \(k\) of characteristic \(p\ge2\). Fix a \(p\)-power \(q=p^a\ge2\) and \(\lambda\in k\setminus\{0,1\}\), and let
\[
  \mathcal O_{q+1}(\lambda) = \bigl(\mathbf P^1_z,\ (q+1)([0]+[1]+[\lambda]+[\infty])\bigr)
\]
be the four-point tame orbifold of equal weights \(q+1\). Recall that \(m=q+1\) is the unique prime-to-\(p\) integer \(m\ge3\) whose base-\(p\) digit sum is less than three, completing the [classification of minimal hyperelliptic four-point atlases](ordinary_hyperelliptic_companions_and_minimal_four_point_atlases.md) in every characteristic.

## Classification and geometry

Up to isomorphism over \((\mathbf P^1_z;0,1,\lambda,\infty)\), the hyperelliptic degree-\((q+1)\) scheme atlases of \(\mathcal O_{q+1}(\lambda)\) are precisely:

* the three cyclic Kummer curves of monodromy \(C_{q+1}\) obtained by partitioning the four marks into two pairs of exponents \(+1\) and \(-1\), and
* for each \(r\in\mathbf F_q\setminus\{0,1,\lambda\}\) (nonempty precisely when \(q\ge3\)), the smooth hyperelliptic curve \(C_{q,r,\lambda}\) of genus \(q\) given by
\[
  r(1-r)z^2 + \Bigl((r-\lambda)(u^{q+1}+r) - r(1-\lambda)(u^q+u)\Bigr)z + \lambda(1-r)u^{q+1} = 0.
\]

For \(q\ge3\), the curves \(C_{q,r,\lambda}\) are pairwise non-isomorphic over \((\mathbf P^1_z;0,1,\lambda,\infty)\), distinguished by the ordered cross-ratio \(r\) of the images of their four totally ramified fibres on the hyperelliptic line \(\mathbf P^1_u\). For every \(q=p^a\ge3\) and every \(r\in\mathbf F_q\setminus\{0,1,\lambda\}\):

1. The projection \(z_1:C_{q,r,\lambda}\to\mathcal O_{q+1}(\lambda)\) is a finite étale curve atlas of degree \(q+1\) whose geometric Galois closure over \(\mathbf P^1_z\) has Galois group \(\mathrm{PGL}_2(\mathbf F_q)\) (equal to \(\mathrm{PSL}_2(\mathbf F_q)\) when \(p=2\)), with point stabilizer a Borel subgroup \(B(\mathbf F_q)\).
2. The Klein four-group \(V_4\) acts faithfully on \(C_{q,r,\lambda}\) via
\[
  \iota_1(u,z)=\Bigl(\frac{r}{u},\frac{\lambda}{z}\Bigr),\qquad
  \iota_2(u,z)=\Bigl(\frac{u-r}{u-1},\frac{z-\lambda}{z-1}\Bigr),
\]
lifting the \(V_4\)-action on \(\{0,1,\lambda,\infty\}\) and commuting with the hyperelliptic involution \(\sigma\). In odd characteristic, writing \(\chi(x)=x^{(q-1)/2}\in\{\pm1\}\) on \(\mathbf F_q^\times\) and choosing \(\epsilon_1,\epsilon_2\in\{0,1\}\) with \((-1)^{\epsilon_1}=\chi(r)\) and \((-1)^{\epsilon_2}=\chi(1-r)\), the involution \(\sigma^{\epsilon_1}\iota_1\) acts freely on \(C_{q,r,\lambda}\), yielding a finite étale double quotient of genus \((q+1)/2\). Whenever \(q\equiv1\pmod4\), the subgroup \(H=\{1,\sigma^{\epsilon_1}\iota_1,\sigma^{\epsilon_2}\iota_2,\sigma^{\epsilon_1+\epsilon_2}\iota_1\iota_2\}\cong V_4\) acts freely on \(C_{q,r,\lambda}\), yielding a finite étale \(V_4\)-quotient \(C_{q,r,\lambda}/H\) of genus \((q+3)/4\).

## Connected self-correspondence and \(p\)-rank companions

Let \(K_{q+1}(\lambda)\) be the cyclic Kummer atlas \(x^{q+1}=(z-1)(z-\lambda)/z\) of \(\mathcal O_{q+1}(\lambda)\). For every \(q=p^a\ge3\) and \(r\in\mathbf F_q\setminus\{0,1,\lambda\}\), the normalized fibre product \(Z_{q,r,\lambda}=\widetilde{C_{q,r,\lambda}\times_{\mathbf P^1_{z_1}}K_{q+1}(\lambda)}\) is smooth and connected of genus \(q^2\). Writing \(z_2=z_1\circ\sigma\) on \(C_{q,r,\lambda}\), setting \(n_q=(q+1)/\gcd(q+1,2)\), and choosing \(\beta\in k^\times\) with \(\beta^{n_q}=\bigl((1-\lambda)/(1-r)\bigr)^{2/\gcd(q+1,2)}\) (so \(\beta^{q+1}=((1-\lambda)/(1-r))^2\)), the functions \((z_1,x_1)\) and \((z_2,x_2)\) with \(x_2=(\beta/x_1)(u-1)(u-r)/u\) define a symmetric bi-étale self-span
\[
  K_{q+1}(\lambda)\xleftarrow{\ f_\lambda\ } Z_{q,r,\lambda}\xrightarrow{\ g_\lambda\ } K_{q+1}(\lambda)
\]
of degree \(q+1\) on both legs, each with geometric monodromy \(\mathrm{PSL}_2(\mathbf F_q)\) (isomorphic to \(A_4\) for \(q=3\)). Whenever \(\lambda\in\mathbf F_q\setminus\{0,1,r\}\), the preimage of \(\mathbf P^1(\mathbf F_q)\subset\mathbf P^1_z\) in \(K_{q+1}(\lambda)\) is a matched finite clump of \(Z_{q,r,\lambda}\) of size \((q-1)^2\).

* **Characteristic two (\(q=2^a\ge4\)).** For every \(\lambda\in k\setminus\{0,1\}\), the cyclic atlas \(K_{q+1}(\lambda)\) is ordinary of \(2\)-rank \(q\). For every \(r\in\mathbf F_q\setminus\{0,1\}\), the curve \(C_{q,r,\lambda}\) is ordinary for all \(\lambda\notin\{0,1,r,\sqrt{r}\}\) and has \(2\)-rank **zero** at \(\lambda=\sqrt{r}\in\mathbf F_q\setminus\{0,1,r\}\). Thus \(K_{q+1}(\sqrt{r})\) and \(C_{q,r,\sqrt{r}}\) form an explicit ordinary / zero-\(2\)-rank pair of genus \(q\) sharing the connected degree-\((q+1)\) finite étale cover \(Z_{q,r,\sqrt{r}}\).
* **Characteristic five (\(q=5\), equianharmonic).** For \(\lambda^2-\lambda+1=0\), every cyclic Kummer atlas of \(\mathcal O_6(\lambda)\) is non-ordinary, whereas \(C_{5,4,\lambda}\) is ordinary of \(5\)-rank five and its finite étale \(V_4\)-quotient \(C_{5,4,\lambda}/H\) is an ordinary genus-two curve sharing a finite étale cover with \(K_6(\lambda)\) and the supersingular elliptic curve \(E_\lambda:y^2=z(z-1)(z-\lambda)\).

[Proof](../../Proofs/partners/four_point_hyperelliptic_atlases_of_degree_q_plus_one.md).
