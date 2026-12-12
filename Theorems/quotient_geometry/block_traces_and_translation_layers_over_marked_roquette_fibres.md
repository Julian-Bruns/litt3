# Block traces and translation layers over marked Roquette fibres

Use a matched span and the notation \(Y,Y',W_0,V,\alpha,D\) of the [full-fibre test](the_full_fibre_of_roquette_phases_and_a_linear_descent_test.md), with \(p\ge5\) and \(dy=\alpha\) descending. Apply the following over **any** intermediate field \(k(Y)\subset k(Y_0)\subset k(Y')\). Write \(D_0\) for the pulled-back marks, \(l=[Y':Y_0]\), \(v=|V|\). For each point of \(D_0\) let \(T\) denote the sum of phases of the \(l\) sheets there, counted with multiplicity. Write \(E\subset D_0\) for its support.

## Reading the translation layer

Let \(L_V(t)=\prod_{a\in V}(t-a)\). The traces
\[
  H=\operatorname{Tr}_{Y'/Y_0} y,\qquad
  B=\operatorname{Tr}_{Y'/Y_0} L_V(x)
\]
have expansions \(H=T u^q-lu^{2-q}/2+O(t^q)\), \(B=L_V(Tu^2)+O(1)\). Their pole divisors are \(qE,2vE\).

* If \(p\mid l\), then \(H=h^p\). If the nonzero \(T\)'s have common \((q-2)\)-nd power, \(H\) is even a \(q\)-th power, \(p\mid |E|\) and \(|E|\ge p|D_0-E|\) when \(E\ne0\).
* If \(p\nmid l\) and the nonzero \(T\)'s have common \((q-2)\)-nd power \(c\), then \(E=D_0\) gives a translation replacement over \(Y_0\) of degree dividing \(v\). When \(lc\ne1\) there is a function of pole divisor \(2E\) on \(Y_0\). In this case \(|E|=1\) requires \(|D_0|=1\).

Two or four phases never sum to zero. Three sum to zero precisely on a coset of the cube roots of unity.

## Five sheets

For \(p=l=5\), \(E\ne0\), even with repeated phases. A block outside \(E\) has all five phases equal. When \(v=1\) use the [five-sheet theorem](five_phases_force_roquette_ordinate_descent.md) for the small-support restrictions.

If \(D\) is a single point and \(Y_0/Y\) is quadratic, both \(h\) and \(B\) after subtracting a constant from \(B\) are anti-invariant, of pole divisors \((q/5)D_0\) and \(2vD_0\). For the nontrivial character line \(\eta\) on \(Y\), both \(\eta((q/5)D)\) and \(\eta(2vD)\) therefore have a section. In particular \(\operatorname{gon}(Y)\le\min(2q/5,4v)\) and the witnessing functions have even zero divisors.

[Proof](../../Proofs/quotient_geometry/block_traces_and_translation_layers_over_marked_roquette_fibres.md)
