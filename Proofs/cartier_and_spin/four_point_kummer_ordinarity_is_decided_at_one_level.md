# Cartier coefficients on the four-point Kummer family

[Statement](../../Theorems/cartier_and_spin/four_point_kummer_ordinarity_is_decided_at_one_level.md). For \(1\le j<m\), write \(k_j=\lfloor dj/m\rfloor\). The regular eigendifferentials of weight \(Y^{-j}\) have basis
\[
 \omega_j=(s-1)^{k_j}\frac{ds}{sY^j}
\]
when \(m\nmid dj\), and are zero otherwise. Indeed \(s=0,1,\lambda\) impose minimal orders \(-1,k_j,0\) on the rational coefficient of \(ds/Y^j\), by tame ramification. All other finite points permit no poles. At infinity the displayed form has order \((dj-mk_j)/\gcd(m,d)-1\), so it is regular precisely when \(m\nmid dj\), and a polynomial multiplier of positive degree would create a pole.

Take \(1\le j'<m\) with \(m\nmid dj'\), and put \(p j'=j+tm\) with \(1\le j<m\), \(0\le t<p\). Multiplication by \(p\) preserves the condition on the indices. Set \(u=k_j+dt-pk_{j'}\), so \(0\le u<p\). In \(\omega_j\), factor out \(Y^{-pj'}(s-1)^{p k_{j'}}/s^p\). The remaining differential is \(s^{p-t-1}(s-1)^u(s-\lambda)^t ds\). Its polynomial degree is at most \(2p-2\). Cartier therefore takes only the \(s^{p-1}\) coefficient, so it sends \(\omega_j\) to the \(p\)-th root of the stated coefficient times \(\omega_{j'}\). Since Cartier permutes the nonzero eigenspaces, it is invertible precisely when all these coefficients are nonzero.

For \(k=\lfloor pdj'/m\rfloor\), the identities \(t=\lfloor k/d\rfloor\) and \(u=k\bmod p\) give the displayed pairs. At \(m=pd+1\) every interval occurs, with \(j'=k+1\), and every eigenspace exists since \(\gcd(m,d)=1\). Thus that test is both necessary and sufficient for all tame levels.

For \(p=5,d=4,\lambda=3\), the rows \(u=0,\dots,4\) and columns \(t=0,\dots,4\) of the coefficients over \(\mathbf F_5\) are
\[
 \begin{pmatrix}
 1&1&1&1&1\\
 4&1&3&0&2\\
 1&2&2&1&4\\
 4&0&4&4&3\\
 1&3&4&2&1
 \end{pmatrix}.
\]
The \(k\)-intervals omit \(u=4-t\) for every \(t\), including both zeros in the table. This proves the characteristic-five assertion.
