# Pointed étale words of unbounded generic jet evaluation rank

Let \(X/\overline{\mathbf F}_p\) be smooth projective connected and hyperbolic, initially with \(p\) odd. Fix a point \(P\) and two connected finite étale self-spans, each with a chosen source point over \((P,P)\). Suppose the two return germs pass the [third-jet tests](two_tame_rotations_force_dense_orbits_of_all_jets.md), either as two rotations or as two independent tangent returns.

Use words in the spans, taking **only the connected component through the specified path**. All words are defined over one finite field of definition of the pointed input data.

Given \(n\ge1\) and a finite-dimensional space \(V\) of regular functions on the parametrized jet space \(P_n(X)\), some such word \(X\leftarrow Z\to X\) tests \(V\) in both directions. At every input jet over a **general** point of either endpoint, the evaluations on the output jets are injective on \(V\). Reverses are optional and any desired initial and final words may be prescribed.

More strongly, given \(0<\epsilon<1\), one can require that **less than an \(\epsilon\) fraction** of the outputs annihilate any given nonzero test, simultaneously for all tests in both directions. The exceptions lie in a fixed finite set independent of the word once the generic bound in the proof holds. For a stable enlargement containing the constants of dimension \(r\) and determinant weight \(w\), one can bound the number of exceptions per direction by
\[
                          2(2g_X-2)w/\epsilon^r .
\]
This holds in every characteristic if the chosen pointed generators still give dense jet orbits after every pointed finite étale change of level, using the components through the chosen lifts. In particular there are words over one finite field with arbitrarily many distinct opposite points in a general fibre.

The two rotations can be taken as paths of the [three-mark construction](jet_dense_etale_correspondences_from_three_tame_fibres_in_every_odd_characteristic.md) in every odd characteristic. The [all-fibre result for Bolza](one_etale_span_tests_all_fibres_against_a_finite_space_of_jet_functions.md) has no exceptional points.

[Proof](../../Proofs/actions/pointed_etale_words_of_unbounded_generic_jet_evaluation_rank.md)
