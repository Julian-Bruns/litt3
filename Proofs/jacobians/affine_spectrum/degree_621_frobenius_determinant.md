# The normalized determinant on the degree-621 affine source

Let \(A\) be the rank-one Frobenius matrix in the [hyperplane quotient calculation](../hyperplane_quotients_detect_isogeny_factors_in_affine_actions.md#certified-middle-slopes-and-residual-orders-at-degree-621). Then the Gauss valuation of \(\det(TI-A)\) is \(-62\), and its primitive reduction modulo five is \(T^{124}(T+1)(T^{12}-1)^{10}\). The only normalized root of unity is the inherited simple root \(-1\).

## Construction and finite calculation

Use the [rank-one reduction](../rank_one_frobenius_reduction_for_simple_pole_sums.md) and its quartic grading. With weight cutoff 250 and input precision 160 the [generator](affine_roquette_rank_one_frobenius.py) computes 369 rows, each at absolute precision at least \(\pi^{20}\). The normalization gives rational precision at least \(5^4\). The comparison at degree 21 gives traces of powers 2, 4, 6 equal to \(-3,65,309\) at the working precision. The [rational projection](affine_roquette_rational_frobenius.py) and [ramified polynomial arithmetic](ramified_modular_polynomials.py) specify the integral frames and divisions.

The [polynomial elimination](affine_roquette_residual_pencil.py) strips successive constant pivot blocks of ranks 2, 11, 46. This accounts for 1,033 powers of five. The residual linear pencil on 310 coordinates has ten independent constant kernel vectors and twelve independent vectors of degree at most one over the rational function field. The exact representative has Gauss valuation 1,045. The [truncated determinant criterion](../gauss_determinants_from_truncated_frobenius_pencils.md) now certifies three digits of the primitive determinant, and normalization subtracts \(3\cdot369\) from its valuation.

In the unit part the nonzero coefficients modulo five in degrees \(0,1,60,61,120,121\) are \(1,1,3,3,1,1\). Remove the inherited \(T+1\). Monic division modulo 125 rules out orders 5, 10, 15, 20, 30, 60. At each remaining candidate evaluate the local pencil and divide the complementary block only while the precision allows it. The certified corank is zero at orders 1, 3, 6 and 12 and at both fourth roots. At order 2 the corank is at most one. Semisimplicity and the inherited root finish the calculation.

From this proof directory, use a new output path for each matrix. SageMath 10.9 suffices.

```sh
rows=$(mktemp)
sage -python affine_roquette_rank_one_frobenius.py --affine --quartic \
    --weight-cutoff 250 --precision 160 --output-precision 20 --rows 369 --save "$rows"
sage -python affine_roquette_residual_pencil.py "$rows" --max-specializations 0
sage -python affine_roquette_residual_pencil.py "$rows" --orders 1 2 3 4 -4 6 12
```

The independent [finite-field trace calculation](affine_roquette_residual_frobenius_traces.py) and [tame lift](affine_roquette_tame_lift.py) compute the initial power sums and critical-value factorization appearing in the hyperplane argument.
