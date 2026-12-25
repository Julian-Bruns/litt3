# Normalizing the images of paths

For each connected path component its map to the normalization of its joint image is finite étale, as are both projections from that normalization. Indeed each composite projection is finite étale, so all intermediate ramification indices are one. Thus passing to a normalized image loses no pointwise arrows or formal germs. Paths of normalized images lift to paths of the original common covers by finite étale base change.

## Finiteness tests

An invariant nonconstant function puts every image in a single finite fibre product over the line. Conversely, if infinitely many points have orbit size at most \(m\), more than \(m\) joint images are impossible. Choose \(m+1\) of them. Outside finitely many projections of pairwise intersections, they already give \(m+1\) different outputs.

At a fixed \(P\), arrows in the disjoint union of normalized images over \(P\) correspond bijectively to the germs of paths out of \(P\). Indeed the completed branch is the graph of that germ since the first leg is étale. Equal graphs give the same integral image and the same branch of its normalization. Germs ending at a given reachable point form a torsor under the return group by reversal and composition. This gives the degree formula, including the implication from finite orbit and finite return group to finitely many images. Finitely many images in turn bound every orbit.

## The quotient

Assume finiteness. On each connected component of composable arrows the outside pair maps dominantly to one of the images. It factors [uniquely through its normalization](https://stacks.math.columbia.edu/tag/035E), even where branches meet. This defines composition. On each component of composable triples both parenthesizations have the same outer pair and hence coincide. Transposition and the diagonal give the inverse and unit in the same way.

The [groupoid quotient](https://stacks.math.columbia.edu/tag/06FI) has the claimed atlas and self-relation by base change. The finite anchor \(R\to C\times C\) gives finite diagonal, and properness follows by the proper surjective atlas since images of closed sets can be tested after pulling back to it. Smoothness and dimension follow étale locally. The germ calculation gives effectivity and only the diagonal has generic stabilizer. Any nonconstant rational function on the coarse curve now pulls back to an invariant, proving the remaining implication. The construction on a disjoint union is componentwise.

For a subrelation \(H=C\times_{\mathcal T}C\), normalization uniqueness makes the inclusion compatible with composition and forces the arrow map in any factorization. Descent gives \([C/H]\to[C/R]\) uniquely up to unique 2-isomorphism. After base change by \(C\) it is the quotient of arrows of \(R\) with fixed target by precomposition with \(H\). This free action gives a finite étale scheme, as seen étale locally on finite sets.

For a hyperbolic connected atlas, \(\pi_1(\mathcal S)\) contains the finitely generated open subgroup \(\pi_1(C)\). Thus there are finitely many connected covers of the atlas degree. The stabilizer of its isomorphism class in \(\operatorname{Aut}(\mathcal S)\) lifts to \(C\), so is a quotient of a subgroup of the finite \(\operatorname{Aut}(C)\). Uniqueness for a given lift follows from the same arrow argument.
