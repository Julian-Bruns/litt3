# Zero orders of Cartier-fixed differentials on large étale levels

Let \(X\) be a smooth projective connected hyperbolic curve over an algebraically closed field of characteristic \(p>0\). For every sufficiently large prime \(\ell\ne p\), one can choose a cyclic étale cover \(Y\to X\) of degree \(\ell\) with ordinary Prym as follows.

Choose a uniformly random nonzero regular Cartier-fixed form \(\eta\) on \(Y\). For fixed \(m\ge1\) put \(t=m-\lfloor m/p\rfloor\). Then
\[
          \mathbb E\#\{P\in Y:\operatorname{ord}_P\eta\ge m\}
                        =O_{X,m}\big(\ell^{(3-t)/2}\big).
\]
For simultaneous conditions on a fixed number of forms at translates \(\sigma P\) by deck transformations, replace \(t\) by the **sum** of the corresponding \(t\)'s. At each translate one may test independent prime-field combinations of a uniformly chosen independent tuple. **The same form may be tested repeatedly at distinct translates.** The constants are uniform in the translates.

In particular one can find, on the same level, a prime-field space of **any fixed dimension** in which every nonzero form has these bounds.

| Characteristic | Orders at zeros | Number above the smallest order | Number at the largest order |
|---|---|---|---|
| \(2\) | \(2,4,6\) | \(O_X(\sqrt\ell)\) | \(O_X(1)\) |
| \(3\) | \(1,3,4\) | \(O_X(\sqrt\ell)\) | \(O_X(1)\) |
| \(p\ge5\) | \(1,2,3\) | \(O_X(\sqrt\ell)\) | \(O_X(1)\) |

The constants in the table can also depend on the dimension. Four general choices over the prime field have no common zero with probability tending to one. The bound for a pair allows common zeros. A [different construction](a_cartier_fixed_form_has_a_basepoint_free_cartier_fixed_companion_on_an_etale_level.md) gives a pair without common zeros.

## Simultaneous vanishing in growing spaces

Let \(A\) be a prescribed set of deck transformations and choose a uniform \(d\)-dimensional prime-field space \(V_0\) of fixed forms. If \(|A|p^d=o(\ell^{1/8})\), then with probability tending to one **at every point** \(P\)
\[
 \sum_{\sigma\in A}\ \sum_{\substack{m\ge1\\p\nmid m}}
 \dim_{\mathbf F_p}\{\eta\in V_0:\operatorname{ord}_{\sigma P}\eta\ge m\}
 \ \le 3.
\]
In particular a single form can be chosen with at most three zeros among the translates of each point, counting an order \(m\) with weight \(m-\lfloor m/p\rfloor\).

## Counting lemma

On any such curve \(Y\), assume the \(k\)-span of the fixed forms maps onto jets of length \(N\) at every point. For \(m\le N\) set
\[
 I=\{i p^j: 1\le i\le m,\ p\nmid i,\ j\ge0,\ i p^j\le N\},
                  \qquad R=|I|,\quad L=(2g_Y-2)\sum_{a\in I}a .
\]
The expected number above is at most \((p+1)L/(p^R-1)\). For orders \(m_i\) at translates as above use the sums of the respective \(R,L\) and assume jet surjectivity of length \(N\) simultaneously at the distinct translates. For this bound take the combinations to span the tuple coordinates and sample the tuple uniformly except for the all-zero tuple.

[Proof](../../Proofs/involutions/zero_orders_of_cartier_fixed_differentials_on_large_etale_levels.md)
