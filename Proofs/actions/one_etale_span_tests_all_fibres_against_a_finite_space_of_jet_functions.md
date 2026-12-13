# Proof by maximizing a rank and then removing the bad fibres

[Statement](../../Theorems/actions/one_etale_span_tests_all_fibres_against_a_finite_space_of_jet_functions.md). A connected finite étale span induces a span on the frame spaces by base change on either side. A word of spans below means the **full** iterated fibre product, with its two outer maps.

## A supply of connected products

Use the [Bolza Hecke spans](../partners/bolza_is_the_residue_level_at_two_and_three_for_discriminant_six.md) at an infinite sequence of primes \(\ell\equiv2\bmod5\). Choose each new prime larger than all previous ones plus one and congruent to two modulo each of them, by Dirichlet's theorem. Thus each prime is absent from the closure orders of all the other spans. We may omit any finite set in advance. Use either orientation, and allow arbitrary automorphisms on the two ends of a step.

Any word with distinct primes is connected, even on starting with a connected finite étale cover of \(B\) whose normal closure order misses the selected primes. Indeed as one appends a step, the order of the normal closure of the previous product over the current endpoint still misses the new prime. This follows by base change and the tower rule, since normal closures of towers are obtained using the lower normal closure and composita of conjugates of the upper one. Hence the connectedness assertion of the Hecke result applies. This works in either direction.

## Moving the input of a test

For one such prime let \(a,b:H\to B\) be the two legs. Join any two values under \(b\) above the same value of \(a\), using all components of \(H\times_{a,B,a}H\) with the two maps to \(B\) given by \(b\). Include all conjugates of these spans by \(\operatorname{Aut}(B)\). There is no nonempty invariant finite subset of \(B\). Indeed invariance under the initial family would make its inverse image by \(b\) a full inverse image by \(a\), forcing the unique four-point set \(S\). A conjugate forces the disjoint translate.

The same family has dense orbits on every \(P_n(B)\). To see this, first adjoin the automorphisms themselves as edges. Translation \(x\mapsto x+1\) at infinity has first nonlinear term of degree three with nonzero coefficient, using a parameter \(z\) with \(x=z^{-2}\). Apply [jet density](jet_density_for_clumpless_etale_correspondences.md). Since the original family is closed under conjugation, the enlarged orbit is a union of finitely many translates of the original orbit. Irreducibility gives density already for the original family.

## One direction on Bolza

Write \(P=P_n(B)\). Enlarge the test space \(V\) on the right to be invariant under right changes of parameter. This costs only finitely many dimensions, since a regular function under the algebraic action has a finite expansion in functions of the group variable, by the coaction into \(H^0(P,\mathcal O)\otimes k[G_n]\).

For a word \(W\) from \(B\) to \(B\), take at each input jet the span in \(V^\vee\) of the output evaluations. Its generic dimension is the rank of the evaluation map into the finite locally free pushforward along the input projection. On the locus of maximal rank it gives a regular map to a Grassmannian. Choose a word maximizing the generic rank, allowing the empty word. Denote its rational Grassmannian map by \(R\).

Prepend a step at a fresh prime, with either leg changed by any automorphism. The new output space at a general input is the sum of the old spaces at all intermediate jets. Each summand has the previous generic dimension and their sum cannot have larger generic dimension by maximality and connectedness. Therefore \(R\) agrees generically along every span in the preceding family for that prime.

This forces \(R\) constant. Indeed the equality extends wherever both sides are defined. More precisely the maximal regularity locus of the rational map is invariant, since regularity of a rational map to a projective variety can be checked after an étale lift at a point. One can see this by descending the map on an étale neighbourhood, where the two descent pullbacks agree on a dense open and hence everywhere by separatedness. Thus a dense orbit through a point of this locus has constant image. The constant subspace must be \(V^\vee\), because the output projection is dominant and no nonzero member of \(V\) vanishes generically.

The bad jets where the rank drops form a closed set invariant under changes of parameter, hence the inverse image of a finite set \(F\subset B\). Prepend another fresh step \(a,b\). A new bad point \(x\) must have \(a^{-1}(x)\subseteq b^{-1}(F)\). Equal degrees bound the number of new bad points by \(|F|\). If equality holds with \(F\ne\varnothing\), we have a clump with output \(F\). Choose the output automorphism to preclude this using the disjoint translates. The bad set strictly shrinks until it is empty.

## Both directions and arbitrary endpoints

For Bolza use two disjoint infinite subsequences. Obtain one word testing the right space and another testing the left space in reverse. Concatenate in that order of targets, with the word testing the right space last. The full product is connected and retains both tests since all lifts at the joining point occur.

Fix bridges \(X\leftarrow A\to B,\ Y\leftarrow E\to B\), and exclude all primes of the normal closures over \(B\). On \(P_n(E)\) pull each right test function back from \(P_n(Y)\) and take its norm to \(P_n(B)\). These norms lie in a finite-dimensional space, since they are values of a homogeneous polynomial map on the test space with coefficients in the ring of regular functions. The norm of any nonzero member is nonzero by integrality and dominance. Use the analogous space from \(A\) on the left.

Take a two-sided word \(W\) for these norm spaces. The products \(A\times_B W\) and \(W\times_B E\) are connected, so any connected component of \(A\times_B W\times_B E\) surjects onto each of them. Starting from a jet of \(X\), lift to \(A\) and take any nonzero right test. Some output of \(W\) has nonzero norm. Every further lift to \(E\) therefore works, including one on the selected component. This proves the assertion in both directions. On passing to the joint normalization the two maps stay étale and the set of output jets remains the same.

Finally \(P_1(Y)\) is the punctured tangent bundle, the punctured cone for the ample canonical line. Higher frame spaces are affine over it, hence quasi-affine. Pluricanonical forms give regular functions by evaluating on the first tangent vector. Taking sufficiently many independent forms forces the claimed number of distinct points since evaluations at the same point in a fixed weight are proportional. For a closed forbidden subset of the product of two frame spaces take affine embeddings as locally closed sets. Finitely many polynomial equations cut it out relatively, and the coefficients in the input variables span a finite-dimensional test space on the output. At each input at least one specialized equation is nonzero, as required.
