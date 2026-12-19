# Solvable étale maps between hyperelliptic curves

Work over an algebraically closed field of characteristic different from two. Let \(X\) be hyperelliptic of genus at least two with branch set \(S\) on a line \(L\). Consider connected finite étale maps \(Y\to X\) with \(Y\) hyperelliptic.

Every intermediate curve is hyperelliptic. For **solvable geometric monodromy**, the possible nontrivial indecomposable steps have degrees
\[
             \boxed{\text{prime},\quad 4,\quad 9,\quad 16}.
\]
The following constructions give exactly these steps. Each is a map between lines with indices only one and two, branched inside \(S\). Normalize its pullback to \(X\). For the next step retain precisely the **unramified** preimages of \(S\) as the new branch set. One can compose arbitrarily many steps with changing degrees.

More generally, an indecomposable step of degree prime to six whose monodromy has a nontrivial abelian normal subgroup necessarily has **prime degree** and is of the odd-prime type below. The complement need not be assumed solvable.

## Primes and quartics

* **Two.** Branch at any two marks.
* **Odd prime \(\ell\).** Choose four marks, form their elliptic double \(E\), take a connected étale isogeny \(E'\to E\) of degree \(\ell\), and pass to the lines modulo negation. There are \(\ell+1\) choices per set of four if \(\ell\) is invertible, one in characteristic \(\ell\) for ordinary \(E\), and none there for supersingular \(E\).
* **Four.** Use an \(S_4\)-quartic with six simple branch values, or four simple values and one further value of type \((2,2)\). All values are distinct marks. Its cubic resolvent comes from a nontrivial cyclic étale triple of the double branched at the simple values, modulo inversion. For each such resolvent there are three quartics. Choose a connected double of the resolvent curve, étale in the six-value case, branched at two of the three points above the further value otherwise.

## Nine and sixteen

Take a double \(D\to L\) branched at two marks, with involution \(\sigma\). Take a map of lines \(A\to D\) as below. Normalize \(A\times_D A^\sigma\) and quotient by exchange over \(\sigma\). The quotient is a line mapping to \(L\) in degree \((\deg(A/D))^2\). In the table, “both” and “one” refer to lifts to \(D\) of further distinct marks. The indicated branch values are simple unless specified.

| Degree | \(A\to D\) | Branch data on \(D\) |
|---|---|---|
| 9 | cubic | Both over one mark, one over each of two others |
| 16 | \(S_4\)-quartic | As for nine, plus type \((2,2)\) at the unused lift of one of the two others |
| 16 | \(S_4\)-quartic | Both over each of three marks. Require that the cubic resolvent and its conjugate by \(\sigma\) be nonisomorphic over \(D\) |

All constructions use only the indicated branch data and covers in the preceding list.

**Degree nine in characteristic three.** Choose five marks, distinguish one \(c\), and partition the other four into two unordered pairs. Use either pair for the double and use both lifts of \(c\). There are exactly **two** maps up to isomorphism over \(X\) for these data, except that there is **one** if the projective involution exchanging the two entries of each pair fixes \(c\). Different data give different maps. In particular every genus-two base has between 90 and 180 such primitive maps.

## Testing the distinct maximum

In characteristic three, on a chain of these steps stop at the first curve of genus one modulo three. If the starting genus was different, the last step has degree three or nine. The [Cartier divisor](a_cartier_divisor_for_fixed_forms_on_etale_levels_and_all_hyperelliptic_sources.md) there decides attainment of the [distinct maximum](multiple_zeros_of_cartier_fixed_differentials_escaping_finite_sets.md) above it on **any** hyperelliptic étale level. At most one further double is needed for a positive answer.

This leaves unbounded initial chains of degree prime to three, nonsolvable monodromy and nonhyperelliptic sources open.

[Proof](../../Proofs/tango/solvable_etale_maps_between_hyperelliptic_curves_by_prime_quartic_nine_and_sixteen_steps.md)
