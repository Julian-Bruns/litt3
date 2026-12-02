# Proof by exact forms and tame inertia weights

The Jacobian map \(h_*\) vanishes on the complementary abelian subvariety, so \(h_*(1-e)=0\) in the \(p\)-local endomorphism category. Pullback on invariant forms gives \(h^*H^0(Y,\Omega_Y^1)\subset e^*H^0(C,\Omega_C^1)\). The coefficients of the idempotent are \(p\)-integral, which allows this action on forms in characteristic \(p\). Cartier commutes with the pullback of differentials through the separable map \(h\), so the pulled-back forms lie in \(V\). An étale local ring map identifies the jet spaces after completion at geometric points. The rank inequality follows. On \(B\), Cartier kills both \(dx/y\) and \(x\,dx/y\). Its canonical system is the hyperelliptic pencil and has vanishing sequence \(0,1\) off the ramification divisor and \(0,2\) on it.

## Exact character jets in the harmonic fields

Use the [Kummer coordinates and supersingular character table](central_harmonic_sources_excluded_by_mixed_deck_differences.md). The sum of the supersingular character idempotents is in \(\mathbf Z_{(5)}[G]\). Indeed, the set of supersingular characters is Galois-stable, so its idempotent coefficients are rational algebraic integers divided by the tame group order. The complementary part has no supersingular isogeny factor by the dimension-one and dimension-two Frobenius tests in that computation. These facts apply on each intermediate field using its quotient deck group.

For a character \(\chi=(k,j,l)\), let \(b=(b_1,b_2,b_3)\) be the residues in \([0,62]\) of \((-k,k+j,k+l)\). Set \(F=(u,u-1,2u-1)\) and \(\epsilon_i=1\) for \(b_i>0\), zero otherwise. Multiplying \(x^kv^jw^l\) by a rational function gives a generator \(Y_\chi\) with \(Y_\chi^{63}=\prod_i F_i^{b_i}\). The regular forms of this character are
\[
\omega_{\chi,P}=Y_\chi\frac{P(u)}{\prod_i F_i^{\epsilon_i}}\,du,\qquad
\deg P\le d=\sum_i\epsilon_i-1-\left\lceil\frac{1+\sum_i b_i}{63}\right\rceil .
\]
At each finite mark \(u_i\), the order is \(b_i+62-63\epsilon_i+63\,\operatorname{ord}_{u_i}P\). Away from the marks the polynomial condition is exactly regularity. At infinity the order is \(63(\sum_i\epsilon_i-1-\deg P)-\sum_i b_i-1\), giving the degree bound. These formulas are on each intermediate field with full inertia and \(d\le1\).

Cartier sends \(\chi\) to \(\chi'=38\chi\) since \(5\cdot38\equiv1\bmod63\). Distinct characters have distinct images under this permutation, so the kernel is the sum of the character kernels. Write \(b'_i=38b_i\bmod63\) in \([0,62]\). Substituting
\[
Y_\chi=Y_{\chi'}^5\prod_i F_i^{-\lfloor 5b'_i/63\rfloor}
\]
and multiplying the differential by \((\prod_i F_i)^5\) reduces the zero condition for Cartier to the vanishing of every coefficient of \(u^{5s+4}\) in
\[
P(u)\prod_i F_i^{5-\lfloor5b'_i/63\rfloor-\epsilon_i}.
\]
The resulting linear equations are over \(\mathbf F_5\), and enumeration of the at most two coefficients gives a spanning set of the kernel over the algebraic closure.

At any point over a mark choose a parameter diagonalizing its inertia group of order \(63\). Every term \(t^i\,dt\) in an eigenform has \(i+1\) in one fixed residue class modulo \(63\). Thus among orders \(0,1,2\) a character can contribute a coefficient in at most one position. Such a coefficient exists exactly when one of the tested eigenforms has that vanishing order. The rank requirements for a Bolza map therefore require order zero and at least one of orders one and two at every mark. All points over a given mark are deck translates, so the four single-point computations suffice. Comparing the resulting masks with the eight order-\(3\) and order-\(7\) inertia masks gives \(63\) failures of both tests, six of the jet test alone, and \(161\) that pass both.

## Full inertia and descent through smaller fields

Let \(M\le(\mathbf Z/63)^3\) be a character subgroup, and let \(C_M\) be the intermediate curve on which its characters are defined. A mark has full inertia on \(C_M\) precisely when its inertia linear form on \(M\) has image \(\mathbf Z/63\). On each primary component this asks for a vector whose evaluation is nonzero modulo the prime. Using the four linear forms above gives \(157\) choices in \((\mathbf Z/9)^3\) and \(85\) in \((\mathbf Z/7)^3\). To enumerate them, lift each subgroup to a lattice containing \(m\mathbf Z^3\) for \(m=9,7\). Its unique column Hermite normal form has columns \((a,0,0),(u,b,0),(v,w,c)\), with \(a,b,c\mid m\), \(0\le u,v<a\), and \(0\le w<b\). Checking containment of each of the three generators of \(m\mathbf Z^3\) and the four local conditions gives the counts.

For each retained \(M\), the maximal cover has the same ramification indices as \(C_M\) over the line. The map from the maximal cover to \(C_M\) is étale, so it and the map to \(O_{63}\) form an actual span. When \(M\) contains \((1,0,0)\), there is also a direct first leg \(C_M\to O_{63}\). This recovers the \(230\) central fields.

Process \(M\) by increasing order. For every cyclic subgroup of prime order in \(\operatorname{Gal}(C_M/\mathbf P^1)\), let \(N\) be its annihilator in \(M\). The subgroup fixes points exactly when it is a prime-order subgroup of the inertia at one of the marks. Otherwise \(C_M\to C_N\) is étale and \(N\) again has full inertia. Retain the subgroup as an operator if it fixes points or if \(C_N\) has already been excluded. In the first case a Bolza map cannot be invariant under it. In the second case invariance would descend the map to an étale Bolza map from \(C_N\), which is already excluded.

For a pair of retained operators, require at least one with a fixed point or require different prime orders. If their two annihilators jointly cover the supersingular support in \(M\), the product of their deck differences annihilates every homomorphism to \(JB\). The [mixed difference lemma](../mixed_deck_differences_force_curve_maps_to_descend.md) then forces invariance under one of the operators. The jet test gives \(7{,}120\) exclusions, and induction using the operator masks gives \(104\) additional exclusions.

## Replay

The scripts are in the sibling directory litt3-computation-data/o63-central-covers-20261202. Generate supersingular_characters.txt with character_input.sage and character_test.cpp as in the [character computation](central_harmonic_sources_excluded_by_mixed_deck_differences.md). Then run cartier_jets.py for the comparison on the central fields and all_full_inertia_fields.py for the full-inertia counts with Python 3. Both scripts check their counts with assertions.

## The cubic test on the first three jets

For an actual étale map from a full-inertia intermediate curve to \(B\), pull its normalized canonical pair back to the maximal source. The projection from the maximal source is étale, so the pair has a nonzero zeroth jet at every point. It is supported in the same supersingular Cartier space used for the jet-rank test, and only in characters belonging to the intermediate field.

At each of the four marks, form the supports \(S_0,S_1,S_2\) by retaining the individual characters with the indicated jet in the preceding calculation. Apply the [local cubic character identity](../../../Theorems/cartier_and_spin/cubic_character_support_forces_bolza_descent.md) to the deck orbit with its transported parameter. One may project characters \((k,j,l)\) to \((j,l)\) for this test, since restriction to the subgroup generated by the \(v,w\) scalings preserves addition and multiplication by five. Replace \(S_0\) by its intersection with the inverse under multiplication by five of \((S_0+S_1+S_1)\cup(S_0+S_0+S_2)\). Repeat to stability. An empty set at any mark forces both zeroth jets to vanish, contradicting étaleness.

After generating the same input, run cubic_jets.py in the same directory. It uses the character bit masks from the earlier census and exact cyclic sums on the two projected coordinates. On the \(6{,}121\) fields left by the two previous tests the cubic iteration excludes \(120\), none among the \(161\) undecided central fields.
