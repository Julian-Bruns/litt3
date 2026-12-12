# Proof by multiplication on the generic hyperplane section

[Statement](../../Theorems/jacobians/a_dimension_bound_for_special_series_away_from_low_genus_double_quotients.md). We give the details in positive characteristic since the monodromy need not be the full symmetric group.

## Tangent bound

Let \(V=H^0(L)\), \(\dim V=k+1\). Let \(D\) be the divisor of the generic section \(s\) on the projective space of sections over its function field \(F\). The incidence variety over \(C\) is a projective bundle, so \(D\) is the spectrum of a degree-\(n\) field \(E/F\). Trivialize \(L|_D\) and use the induced trivialization for its square. In what follows extend scalars to \(F\).

Take \(T\subset H^1(\mathcal O_C)\) annihilated by multiplication by every element of \(V\), precisely the directions lifting all sections. Let \(U\subset E\) be its inverse image under the boundary for
\[
            0\to\mathcal O_C\xrightarrow{s}L\to L|_D\to0 .
\]
Then \(\dim U=k+\dim T\) since \(sT=0\). Write \(S=V|_D\), of dimension \(k\). The boundary for the sequence tensored with \(L\) kills \(US\) by naturality. Hence
\[
           \dim_F\langle US\rangle\le h^0(L^2)-k-1<n
\]
by Clifford's theorem.

For \(k=1\) multiplication by the generator of \(S\) preserves dimension. For a birational series with \(k\ge2\), \(E/F\) is separable and has no proper intermediate field. Indeed a general hyperplane meets only the smooth image locus and meets it transversely. The incidence for **ordered distinct pairs** over this locus is an open part of a projective bundle over the ordered pairs of points, with fibres \(\mathbf P^{k-2}\). Thus the geometric monodromy on the generic fibre is doubly transitive, in particular primitive. The [field Kneser theorem of Hou–Leung–Xiang](https://arxiv.org/pdf/1510.01354#page=2) gives
\[
         \dim_F\langle US\rangle\ge\dim U+\dim S-1 .
\]
Indeed the product is nonzero and proper, so cannot be stable under the full extension field. The two bounds give \(\dim T\le h^0(L^2)-3k\).

## Moving parts

The hypothesis excludes hyperellipticity. Separate the fixed divisor of degree \(a-n\) at cost at most \(a-n\) parameters, and stratify by the actual dimension \(k\ge r\) of the moving series. On a smooth open of a reduced family with constant \(h^0\), all sections lift to first order by base change. For a pencil or birational series, the bound just proved gives dimension at most \(n-3k\), since \(h^0(L^2)\le n\) by Clifford with its equality case. The only exception is \(L^2=\omega_C\), which forces \(n=a=G-1\) and gives only finitely many lines. In particular the same argument bounds the dimension of basepoint-free complete pencils of degree \(n\le G-1\) by \(n-3\) when \(n\ge3\).

## Composite series

Suppose \(k\ge2\) and the moving series factors through the normalization \(C'\) of its image with degree \(q\ge2\). Write \(n=q\delta\). On \(C'\) the series of degree \(\delta\) is complete of dimension \(k\), since a further section would pull back. The map is separable. Otherwise the ratios are \(p\)-th powers, so their roots define a basepoint-free series of dimension \(k\) whose \(p\)-th tensor power is \(L\). Products of \(p\) sections span dimension at least \(pk+1\) by adding orders at one point, a contradiction.

For a target of genus \(j\ge2\) there are only finitely many such subfields by [Severi's theorem](https://mathweb.tifr.res.in/sites/default/files/publications/ln/tifr36.pdf#page=57). For \(j=1\) countability suffices after uncountable algebraically closed extension. Indeed elliptic quotients of a fixed Jacobian are in finitely many isogeny classes, and up to translation the maps come from homomorphisms. There are countably many elliptic curves in each class by factoring isogenies into Frobenius and separable isogenies, and the Hom groups are finitely generated. The hypotheses and dimensions persist by base change. A variety cannot be covered by countably many lower-dimensional closed subvarieties over such a field.

For fixed positive-genus quotient the family has dimension at most \(\delta-k\) by the fibres of the Abel map. This is at most \(q\delta-3k\) if \(q\ge3\), or if \(\delta\ge2k\). In the remaining case \(q=2,\ \delta<2k\), the line is nonspecial by Clifford. Thus \(\delta=k+j\), and \(j\ge r\) by hypothesis. The dimension is at most \(j\le 2\delta-3r\).

For \(C'=\mathbf P^1\) we have \(\delta=k\). The map comes from a complete pencil of degree \(q\ge3\), because extra sections of that pencil would yield more than \(k+1\) products in degree \(k\). Such pencils vary in dimension at most \(q-3\le qk-3k\). Restoring the fixed divisor proves the assertion.
