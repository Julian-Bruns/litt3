# Exact stopping, reduced-root extraction, and completeness certificates

Version 5. Use [finite-algebra conventions](../../../Definitions/finite_algebra_certificates.md).

**Obtaining the length from leading powers.** In \(K[z_1,\ldots,z_r]\), if verified rows of \(I\) have leading monomials \(z_i^{m_i}\) for all \(i\) in a common monomial order, the residue algebra has length at most \(\prod_i m_i\). Equality holds if those rows generate \(I\). This includes two degree-\(m\) equations whose top parts independently span \(x^m,y^m\) after row reduction, giving length \(m^2\) for the pair alone. Over \(K=\mathbf F_q(t)\) any solution in \(\overline{\mathbf F}_q(t)^r\) has constant-field degree at most the length. This bounds only the coefficients of that solution.

With independently known length \(D=\dim_K(R/I)\), the following tests certify a complete answer.

1. If G is a finite set of derived polynomials in I and the ideal generated
   by their leading monomials has at most D standard monomials, then it has
   exactly D and G is a Groebner basis of I. No remaining S-pair need be
   processed. A count below D contradicts the hypotheses.
   Alternatively, D elements of A whose span contains1 and is stable under
   multiplication by all z_i form a basis. The stability identities must
   be certified modulo the actual I.

2. Over any perfect field K, the quotient A->A/N has a unique K-algebra
   section, with image the canonical reduced subalgebra B.
   In characteristic p let F_A(a)=a^q for any specified power q=p^r
   with r>=1, equivalently q>1.
   Then N^D=0. If q^e>=D, then

       ker(F_A^e)=N,    B=im(F_A^e) -> A/N is an isomorphism

   under the quotient map. The image is a K-subspace; its rank is
   semilinear over K and ordinary linear when K=F_q.
   A sharper adaptive certificate is rank(F_A^e)=rank(F_A^(e+1)); this
   already implies the same conclusions, including e=0.
   If e_i are B's primitive idempotents and d_i=[e_i B:K], then
   dim_K(e_i A)=d_i*ell_i recovers multiplicities. In particular a
   product of finite fields need not be monogenic over F_q.

3. Verified distinct closed points with certified local lengths ell_i are
   exhaustive exactly when sum(d_i*ell_i)=D. Certified lower bounds already
   suffice if their weighted sum equals D. Exact consecutive local
   truncation lengths that agree certify the entire local algebra by
   Nakayama; an apparent numerical plateau is not such a certificate.

These certificates retain roots and multiplicities. They require the
stated independent lengths or exact identities; a solver's progress or
an approximate plateau does not supply those hypotheses.

The perfect-field formulation is a direct application of formal
étaleness; the Frobenius rank criterion is checked in the proof.
[Proof and exact references](../../../Proofs/atlases/finite_algebras/finite_algebra_completion_certificates.md).
