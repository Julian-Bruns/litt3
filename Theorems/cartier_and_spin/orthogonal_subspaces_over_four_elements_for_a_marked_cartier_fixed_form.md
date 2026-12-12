# Orthogonal subspaces over four elements for a marked Cartier-fixed form

In characteristic two over an algebraically closed field let \(D\) be a smooth projective connected hyperbolic curve of \(2\)-rank \(\gamma\). Fix a nonzero regular Cartier-fixed \(h\) with divisor \(2A\) for reduced \(A\). Choose parameters \(z\) at its zeros with \(h=(z^2+\cdots)\,dz\). On further étale levels pull these choices back.

Let \(V_h(D)\subset k^A\) consist of the vectors of values of \(w/dz\) at \(A\), where \(w\) ranges over regular Cartier-fixed forms on connected finite étale levels whose conjugates over \(D\) differ by \(\mathbf F_2\)-multiples of \(h\). These are the evaluations of the [translation space](residues_pair_cartier_fixed_forms_modulo_a_line_with_their_etale_lifts.md).

For \(\lambda\in k\) define
\[
 W_\lambda=\ker(T^4+\lambda T^2+T:k\to k),\qquad
 S_\lambda(D)=\{u\in\mathbf F_4^A:W_\lambda u\subset V_h(D)\}.
\]
The index \(s=\lambda^3\) determines \(S_\lambda\) up to an overall cube root of unity. Write \(C_s(D)=\mathbf F_4 S_\lambda(D)\).

* For \(a\ne0\), choose \(\alpha^3=1/a\) and \(\lambda=(\alpha^4+\alpha)/\alpha^2\), so \(s=(1+a)^3/a^2\). Then \(S_\lambda\) consists exactly of \(u\in\mathbf F_4^A\) with \(\alpha u\in V_h(D)\). A vector without zero coordinates is equivalent to a basepoint-free pair \(h,w\) in this construction satisfying the [local coefficient test](two_cartier_fixed_differentials_recognize_ordinary_genus_two_partners.md) with value \(a\) at **every** zero of \(h\). This tests only one of the three fibres. In the union over étale levels the translation restriction on \(w\) is automatic by changing level.
* The \(C_s\) for different \(s\) are mutually orthogonal for the usual Hermitian pairing on \(\mathbf F_4^A\) and form a **direct sum**, with
\[
 \sum_s \dim_{\mathbf F_4} C_s(D)\le \gamma-1.
\]
For \(\lambda\ne0\), an \(\mathbf F_2\)-basis of \(S_\lambda\) is an \(\mathbf F_4\)-basis of \(C_s\). For \(\lambda=0\), \(S_0=C_0\).
* Pullback repeats coordinates. For an étale Galois level the invariant subspaces of \(S_\lambda,C_s\) are the spaces on the base. Thus the spaces in the union remain independent, with invariant dimensions bounded on **every** finite level. Orthogonality is asserted on each finite level.

In particular, on a common étale source of two ordinary genus-two curves with one shared marked fibre, write \(a,a'\) for their marked coefficients. If their indices \(s,s'\) differ, the ratios of the two other forms on that fibre take values in one coset of \(\mathbf F_4^\times\), with all three multiplicities of the same parity. In odd degree all three occur. These conclusions allow arbitrary monodromy. Equality of indices is exactly the [three-value alternative](ordinary_genus_two_prime_moves_have_components_of_size_at_most_nine.md#a-shared-fibre).

[Proof](../../Proofs/cartier_and_spin/orthogonal_subspaces_over_four_elements_for_a_marked_cartier_fixed_form.md)
