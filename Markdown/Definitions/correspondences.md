# Common covers and their operations

ID: `correspondences`. Uses [base conventions](base_conventions.md).

A *common cover* is a diagram X <-f- Z -g-> Y where both maps are covers
(connected finite étale covers of smooth projective connected curves). A
*twin cover* of X is a common cover X <-f- Z -g-> X of X with itself. A
*joint image* is the reduced integral image Gamma⊂X×Y. The common cover
is *jointly minimal* when Z is the normalization of Gamma; on fields,
k(Z)=f^*k(X)g^*k(Y).

The common cover has a *core* when

    trdeg_k(f^*k(X) ∩ g^*k(Y))=1 inside k(Z).

It is *coreless* when the intersection is k. These terms refer to the
actual embeddings supplied by the two maps, not abstract isomorphism
classes of their fields. A positive-genus core is stronger than a core.

A *source refinement* replaces Z by a cover W→Z, leaving the two
composites to X,Y. It does not change the joint image. To *compose*
common covers X←Z→Y and Y←T→V, take connected components of Z×_Y T and
then normalize their outer joint images. Composition can create
genuinely new images. Transposition exchanges the two endpoint maps.

A *clump* is a nonempty finite subset S⊂Z(k) saturated under both fiber
relations: f^(-1)f(S)=S=g^(-1)g(S). Regarding finite subsets as reduced
divisors, this is the equality of the two pullbacks of the endpoint
markings. A marking is not automatically supplied by an arbitrary common
cover.

A *finite common-cover groupoid* uses distinct normalized joint images
as arrows, with source/target the two covers and composition obtained
from outer joint images. Its existence from a finite composition-closed
list is a theorem, not part of this definition.

An approximate cover (not unramified) of smooth projective curves is
*genuinely ramified* if it factors through no nontrivial cover of its
target. The equivalence with surjectivity on étale fundamental groups,
and the Galois inertia criterion, are proved/cited in
`inertia_generated_core_preserving_refinement`. This term does not mean
merely that some point is ramified.
