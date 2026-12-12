# Proof by comparing the abscissae and ordinates with the same coefficients

[Statement](../../Theorems/quotient_geometry/the_full_fibre_of_roquette_phases_and_a_linear_descent_test.md). The divisor of \(dy\) is the pullback of \((q-3)D\). It trivializes the pulled-back line \(K_Y(-(q-3)D)\), so the group acts on the trivialization by a character. A power of the line is trivial on \(Y\) exactly when the corresponding power of this character is trivial, by descent of the nowhere-zero section and constancy of units. The stabilizer defining \(W\) is in its kernel. The character quotient is cyclic of order prime to \(p\). This proves the claimed reduction. In particular degree a power of \(p\) suffices for descent, as does a perfect monodromy group. In the natural symmetric action the sheet stabilizer already surjects on the abelianization for degree at least three.

Both maps factor through \(W_0\), so both projections from it are étale. Over \(Y'\) all possible conjugates of \(x\) differ by constants in \(\mathbf F_q\), proving the translation assertion. Each factor \(T-y_i\) is killed by \(d_Y+\alpha\partial_T\), so the coefficient identities follow by the product rule.

## Remembering all lifts

Use the [local expansions](finite_phase_residue_criterion_for_roquette_covers.md) on the individual discs of \(Z\). The formula for \(x_i\) also follows by subtracting \(z_i u^2\) in the additive equation and using \(z_i^q=z_i^2\). The choices of \(u\) are made downstairs. Thus the group permutes both the indices and the points. If \(S=0\) everywhere then \(H\) is regular and vanishes on the marks, and \(X\) is regular. Conversely \(H=0\) forces \(S=0\). This proves the assertions on spans. With \(a=0\), every zero coordinate gives a zero of \(H\) of order at least \(q\), and every nonzero one a pole of order \(q\). This proves the support bound. The conditional degree bounds follow by counting tuples. For a primitive leg one has either \(Y'=Y\) or \(Y'=W\). In the former case the only possible nontrivial primitive translation step has degree \(p\).

## Comparing the two leading terms

At every marked point
\[
     H^2=S^2u^{2q}-aS u^2+O(1),\qquad
     X^q=S^q u^{2q}+O(1).
\]
Thus \(X^q-caX-cH^2\) is regular everywhere under the scalar hypothesis, including off the support. Also \(dX=-2H\alpha\).

If \(a=0\), then \(H^2\) is a \(q\)-th power. So is \(H\), since \(q\) is odd. Its unique root \(h\) is fixed by the stabilizer of \(S\), hence belongs to \(k(T)\). We have \(X=c^{1/q}h^2+\mathrm{const}\), whence
\[
                       dh=-c^{-1/q}h^{q-1}\alpha .
\]
At a zero of order \(j>0\) prime to \(p\), the left side has order \(j-1\), while the right has order at least \((q-1)j\). This proves the divisibility. The pole and remaining zero statements follow from the expansions.

If \(a\ne0\), choose \(A^{q-1}ca=1\) and \(B\) cancelling the constant so that
\[
          (AX+B)^q-(AX+B)=(\sqrt{A^q c}\,H)^2.
\]
The right hand side comes from \(T\). The extension obtained by adjoining \(X\) is a translation extension inside the étale field \(k(Z)\). If the support is full, the ordinate has pole degree \(q\) times the number of marks on this extension and has nonzero differential. Hence the degree to \(R_q\) equals that number of marks. Since \(\operatorname{div}\alpha\) is \((q-3)\) times the marking, Hurwitz gives étaleness.
