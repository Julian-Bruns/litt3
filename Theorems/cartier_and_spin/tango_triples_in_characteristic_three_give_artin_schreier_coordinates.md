# Tango classes and étale cubics in characteristic three

## Triple construction

Work over an algebraically closed field of characteristic three. On a smooth connected projective hyperbolic curve a **Tango class** is a nonzero rational exact differential \(\alpha\) with \(\operatorname{div}\alpha\) divisible by three, modulo multiplication by nonzero cubes of rational functions. Poles are allowed. This uses the level-one Tango condition as in [Hoshi](https://www.kurims.kyoto-u.ac.jp/~yuichiro/rims1917revised.pdf).

Any three distinct Tango classes on \(D\) give a separating function \(t\) on \(D\). Put \(f=t^3-t\). Then
\[
 h=df/f\ne0\ \text{is regular},\qquad
 \operatorname{div}(t\,dt)\equiv0\pmod3.
\]
The permutation group of the triple acts on \(t\) by the corresponding affine transformations of \(\mathbf F_3\), so fixes \(h\). Conversely any separating \(t\) satisfying the displayed conditions gives three distinct classes \((t-a)dt\), \(a\in\mathbf F_3\).

Let \(3\nmid(g(X)-1)\). A connected finite étale **cubic** \(Y\to X\) can carry a Tango class only if \(X\) has positive 3-rank. More precisely such a cubic exists if and only if the following data exist.

* Use \(X'=X\) or a connected étale double \(X'\to X\). Take a separating \(f\in k(X')\), anti-invariant under the involution in the double case.
* The Artin–Schreier cover \(t^3-t=f\) is connected and étale over \(X'\), \(df/f\) is regular, and on \(X'\)
\[
 \operatorname{div}(df)\equiv (f)_\infty/3\pmod3 .
\]

The two choices give cyclic and non-Galois cubics respectively. Moreover if **any** finite étale level over \(X\) carries a Tango class, some intermediate level of a Galois refinement admits a cyclic cubic with a moving Tango class. The intermediate degree is unrestricted. If \(X\) has 3-rank at most one, no level with 3-group monodromy carries a Tango class.

These tests apply to the \(X\)-leg of any common finite étale cover with a Tango curve. They do not supply a second leg.

[Proof](../../Proofs/cartier_and_spin/tango_triples_in_characteristic_three_give_artin_schreier_coordinates.md#triple-construction)

## Genus two

Let \(X\) have genus two over an algebraically closed field of characteristic three. To decide whether some connected étale cubic over \(X\) carries a [Tango class](#triple-construction), run the following test for each nonzero regular differential \(h\) fixed by Cartier. There are at most eight. Choose hyperelliptic coordinates with the two zeros of \(h\) at infinity and
\[
 h=dx/y,\qquad y^2=F(x)=\sum_{j=0}^6 F_j x^j,\quad F_6\ne0,\quad F_5=0,\quad F_2=1.
\]
For the given \(h\), the complete list of possibilities is as follows.

* A cyclic cubic exists exactly when \(F_4^2=-F_6\).
* A non-Galois cubic with quadratic resolvent given by the pair of branch roots \(\{\alpha,\beta\}\) exists exactly when
\[
 \big(F_4+F_6(\alpha-\beta)^2\big)^2=-F_6 .
\]

Here \(h\) is the regular logarithmic form produced by the triple construction. The proof constructs the covers. In the cyclic case [six classes and two distinct triple zeros follow automatically](six_tango_classes_on_a_quadric_and_a_cubic_in_characteristic_three.md#cyclic-cubics-over-genus-two).

For \(i^2=-1\) the curves
\[
 X_-:\ y^2=x^6+x^2+1,\qquad X_+:\ y^2=x^6+x^3+x^2-i x
\]
both have 3-rank one. No étale cubic over \(X_-\) carries a Tango class. A non-Galois étale cubic \(T\to X_+\) does. Thus any actual common étale source over \(X_-\) and \(T\) has respective degrees \(3e,e\) with \(e\ge2\) and cannot have 3-group monodromy over \(X_-\).

[Proof](../../Proofs/cartier_and_spin/tango_triples_in_characteristic_three_give_artin_schreier_coordinates.md#genus-two)
