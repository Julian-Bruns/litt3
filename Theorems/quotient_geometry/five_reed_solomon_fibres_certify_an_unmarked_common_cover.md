# Five Reed–Solomon fibres certify an unmarked common cover

Let \(m\ge1\).

Over the algebraic closure of a finite field, two smooth projective curves \(X,Y\) of genera at least two have a common finite étale source of genus \(m+1\) **if and only if the following finite-field code exists**. The tables are arbitrary input matrices. No source curve, function field, irreducibility assertion or monodromy group is part of the input.

Encode each endpoint by the quadratic relations of its tricanonical evaluation code. These are the kernel of pairwise coordinatewise multiplication on a basis, sampled at more than twice the tricanonical degree on the endpoint. All fields and linear maps may be extended.

Use \(D=6m\) rows of weights \(0,1,2\), with multiplicities \(1,5m-2,m+1\). Choose five distinct scalars \(t_j\) and an invertible \(D\)-by-\(D\) table at each, with first row one. Write \(e_i\) for its rows.

* In each table expand the coordinatewise product \(e_i e_l\) in the row basis for each weight-one \(i\) and every \(l\). Across the five tables, each coefficient at row \(k\) must be evaluations of a single polynomial of degree at most \(1+w_l-w_k\); a negative bound requires zero. The constant weight-two coefficients of products of two weight-one rows must together span all \(m+1\) weight-two directions.
* Write \(R_s\) for the code spanned across all blocks by \(t^b e_i\), \(0\le b\le s-w_i\). For **each** endpoint inject its tricanonical section space into the same \(R_1\), writing \(U\) for its image. Require its quadratic relations to vanish coordinatewise and \(U*R_2=R_3\), where the star denotes the span of coordinatewise products.
* At the first fibre every endpoint column and its derivative column must be independent. The derivatives are computed from the same five tables by polynomial interpolation, as in the proof. This tests separability on every potential component.

There are \(30m\) sampled coordinates; the five tables have \(180m^2\) entries altogether. The number of tables and the interpolation degrees are independent of the cover degree. For a fixed first endpoint one may fix its tricanonical pencil and the five regular fibres once and replicate each first-endpoint column equally often, with free sheet order inside its fibre. The unknown size \(m\) is unbounded.

[Reconstruction and converse](../../Proofs/quotient_geometry/five_reed_solomon_fibres_certify_an_unmarked_common_cover.md).
