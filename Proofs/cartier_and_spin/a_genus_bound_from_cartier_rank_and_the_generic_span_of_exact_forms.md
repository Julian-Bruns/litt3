# Proof by multiplying by primitives with prescribed poles

[Statement](../../Theorems/cartier_and_spin/a_genus_bound_from_cartier_rank_and_the_generic_span_of_exact_forms.md). The starting point is the principal-part construction of [Re](https://doi.org/10.1006/jabr.2000.8479), also used by [Zhou](https://arxiv.org/pdf/1710.01058#page=3). We keep the original \(r\) auxiliary points fixed. Each extra point supplies a new multiplier, and all the products remain exact.

## Two linear facts

For a space \(W\) of regular differentials write \(\rho(W)=\dim_{K^p} K^p W\). At a general point \(Q\),
\[
 \dim_k W-\dim_k\bigl(W\cap H^0(\omega_X(-pQ))\bigr)=\rho(W).
 \tag{1}
\]
In a separating variable \(x\), write a basis of \(W\) in the \(K^p\)-basis \(x^i\,dx\), \(0\le i<p\). At a general point the matrix of coefficients is regular and retains its rank on evaluation. Modulo the \(p\)-th power of the maximal ideal each coefficient is constant, and \(x^i\,dx\) still give a basis of the jets, since \(x-x(Q)\) is a parameter.

For nonzero \(K^p\)-subspaces \(L,M\subset K\) whose product span \(LM\) is proper in \(K\),
\[
            \dim LM\ge\dim L+\dim M-1
            \tag{2}
\]
over \(K^p\). Here is a proof valid for this inseparable extension. Scale \(M\) to contain \(1\) and induct on \(\dim M\), starting with dimension one. Otherwise some \(v\in L\) satisfies \(vM\not\subset L\), since any element of \(M\setminus K^p\) generates this prime degree extension. Replace the pair by
\[
           L+vM,\qquad M\cap v^{-1}L .
\]
The second space contains \(1\) and has smaller dimension. The sum of dimensions is unchanged and the product lies in \(LM\). This proves (2). The same inequality holds with differentials in the second factor by dividing by \(dx\).

## A spanning family of primitives

Choose \(A=P_1+\cdots+P_r\) as in the statement. Such points exist by evaluating a basis of \(\operatorname{im} C\) successively. Let \(\xi_P\in H^1(X,\mathcal O_X)\) be the class of \(1/t_P\) for a local parameter \(t_P\). By residues this is evaluation on regular differentials in that parameter. Cartier–Frobenius duality gives
\[
 \langle F\xi_P,\omega\rangle=\langle\xi_P,C\omega\rangle^p .
\]
Consequently \(F\xi_{P_i}\) form a basis of the image of Frobenius. Project \(\xi_Q\) to \(\ker F\) along the span of the \(\xi_{P_i}\), writing the result as
\[
 \eta_Q=\xi_Q-\sum_i c_i\xi_{P_i},\qquad Q\notin A .
\]
Since \(F\eta_Q=0\), there is a rational function \(f_Q\) whose only principal parts are
\[
        t_Q^{-p}\ \text{at }Q,\qquad
       -c_i^p t_{P_i}^{-p}\ \text{at }P_i .
\]
In particular \(df_Q\) is a regular exact differential.

As \(Q\) ranges over any nonempty open set away from \(A\), the \(\xi_Q\) span \(H^1(\mathcal O_X)\), since a regular differential vanishing there is zero. Thus the \(\eta_Q\) span \(\ker F\), and the \(df_Q\) span \(\ker C\). For the last identification use
\[
 0\longrightarrow\mathcal O_X\xrightarrow{F} F_*\mathcal O_X
       \xrightarrow{d} B_1\longrightarrow0
\]
in absolute Frobenius notation. The connecting map identifies global exact forms with \(\ker F\). Subtracting the displayed principal parts gives regular local primitives of \(df_Q\), so its connecting class is \(\eta_Q\) up to sign.

Hence one can choose successive general \(Q_1,\ldots,Q_u\) so that
\[
            1,f_{Q_1},\ldots,f_{Q_u}
\]
are independent over \(K^p\). At each step choose \(df_Q\) outside the previous \(K^p\)-span, possible on every nonempty open set by the spanning assertion. Differentiating a relation gives independence because \(\ker(d:K\to\Omega_K)=K^p\). We may simultaneously impose (1) at each step for the space then under consideration.

## The declining rank bound

Put \(D_j=A+Q_1+\cdots+Q_j\), \(W_j=H^0(\omega_X(-pD_j))\) and \(L_j=\langle 1,f_{Q_1},\ldots,f_{Q_j}\rangle_{K^p}\). If \(\omega\in W_j\), then \(C\omega\) vanishes along \(A\), hence is zero. Indeed \(C(t^p\alpha)=t C(\alpha)\) for regular \(\alpha\).

For every \(i\le j\), \(f_{Q_i}\omega\) is regular. At each point of \(A\) write \(f_{Q_i}=a/t^p+h\) with \(h\) regular. Then
\[
 C(f_{Q_i}\omega)=a^{1/p}t^{-1}C\omega+C(h\omega)
\]
vanishes there. The first term is zero and the second vanishes by the order of \(\omega\). Evaluation on \(A\) therefore gives \(C(f_{Q_i}\omega)=0\) globally. This proves
\[
                 L_j(K^p W_j)\subset K^p\ker C .
\]
The right side has dimension \(u\le p-1\), since rational exact forms omit the basis term \(x^{p-1}\,dx\). If \(W_j\ne0\), (2) gives \(j+\rho(W_j)\le u\). In particular \(W_u=0\).

By (1) the successive drops from \(W_j\) to \(W_{j+1}\) are at most \(u-j\). Summing backwards gives the asserted section bound. The choices can be made in any dense open set of tuples by choosing successively in dense open fibres. Equivalently one can work on the open sets of constant ranks for the jet maps. Finally, imposing \(pA\) costs at most \(pr\) dimensions out of \(g\), giving the genus bound. Riemann–Hurwitz gives the formula on covers.
