# Proof by descent of the second principal part

[Statement](../../Theorems/cartier_and_spin/a_secondary_class_at_zeros_of_order_four_and_a_local_vanishing_test.md)

The quotient of two nonzero exact forms is a square. Changing the global primitive by a square changes the displayed list by a global function. For local primitives one can retain the odd exponents in any parameter, using a parameter linearizing the order-three action at \(D\). There the leading exponent is five. Two allowed primitives differ by a square with exponents congruent to five modulo three, hence by a term of order at least eight. The change to \(h_P\) has order at least four, and so does its derivative since four is even. This proves independence. Scaling follows from the formula.

## Local vanishing

Work at a pole, with valuation normalized upstairs. The local Galois group \(G\) is normalized by the chosen order-three action. Together they generate a finite group with tame quotient of order fifteen. Choose a tame complement containing the order-three action, using conjugacy of Sylow three-subgroups, and a parameter \(z\) linearizing the complement. Then \(H\) has exponents divisible by five. Take \(w\) to be its odd terms, \(h^2=H+w\) and \(u=\sqrt{dh/dH}\).

The tame order-five subgroup fixes \(u\). Each wild element \(\sigma\) has \(\sigma z=z+O(z^4)\), so \(\sigma w-w\) has order at least eight and \(\sigma h-h\) has order at least four. Thus \(u\) has invariant principal part. Its pole order is at most \((e/2+5)/2<e/2\).

Suppose \(u\) has a pole. By [descent of invariant principal parts](../../Theorems/quotient_geometry/local_actions/invariant_principal_parts_and_elementary_abelian_subextensions.md), take the least \(n\) for which
\[
                         u^{2^n}=P(H)+O(1)
\]
with \(P\) polynomial. The pole bound gives \(n\ge2\). Differentiating gives regular \(P'(H)dH\), so \(P=Q^2+aH\) with \(a\in k\), nonzero by minimality. Taking a square root and differentiating again gives
\[
                  Q'(H)dH+\sqrt a\,dh\quad\text{regular}.
\]
If \(Q'\) were nonconstant the first term would have pole order at least \(e-4>e/2+1\), too large to cancel. Thus \(dh\) is regular. Now \(u\) has pole order at most two, impossible for a pole fixed by the order-five rotation of \(z\). This proves the assertion.
