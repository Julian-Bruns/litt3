# Proof of residues of Cartier-fixed forms modulo a line

## Residue pairing

The difference character is continuous and well-defined, and its kernel on \(\Gamma\) fixes the actual differential. Invariant regular differentials descend through finite étale Galois covers, so the kernel on classes of \(w\mapsto\chi_w\) is \(W\). For \(s=w/h\) the principal parts are independent of lifts since deck translations add constants. If they all vanish, \(s\) is regular on a connected projective level, therefore constant, and Cartier forces that constant into \(\mathbf F_p\).

Artin–Schreier theory identifies \(H^1_{\rm et}(D,\mathbf F_p)\) with the Frobenius-fixed part of \(H^1(D,\mathcal O_D)\). Serre duality on the fixed spaces is perfect over \(\mathbf F_p\) since Frobenius and Cartier are adjoint with the Frobenius twist, and semilinear descent applies on their stable images. Restriction on these cohomology classes is dual to trace on fixed forms.

For a nonzero character \(\psi\) let \(E\to D\) be the associated cyclic cover with generator \(\tau\) chosen by \(\psi(\tau)=1\). The equation \((\tau-1)w=h\) on \(V(E)\) is solvable exactly when \(h\) pairs trivially with the \(\tau\)-invariants of \(H^1_{\rm et}(E,\mathbf F_p)\). By duality this is the annihilator condition for the transfer of these invariants to \(H^1_{\rm et}(D,\mathbf F_p)\). This transfer image is exactly \(\mathbf F_p\psi\). Indeed for \(N=\ker\psi\) an invariant character \(\nu:N\to\mathbf F_p\) transfers to zero on \(N\) and has value \(\nu(\tilde\tau^p)\) on a lift of \(\tau\), by the coset formula. Lift \(\psi\) to a character modulo \(p^2\) and divide its restriction to \(N\) by \(p\) to achieve value one. Such a lift exists since \(H^2_{\rm et}(D,\mathbf F_p)=0\) by Artin–Schreier and surjectivity of Frobenius minus identity on \(H^1(\mathcal O_D)\). This proves exactness.

Changing a lift or representative changes \(wv/h\) by a regular form, so the residues are well-defined. Put \(s=w/h,\ t=v/h\). The differential \((s^p-s)(t^p-t)h\) descends and has poles only at \(Z(h)\). Locally the identity \(\operatorname{Res}\mathcal C(\eta)=(\operatorname{Res}\eta)^{1/p}\) gives
\[
 \operatorname{Res}(s^pt^p h)=\operatorname{Res}(s^pt h)=
 \operatorname{Res}(st^p h)=(\operatorname{Res}(st h))^p.
\]
Here \(h,sh,th\) are fixed by Cartier. The residue theorem gives \(B_h^p=B_h\). In characteristic two each diagonal residue is \(\operatorname{Res}(s^2h)=(\operatorname{Res} w)^2=0\).

For \(v\in V\), the pairing with \(w\) is the Serre pairing of \(v\) with the class of the principal parts of \(s\). That class equals \(\chi_w\) up to the choice of Čech sign. Indeed \(s^p-s\) is rational downstairs, and the local solutions \(s\) of its Artin–Schreier equation differ by exactly the deck character. Subtracting their principal parts gives regular local solutions of the corresponding adjusted equations, the principal-parts description of the map to \(H^1(\mathcal O_D)\). Thus the induced pairing of \(A(D,h)/W=h^\perp\) with \(W\) is perfect. The residue theorem makes \(W\) isotropic, proving both remaining assertions about the pairing. Pullback preserves every local principal part and repeats each residue once per sheet.

[Statement](../../Theorems/cartier_and_spin/residues_pair_cartier_fixed_forms_modulo_a_line_with_their_etale_lifts.md#residue-pairing)

## Double zeros in characteristic two

The [local differential identity](two_cartier_fixed_differentials_recognize_ordinary_genus_two_partners.md) gives \(dt=F h\), so \(dF/F=h\) and \(\operatorname{div}F=2B-4A\). For a form \(w\) in the [translation construction](#residue-pairing) let \(u=w/h\). The function \(u^2+u\) descends. Since both \(h,w\) are fixed, \(du=(u^2+u)h\). Consequently \((u^2+u)/F\) has zero derivative downstairs and is a unique square \(T^2\). It has poles bounded by \(2B\), since \(u\) has poles bounded by \(2A\).

Conversely use \(T\) as stated. The equation for \(u\) is regular off \(A\). At \(P\in A\) abbreviate the local data by \(z,a,v,r\). The normalizations and the fixed-form equation give
\[
 t=a^{-1}(z^{-2}+z^{-1})+O(1).
\]
Replacing \(u\) by \(u+Tt\) leaves right side \((T^2+T)t\) with polar coefficients \((v^2+v)/a\) and \((v^2+v+r)/a\) in degrees \(-2,-1\). Equality of the former with the square of the latter is precisely the claimed equation. It is equivalent to local splitting. Thus a component defines an étale cover. The form \(w=u h\) is regular since \(u\) has poles bounded by \(2A\). It is Cartier-fixed by \(du=(u^2+u)h\), obtained by differentiation. Changing the root adds \(h\) to \(w\).

The local polar part of \(u\) is \((v z^{-2}+v^2 z^{-1})/a\), so \(w(P)=v g(P)\). Uniqueness and the number of solutions now follow from the residue theorem for the translation space. For a second form the constant and linear coefficients of \(w'/dz\) are \(v'\) and \((v')^2\), giving the stated pairing by taking the residue of \(u w'\).

Finally \(\operatorname{div}(dt)=2B-2A\), so \(\mathcal O(B-A)\) is the canonical theta characteristic of locally exact differentials under the scalar twist. Indeed \(dt\) generates the rational exact forms over squares, and regularity of \(f^2dt\) is the divisor condition for \(f\) in this line bundle. In the ordinary case this theta characteristic has no sections, hence also no first cohomology by degree. Evaluation at \(A\) on \(H^0(\mathcal O(B))\) is therefore bijective. Constants have zero derivative. The only possible poles of \(T_1 T_2\,dt\) lie on \(A\). Its residues are \((v_{1,P}r_{2,P}+v_{2,P}r_{1,P})/a_P\), giving self-adjointness.

[Statement](../../Theorems/cartier_and_spin/residues_pair_cartier_fixed_forms_modulo_a_line_with_their_etale_lifts.md#double-zeros-in-characteristic-two)
