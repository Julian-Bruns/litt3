# Proof by wild break bounds and a congruence modulo \(p-1\)

[Statement](../../Theorems/towers/tame_orbifold_hurwitz_bound_in_large_characteristic.md). Set \(B=2(g_0-1)\ge2\). For a representable finite étale curve atlas \(X\to\mathcal S\) of degree \(n\), the canonical degree identity is \(n\deg\omega_{\mathcal S}=2g(X)-2\). At any geometric point of \(\mathcal S\) with inertia group \(I\) of order \(e\), pulling back \(X\to\mathcal S\) to the formal disc \(\operatorname{Spec} k[[z]]\to[\operatorname{Spec} k[[z]]/I]\) produces \(n\) disjoint copies of \(\operatorname{Spec} k[[z]]\) on which \(I\) acts freely (by representability), so \(e\mid n\). For a family of atlases \(X_i\to\mathcal S\) with \(a_i=(g(X_i)-1)/(g_0-1)\) coprime, \(n:=B/\deg\omega_{\mathcal S}\) satisfies \(a_i n=\deg(X_i/\mathcal S)\) and \(e\mid a_i n\) for each \(i\); a Bézout combination gives \(e\mid n\) and \(n\in\mathbf Z_{>0}\).

Let \(C\) be the coarse curve of \(\mathcal S\), with genus \(g(C)\). At each stacky point \(x_i\) of \(\mathcal S\) let \(I^{(i)}\) be its inertia group, \(e_i=|I^{(i)}|\), and \(\delta_i\) the local different exponent. Then
\[
  B = n\left(2g(C)-2+\sum_i\frac{\delta_i}{e_i}\right).
\]
At a tame point (\(p\nmid e_i\)), \(\delta_i/e_i=1-1/e_i\ge1/2\). At a wild point, \(I^{(i)}=I^{(i)}_1\rtimes C_{T_i}\) with \(q_i=|I^{(i)}_1|=p^{k_i}\ge p\), \(p\nmid T_i\), \(e_i=T_i q_i\), \(\delta_i=e_i-1+\epsilon_i\), and \(\epsilon_i=\sum_{j\ge1}(|I^{(i)}_j|-1)\ge q_i-1\ge p-1\). By [Swan divisibility and tame characters](ramification_constraints.md), \(T_i\mid\epsilon_i\), and since every \(|I^{(i)}_j|-1=p^{r}-1\) is divisible by \(p-1\), we also have \((p-1)\mid\epsilon_i\). In particular \(\delta_i/e_i=1+(\epsilon_i-1)/e_i>1\), and \(p\mid e_i\mid n\) gives \(n\ge p\) whenever \(\mathcal S\) has a wild point.

## Purely tame bound and elimination of multiple marks

If \(\mathcal S\) is purely tame, positivity of \(\deg\omega_{\mathcal S}\) gives \(\deg\omega_{\mathcal S}\ge1/42\) (by the classical Hurwitz signature bound: \(\ge2\) if \(g(C)\ge2\), \(\ge1/2\) if \(g(C)=1\), and \(\ge1/42\) if \(g(C)=0\)), so \(n\le 42B=84(g_0-1)\).

Assume henceforth that \(\mathcal S\) has at least one wild point, and either \(p>6B=12(g_0-1)\) or \((g_0,p)\in\{(2,7),(2,11)\}\). Note \(p\ge7\) in all cases.

* If \(g(C)\ge2\), then \(\deg\omega_{\mathcal S}>2+1=3\), so \(B>3n\ge3p\), impossible since \(p>B/3\).
* If \(g(C)=1\), then \(\deg\omega_{\mathcal S}>1\), so \(B>n\ge p\), impossible since \(p>B\).
* Thus \(C\cong\mathbf P^1\). Suppose \(\mathcal S\) has at least two marks besides one wild mark, or at least two wild marks.
  * When \(g_0=2\) (\(B=2\)) and \(p\ge7\): every wild mark satisfies \(\epsilon_i-1\ge p-2\ge5\), contributing \(n+(n/e_i)(\epsilon_i-1)\ge n+5\) to \(n\sum\delta_i/e_i\). Two wild marks contribute at least \(2n+10>2n+2\); one wild and at least two tame marks contribute at least \((n+5)+n/2+n/2=2n+5>2n+2\). Both are impossible.
  * When \(p>6B\):
    - at least two wild marks and at least one further mark give \(\deg\omega_{\mathcal S}>-2+1+1+1/2=1/2\), so \(B>p/2\), impossible;
    - one wild mark and at least three tame marks give \(\deg\omega_{\mathcal S}>-2+1+3/2=1/2\), so \(B>p/2\), impossible;
    - one wild mark and two tame marks not both of order \(2\) give \(\deg\omega_{\mathcal S}>-2+1+1/2+2/3=1/6\), so \(B>p/6\), impossible;
    - one wild mark and two tame marks of order \(2\) give \(B=(n/e_1)(\epsilon_1-1)\ge p-2\), impossible since \(p>B+2\);
    - two wild marks and no tame marks give \(B=(n/e_1)(\epsilon_1-1)+(n/e_2)(\epsilon_2-1)\ge 2(p-2)\), impossible since \(p>B/2+2\).

Therefore \(\mathcal S\) has coarse curve \(\mathbf P^1\), **exactly one** wild mark (of order \(e=Tq\) with \(q=|I_1|=p^k\ge p\) and \(p\nmid T\)), and **at most one** tame mark (of order \(m\ge1\) with \(p\nmid m\), setting \(m=1\) if absent).

## Reduction of the one-wild-mark equation

Put \(a=n/e\in\mathbf Z_{>0}\). Since \(q\mid e\mid n\) and \(p\nmid m\), \(u:=n/(mq)=aT/m\) is a positive integer, and the canonical degree formula reads
\[
  B = n\left(-2+1+\frac{\epsilon-1}{e}+1-\frac1m\right) = a(\epsilon-1)-qu.
\]
Set \(d_0=\gcd(a,u)\); then \(d_0\mid B\). Put \(A=a/d_0\), \(U=u/d_0\), \(H_0=B/d_0\), so \(1\le H_0\le B\) and \(\gcd(A,U)=1\). Since \(AT=Um\), there is \(c\in\mathbf Z_{>0}\) with \(T=cU\) and \(m=cA\), whence \(p\nmid AcU\). Because \(T\mid\epsilon\), we have \(U\mid\epsilon\). Rewriting
\[
  A(\epsilon-1)=qU+H_0
\]
as \(A\epsilon=qU+(A+H_0)\) shows \(U\mid(A+H_0)\). Put \(\ell=(A+H_0)/U\in\mathbf Z_{>0}\); then \(A\epsilon=U(q+\ell)\), and \(\gcd(A,U)=1\) gives \(A\mid(q+\ell)\). Note also \((p-1)\mid\epsilon\).

## Ruling out \(q=p^k\ge p^2\)

Assume \(q=p^k\ge p^2\).

1. **Exclusion of \(\epsilon=q-1\).** If \(\epsilon=q-1\), put \(j=A-U\). Then \(qj=2A+H_0>0\), so \(j\ge1\), and \(U\mid(A+H_0)=U+j+H_0\) gives \(U\le j+H_0\). Hence \((q-2)j=2U+H_0\le 2j+3H_0\), so \((q-4)j\le 3H_0\le 3B\), forcing \(p^2\le q\le 3B+4\). This is impossible since \(p^2\ge49>10\) for \(B=2\) and \(p^2>36B^2>3B+4\) for \(p>6B\).

2. **Forcing \(U>A\).** Since \(\epsilon>q-1\) and \((p-1)\mid\epsilon\), we have \(\epsilon\ge q+p-2\). Substituting into \(A(\epsilon-1)=qU+H_0\) yields
   \[
     q(U-A)=A(\epsilon-1-q)-H_0\ge A(p-3)-H_0.
   \]
   For \(p>6B\) this is at least \(p-3-B>0\); for \(B=2\) and \(p\ge7\) it is at least \(4A-2>0\). Hence \(U>A\).

3. **Forcing \(\ell=1\), \(A>H_0\), and first positive break \(b=1\).** Let \(b\ge1\) be the first positive lower break of \(I_1\), so \(b(q-1)\le\epsilon\). By [Swan divisibility](ramification_constraints.md), \(p\mid(\epsilon+b)\), hence
   \[
     p\mid A(\epsilon+b)=qU+H_0+A(b+1)\equiv A(b+1)+H_0\pmod p.
   \]
   * *If \(\ell\ge2\):* \(2A<2U\le A+H_0\) gives \(A<H_0\) and \(U<H_0\). Since \(U>A\ge1\), we have \(U\ge2\) and \(\ell=(A+H_0)/U<H_0\) (note this is vacuous for \(B=2\), since \(H_0\le2\) forces \(A=1,H_0=2,U\mid3,U>1\), hence \(U=3\) and \(\ell=1\)). For \(p>6B\), \(U(\ell+1)<H_0^2\le B^2<p^2-1\le q-1\), so
     \[
       Ab\le\frac{A\epsilon}{q-1}=U+\frac{U(\ell+1)}{q-1}<U+1
     \]
     forces \(Ab\le U<H_0\). Then \(1\le A(b+1)+H_0<3H_0\le 3B<p\), contradicting \(p\mid A(b+1)+H_0\).
   * *Therefore \(\ell=1\), \(U=A+H_0\), and \(A\epsilon=(A+H_0)(q+1)\).*
   * *If \(A\le H_0\):* for \(p>6B\) we have \(2(A+H_0)\le 4B<p^2-1\le q-1\), so
     \[
       Ab\le\frac{(A+H_0)(q+1)}{q-1}=A+H_0+\frac{2(A+H_0)}{q-1}<A+H_0+1
     \]
     forces \(Ab\le A+H_0\), whence \(1\le A(b+1)+H_0\le 4H_0\le 4B<p\), contradiction. For \(B=2\) and \(p\ge7\): \(A=2,H_0=2\) contradicts \(\gcd(A,U)=1\); \(A=1,H_0=1\) gives \(\epsilon=2(q+1)<3(q-1)\), so \(b\in\{1,2\}\) and \(A(b+1)+H_0=b+2\in\{3,4\}\) is not divisible by \(p\ge7\); \(A=1,H_0=2\) gives \(\epsilon=3(q+1)<4(q-1)\), so \(b\in\{1,2,3\}\) and \(A(b+1)+H_0=b+3\in\{4,5,6\}\) is not divisible by \(p\ge7\).
   * *Therefore \(A>H_0\).* Then \(A\ge H_0+1\), so \(1+H_0/A\le(2H_0+1)/(H_0+1)\). Since \(q\ge p^2>4B+3\ge 4H_0+3\) (for both \(p>6B\) and \(B=2,p\ge7\)), we obtain \(\epsilon=(1+H_0/A)(q+1)<2(q-1)\), forcing **\(b=1\)**.

4. **The congruence modulo \(p-1\) and the \(v\)-equation.** Put \(p^s=[I_1:I_2]\) (\(s\ge1\)), \(R=p^{\lceil s/2\rceil}\), and \(\kappa=R^2/p^s\in\{1,p\}\). By [tame characters and Swan divisibility at \(b=1\)](ramification_constraints.md):
   * \(U\mid T\mid(p^s-1)\), so \(U\mid(R^2-\kappa)\) and \(U\le R^2/\kappa-1\);
   * \(R\mid A(\epsilon+1)=qU+2A+H_0\); since \(R\mid p^s\mid q\), this gives \(R\mid(2A+H_0)\).

   Write \(2A+H_0=jR\) with \(j\in\mathbf Z_{>0}\). Then
   \[
     2U = 2A+2H_0 = jR+H_0, \qquad jR<2U<2R^2/\kappa \implies j<2R/\kappa.
   \]
   Because \((p-1)\mid\epsilon\), \(q\equiv1\pmod{p-1}\), and \(R\equiv1\pmod{p-1}\), we have
   \[
     0\equiv A\epsilon=U(q+1)\equiv 2U=jR+H_0\equiv j+H_0\pmod{p-1}.
   \]
   Since \(j+H_0>0\), this yields the key divisibility and bound
   \[
     (p-1)\mid(j+H_0),\qquad p-1\le j+H_0.
   \]
   Furthermore, \(jR\equiv-H_0\pmod U\) and \(R^2\equiv\kappa\pmod U\) give \(\kappa j^2\equiv j^2R^2\equiv H_0^2\pmod U\), so
   \[
     v:=\frac{\kappa j^2-H_0^2}{U}=\frac{2(\kappa j^2-H_0^2)}{jR+H_0}\in\mathbf Z.
   \]
   Using \(\kappa j^2<2jR\) gives \(2(\kappa j^2-H_0^2)<4jR<4(jR+H_0)\), so \(v\le3\).

   * **If \(v\le0\):** \(\kappa j^2\le H_0^2\), so \(j\le H_0\), whence \(p-1\le j+H_0\le 2H_0\le 2B\), contradicting \(p>6B\) and also contradicting \(p\ge7\) when \(B=2\).
   * **If \(v\in\{1,2,3\}\):** clearing denominators gives
     \[
       vjR = 2\kappa j^2-H_0(2H_0+v).
     \]
     Reducing modulo \(j\) gives \(j\mid H_0(2H_0+v)\). On the other hand, \(\gcd(H_0,U)=\gcd(U-A,U)=\gcd(A,U)=1\), while \(\gcd(H_0,j)\mid(jR+H_0)=2U\), so \(\gcd(H_0,j)\mid2\). Hence \(j\mid 2(2H_0+v)\).
     - *\(v=1\):* \(j\mid 2(2H_0+1)\le 4H_0+2\), so \(p-1\le j+H_0\le 5H_0+2\le 5B+2\). For \(B\ge4\), \(5B+3<6B<p\), contradiction. For \(B=2\): if \(H_0=1\) then \(\gcd(H_0,j)=1\) gives \(j\mid3\), so \(j+1\in\{2,4\}\), not divisible by \(p-1\ge6\). If \(H_0=2\) then \(j\mid10\), so \(j+2\in\{3,4,7,12\}\); since \((p-1)\mid(j+2)\) and \(p\ge7\), this forces \(j=10\) and \(p\in\{7,13\}\). Substituting \(v=1,H_0=2,j=10\) into \(vjR=2\kappa j^2-H_0(2H_0+1)\) gives \(R=20\kappa-1\), which equals \(19\) (for \(\kappa=1\)), \(139\) (for \(\kappa=p=7\)), or \(259=7\cdot37\) (for \(\kappa=p=13\)), none a power of \(p\).
     - *\(v=2\):* dividing by \(2\) gives \(jR=\kappa j^2-H_0(H_0+1)\), so \(j\mid H_0(H_0+1)\) and thus \(j\mid 2(H_0+1)\). Hence \(p-1\le j+H_0\le 3H_0+2\le 3B+2\). For \(p>6B\) this contradicts \(3B+3<6B\). For \(B=2\) and \(p\in\{7,11\}\): if \(H_0=1\) then \(j\mid2\) gives \(j+1\in\{2,3\}\); if \(H_0=2\) then \(j\mid6\) gives \(j+2\in\{3,4,5,8\}\); none is divisible by \(6\) or \(10\).
     - *\(v=3\):* if \(\kappa=1\), then \(3jR<2j^2\), so \(p\le R<2j/3\le 4(2H_0+3)/3\le (8B+12)/3\). This contradicts \(p>6B\) (since \((8B+12)/3<6B\) for all \(B\ge2\)) and contradicts \(p=11\) for \(B=2\) (since \(28/3<10\)); for \(B=2,p=7\), it forces \(R=7\), and \(2j^2-21j-H_0(2H_0+3)=0\) has discriminant \(481\) (for \(H_0=1\)) or \(553\) (for \(H_0=2\)), neither a square. If \(\kappa=p\), then \(p\mid R\) gives \(p\mid H_0(2H_0+3)\), whence \(p\le 2B+3<6B\); for \(B=2\) and \(p\in\{7,11\}\), this forces \(p=7,H_0=2\), so \(j\mid14\) and \(j+2\in\{3,4,9,16\}\), none divisible by \(p-1=6\).

This completely rules out \(q\ge p^2\) for all \(p>6B\) and for \((B,p)\in\{(2,7),(2,11)\}\).

## Ruling out \(q=p\) for \(p>6B\), and classification at \(g_0=2,p\in\{7,11\}\)

Now suppose \(q=p\), so \(I_1\cong C_p\) and \(\epsilon=b(p-1)\) for the unique break \(b\ge1\). Substitute into \(A(\epsilon-1)=pU+H_0\) and set \(k=Ab-U\):
\[
  kp = (Ab-U)p = A(b+1)+H_0 > 0,
\]
so \(k\in\mathbf Z_{>0}\).

* **If \(b=1\):** \(2A=kp-H_0\) and \(2U=2(A-k)=k(p-2)-H_0\). Since \(U=A-k<A+H_0\), we have \(\ell=(A+H_0)/U\ge2\). Multiplying \(\ell\cdot 2U=2A+2H_0\) gives
  \[
    k\bigl((\ell-1)p-2\ell\bigr)=(\ell+1)H_0.
  \]
  Since \(k\ge1\) and \(\ell\ge2\),
  \[
    p\le H_0+2+\frac{2H_0+2}{\ell-1}\le 3H_0+4\le 3B+4<6B.
  \]
* **If \(b\ge2\):** since \(U=Ab-k\le A+H_0\), we have \(A(b-1)\le k+H_0\). Multiplying by \(b+1\) and substituting \((b+1)A=kp-H_0\) gives
  \[
    (b-1)(kp-H_0)\le(b+1)(k+H_0)\implies k\bigl((b-1)p-(b+1)\bigr)\le 2bH_0.
  \]
  Since \(k\ge1\) and \(b\ge2\),
  \[
    p\le 2H_0+1+\frac{2H_0+2}{b-1}\le 4H_0+3\le 4B+3<6B.
  \]

Thus for \(p>6B=12(g_0-1)\) no wild signature exists at all, proving part 1.

For \(g_0=2\) (\(B=2\), \(H_0\in\{1,2\}\), \(d_0=2/H_0\), \(a=d_0A\), \(T=cU\mid b(p-1)\), \(m=cA\), \(n=apT\)):

* **At \(p=11\):** \(b=1\) requires \(11\le 3(2)+4=10\) (impossible). For \(b\ge2\), \(11\le 5+6/(b-1)\) forces \(H_0=2\), \(b=2\), \(k=1\), giving \(A=(11-2)/3=3\), \(U=5\), \(\epsilon=20\), \(d_0=1\), \(a=3\). Then \(5c\mid20\) gives \(c\in\{1,2,4\}\), yielding the three signatures \((n;e,m)=(165;55,3),(330;110,6),(660;220,12)\).
* **At \(p=7\):**
  - \(b=1\): \(k(5\ell-7)=(\ell+1)H_0\) with \(\ell\ge2\) forces \(\ell=2,k=H_0\). For \(H_0=2\), \(A=6,U=4\) fails \(\gcd(A,U)=1\); for \(H_0=1\) (\(d_0=2\)), \(A=3,U=2,a=6,\epsilon=6\), and \(2c\mid6\) gives \(c\in\{1,3\}\), yielding \((n;e,m)=(84;14,3),(252;42,9)\).
  - \(b=2\): \(4k\le 4H_0\) and \(3A=7k-H_0\) give only \(H_0=1,k=1,A=2,U=3,d_0=2,a=4,\epsilon=12\) (since \(H_0=2,k=1\) has \(3\nmid5\) and \(H_0=2,k=2\) gives \(A=4,U=6\)). Then \(3c\mid12\) gives \(c\in\{1,2,4\}\), yielding \((n;e,m)=(84;21,2),(168;42,4),(336;84,8)\).
  - \(b=3\): \(10k\le 6H_0\le12\) forces \(H_0=2,k=1\), where \(4A=5\) has no solution.
  - \(b=4\): \(16k\le 8H_0\le16\) forces \(H_0=2,k=1,A=1,U=3,d_0=1,a=1,\epsilon=24\). Then \(3c\mid24\) gives \(c\in\{1,2,4,8\}\), yielding \((n;e,m)=(21;21,1),(42;42,2),(84;84,4),(168;168,8)\).
  - \(b\ge5\): \(7\le 5+6/(b-1)\le 6.5\), impossible.

## Attainment at \(p=7\) and \(p=11\)

For an odd prime \(p\), the Roquette curve \(R_p:y^2=x^p-x\) has genus \((p-1)/2\). Each pair \((M,s)\) with \(M=\begin{pmatrix}a_0&b_0\\c_0&d_0\end{pmatrix}\in\mathrm{GL}_2(\mathbf F_p)\) and \(s\in k^\times\) satisfying \(s^2=\det M\) acts on \(R_p\) by
\[
  (x,y)\longmapsto\left(\frac{a_0x+b_0}{c_0x+d_0},\ \frac{sy}{(c_0x+d_0)^{(p+1)/2}}\right).
\]
For \(M=\lambda I\) (\(\lambda\in\mathbf F_p^\times\)), taking \(s=\lambda^{(p+1)/2}\) satisfies \(s^2=\lambda^{p+1}=\lambda^2=\det(\lambda I)\) and acts trivially, while \(s=-\lambda^{(p+1)/2}\) is the hyperelliptic involution. Hence these automorphisms form a subgroup \(G_0\le\operatorname{Aut}_k(R_p)\) of order \(2|\mathrm{PGL}_2(\mathbf F_p)|=2p(p^2-1)\).

* **\(p=7\) (\(n=336\)):** \(g(R_7)=3\) and \(|G_0|=672\). The element \(\tau=\bigl(\begin{pmatrix}0&-1\\1&0\end{pmatrix},-1\bigr)\in G_0\) has \(\tau^2=(-I,1)=\mathrm{id}_{R_7}\) (since \((-1)^4=1\)). On \(\mathbf P^1_x\), \(\tau\) swaps \(0,\infty\) and fixes only the two points \(x^2=-1\in\mathbf F_{49}\setminus\mathbf F_7\) (neither a Weierstrass point, as \(x^7-x=-2x\ne0\)); there \(x^4=1\), so \(\tau(x,y)=(x,-y)\ne(x,y)\). Thus \(H=\langle\tau\rangle\cong C_2\) acts freely on \(R_7\), \(X_7=R_7/H\) has genus \(2\), and \(X_7\to[R_7/G_0]\) is a representable finite étale curve atlas of degree \(672/2=336\).
* **\(p=11\) (\(n=660\)):** \(g(R_{11})=5\) and \(|G_0|=2640\). Since \((-1)^6=1\), \((-I,1)=\mathrm{id}_{R_{11}}\). Take the four matrices in \(\mathrm{SL}_2(\mathbf F_{11})\),
  \[
    I,\quad M_1=\begin{pmatrix}0&-1\\1&0\end{pmatrix},\quad
    M_2=\begin{pmatrix}3&1\\1&-3\end{pmatrix},\quad
    M_3=\begin{pmatrix}-1&3\\3&1\end{pmatrix}.
  \]
  Modulo \(\{\pm I\}\) they form a Klein four-group \(H\le G_0\) via \((M_i,1)\). Each \(M_i\) has \(\det=1\), \(\operatorname{tr}=0\), and lower-left entry nonzero, so it does not fix \(\infty\) and its fixed points \(x_0\) on \(\mathbf P^1_x\) satisfy \(\lambda^2+1=0\) where \(\lambda=c_0x_0+d_0\in\mathbf F_{121}\setminus\mathbf F_{11}\) (hence \(x_0\notin\mathbf P^1(\mathbf F_{11})\), so \(y\ne0\)). At \((x_0,y)\) we have \(\lambda^6=(-1)^3=-1\), so \((M_i,1)\) sends \((x_0,y)\) to \((x_0,-y)\ne(x_0,y)\). Thus \(H\cong V_4\) acts freely on \(R_{11}\), \(X_{11}=R_{11}/H\) has genus \(2\), and \(X_{11}\to[R_{11}/G_0]\) is a representable finite étale curve atlas of degree \(2640/4=660\).

For \(p=5\) the sharp bound \(n\le42000\) is [the characteristic-five genus-two bound](genus_two_orbifold_bound_characteristic_five.md). This completes part 2.

## Consequences for Galois covers, core detection and partner counts

For part 3, let \(D\to X\) be any connected finite étale Galois cover with deck group \(H=\operatorname{Aut}_k(D/X)\), and put \(G=\operatorname{Aut}_k(D)\). Since \(g(D)\ge g\ge2\), \(G\) is finite and acts faithfully on \(D\), while \(H\le G\) acts freely with \(D/H\cong X\). Hence \(X\to[D/G]\) is a representable finite étale curve atlas of degree \(n=[G:H]\). Applying part 1 with \(g_0=g\) shows that every stabilizer in \(G\) has order prime to \(p\) (so every \(p\)-subgroup of \(G\) acts freely on \(D\)) and \([G:H]\le84(g-1)\), whence \(|G|=n|H|\le84(g-1)\deg(D/X)=84(g(D)-1)\).

For part 4, let \(X\leftarrow Z\to Y\) be a cored finite étale span with \(\gcd(g(X)-1,g(Y)-1)=g_0-1\) and \(p>12(g_0-1)\). By the [cored-span bridge](cored_orbifold_bridge.md) it gives representable finite étale curve atlases from \(X,Y\) to a common effective orbifold \(\mathcal S\). By part 1, \(\mathcal S\) is purely tame, so [canonical tensor recovery](cored_ring_and_marking_spectrum.md) shows that weight \(42\) generates the full common field; conversely two independent shared tensors of any one weight give a nonconstant ratio and hence a core. Finally, for every \(g\ge2\) with \(p>12(g-1)\) (taking \(B_{\max}=84(g-1)\)) and for \(g=2\) with \(p\ge5\) (taking \(B_{\max}=42000,336,660,84\) for \(p=5,7,11,p\ge13\)), every effective orbifold atlas of a genus-\(g\) curve \(X\) has degree at most \(B_{\max}\), so [bounded-atlas partner finiteness](bounded_atlas_partner_finiteness.md) bounds the number of genus-\(g\) isomorphism classes sharing a cored span with \(X\) by an explicit constant \(L(g,p)\) depending only on \(g\) and \(B_{\max}\). In a compact common-cover class every span has a core by the [cored-span bridge](cored_orbifold_bridge.md).
