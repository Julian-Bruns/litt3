# Proof by splitting a moving point as well as the pole set

[Statement](../../Theorems/cartier_and_spin/moving_zeros_of_logarithmic_forms_from_a_wild_fibre.md). Put \(F=\mathbf F_{p^f}\), and let \(T\subset C(F)\) be the \(u\) points. We use poles over \(T\) to supply parameters. The zeros will be imposed over a different, arbitrarily long Frobenius orbit.

## Splitting covers

Given any one additional closed point \(Q\) of \(C/F\), there are geometrically connected Galois étale \(\ell\)-covers \(C_n\to C\) of unbounded degrees \(n\), defined over \(F\), splitting \(T\) and \(Q\) completely.

Indeed the geometric pro-\(\ell\) fundamental group has \(2g\) generators and one surface relation by [SGA 1, XIII, Corollary 2.12](https://arxiv.org/abs/math/0206203). Use the Frobenius of one point of \(T\) to split the arithmetic group over the constants, and kill this Frobenius. On the geometric group this imposes \(2g\) relations equating generators to their Frobenius images. All are zero modulo the Frattini subgroup by rationality of the Jacobian torsion and the identification of the abelianization modulo \(\ell\) with that torsion. Impose at most \(u\) more relations by killing Frobenius at each remaining point and at \(Q\). The quotient has generator rank at least \(2g-u\) and relation rank at most \(1+2g+u\). It is infinite by the [Golod–Shafarevich inequality](https://www.numdam.org/item/10.5802/pmb.a-135.pdf#page=18). Finite quotients give the assertion since the geometric group maps onto each of them.

## Counting rational forms

On a smooth projective geometrically connected \(B/F\), at a nonempty set of \(N\) rational points there are at least \(N-1\) independent forms over \(\mathbf F_p\) of the shape \(d\log z\), \(z\in F(B)^\times\), regular elsewhere. Indeed the space of degree-zero divisors on the set modulo \(p\) has dimension \(N-1\). Its kernel in \(J_B(F)/p\) consists of attainable residue vectors. For a representative \(A\) in the kernel take \(\operatorname{div}z=A-pD\) with \(D\) rational, using a rational base point. The loss is at most \(\dim_{\mathbf F_p}J_B(F)[p]\) by finiteness of \(J_B(F)\). Regular logarithmic forms from \(\operatorname{div}z=pD\) recover that dimension, since zero logarithmic derivative means a \(p\)-th power. All poles are at most simple.

Vanishing to order at least \(s\) at a degree-\(d\) closed point away from the poles costs at most \(fd(s-\lfloor s/p\rfloor)\) prime-field conditions. Indeed the coefficients indexed by \(pj+p-1\) are the \(p\)-th powers of those indexed by \(j\), by Cartier fixedness. Use a parameter over the residue field.

## Pullback and escape

Take \(Q\) outside the branch set of \(w\), of arbitrarily large degree \(d\). Such degrees are unbounded by infinitude of the geometric points. Apply the count on \(C_n\) with \(N=nu\) points above \(T\). For all large \(n\) we can impose order \(s\) at
\[
             k_n=\left\lfloor
             \frac{nu-2}{fd(s-\lfloor s/p\rfloor)}\right\rfloor
\]
of the \(n\) points above \(Q\), keeping a nonzero form. Choose \(d\) large enough that \(k_n\le n\).

On \(W\times_C C_n\) the pulled form is regular. In a parameter the pullback of a logarithmic pole has residue multiplied by the index, hence zero over \(T\). The form stays nonzero on each component by separability. There are at least \(m d k_n\) distinct qualifying zeros, and the sum of genus minus one is \(n(g_W-1)\) since the projection to \(W\) is étale. Choose a geometric component with ratio at least the ratio of these totals. It is an étale level with \(\ell\)-group monodromy over \(W\).

There are at most \(m\) geometric components by projection to \(C_n\). Thus a single constant extension of degree \(m!\) suffices for all choices. The counted images on \(W\) still have degree at least \(d/m!\) over those constants. For any cutoff first choose \(d\) above it by this factor, then let \(n\) tend to infinity. This gives the bound without varying the initial bridge or field.

## Small genera and the quintics

When \(g\ge2\), pull back first along a connected étale cover of \(C\) of sufficiently large degree, for instance by iterating cyclic prime-to-\(p\) covers. Any component upstairs is still étale over \(W\), with the divisibility intact over any lift of a marked point. Genus at least four suffices with \(u=1\).

For a ramified cyclic \(p\)-map to an elliptic curve, pull back first by multiplication by \(\ell\), giving a connected curve by coprimality. Over a branch point there are now at least four conjugate places on the elliptic base. In translated coordinates they have identical Artin–Schreier principal parts. Use one part and its negative at two such places, and no others. Their residues against an invariant differential cancel, so these are the principal parts of a global rational function by Serre duality. Its Artin–Schreier curve has genus \(1+(p-1)(j+1)\ge2\) for local jump \(j\). It matches the original completions at the two places and is unramified elsewhere. The normalized product is connected by the remaining branch points, étale over the first curve and ramified cyclic of degree \(p\) over the new base. Apply the preceding case.

For the explicit quintic bound, let \(C\) be the off-diagonal component of the normalized self-product of a matched elliptic sextic over the line. It is connected of degree 30 since \(A_6\) is doubly transitive. Inertia at infinity acts by a three-cycle on the six sheets, hence fixes six ordered pairs and has eight three-cycles on the others. Each triple has the matched completion of jump five, different twelve. Thus \(2g_C-2=-60+8\cdot12=36\). The normalized product \(W\) of \(X\) with \(C\) over the line is étale of degree 30 over \(X\). It is connected since the cubic over \(C\) ramifies over the six singles. Take \(g=19,\ u=6,\ m=3,\ g_W-1=90\). This gives the stated constant.
