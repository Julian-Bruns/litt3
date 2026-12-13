# Proof by the first quotient with large wild order

[Statement](../../../Theorems/quotient_geometry/local_actions/bounded_prime_support_bounds_the_degree_of_an_orbifold_atlas.md). Put \(B=2g-2\). The Galois closure is a curve since it covers \(X\) étale. Its group \(G\) acts faithfully, with the given inertia groups, since the orbifold has trivial generic stabilizer. In characteristic zero \(d\le42B\) by Hurwitz. Otherwise take the [wild fibre constant](uniform_bounds_at_the_wild_fibre_of_large_orbifold_atlases.md) \(C\) and assume \(d>C\). In particular
\[
  2g_D-2=B|H|=B|G|/d,\qquad
  |I|=Tq=d/a,\qquad a,T,m\le C
\]
for the inertia \(I\) at infinity and tame order \(m\) at zero, possibly one.

## Small quotients

Put \(L=C^2(B+1)+1\). Take a quotient \(J=G/N\) with \(|J|_p<d/L\), using \(|\cdot|_p\) for the largest \(p\)-power dividing an order. Then
\[
              |I\cap N|\ \ge\ |I|/(T|J|_p)> B+1 .
\]
Above infinity there are \(|G|/|I|\) points of \(D\), each contributing at least \(|I\cap N|-1\) to the different of \(D\to D/N\). Their sum exceeds \(B|G|/d\). Thus \(D/N\) has genus zero.

Write \(t'q'\) for the image inertia order at infinity with \(q'\) its \(p\)-part, and \(m'\) for the image tame order at zero. Now \(t',m'\le C\). A finite stabilizer on the projective line acts by affine maps in a coordinate with the fixed point at infinity. Its wild part consists of translations and its second lower group is trivial. Hence the different at a point above infinity is \(t'q'+q'-2\), including trivial inertia. Riemann–Hurwitz for the \(J\)-action gives
\[
              \frac{2}{|J|}
                = \frac{1}{m'}-\frac{q'-2}{t'q'} .
\]
If \(t'>m'\) this bounds \(|J|\) by \(2C^2\). If \(t'<m'\) positivity gives \(q'<2C\), so \(|J|\le4C^3\). If \(t'=m'\) then \(J\) is the stabilizer itself.

In all cases \(J\) has a normal elementary abelian \(p\)-subgroup, possibly trivial, of index at most \(F=4C^3\). Every simple \(\mathbf F_p[J]\)-module has dimension at most \(F\), since a normal \(p\)-subgroup acts trivially. The image of \(H\) has order at most
\[
                      R=F p^{1+F(2g-1)} .
\]
Indeed \(H\) is an étale quotient of the [\(2g\)-generated curve group](https://stacks.math.columbia.edu/tag/0C0P) by lifting and specialization. Intersect its image with the elementary abelian subgroup and use Schreier's generator bound.

## Crossing the threshold

The group \(G\) itself crosses the threshold since \(q\ge d/C^2\). Choose \(J'\) of least order with \(|J'|_p\ge d/L\). For any minimal normal subgroup \(A\) of \(J'\) write \(J=J'/A\). The preceding bounds apply to \(J\). By minimality \(p\mid |A|\).

If \(A\) is abelian, it is a simple \(\mathbf F_p[J]\)-module and \(|A|\le p^F\). Otherwise \(A=S_0^v\) for a nonabelian simple group \(S_0\) with \(p\mid |S_0|\). Suppose \(|S_0|\le M\). For \(v\le5\) this gives \(|A|\le M^5\).

For \(v\ge6\), take the kernel of projection onto six factors of \(A\) and its inverse image \(K\) under \(G\to J'\). The group \(S_0^6\) acts faithfully on \(D/K\) since \(K\) is normal in the preimage of \(A\). Choose a prime \(\ell\ne p\) dividing \(|S_0|\). Neither a projective line nor an elliptic curve admits a faithful action of \((\mathbf Z/\ell)^6\). On a line the centralizer of an element of order \(\ell\) preserves the pair of its fixed points, with the pointwise stabilizer cyclic in a finite group. On an elliptic curve the translations contribute rank at most two and the origin stabilizer has order at most 24. Hence \(g_{D/K}\ge2\) and
\[
            2\le 2g_{D/K}-2\le B[G:K]/d
               = B|J|\,|S_0|^6/d .
\]
Thus in all the bounded cases
\[
             d/|J|\le D_0:=L(p^F+M^5)+B M^6
\]
using \(M\ge1\). This estimate does not need a bound on the number of copies in a chief factor.

## Returning to the original stabilizer

For \(N=\ker(G\to J)\) put \(H_0=H\cap N\). We have
\[
             [H:H_0]\le R,\qquad
             [N:H_0]= d[H:H_0]/|J|\le t:=D_0 R .
\]
So \(N\) has at most \(k=1+R(2g-1)+t\) generators, using Schreier on \(H_0\) and adding coset representatives. All \(G\)-conjugates of \(H_0\) are subgroups of \(N\) of index at most \(t\), and their intersection is trivial since \(H\) is a point stabilizer in a faithful action. Thus the homomorphisms \(N\to S_t\) separate elements, using coset actions and padding by fixed letters. There are at most \((t!)^k\) of them. Consequently
\[
        |N|\le (t!)^{(t!)^k},\quad |H|\le R|N|,\quad
        d\le |G|\le 81\bigl(1+(g-1)|H|\bigr)^4
\]
by [Stichtenoth’s bound, including the Hermitian exception](https://arxiv.org/pdf/1804.03398#page=1). In the exceptional genus \(g_D=u(u-1)/2\), \(u\ge3\), the order of \(\operatorname{PGU}(3,u)\) is less than \(u^8\le81g_D^4\). This proves the claim about every minimal normal subgroup and gives an effective bound when the indicated simple groups have bounded order.

For uniqueness, two distinct minimal normal subgroups have trivial intersection. Modding out one would embed the other into a small quotient \(J\), which has an abelian normal subgroup of index at most \(F\). A nonabelian simple factor of order greater than \(F\) cannot embed there.

Finally if the primes in \(|H|\) belong to a fixed finite set, the same is true of \(|G|=d|H|\) after adding \(p\) and all primes at most \(C^2\). Only finitely many simple groups have order supported there and they are effectively bounded by the classification, see [Zavarnitsine, §2](https://arxiv.org/pdf/0810.0568#page=1). Apply the preceding estimate.
