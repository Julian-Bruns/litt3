# The residue of an invariant product

Use the [normalized local parameter and Fourier convention](all_s_five_group_and_abelian_roquette_ordinate_elimination_via_e2_reduction.md). The ordinate differential descends because \(P\) is subcanonical. It is formally exact by étaleness. Put \(u=t^{-1}\), where the descended differential is \(\alpha=d(-t^{123}/2)=t^{122}\,dt\). For a function on \(Y\) regular away from \(P\), the coefficient of \(t^{-123}\) vanishes by the residue theorem applied after multiplication by \(\alpha\). This applies regardless of the order of its pole at \(P\).

Use additive notation for characters. Put \(a=(1,1)\), \(b=(2,0)\), \(c=5a=(5,2)\) and let \(v_\chi\) be the Fourier coefficients of the block sums. Thus \(v_a,v_b\ne0\), \(v_c=0\) and \(5b=b\). Write \(h^5=\operatorname{Tr}_{Y'/Y_0}(y)\), and let \(H_c,H_b\) be the corresponding projections of \(h\) in these two characters. They have expansions
\[
H_c=v_a^{1/5}u^{25}+O(t^{25}),\qquad H_b=v_b^{1/5}u^{25}+O(t^{25}).
\]
The Fourier projection \(\Phi=F_a\) of \(F=-\operatorname{Tr}_{Y'/Y_0}(y^2)\) has character \(a\) and leading term \(v_a u^2\). Indeed the coefficient of \(u^{250}\) in \(F_a\) is \(-v_{a/125}^{125}=0\), since \(a/125=c\). Its fifth power has leading exponent 10 in \(u\) and all its exponents are multiples of five.

The degree-five abscissa extension of \(k(Y')\) is Galois by translations by an order-five subgroup \(V\subset\mathbf F_{125}\). Its monic additive polynomial \(P_V(X)=X^5+\epsilon X\), with \(\epsilon\ne0\), makes \(P_V(x)\) a function on \(Y'\). Let \(Z_b\) be the \(b\)-projection of its trace to \(Y_0\). The [sheet expansion](zero_gap_laurent_subleading_s1_elimination_s3_a4_s4_and_thirty_six_of_thirty_seven_abelian_groups.md#11-exact-sheet-expansions) gives
\[
 Z_b=v_b^5t^{-10}+\epsilon v_bt^{-2}+d_b+O(t^5),
\]
with only multiples of five among the regular exponents through \(t^{22}\). The leading coefficient uses \(5b=b\). The same statement about regular exponents holds for every Fourier component \(Z_\chi\) since the parameter comes from \(Y\).

In the general invariant product of leading pole order 155, normalize each factor by its leading monomial. The fifth powers have only drops divisible by five. The normalized ordinate trace roots have their first possible correction in degree 50. For each normalized \(Z_\chi\), the only drop outside \(5\mathbf Z\) through degree 32 is 8, with coefficient \(B_\chi/A_\chi\). To reach total drop 32, the number of these drops must be \(4\bmod5\) and at most four. Thus exactly four of them occur and there is no contribution from positive drops divisible by five. This proves the claimed coefficient identity.

The function \(J=\Phi^{20}Z_b^4H_c^2H_b\) on \(Y_0\) is regular off the fibre over \(P\), has character \(20a+5b+2c=0\), and descends to \(Y\). Its leading pole order is \(40+40+75=155\). The coefficient identity thus forces \((\epsilon v_b^{-4})^4=0\), a contradiction. This excludes the support without making any assumption about the monodromy of \(Y'\to Y_0\).
