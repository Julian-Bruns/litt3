# A Cartier pairing for sheetwise choices after an Artin–Schreier step

Let \(X\) be a smooth projective connected hyperbolic curve in characteristic \(p>0\) over an algebraically closed field \(k\), with nonempty finite reduced divisor \(D\). Write \(F\) for Frobenius on cohomology and \(C\) for Cartier. Prescribe a simple principal part \(a_P\) at each point of \(D\), with boundary \(\partial a\in H^1(\mathcal O_X)\) in the Frobenius-stable part.

For every \(F\)-fixed class \(\chi\in H^1(\mathcal O_X(-D))\) there is a class \(\beta\in H^1(\mathcal O_X)\), well-defined modulo the stable part, with the following properties.

1. On a connected finite étale cover one can represent the pullback of \(\beta\) by **one of the choices \(\mathbf F_p a_P\) on each sheet** over \(P\), with no other poles. One cyclic step of order at most \(p\), followed by an elementary abelian \(p\)-step, suffices.
2. For every regular \(\eta\) with \(C^m\eta=0\), \(m\ge1\), the Serre pairing is given by
\[
           \langle\beta,\eta\rangle^{1/p^m}
                 =\langle\chi,C^m(h\eta)\rangle .
\]
Here \(h\) is a collection of étale local meromorphic functions with the given principal parts and locally constant differences. It exists by the stable-part hypothesis. The Cartier expression glues to a section of \(K_X(D)\) independent of that choice.

For exact \(\eta\), the expression \(C(h\eta)\) is the Raynaud pairing of the class of \(h\) modulo \(p\)-th powers with \(\eta\). The pairing can produce classes beyond the original [prime-field affine choices](finite_choices_of_principal_parts_and_their_prime_field_affine_span.md) on \(X\).

## With local coefficients

Let \(L\) be a finite locally constant étale \(\mathbf F_p\)-sheaf, \(E=\mathcal O_X\otimes L\). At each mark take a principal part of **any** order in \(E\), using locally constant frames, and require the boundary to be stable in \(H^1(E)\). Use \(F\) on the function factor. Take \(\chi\) fixed in \(H^1(E^\vee(-D))\).

The same conclusions hold with the following conventions.

* The allowed scalar principal parts are all contractions of the specified part with \(L_P^\vee\). First trivialize \(L\) on a connected finite étale cover. A further elementary abelian \(p\)-cover allows the simultaneous sheet choices and another kills a stable error.
* Take \(h\) with locally constant differences in \(k\otimes_{\mathbf F_p} L\). If the pole orders are at most \(p^m\), then \(C^m(h\eta)\) is a section of \(K_X(D)\otimes E\), by applying Cartier in constant frames. Use this range for the formula.

The construction is simultaneous for a tuple of principal parts, using the same \(\chi\) and the same sheetwise contractions in all coordinates.

[Proof](../../Proofs/cartier_and_spin/a_cartier_pairing_for_sheetwise_choices_after_an_artin_schreier_step.md)
