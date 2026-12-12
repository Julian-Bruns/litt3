# Quadratic traces and character orders at a marked Roquette point

Fix the [single marked point](one_marked_roquette_fibre_and_the_monodromy_of_the_ordinate.md) with \(dy=\alpha\) descending, \(p\ge5\), \(q=p^a\). Write \(Y'\) for the ordinate cover. Choose **any** \(Y'\to Y_0\to Y\) of top degree \(d_0\). There is no bound on either degree and no restriction on the abscissa layer.

## 1. Two traces

Take \(t\) at the mark with \(\alpha=d(-t^{q-2}/2)\), \(u=t^{-1}\). At a point over the mark write \(S\) for the sum of phases of the \(d_0\) sheets, counted with multiplicity. On \(Y_0\) one has
\[
 H=\operatorname{Tr} y=S u^q-d_0 u^{2-q}/2+O(u^{-q}),\qquad
 F=-\operatorname{Tr}(y^2)=-S^q u^{2q}+S u^2+O(1).
\]
Here \(F=2e_2-H^2\), and if \(p\mid d_0\) then \(H=h_1^p\).

## 2. A product with a \(p\)-group

Suppose the Galois closure of \(Y_0/Y\) has group \(A\times U\), where \(A\) is abelian of order prime to \(p\) and \(U\) is any \(p\)-group. Pull \(S,H,F\) to that closure. Use additive notation for characters. Put \(v_\chi=\sum_{g\in A}\chi(g)g^* S\), a vector on the full marked fibre. For a nontrivial \(\chi\) let \(r_\chi\) be the largest length of a product of differences \((\sigma-1)\) with \(\sigma\in U\) that does not annihilate \(v_\chi\), or \(-1\) if \(v_\chi=0\). Let \(T\) consist of those \(\chi\) with \(r_\chi\ge0\).

On the \(A\)-cover one obtains eigenfunctions regular away from the marks, indexed by inverse eigencharacter as in the sum above.

* Each \(\chi\in T\) gives \(H_{\chi/p}\) of pole order \(q/p\) in character \(\chi/p\).
* It also gives \(\Phi_\chi\) of pole order two, with no \(u\) term, if \(r_\chi>r_{\chi/q}\), or if \(r_\chi=r_{\chi/q}\) and \(\chi\in T+T\).

## 3. Excluded orders

No character in \(T\) has order dividing \(q-2\). For another test put \(f=\operatorname{ord}_{q-2}(p)\). For \(n>1\) prime to \(p\) set
\[
 O=\langle p^f\rangle,\qquad J=\langle p^f,q\rangle
       \quad\text{in }(\mathbf Z/n)^\times .
\]
Then **order \(n\) is absent** if \(1\in J+J\) and there are \(i,j\ge0\) with
\[
       2i+(q/p)j=q-2,\qquad 0\in iO+j(p^{-1}O).
\]
Here coefficients outside parentheses denote repeated sumsets, allowing repetitions.

At \(q=125\) this excludes order 21 and **all positive powers** of
\[
                    3,7,17,19,23,29,37,41,43,47.
\]
If all nontrivial character orders of \(A\) are excluded, then \(S\) is constant. Thus \(p\mid d_0\) forces all block sums to vanish. In characteristic five this rules out \(d_0=5\) by [five-sheet cancellation](block_traces_and_translation_layers_over_marked_roquette_fibres.md). Taking \(Y_0=Y'\) instead forces **the ordinate itself to descend**. These conclusions allow repeated phases.

## 4. With distinct phases

At \(q=125\) assume the [distinct-phase hypothesis](zero_sums_with_multiplicities_and_disjoint_blocks_of_roquette_phases.md). With \(d_0=10\) the vanishing conclusion above is impossible. With \(d_0=5\) and arbitrary \(U\), the additional groups \(A=C_4,C_2^2,C_4\times C_2,C_2^3\) are excluded. So is \(A=B\times C_2\) whenever all nontrivial orders in \(\widehat B\) are excluded by Part 3.

[Proof](../../Proofs/quotient_geometry/quadratic_traces_and_character_orders_over_a_marked_roquette_point.md)
