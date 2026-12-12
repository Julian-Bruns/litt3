# Proof by comparing Artin–Schreier character spaces

[Statement](../../../Theorems/quotient_geometry/tame_covers/normal_closures_and_fibre_products_at_pure_power_poles.md)

## A tame base change

Write \(t=x^n\) and choose \(W=x^{-q}(1+t^q b(t))^{1/n}\) with unit factor of constant term one. The field \(E=k((x))\) has degree \(q\) over \(K=k((1/W))\). Compute in \(E\) modulo the image of \(z\mapsto z^q-z\). Regular series vanish there by Hensel's lemma, and a \(q\)-th power can be replaced by its root.

Set \(\kappa=-(r+1)\), the image of \(h/n\) in \(k\). Then
\[
 A W^h\equiv A^{1/q}x^{-h}+
         \kappa A\sum_{i\ge2,\ ni<qj} b_i x^{ni-qj}.
\]
Indeed \(b_1=0\). Terms of order two and higher in \(t^q b\) are regular since \(q(n-j)+4n\ge0\). The displayed sum ends at \(d\) for \(q>d\), at \(d+1\) for \(q=d\). The terms at \(d-1,d\) have pole orders \(h,j\). The exceptional last term has order one and \(j=q\) in that case, so \(a x^{-1}\equiv a^q x^{-j}\). Also \(B W^j\equiv B^{1/q}x^{-j}\), since \(q(n-j)+2n\ge0\).

In characteristic two the term at \(i=2\) has pole order \(2n+4\). Squaring the expansion of \(W^{n+2}\) gives
\[
 C W^{2n+4}\equiv C^{1/q}x^{-2n-4}+C b_2^2 x^{-4}.
\]
The three coefficient equations now cancel every pole, including the term of order one when \(q=d\). Hence the asserted equation has a solution in \(E\).

## Identifying the closure

For a right hand side \(H\) of an equation \(u^q-u=H\) over \(K\), the \(\mathbf F_p\)-characters are obtained from
\[
 z_\lambda=\sum_{i=0}^{a-1}(\lambda u)^{p^i},
 \qquad z_\lambda^p-z_\lambda=\lambda H,\qquad\lambda\in\mathbf F_q .
\]
The trace pairing on \(\mathbf F_q\) is perfect. Thus if all nonzero \(\lambda H\) are nontrivial modulo \(z^p-z\), translations give the full group \(\mathbf F_q\).

Reduce Laurent polynomials by replacing \(c W^{pm}\) by \(c^{1/p}W^m\) until only positive exponents prime to \(p\) remain, discarding regular terms. The representative is unique by pole order. For \(\lambda\ne0\) the leading term is \(\lambda A W^h\), since \(h\) is prime to \(p\). In characteristic two the \(C\)-term reduces to order \(n+2<h\), and the \(B\)-term has order at most \(j<h\). This proves degree \(q\) over \(K\) and identifies the field with \(E\).

The action \(W\mapsto\zeta W,\ u\mapsto\zeta^j u\) for \(\zeta\in\mu_n\subset\mathbf F_q^\times\) gives the semidirect product. As \((n,j)=1\) and \(n>1\), this is a faithful affine action on \(\mathbf F_q\). Any subgroup of order \(n\) fixes a point by averaging and is the full stabilizer of that point. All these subgroups are conjugate and core-free. In particular \(E\) is exactly the normal closure of \(k((t))\).

For two poles the two character spaces over \(K\) intersect nontrivially only when the leading lines coincide. Scale to the same \(A\). Matching a nonzero character now requires the same \(\lambda\), then the same \(C\) and \(B\) by their distinct reduced orders. Conversely proportional triples give identical fields over \(K\), and the point stabilizers are conjugate. These comparisons use a common \(W\), since changing its choice scales a triple by \(\zeta^j\). This proves the classification.

## Branches and differents

For identical closures, the orbits of one point stabilizer on the other set of \(q\) sheets have lengths \(1,n,\ldots,n\), with \(g\) nontrivial orbits. This gives the first branch assertion. For different closures, disjoint character spaces imply linear disjointness over \(K\), since any nontrivial intersection would have a cyclic degree-\(p\) quotient. In the compositum \(E_{12}\) the translations \(\mathbf F_q^2\) act transitively on pairs of sheets. There is one branch with field \(L\) of degree \(q^2\) over the base, and \(E_{12}/L\) is tame of degree \(n\).

For clarity, an elementary abelian extension of \(K\) has different exponent equal to the sum of \(1+m\) over its nonzero characters of reduced pole order \(m\). Indeed the degree-\(p\) equation \(z^p-z=H\) of order \(m\) has different exponent \((p-1)(1+m)\), by using a uniformizer \(W^i z^s\) with \(-pi-ms=1\) and translating \(z\). For a subgroup \(J\) of index \(p\), transitivity of differents gives \(|J|(p-1)(1+m)\) as the difference between the full different exponent and that for the subgroup. Sum over the hyperplanes. By the uniformizer formula for the different each nonidentity automorphism is counted \(|J|\) times, proving the sum formula.

In \(E_{12}/K\) the \(q^2-q\) characters outside a subspace of size \(q\) have order \(h\). When the leading lines agree, use the subspace cancelling the leading term. Its nonzero characters have order \(\ell\) as in the statement. For distinct lines every nonzero character has order \(h=\ell\). Subtracting \(q\) times the different exponent of \(E_1/K\) gives
\[
                 \delta(E_{12}/E_1)=(q-1)(1+\ell).
\]
The two tame steps \(E_1/k((t_1))\) and \(E_{12}/L\) both have degree \(n\). Transitivity gives \(n\delta(L/k((t_1)))=(q-1)(n+\ell)\), and likewise on the other side.
