# Proof by removing one fixed divisor

[Statement](../../Theorems/sections/a_sharp_slope_bound_for_killing_cohomology_and_interpolating_on_etale_levels.md)

## A uniform positive filtration

Put \(b=g-1\). The maximum of \(b\operatorname{rk}Q-\deg Q\) over quotients including zero is the sum of \(\operatorname{rk}(G)(b-\mu(G))\) for the Harder–Narasimhan factors \(G\) below slope \(b\). Take the quotient retaining those factors. The reverse bound follows by filtering any quotient by the images of the same filtration and using semistability. This maximum scales with the étale degree, since the filtration pulls back. Indeed on a Galois cover its uniqueness gives descent, and one can pass to a Galois closure.

The maximum is unchanged by Frobenius direct image. Indeed the direct image of a semistable factor is semistable by [Sun’s theorem](https://arxiv.org/abs/math/0611360), applied to its stable factors of equal slope. Its rank is multiplied by \(p\) and its slope becomes \(b+(\mu-b)/p\) by Riemann–Roch. Thus the transformed filtration is still the Harder–Narasimhan filtration and every contribution is unchanged. Direct image is exact.

For the first hypothesis the maximum is strictly less than \(b\). Take a cyclic étale cover \(X_1\to X\) of prime degree \(d>(n+1)r\) outside the avoided primes and \(p\). Fix a point \(x\) of \(X_1\). For any quotient \(Q\) of the pullback of \(E\), of rank \(s>0\),
\[
 \deg Q-(s-1)(g_{X_1}-1)\ge d.
\]
The [Mukai–Sakai bound](https://projecteuclid.org/journals/arkiv-for-matematik/volume-43/issue-1/Mukai-Sakai-bound-for-equivariant-principal-bundles/10.1007/BF02383614.pdf#page=1) gives a line subbundle of \(Q\) of degree at least \((\deg Q-(s-1)g_{X_1})/s>n\). Iterate on the quotient. Under the second hypothesis apply this on the very same cyclic cover to each factor of the given filtration, and concatenate. In both cases twisting down by \(nx\) leaves a positive filtration.

## Killing cohomology and generating sections

Apply the [uniform line construction](finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md#avoiding-prescribed-quotients) successively \(r\) times. Each step kills first cohomology pulled from every positive line and generates it. For an extension by a positive line first kill the image of a class in the quotient and generate the quotient. The final step kills classes coming from the line and removes the obstructions to lifting the generators. This proves both properties simultaneously by induction.

Apply this to \(E\) and to its twist above, including the line \(\mathcal O(x)\) among the bundles to generate. The uniform steps can be Galois with the prescribed avoidance. The restriction sequence for \(E(-D)\) proves (3). Either hypothesis persists under étale pullback, giving the direct limit assertion by restarting at any level.

## Separating points on the final cover

It remains to make \(B=\mathcal O(x)\) very ample on a further cover. The \(n\)-th power of a very ample line separates every length-\(n\) scheme. In an affine chart containing the scheme, polynomials of degree at most \(i\) increase in dimension until they span its algebra, since equality at one step gives stability under all coordinates. Homogenize and multiply by the generators of the twist by \(B^{-n}\). This suffices by exactness of sections on a finite scheme.

Use the [genus adjustment](finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md#avoiding-prescribed-quotients) to work on a level \(U\) Galois over \(X\), of genus \(m\ge3\) prime to \(2p\) and the avoided primes. Repeat the [Jacobian construction](finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md#one-cover-generating-all-positive-lines). On the pullback \(\pi:W\to U\) of multiplication by \(m\) the line from \(B\) has the form
\[
                        j^*(H^{ma}\otimes P)\otimes T ,
\]
where \(a=[U:X_1]\), \(j:W\hookrightarrow J_U\) is a closed immersion by base change, \(H\) is a principal theta line, \(P\) has degree zero in the sense of \(\operatorname{Pic}^0\), and \(T\) is the \(a\)-th power of the invariant torsion line in that construction.

Trivialize \(T\) on the connected cyclic cover \(V\to W\) of its exact order. The first factor is very ample since \(ma\ge3\). Its sections on \(V\) separate tangents and points over different points of \(W\). They transform by a faithful scalar character, while sections from \(U\) are invariant. Both systems have no base points, so comparing their values also separates every pair over the same point of \(W\). The lifting argument in the Jacobian construction applies since \(m\) is odd. Hence \(V/X\) itself is Galois. The last two steps are abelian of orders prime to the avoided primes. This proves (2). If a preliminary level is needed, start on its Galois closure. Take the first cyclic step together with all conjugates over \(X\), still an abelian step of at least the required degree. Use the iterative construction over \(X\) throughout. The final Jacobian steps then lift the whole deck action as above. For points of the inverse limit, first separate them on a finite level and then apply (2) there.

## Sharpness

On a nonordinary curve \(F_*^a\mathcal O\) is stable by [Sun’s theorem](https://arxiv.org/abs/math/0611360) applied repeatedly. Its degree is \((p^a-1)b\) by Riemann–Roch. Its cohomology is that of \(\mathcal O\), compatibly with étale pullback by the cartesian Frobenius square. The nonzero kernel of Frobenius on \(H^1(\mathcal O)\) survives every cover by the [degree-zero criterion](finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md#other-degrees-and-jets).
