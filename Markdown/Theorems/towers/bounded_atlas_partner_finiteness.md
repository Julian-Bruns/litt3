# Counting partners through bounded orbifold atlases

Let \(X\) be a smooth projective connected curve of genus \(g\ge2\) over an algebraically closed field. Fix integers \(B\ge1\) and \(h\ge2\). Write \(N=N_X(B)\) for the number of [normalized étale self-images](cored_orbifold_bridge.md) of degree at most \(B\). Put
\[
        b=\lfloor\log_2 B\rfloor,\qquad
        m=\left\lfloor\frac{(h-1)B}{g-1}\right\rfloor .
\]

* At most \(N^b\) isomorphism classes of smooth proper effective orbifold curves admit a representable finite étale atlas from \(X\) of degree at most \(B\).
* At most \(N^b(m!)^{2g+b}\) genus-\(h\) curve classes admit a representable finite étale atlas to one of them. There are none if \(m=0\). If every effective atlas degree of \(X\) is bounded by \(B\), this counts all partners of genus \(h\) through spans with a core.

Wild inertia and non-Galois atlases are allowed. A bound using just \(g,B\) is
\[
                  N\le 81 B(1+(g-1)B)^4(B!)^{4g}.
\]

## Fixed targets over a finite field

For a smooth projective curve \(D/\mathbf F_q\) of genus \(d\ge2\) with an action of a finite constant group \(G\), put
\[
 n=\frac{(h-1)|G|}{d-1},\qquad a=2d+\lfloor\log_2|G|\rfloor.
\]
There are at most \((n!)^a\) geometric genus-\(h\) curve classes admitting such an atlas to \([D/G]\), and none unless \(n\) is integral.

For a finite list of these targets let \(L\) be the sum of the bounds. Suppose a family over \(\mathbf F_q\) has at most \(c\) geometric parameters per isomorphism class. A parameter giving an atlas has degree \(uv\) over \(\mathbf F_q\) with \(u\le L\) and \(v\le c\). In particular any prime degree greater than both bounds avoids the list.

[Proof](../../Proofs/towers/bounded_atlas_partner_finiteness.md)
