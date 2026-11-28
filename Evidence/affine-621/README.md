# Degree-621 calculation

The [proof](../../Proofs/jacobians/hyperplane_quotients_detect_isogeny_factors_in_affine_actions.md#exclusion-of-the-degree-621-source) uses a 369-dimensional normalized Frobenius matrix. The saved logs are outputs from the original computation. The matrix itself was removed during cleanup. From the repository root, use SageMath to generate it outside the workspace.

```sh
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
run_dir=$(mktemp -d)
rows="$run_dir/frobenius_pi20.jsonl"
sage -python scripts/arithmetic/affine_roquette_rank_one_frobenius.py \
  --affine --quartic --weight-cutoff 250 --precision 160 \
  --output-precision 20 --rows 369 --save "$rows"
sage -python scripts/arithmetic/affine_roquette_residual_pencil.py "$rows"
sage -python scripts/arithmetic/affine_roquette_residual_pencil.py "$rows" \
  --orders 1 2 3 4 -4 6 12
```

The generator appends rows. To resume, use the first missing row as `--start-row` and give the number of rows remaining as `--rows`. Each row must pass the absolute precision check.

Compare the determinant calculation with [the original output](residual_pencil_pi20.log). The expected Gauss valuation is −62, the residual zero multiplicity is 124, and the order list after the monic divisibility tests is (1,2,3,4,6,12). In the local pencil output, the expected corank bound is one at order 2 and zero at every other specified root. The `4` and `-4` arguments test the two fourth roots separately. See the [order-two and other tame tests](tame_root_pencils_pi16.log) and [fourth-root tests](fourth_root_pencils_pi20.log).

The command above uses one matrix at precision 20 for all tests. The archived run used matrices at several precisions. The full command sequence has not been replayed since the cleanup.
