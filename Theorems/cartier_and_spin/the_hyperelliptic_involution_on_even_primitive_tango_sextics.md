# The hyperelliptic involution on even primitive Tango sextics

Let \(X\) be a genus-two curve of three-rank zero over an algebraically closed field of characteristic three. Write
\[
 X:y^2=f(x)=a x^6+x+\kappa,\qquad a\ne0,\qquad W=\{f=0\}.
\]
Suppose \(Y\to X\) is a connected finite étale sextic with primitive even monodromy \(G\) and a Tango class. Write \(C\to X\) for the Galois closure.

The hyperelliptic involution lifts to \(C\). The cover \(C\to\mathbf P^1_x\) is Galois, branched exactly at \(W\) with inertia of order two. There are two possibilities.

* **Inner.** The group is \(G\times C_2\), with \(G=A_5\) or \(A_6\). The central involution is free on \(C\). On \(Y\) its quotient is an elliptic curve \(E\). The map \(x:E\to\mathbf P^1\) has degree six with profile \(2,2,1,1\) at each point of \(W\), unramified elsewhere. The normalization of \(E\times_{\mathbf P^1}X\) is \(Y\).
* **Outer.** The group is \(\mathrm{PGL}_2(\mathbf F_9)\) with \(G=A_6\). The involution exchanges the two inequivalent degree-six quotients of \(C\) over \(X\). It does not lift to \(Y\).

In **both** cases the three-rank of \(C\) is at least \(10\) for \(A_5\), at least \(19\) for \(A_6\). In the inner case the *other* action of \(G\) on the [six coordinates](six_coefficients_classify_the_genus_four_curves_with_six_tango_classes.md) gives an additional restriction. For \(A_6\) the corresponding elliptic quotient is **ordinary**. For \(A_5\) the five moving coordinates give a degree-five intermediate cover whose central quotient has genus two and positive three-rank.

## Exact elliptic test

Start with **any** degree-six map from an elliptic curve \(E\) of the stated branch profile. Put \(H=x^*(\infty)\), let \(B\) be the twelve unramified points over \(W\), and use \(\partial=d/dx\) on \(E\).

The Tango classes on the normalized product \(Y\) come in pairs exchanged by the involution of \(Y/E\). The pairs are in bijection with functions \(w\) up to sign satisfying
\[
             \operatorname{div} w+H=3D,\qquad
             \partial^2(fw)=-w^3,\qquad D\ge0 .
\]
The pair difference is \(w\,dy\) up to sign, with divisor three times the pullback of \(D\). It attains the [distinct maximum](multiple_zeros_of_cartier_fixed_differentials_escaping_finite_sets.md) exactly for \(D\) reduced and disjoint from \(B\).

There are at most three candidate divisor classes. For each \(3D_0\sim H\) choose \(w_0\) with \(\operatorname{div} w_0=3D_0-H\). Solve just
\[
                     u^6=-\partial^2(fw_0)/w_0^3
\]
for a nonzero rational function, and check \(D_0+\operatorname{div}u\ge0\). Then \(w=u^3w_0\).

**Every success gives primitive even monodromy** in the inner case. This test assumes the elliptic map given. It makes no assertion that such a success exists.

## The lifting principle

More generally, in any characteristic different from two, let a projective line bundle on a genus-two curve be trivialized by a finite étale cover. Suppose it is the projectivization of a bundle of even degree and its projective monodromy has no common fixed point. Then the hyperelliptic involution lifts to the least connected Galois trivializing cover. It acts on the monodromy by conjugation in the projective linear group. The corresponding bundle involution acts nontrivially on every Weierstrass fibre.

[Proof](../../Proofs/cartier_and_spin/the_hyperelliptic_involution_on_even_primitive_tango_sextics.md)
