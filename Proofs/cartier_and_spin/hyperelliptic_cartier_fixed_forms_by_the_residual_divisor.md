# Proof by extracting every third coefficient

[Statement](../../Theorems/cartier_and_spin/hyperelliptic_cartier_fixed_forms_by_the_residual_divisor.md). A polynomial \(a\) representing \(a\,dx/y\) is read in degree \(b\). Its divisor as a differential is the pullback of its binary zero divisor. This convention also works for rational sections. At a nonbranch root of \(a\) the vanishing order is its multiplicity. At a branch root the order is twice that multiplicity.

## The classification

An exact class of residual divisor \(R\) needs \(2b\equiv m+2n\bmod 3\). This is integrality of \(\ell\). Then \(\alpha=c^2v\,dx/y\) has this residual divisor, including at infinity since its binary degree differs from \(b\) by a multiple of three. It is the only possible class fixed by the hyperelliptic involution \(\iota\). Indeed the ratio of another representative to \(\alpha\) has triple divisor. Its norm on the line has triple divisor too, hence is a cube. If its class modulo cubes is invariant then its square is a cube and so is the ratio itself.

Cartier sends \(\alpha\) to \(c B\,dx/y\) by extracting exponents two modulo three in \(fc^2v=c^3(f/c)v\). This proves the singleton test by the [pair theorem](tango_pairs_and_five_term_relations_in_characteristic_three.md), since any pair is swapped. A difference \(h\) is regular and its divisor is invariant under \(\iota\). The residue of the order forces precisely \(a=c^2v u^3\) in degree \(b\). Cartier sends this differential to \(u c B\,dx/y\). Fixedness therefore says \(B=cv u^2\). The two square roots give one prime-field line, which corresponds to one unordered pair. This also proves exhaustiveness without having assumed an invariant divisor for the input \(h\).

## The short list

The number of distinct multiple zeros is at most \(m+2\ell\), with equality exactly when \(u\) is squarefree and prime to \(f\). Overlap with \(v\) is allowed. Indeed every branch root in \(c\) contributes one, every nonbranch root in \(u\) contributes two, and a branch root in \(u\) can add at most one. Since
\[
                  2b=3(m+2\ell)+m+2n,
\]
attainment requires \(m+2n\le2\). This gives the table.

In the linear \(v\) case let \(r\) be its root. Divisibility by \(v\) requires \((fv)''(r)=0\), since \(G''=-L(G)^3\). This is \(f'(r)=0\). Here \(3\mid N\), so the vanishing condition also makes sense in the other chart, where the derivative at zero is \(f_{N-1}\). The derivative is nonzero as a section of degree \(N-2\) by squarefreeness.

For two finite branch roots put \(e=f/((x-r)(x-s))\). Then \(c\mid L(e)\) implies \(e''(r)=0\). Expand \(f(r+z)=z(r-s+z)e(r+z)\) to order three to get the quadratic test. With \(s=\infty\) the second factor is omitted. At infinity as the first root the other chart gives the same necessary test. Since \(f'(r)\ne0\) in a finite chart, every vertex has at most two neighbors. This proves the linear bound.

## Field arithmetic

The implementation cubes coefficients in the square equation so that it needs no inverse Frobenius. For pairs it reduces \(f(r-h)\) modulo the indicated quadratic in \(h=r-s\) over the algebra of branch roots. The norm of the remainder must vanish. Degenerate quadratics are retained separately. The two root fields of any valid pair are nested over a finite field, as their compositum has degree at most two over each. Enumerating from the larger field suffices. Pairs with equal root fields are counted twice before division.

For finite roots \(r\) of \(f'\) in the linear \(v\) case the required polynomial is \(A(T)-rB(T)\), where \(A_i=f_{3i+1}, B_i=f_{3i+2}\). Divide by \(T-r^3\) and test for a square by descending from its leading term in the reduced algebra of critical points. Compare the remaining coefficients by gcd. A vanishing leading coefficient is handled separately. Every surviving orbit receives the full binary square and coprimality tests, including any degree drop at infinity.
