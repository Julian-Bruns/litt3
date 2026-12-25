# Hodge degrees and Hasse multiplicities on an étale tower

Let \(X/k\) be a smooth projective connected curve of genus \(g\ge2\) over an algebraically closed field of characteristic \(p>0\). Consider generically ordinary, prime-to-\(p\) polarized abelian schemes \(A/X\) of relative dimension \(r>0\) with generically invertible Kodaira–Spencer map \(\theta:E\to E^\vee\otimes\omega_X\) on the Hodge bundle. Put
\[
 s_X(A)=\frac{\deg E}{r(g-1)}\in(0,1],\qquad D_A=\operatorname{div}(\det\theta).
\]
The value \(1\) means that \(\theta\) is invertible everywhere. Let \(\mathcal H_T(X)\) be the set of values attained by families ordinary on a prescribed finite set \(T\), and \(\mathcal H(X)\) the intersection over finite \(T\).

**Invariance and separable functoriality.** For every connected finite étale \(u:Y\to X\),
\[
 \mathcal H_T(X)=\mathcal H_{u^{-1}T}(Y),\qquad \mathcal H(X)=\mathcal H(Y).
\]
The equalities hold jointly with all counts
\[
 c_{n,j}=\frac{1}{r(g-1)}\sum_{x\in X}\#\{i:e_{n,i}(x)\ge j\},\qquad n,j\ge1,
\]
where \(e_{n,i}(x)\) are the local Smith exponents of the iterated Hasse map \(E\to F^{n*}E\). In contrast a finite separable \(v:Y\to X\) gives
\[
 D_{v^*A}=v^*D_A+r\,\operatorname{Diff}(v),\qquad
 s_Y(v^*A)=s_X(A)\frac{\deg v\,(g-1)}{g(Y)-1}.
\]
Thus ramification strictly lowers the value for this family, and yields the general spectral inclusion
\[
 \frac{\deg v\,(g(Y_0)-1)}{g(Z)-1}\,\mathcal H(Y_0)\;\subseteq\;\mathcal H(X)
\]
for any connected finite étale \(u:Z\to X\) and finite separable \(v:Z\to Y_0\) between smooth projective connected hyperbolic curves.

The spectra are rationally convex. Convexity, étale invariance, and separable functoriality all hold with any of the following extra conditions.

* The fibrewise \(p\)-kernels are products of ordinary and superspecial ones.
* The positive exponents of the first Hasse map are all one.
* A fixed maximal order in an indefinite rational quaternion algebra split at \(p\) acts compatibly with the polarization.
* Connected geometric monodromy over \(\overline{\mathbf Q}_\ell\), \(\ell\ne p\), is a product of copies of \(\mathrm{SL}_2\).

With the first two conditions, \(c_{n,j}=(p-1)s_X(A)\) for \(j\le1+p+\cdots+p^{n-1}\), and zero thereafter. Strong semistability of \(E\) may also be imposed for **invariance** and **separable functoriality**.

## How much of the spectrum is known?

Over \(\overline{\mathbf F}_5\), all four conditions can be imposed together, using discriminant six. For \(q=5^a\), \(a\ge1\),
\[
 \mathbf Q\cap\left(0,\frac{q-1}{2(q-3)}\right]\subseteq\mathcal H(R_q),
 \qquad R_q:\ y^2=x^q-x.
\]
The right endpoint is attained even with strongly semistable Hodge bundle. This gives the full interval for Bolza \(B=R_5\), and values through \(31/61\) for \(R_{125}\). Whether \(1\) occurs for the latter remains open. Any common cover with degree \(n\) over \(R_q\) and other endpoint \(B\) supplies a family of value \(1\) on \(R_q\) in dimension at most \(192n\), without prescribed ordinary points. More generally, by separable functoriality from \(B\) combined with [bounded-degree tail domination](../pencils/primitive_bounded_degree_domination_of_etale_tails.md), **every** curve \(X/\overline{\mathbf F}_5\) satisfying the \(\ell\)-elliptic-fibre criterion (in particular every hyperelliptic curve and every prime-to-\(5\) cyclic cover of \(\mathbf P^1\) of genus at least two) admits a positive rational \(s_X>0\) such that \(\mathbf Q\cap(0,s_X]\subseteq\mathcal H(X)\) jointly with all four conditions for discriminant six (and with \(s_X\) attained by a strongly semistable Hodge bundle).

**Universal fixed-set positivity in every characteristic \(p\ge2\).** Let \(p\ge2\) be **any** prime, let \(D/\mathbf Q\) be **any** indefinite rational division quaternion algebra split at \(p\) (for instance discriminant \(6\) for \(p\ge5\), \(10\) for \(p=3\), and \(15\) for \(p=2\)), and let \(X/\overline{\mathbf F}_p\) satisfy the \(\ell\)-elliptic-fibre criterion of [bounded-degree tail domination](../pencils/primitive_bounded_degree_domination_of_etale_tails.md) (in particular any hyperelliptic curve or prime-to-\(p\) cyclic cover of \(\mathbf P^1\) of genus at least two for odd \(p\ge3\), and any cyclic trigonal curve of genus at least two for \(p\ne3\), including \(p=2\)). Then for **every** finite subset \(T\subset X(\overline{\mathbf F}_p)\) there exists a positive rational \(s_{X,T}>0\) such that
\[
 \mathbf Q\cap(0,s_{X,T}]\;\subseteq\;\mathcal H_T(X)
\]
jointly with **all four extra conditions** for \(D\), together with a sequence of positive values tending to \(0\) attained with strongly semistable Hodge bundle. Passing from \(\mathcal H_T(X)\) to a uniform positive interval inside \(\mathcal H(X)=\bigcap_T\mathcal H_T(X)\) in characteristic \(p\) reduces to displacing the supersingular locus on a single quaternionic Shimura curve \(\mathcal S_D(N)\) over \(\overline{\mathbf F}_p\) (as realized at \(p=5\) via \(B\sim X_1^6(7)\)).

On any curve in the Bolza class there are families of value \(1\) with pairwise disjoint nonempty nonordinary loci, avoiding any prescribed finite set. For each \(m\ge1\) a single étale level carries a product of \(m\) such quaternionic surfaces with connected monodromy \(\mathrm{SL}_2^m\) for \(\ell\nmid 2\cdot3\cdot5\cdot7\). For \(m>1\) neither this product nor its Weil restriction lifts as a polarized family with its base to mixed characteristic.

[Proof](../../Proofs/lifts/normalized_hodge_higgs_spectra_of_abelian_schemes.md)
