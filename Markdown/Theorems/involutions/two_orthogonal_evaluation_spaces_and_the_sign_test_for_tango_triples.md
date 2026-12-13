# Two orthogonal spaces of principal parts and the local test for triples

Let \(X\) be smooth projective connected of genus \(b+1\ge2\) in characteristic three over an algebraically closed field. Let \(h\) be a nonzero regular Cartier-fixed form, \(D=\operatorname{div}h\), with **arbitrary multiplicities**. At a zero of order \(\ell\) choose a parameter \(z\) with
\[
                     h=d\log x_P,\qquad x_P=1-z^{\ell+1}.
\]
Use the \(2b\)-dimensional space \(J\) of principal parts bounded by \(D\), with perfect pairing \((v,w)=\sum_P\operatorname{Res}_P(vw h)\). For \(\epsilon=\pm1\), let \(L_\epsilon\subset J\) be the vectors of principal parts of the local cube roots
\[
      (u/x_P^\epsilon)^{1/3},\qquad
      u\in H^0(\mathcal O(3D)),\qquad du=\epsilon u h.
\]
These two linear spaces have dimension \(b\) and are each other's orthogonal complements.

## Translation space

Take a regular Cartier-fixed \(w\) on an étale level whose conjugates differ by \(\mathbf F_3\)-multiples of \(h\). The principal parts \(v\) of \(w/h\) at \(D\) are independent of the sheets. Their space consists exactly of solutions
\[
            v^3-v\equiv x_P a^3+x_P^{-1}c^3\pmod{\mathcal O_P}
           \quad(P\in D),\qquad a\in L_+,\quad c\in L_- .
\]
The two vectors are unique for each solution. The pairing on \(J\) restricts to the [perfect prime-field pairing on the translation space](residues_pair_cartier_fixed_forms_modulo_a_line_with_their_etale_lifts.md).

For simple zeros the pairing is the dot product, the intersection \(L_+\cap L_-\) has dimension the \(a\)-number, and the equations reduce to
\[
          v^{[3]}+v\in L_+^{[3]},\qquad
          v^{[3]}-v\in L_-^{[3]} .
\]
Here \([3]\) means cubing the coefficients, so \(L_\pm^{[3]}\) use the leading coefficients of \(u\) itself. On an ordinary curve with simple zeros, \(v^{[3]}=R v\) for the orthogonal involution acting by \(\pm1\) on \(L_\pm^{[3]}\).

## Sign test

For [three exact classes with a common remainder](../tango/tango_pairs_and_five_term_relations_in_characteristic_three.md#every-triple-and-the-first-dependence), require trace \(h\) and permutation by translations over \(X\). The complete test is **\(c=0,\ v\ne0\)** in the equation above. The identity or an étale cyclic cubic suffices. To allow all permutations, one can also test on étale doubles, requiring \(v\) anti-invariant under the involution.

Here are all local choices when \(c=0\). At each zero put \(M=\lfloor(\ell+1)/2\rfloor\) and write \(v=\sum_{j=1}^M v_j z^{-j}\), extending by zero at larger indices.

* Choose the \(v_j\) with \(3\mid j\) freely. For odd \(\ell\) choose \(v_M\in\{0,1,-1\}\).
* For the remaining \(j\) in decreasing order take \(v_j=v_{(j+\ell+1)/3}^3\) for an integral subscript, and zero otherwise. The coefficient of \(z^{-j}\) in \(a\) has cube \(v_j^3-v_{3j}\).
* The common remainder equals the zero orders of \(h\) modulo three with the value **toggled** exactly at the odd zeros where \(v_M\ne0\).

Thus for a Tango triple any zero of order \(4\bmod6\) is forbidden. At orders \(1,3\bmod6\) require respectively a sign and zero for \(v_M\). For simple and triple zeros only, the test is a sign on every simple zero and no principal part at any triple zero, with the vector nonzero and in \(L_+\). In particular **a fixed form with all zeros triple is never a Tango triple trace**, even after arbitrary finite étale pullback.

For a prescribed \(h\) the translation condition tests the indicated lifts only. For existence somewhere on the tower one may use the test at any level, including one where the triple itself is defined.

[Proof](../../Proofs/involutions/two_orthogonal_evaluation_spaces_and_the_sign_test_for_tango_triples.md)
