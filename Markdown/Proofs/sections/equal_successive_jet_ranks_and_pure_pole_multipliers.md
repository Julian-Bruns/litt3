# Proof by cancelling jets one point at a time

[Statement](../../Theorems/sections/equal_successive_jet_ranks_and_pure_pole_multipliers.md).

## Jets and the rational span

For any finite-dimensional space \(W\) of regular sections of \(E\), the rank of the restriction to \(qP\) at a general point \(P\) equals \(\dim_{K^q}K^qW\). Choose a rational frame of \(E\) and a separating variable \(x\). Expand the sections in the frame times \(1,x,\ldots,x^{q-1}\), a basis over \(K^q\). At a general point the matrix of coefficients is regular and retains its rank on evaluation. Modulo the \(q\)-th power of the maximal ideal each coefficient is constant, and \(x-x(P)\) is a parameter. This proves the assertion and the formula for \(s_n\). In particular the \(s_n\) are nonincreasing.

## Exchanging one point

For \(T=D+Q\) general, let \(W_B=H^0(E(-qB))\) for any subdivisor \(B\) of \(T\). By inclusion and equality of dimensions,
\[
            K^qW_T=K^qW_{T-P}=S_D\qquad(P\in T).
\]
Fix \(w\in W_T\). Then \(fw\) is regular. At \(P\in D\) with principal part \(a/t_P^q\), its jet on \(qP\) is that of \(a t_P^{-q}w\). The latter is a regular germ in the rational span \(K^q W_{T-P}\).

Every such germ has the same jet as a section \(v_P\in W_{T-P}\). Indeed choose a basis of this common cover among the sections. The jets of the basis are independent at \(P\), since \(P\) is general relative to \(T-P\). In a \(K^q\)-linear combination regular at \(P\) all coefficients are regular there. Otherwise multiply by a positive \(q\)-divisible power of \(t_P\) just clearing the poles. Reduction modulo \(t_P^q\) would give a nontrivial constant relation among the jets. The regular coefficients can now be replaced by their values.

Each \(v_P\) has zero jet at the other points of \(D\). Hence \(fw-\sum_{P\in D}v_P\in W_D\), proving \(fw\in S_D\). Since \(W_T\) spans \(S_D\) over \(K^q\), this proves stability. The stabilizing scalars form a field for a nonzero finite-dimensional span, giving the divisibility. For zero span it is immediate.

## Producing a separating multiplier

The principal-part method goes back to [Re](https://doi.org/10.1006/jabr.2000.8479), see also [Zhou](https://arxiv.org/pdf/1710.01058#page=3). Let \(\xi_P\in H^1(\mathcal O_X)\) be the class of \(1/t_P\). It evaluates regular differentials by residues. For Frobenius \(F\) one has
\[
          \langle F^i\xi_P,\omega\rangle
             =\langle \xi_P,C^i\omega\rangle^{p^i}.
\]
Choose \(A\subset D\) of degree \(r_e\). By generality \(F^e\xi_P\), \(P\in A\), form a basis of \(\operatorname{im} F^e\). Project \(\xi_Q\) to \(\ker F^e\) along the span of the \(\xi_P\) for \(P\in A\), obtaining
\[
                 \eta_Q=\xi_Q-\sum_{P\in A}c_P\xi_P.
\]
There is a function \(f_Q\) with precisely the indicated principal parts \(t_Q^{-q}\) and \(-c_P^q t_P^{-q}\), since \(F^e\eta_Q=0\). As \(Q\) varies on any nonempty open set the \(\eta_Q\) span \(\ker F^e\), by projection of the spanning family of evaluations. If \(r_{e-1}>r_e\) we may therefore take \(F^{e-1}\eta_Q\ne0\). Then \(f_Q\notin K^p\), since a \(p\)-th root would solve the principal-part problem for \(F^{e-1}\eta_Q\). Consequently \(K=K^q(f_Q)\), of degree \(q\) over \(K^q\). The stability assertion finishes the proof.
