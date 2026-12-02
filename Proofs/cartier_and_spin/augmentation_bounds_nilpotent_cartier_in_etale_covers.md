# Proof of the augmentation bounds

## Exact nilpotent cohomology and the filtration

For a finite \(\mathbf F_p[P]\)-module \(M\), let \(\mathcal E(M)\) be the vector bundle descended from the constant bundle on \(T\) over \(W\). Coordinatewise Frobenius in the trivialization defines Frobenius on its cohomology. The functor
\[
M\longmapsto H^1(W,\mathcal E(M))_{\mathrm{nil}}
\]
is exact. Indeed \(H^0(W,\mathcal E(M))\) is the space of invariant constant sections, with bijective Frobenius. The finite-dimensional nilpotent and bijective summands of semilinear Frobenius are functorial and taking either summand is exact. Apply this to the long cohomology sequence and use \(H^2=0\) on the curve.

For the regular module the functor gives \(N_T\), and for the trivial module it gives \(N_W\). In the regular module, each augmentation power is the sum of the images of right multiplications by its elements. Applying the exact functor to these image and sum descriptions identifies the induced subspaces with \(I^iN_T\) for the deck action. The quotient \(I^i/I^{i+1}\) carries trivial left \(P\)-action, so the resulting graded pieces are \((I^i/I^{i+1})\otimes_k N_W\), with conjugation by the complement on the first factor. Here the augmentation powers can all be formed over \(\mathbf F_p\) before scalar extension. At \(i=0\) the quotient map is induced by the augmentation, which is the trace of the cover. In particular \(\dim N_T=|P|\dim N_W\). Lifts of a basis of \(N_T/IN_T\) generate \(N_T\) over \(A\) by Nakayama's lemma. The dimension identity proves freeness.

Choose a \(Q\)-equivariant linear splitting of \(N_T\to N_W\) by averaging. Since \(F^s\) vanishes on \(N_W\), its value on the splitting lies in \(IN_T\). For each \(1\le i<\rho\), if that value lies in \(I^iN_T\) its projection to the next graded piece is a \(Q\)-map from \(N_W^{(s)}\), hence zero. Thus its value lies in \(I^\rho N_T\). Frobenius commutes with the deck transformations and acts on coefficients of \(A\) by their \(p\)-th powers, preserving \(I^i\). It follows that \(F^s(I^iN_T)\subseteq I^{i+\rho}N_T\). Iteration proves the bound.

Via Serre duality the ranks on the Frobenius and Cartier nilpotent summands agree. An étale second map pulls back differentials injectively and preserves Cartier and its nilpotent summand. If the second leg starts on \(T/H\), compose it with the étale quotient map \(T\to T/H\). The first leg on the refined source is the original \(T\to X\).

## Application to Bolza

Use the [Bolza theta computation](../../Theorems/jacobians/isogeny_sieves/bolza_raynaud_theta_and_roquette_normal_sylow_exclusion.md). When the character group of \(W/B\) meets its Raynaud divisor \(D\) only at zero, \(N_W\) is the trivial two-dimensional representation of \(Q\) and \(F N_W=0\).

For elementary abelian \(P\) of rank \(n\), the graded algebra for \(I\) is the truncated polynomial algebra on \(I/I^2\) with \(p\)-th powers of the variables zero. Identify \(I/I^2=k\otimes_{\mathbf F_p}P\). If an element acts on \(P\) by a primitive scalar of \(\mathbf F_{5^n}^{\times}\), its weights on this space are \(1,5,\dots,5^{n-1}\) modulo \(5^n-1\), after choosing a primitive eigenvalue. Monomials with exponents between zero and four have weights between zero and \(5^n-1\). Only the constant and the top monomial have weight zero modulo \(5^n-1\). Thus \(\rho\ge4n\), \(\dim I^{4n}=1\), and \(I^{8n}=0\). This gives the two asserted Frobenius bounds. On \(R_{5^r}\) with \(r\ge3\), Cartier sends \(x^{12}\,dx/y\) to \(x^2\,dx/y\), then to \(dx/y\), then to zero. On \(R_{25}\), the three differentials \(x^2\,dx/y,x^3\,dx/y,x^4\,dx/y\) have linearly independent images \(dx/y,x^5\,dx/y,x^{10}\,dx/y\), each killed by Cartier. These identities follow from the residue-four rule applied after multiplication by \((x^{5^r}-x)^2\). They violate the nilpotent bounds, so no claimed second map exists.

## Existence of arbitrarily large tame and wild groups

Put \(m=5^n-1\) and \(e=61m\). We construct a cyclic character subgroup \(M\subset J[e]\) of order \(e\) that misses \(D\) away from zero. For any positive integer \(d\) prime to five, the divisor \(D\) meets \([d]^{-1}C\) properly, since \([d]D=[2d]C\) has numerical class \((2d)^2[C]\), different from \([C]\). The class follows from the trivial stabilizer of \(C\) and the generic degree one of \([2d]|_C\). Hence
\[
\#(D\cap J[d])\le D\cdot[d]^*C=8d^2.
\]
There are at least \(d^3\) cyclic subgroups of order \(d\) in \(J[d](k)\cong(\mathbf Z/d)^4\), by counting elements of exact order \(d\) and dividing by \(\varphi(d)\). In a uniformly chosen cyclic subgroup of order \(e\), its subgroup of order \(d\mid e\) is uniformly distributed, by transitivity of \(\operatorname{Aut}((\mathbf Z/e)^4)\). The chance of meeting \(D\) at a point of exact order \(d>1\) is therefore at most \(8/d\).

For \(n=3\), \(m=4\cdot31\), and the sum of these bounds for \(d\mid e\), \(d\nmid244\) is \(8(1+1/2+1/4)(1+1/61)/31<1\). The other orders are excluded by \(D\cap J[244]=\{0\}\). For a prime \(n>30\), the two-part of \(m\) is four, \(61\nmid m\), and every odd prime \(\ell\mid m\) has \(\operatorname{ord}_{\ell}(5)=n\), so \(\ell\ge2n+1\). There are at most \(n\log(5)/\log(2n+1)\) such primes. Consequently \(\sum_{\ell\mid m,\ \ell>2}1/(\ell-1)\) tends to zero as \(n\) grows through primes. The union bound over the eligible divisors is at most
\[
8(1+1/2+1/4)(1+1/61)
\left(\prod_{\ell\mid m,\ \ell>2}(1-1/\ell)^{-1}-1\right),
\]
which is below one for all sufficiently large prime \(n\). Again the divisors of \(244\) pose no condition beyond avoiding zero in the count. This gives \(M\).

The line bundles of \(M\) define the connected tame cyclic étale cover \(W\to B\) by Kummer theory. A primitive character of order \(m\) is in a Frobenius orbit of length \(n\), since \(5\) has order \(n\) modulo \(5^n-1\). Its one-dimensional coherent cohomology spaces form a bijective Frobenius orbit because none of the characters meets \(D\). The Frobenius-fixed subspace of their sum has dimension \(n\) over \(\mathbf F_5\) and spans the sum over \(k\). This follows by cycling the character coordinates under Frobenius, which reduces the fixed-point equation to one equation \(u^{5^n}=cu\) with \(c\ne0\). By Artin–Schreier it gives a \(Q\)-stable subspace of \(H^1_{\mathrm{et}}(W,\mathbf F_5)\). Its dual is an elementary abelian quotient of \(\pi_1(W)\) of rank \(n\). Independence of the characters defining this quotient gives surjectivity, and \(Q\)-stability makes its kernel normal in \(\pi_1(B)\). Thus it defines an actual connected étale cover \(T\to W\) with \(T\to B\) Galois. A complement acts on \(P\) with a primitive eigenvalue of order \(m\) and its Frobenius conjugates, giving the required irreducible Singer cycle.
