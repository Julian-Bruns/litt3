# Testing imprimitive Tango sextics in genus two in characteristic three

On a smooth projective connected genus-two curve \(X\) over an algebraically closed field of characteristic three, the following are equivalent.

* An imprimitive connected finite étale sextic over \(X\) carries a [Tango class](tango_triples_in_characteristic_three_give_artin_schreier_coordinates.md).
* A sextic with solvable geometric monodromy does.
* At least one of the following tests succeeds, in order from \(X\).

| First step | Test |
|---|---|
| Cyclic cubic | [The cubic and its doubles](tango_classes_on_doubles_of_cyclic_cubics_over_genus_two.md) |
| Non-Galois cubic | [The hyperelliptic binary test](a_cartier_divisor_for_fixed_forms_on_etale_levels_and_all_hyperelliptic_sources.md#binary-test-for-zero-remainder) on the cubic, including the realizing double, or a [mixed double](a_binary_quartic_detects_all_mixed_tango_doubles_of_a_hyperelliptic_genus_four_curve.md) |
| Double | [All cubics over the genus-three double](all_tango_cubics_over_a_hyperelliptic_curve_of_genus_three.md) |

Success gives a **pair** of classes on a level of degree six or twelve and hence the weighted maximum. For the [distinct score](multiple_zeros_of_cartier_fixed_differentials_escaping_finite_sets.md) one must account for repeated zeros. In the last row there are six classes generating the canonical line by their differences on a level of degree \(6,12\) or \(36\). The [resultant count](counting_differences_between_families_of_tango_classes_by_resultants.md) tests all fifteen differences for each such configuration.

## Genus-two search

The [SageMath program](../../Proofs/cartier_and_spin/genus_two_score_search.py) takes one squarefree branch polynomial via `certificates(f)` or a batch of [geometric keys](../quotient_geometry/four_critical_values_classify_genus_two_curves_in_characteristic_three.md). The following fields have different scopes.

* **`imprimitive`** decides the theorem. Even a negative answer leaves primitive sextics and higher levels open.
* **`thirty_sixths`** divided by \(36\) is a lower bound for \(\tau(X)\). A value of \(24\) proves equality to \(2/3\). The older `sixths` rounds down. A submaximal value gives no upper bound. The search also uses fixed forms on the first doubles and higher doubles of hyperelliptic sextics. The `bridge` field gives a common degree to the reference curve from the [sixty genus-two classes](../quotient_geometry/quartic_maps_join_genus_two_classes_in_characteristic_three.md). Saved records are checked again for these covers when read. Other score witnesses alone do not supply a bridge.
* In the examples, `23T` records the lower marking and orbit size, trace type, upper split, hyperellipticity and three counts in thirty-sixths. They refer to the triple, aligned cross pairs and shifted cross pairs, with equal entries when all the cross pairs are conjugate. For a cyclic cubic at the top, both cross fields give the best row. The additional comparisons `32T` and `translate` give the best count out of four on a mixed double and the total out of eight for a pair and its cyclic translate. These run only when the earlier score is submaximal.

**Completed calculation.** Over the four exact degrees the search certified \(\tau=2/3\) for \(21/27,\ 129/351,\ 1\,056/6\,552,\ 7\,892/132\,678\) keys, respectively. All 9,093 positive imprimitive tests were among these 9,098 certificates. The other five came from the extra bridge and four higher doubles. The other 130,510 keys remain undecided by this computation.

Run from the root with `sage -python Proofs/cartier_and_spin/genus_two_score_search.py` and one of the following options.

* `--check` compares to direct enumeration.
* `--out /tmp/zeros.jsonl --degrees 1 2 3` runs or resumes by exact field of moduli, up to absolute Frobenius. Append 4 to include 132,678 more classes. `--ranks` restricts the three-ranks.
* `--add-mixed /tmp/earlier.jsonl --out /tmp/extended.jsonl` adds the mixed and cyclic-cubic double tests to an earlier batch without repeating the other steps. Resume with the same command.
* `--add-cubics /tmp/extended.jsonl --out /tmp/complete.jsonl` completes the imprimitive test and the extra pair comparisons on an earlier mixed batch.
* `--out /tmp/zeros.jsonl --report` summarizes the completed records.

[Proof and verification](../../Proofs/cartier_and_spin/testing_imprimitive_tango_sextics_in_genus_two_in_characteristic_three.md) · [Classification in three-rank zero](imprimitive_degree_six_and_the_first_tango_degree_in_three_rank_zero_genus_two.md)
