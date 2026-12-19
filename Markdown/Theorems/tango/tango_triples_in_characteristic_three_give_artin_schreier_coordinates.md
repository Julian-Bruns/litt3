# Tango classes and étale cubics in characteristic three

## Triple construction

Work over an algebraically closed field of characteristic three on smooth connected projective hyperbolic curves. Use the [exact-class triple construction](tango_pairs_and_five_term_relations_in_characteristic_three.md#every-triple-and-the-first-dependence) with remainder zero. For the cubic test write \(t\) for the triple coordinate and \(f=t^3-t\).

A connected finite étale **cubic** \(Y\to X\) with a Tango class not descending to \(X\) exists exactly for the following data.

* Take \(X'=X\) or a connected étale double \(X'\to X\). Take a separating \(f\in k(X')\), anti-invariant under the involution in the double case.
* The Artin–Schreier cover \(t^3-t=f\) is connected and étale over \(X'\). The form \(h=df/f\) is regular and
  \[
                 \operatorname{div}h\equiv (f)_\infty/3\pmod3 .
  \]

The choices give cyclic and non-Galois cubics respectively. The trace \(h\) descends to \(X\), so \(X\) has positive three-rank. **The cyclic character over \(X'\) annihilates \(h\)** under Serre duality, using the Artin–Schreier inclusion in \(H^1(X',\mathcal O)\). In particular \(X'\) has three-rank at least two. If \(X\) itself has no Tango class, the connectedness test is automatic.

A Tango class of orbit size divisible by three on any Galois level yields a moving triple on an intermediate cyclic cubic, allowing a new base in the tower. If \(X\) has three-rank at most one, every Tango class on a level with three-group monodromy descends to \(X\). When \(3\nmid(g(X)-1)\), all orbit sizes are divisible by three and no such level has a Tango class.

These tests apply to the \(X\)-leg of any common finite étale cover with a Tango curve. They do not supply a second leg.

[Proof](../../Proofs/tango/tango_triples_in_characteristic_three_give_artin_schreier_coordinates.md#triple-construction)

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

These tests identify the actual covers up to isomorphism over \(X\). In the cyclic case the base is ordinary and the character line is the annihilator of \(h\) on the Cartier-fixed space. Thus the number of cyclic cubics carrying a class is the number of **lines** of \(h\)'s passing the test. Each such cubic has [six classes](six_tango_classes_on_a_quadric_and_a_cubic_in_characteristic_three.md#cyclic-cubics-over-genus-two). For each quadratic resolvent at most one non-Galois cubic exists. Count that resolvent once if any \(h\) passes.

[Proof](../../Proofs/tango/tango_triples_in_characteristic_three_give_artin_schreier_coordinates.md#genus-two)
