# Proof by taking one invariant linear combination

[Statement](../../Theorems/bolza/one_marked_roquette_fibre_and_the_monodromy_of_the_ordinate.md). Use \(S,H,X,a\) from the [full-fibre calculation](the_full_fibre_of_roquette_phases_and_a_linear_descent_test.md).

## No fixed vector in the augmentation space

If a nonzero \(S\in A\) spans a character line of order \(e\mid q-2\), it has full support since \(G\) acts transitively on the lifts. Its nonzero entries have constant \((q-2)\)-nd power. It descends to the intermediate curve of degree \(e\) fixed by the kernel of that character. Since \(a=0\), the calculation forces \(p\mid e\), impossible.

Any nonzero submodule on which the action factors through a group of the indicated type would have a nonzero subspace fixed by the normal \(p\)-subgroup, by the fixed-vector property in characteristic \(p\). This subspace is stable, and the abelian quotient has an eigenline there. Thus no such submodule exists. Apply this to \(A\) itself, or to the span of the conjugates of a block trace. The trace has coefficient sum zero because the block size is divisible by \(p\). Its orbit is a quotient of the permutation action on blocks. For the whole trace the orbit is trivial.

If the phase sum vanishes, so do the sums of squares and fourth powers since \(z^q=z^2\). Newton's identities give the claimed elementary symmetric vanishings. The second symmetric function of the ordinates is regular since in
\[
 e_2(y)=e_2(z)u^{2q}-(n-1)\Big(\sum z_i\Big)u^2/2+O(1)
\]
both polar coefficients vanish.

In characteristic five a zero sum of five phases forces equality of the five by [five-phase cancellation](five_phases_force_roquette_ordinate_descent.md). For a trace vanishing as a function this holds at **every** lift, so the five ordinates agree by the full-fibre test. The block consists of distinct functions, a contradiction.

## The invariant with nonzero coefficient sum

A nonzero invariant has \(a\ne0\) and can be normalized to \(a=1\). Its values are constant \(s\ne0\) on the single fibre. The full-fibre calculation gives the replacement with ordinate proportional to \(H\) and abscissa affine in \(X\).

For \(p\nmid n\), take all weights \(1/n\). The group translates \(X\) by elements of \(V\) since any two choices for a fixed \(x_i\) differ by an element of \(V\). Thus the degree divides \(|V|\). Each such shift \(v\) also satisfies \(v^q=s^{q-2}v\), proving the degree-one claim when \(s^{q-2}\ne1\). The replacement has both degrees equal by matching markings, so in degree one it identifies the pointed curves. In all degrees a replacement with descended ordinate passes the additive residue test by its necessity. When \(s^{q-2}=1\) the centered phases have sum of squares zero. The centered ordinates have expansions \((z_i-s)u^q+O(t^q)\), so their second symmetric function has no pole. For two phases with this mean, the sum of centered squares is twice the square of the first centered phase. Thus the two phases agree on the entire fibre, which would identify the two ordinates. If \(p=5\) and \(n<5\), complete the list of phases to length five by adjoining \(5-n\) copies of \(s\). The sum is zero at each lift. Cancellation again proves \(n=1\).

If \(b\in k(Y)\) has just a double pole at \(P\), take \(b=t^{-2}\) and use the hyperelliptic involution. Since \(\alpha\) is odd, the coefficient in order \(q-2\) in its expansion is zero. Thus \(u\) is proportional to \(t^{-1}\). The abscissa \(X\) differs from a constant multiple of \(b\) by a regular function, so belongs to \(k(Y)\). The replacement has degree one to \(Y\) and to \(R_q\).

## Testing the bound against actual spans

For \(q=125\) reverse the [degree-\(2q\) common self-cover](one_weierstrass_fibre_on_abelian_roquette_covers.md) with one matched infinity fibre. Its new left leg has [natural alternating monodromy](alternating_reverse_monodromy_of_roquette_self_covers.md), so it is primitive. The two curve fields jointly generate. Adjoining the opposite ordinate cannot be trivial because the remaining translation degree divides \(q\). Thus \(n=2q\). In the original direction the new ordinate is \(c(y+\lambda z^q)\), with \(z^2=x-b\). The ratio of leading coefficients takes the two distinct values \(c(1\pm\lambda)\), each on \(q\) sheets. Inverting the ratio and applying the common normalization gives the two phases in the reverse direction.

For general \(p\ge5\), compose the original common cover at its Roquette end with the [unbounded jointly minimal common self-covers preserving infinity](one_weierstrass_fibre_on_abelian_roquette_covers.md). Use one component of the normalized fibre product at each step. The new differential still descends since on the common self-cover the two ordinate differentials have the same divisor. Write \(F,B,E\) for the original left field, intermediate Roquette field and final Roquette field in this component. Degree multiplicativity gives
\[
   [BE:B]\le[FBE:B]=[FBE:FB]\,[FB:B]
                    \le [FE:F]\,[FB:B].
\]
The left side is unbounded, and \([FB:B]\) is fixed. Since \([FE:F]\le q n\) for the new ordinate degree \(n\), the assertion follows.
