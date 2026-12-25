# Recovering the pencil from two sections of powers of its line bundle

[Statement](../../Theorems/partners/ramification_and_marked_fibres_recover_a_separating_pencil.md). The two projective pencils may have different line bundles and the marks need not be labelled.

## Passing to one line bundle

Take basepoint-free frames \(s_i,t_i\) of the two pencils in \(H^0(C,L_i)\). Their Wronskians \(W_i=s_i\,dt_i-t_i\,ds_i\) are nonzero sections of \(L_i^2\otimes\omega_C\). In a chart where \(s_i\) is nonzero, \(W_i=s_i^2d(t_i/s_i)\), so the zero divisor is precisely the different, also at wild points. Equality gives \(L_1^2\simeq L_2^2\). The two sections \(P_i(s_i,t_i)\) of \(L_i^N\) have the same divisor, giving \(L_1^N\simeq L_2^N\). Therefore the quotient line bundle has order dividing \(\gcd(2,N)\), prime to \(p\). Pull back along its connected Kummer cover if necessary. Both pencils now lie in the same bundle on \(T\), their Wronskians are proportional, and their marked sections are proportional. We work on \(T\) in the next calculation.

## Two frames for the same matrix

Use one common local frame for the line bundle and write \(v_i=(s_i,t_i)^t\) for the resulting columns. At the generic point and for a nonzero derivation \(\partial\), define
\[
                 G=[v_2,\partial v_2][v_1,\partial v_1]^{-1}.
\]
It is independent of the derivation and frame, since both matrices acquire the same right factor. Its determinant is the constant Wronskian ratio. At any point take a regular frame and a uniformizer derivative. This bounds its poles by \(R_T\).

Put \(\ell_i=(A_i(v_i)^p,B_i(v_i)^p)\), rescaling the marks so that \(\ell_2v_2=\ell_1v_1\). Differentiating gives equality on the derivative columns as well, hence \(\ell_2G=\ell_1\). Consequently
\[
                 (\partial G)v_1=0,\qquad \ell_2(\partial G)=0 .
\]
The endomorphism \(G^{-1}\partial G\) kills \(v_1\) and takes values in \(\ker\ell_1\), a complementary line. Its trace is zero by constancy of the determinant. Thus \(\partial G=0\), so all entries are \(p\)-th powers.

For the other pole bound put \(b_i=(-\ell_{i,2},\ell_{i,1})^t\). Then \(G b_1=(\det G)b_2\), so
\[
           G=[v_2,(\det G)b_2][v_1,b_1]^{-1}.
\]
This denominator is the marked section. Combining the two bounds shows that the entrywise \(p\)-th roots are sections of \(\mathcal O_T(E_T)\).

On the nontrivial degree 2 cover the deck involution negates \(G\), since it negates the chosen identification of the two line bundles. It also negates the roots, as \(p\) is then odd. Thus in either case the roots descend to sections of \(\epsilon(E)\). If they are proportional, their determinant, a nonzero constant on \(T\), forces them to be constant. Then the pencils differ by a constant projectivity already on \(C\). Otherwise the ratio of two independent sections bounds the gonality of \(C\) by \(\deg E\). Surjectivity proves uniqueness of the projectivity and equality of the transported markings.

## The hyperelliptic consequence

For an étale map to a hyperelliptic double, the composite pencil has index two exactly above the target branch set. Its different is the reduced inverse image of the Weierstrass divisor, and its pulled-back marking is twice that reduced divisor. Thus equal reduced inverse images give both hypotheses of the pencil theorem, with coefficients two in odd characteristic. The projectivity identifies the two branch divisors. Their quadratic extensions become the same extension of the rational function field, since a rational function of even divisor on the projective line is a square up to a scalar. Choose the sign of the resulting target isomorphism to agree with the two maps on the source. Surjectivity makes this choice unique. For the projective subline the stabilizer is \(\mathrm{PGL}_2(\mathbf F_q)\), since a projectivity is determined by its effect on three points. Each projectivity has two lifts.
