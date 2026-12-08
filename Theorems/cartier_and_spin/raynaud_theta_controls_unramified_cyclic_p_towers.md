# Raynaud theta controls Cartier kernels in unramified cyclic \(p\)-towers

Let \(X/k\) be smooth projective connected of genus at least two over an algebraically closed field of characteristic \(p>0\). Put \(D=X^{(1)}\), let \(J=\operatorname{Pic}^0(D)\), and let \(\Theta\subset J\) be the Raynaud theta divisor of \(\mathcal B=\operatorname{coker}(\mathcal O_D\to F_{X/k,*}\mathcal O_X)\). For a surjection \(\psi:\pi_1(X)\to\mathbf Z_p\), write \(X_n\to X\) for the corresponding cyclic étale cover of degree \(p^n\). The characters \((1+T)^\psi\bmod T^{p^n}\) define a formal group map \(i_\psi:\widehat{\mathbf G}_m\to\widehat J\) by descent on the Frobenius twists of these covers.

Pull the two-term determinantal complex defining \(\Theta\) back along \(i_\psi\). In Smith normal form over \(k[[T]]\), its diagonal entries have orders \(e_1,\dots,e_r\), with order \(\infty\) for zero entries. Then the Cartier kernel on \(X_n\), as a module for \(k[C_{p^n}]=k[T]/T^{p^n}\) with \(T=\sigma-1\) for a deck generator, has block lengths
\[
 \min(e_1,p^n),\dots,\min(e_r,p^n),
\]
omitting zero lengths. In particular its dimension is the sum of these lengths. The \(a\)-numbers are bounded exactly when the local equation of \(\Theta\) pulls back to a nonzero series. Their eventual value is the order of this series.

The Zariski closure of \(i_\psi\) in \(J\) is a positive-dimensional abelian subvariety. Thus if \(J\) is simple, the order is finite for every \(\psi\). In this case the orders have a uniform bound \(E_X\), independent of the direction. More generally the same uniformity holds whenever no primitive direction has Zariski closure contained in \(\Theta\).

If \(J\) is simple, there is also a uniform bound \(E\) on the orders of the local equation of \(\Theta\) pulled back along \(L+i_\psi\), for all \(L\in J(k)\) and all primitive directions \(\psi\). This holds more generally if no translate of any of the Zariski closures of these directions is contained in \(\Theta\).

## Descent of the second map

In characteristic five, if \(p^m\ge E_X\), every finite étale map \(X_n\to B:y^2=x^5-x\) with \(n\ge m\) descends to \(X_m\). The maps \(X_m\to X\) and \(X_m\to B\) are both finite étale. It suffices to check a finite level \(m\) at which every cyclic étale cover of \(X\) of degree \(p^m\) has \(a<p^m\). This check terminates for a simple \(J\), and every finite cyclic \(p\)-power cover is a level of a \(\mathbf Z_p\)-tower.

[Proof](../../Proofs/cartier_and_spin/raynaud_theta_controls_unramified_cyclic_p_towers.md)
