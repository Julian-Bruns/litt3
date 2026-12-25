# Proof by comparing the two pullbacks

[Statement](../../Theorems/recognition/recovering_etale_maps_from_the_common_part_of_first_cohomology.md). Ignore the common Tate twist when identifying \(H\) with the rational Tate module of the Jacobian. Every finite separable pullback is injective by trace. Hence replacing \(C\) by \(D\) or making a further source refinement preserves the intersection. It also preserves the product trace, by cyclicity and the degree formula for push-pull.

## Common characters

In \(J_C\) take the identity component, reduced, of the intersection of the images of the two Jacobians. Call this abelian variety \(B\). Its rational Tate module gives exactly \(I\) by exactness up to isogeny. By duality, a common nonzero \(B\) gives a quotient \(J_C\to B^\vee\) factoring through both norm maps up to isogeny. Indeed use the inclusion into each image and invert the isogenies onto those images rationally, then dualize with the canonical polarizations. Clear both denominators at once.

On composing with the Abel map based at a common point one obtains a map from \(C\) to \(B^\vee\) factoring through both curves. Its image generates \(B^\vee\), so its function field is nonconstant and contained in \(k(X)\cap k(Y)\). The Jacobian of the curve of this latter field therefore surjects onto \(B^\vee\). Conversely its cohomology pulls into \(I\) by both maps. Pullback remains injective for any inseparable part by invariance under universal homeomorphisms. This proves the claimed equality, also when the intersection of fields is constant.

## The full trace

Work on \(D\). Let \(W\) be the joint image divisor in \(X\times Y\). The part of its class in \(H(X)\otimes H(Y)\) induces the correspondence \(T=g_*f^*\). Transposition gives the adjoint \(T^t\) for the alternating pairings. Künneth and the cup-product sign give
\[
             W^2=2d_Xd_Y-\operatorname{Tr}(T^t T).
\]
Indeed the two fibre terms pair to \(2d_Xd_Y\). For two mixed tensors \(a\otimes b,c\otimes d\) their pairing is \(-\langle a,c\rangle\langle b,d\rangle\), the negative of the trace pairing of the corresponding maps. By adjunction \(W^2=2(b_D+\delta)-2d_X b_X-2d_Y b_Y\). Divide the trace by \(d_Xd_Y\) and use cyclicity. This gives the identity, and \(b_D\ge\max(d_X b_X,d_Y b_Y)\) gives the upper bound.

For the other inequality put \(P=P_f,\ Q=P_g\) on \(H(D)\), viewed as Rosati-symmetric idempotents in \(\operatorname{End}(J_D)\otimes\mathbf Q\). Let \(R\in\operatorname{End}(J_D)\otimes\mathbf Q\) be the Rosati-orthogonal idempotent onto the abelian subvariety \(B\subset J_D\) with rational Tate module \(I\), obtained from Poincaré complete reducibility by projecting along the connected kernel of \(J_D\to J_D^\vee\to B^\vee\). Since \(B\subset\operatorname{im} f^*,\operatorname{im} g^*\), we have \(PR=R=QR\), and taking Rosati transposes gives \(RP=R=RQ\). Thus \(P-R\) and \(Q-R\) are Rosati-symmetric idempotents, so with \(u=(Q-R)(P-R)\) we have \(u^t u=(P-R)(Q-R)(P-R)\), and cyclicity of trace yields
\[
\operatorname{Tr}(PQ)-\dim I=\operatorname{Tr}(PQ-R)=\operatorname{Tr}((P-R)^2(Q-R))=\operatorname{Tr}(u^t u)\ge0,
\]
since the Rosati trace form \((u,v)\mapsto\operatorname{Tr}(u^t v)\) is positive definite on \(\operatorname{End}(J_D)\otimes\mathbf Q\) (on divisor classes on \(D\times D\) orthogonal to the two fibres, the mixed-tensor computation above identifies it with negative self-intersection, which is positive definite by the Hodge index theorem). Equality holds precisely when \((P-R)(Q-R)=0\), i.e. \(PQ=R\).

## Recovering the common source

Either score above one half forces \(d_X=d_Y=1\), hence \(X\) and \(Y\) are the same quotient of the source. Conversely identical quotients give both scores one.

For a finite separable map the image of the fundamental group is open and gives its largest intermediate cover. Indeed the indices seen in finite étale quotients are bounded by the degree of the map, by lifting to the corresponding intermediate covers. If the two kernels on \(\Pi_C\) agree, lift to these two largest covers for **\(C\)**. Their continuous \(\mathbf Q_\ell\)-characters pull back to precisely the characters killing the common kernel, by surjectivity onto the images. Hence both spaces coincide, and both lifted maps give the same quotient of \(C\). In particular the original maps factor together through a genuine common cover.

Whenever such a factorization exists, the intermediate field \(k(D)\) inside that common cover is itself unramified over each endpoint by transitivity of ramification. Conversely if \(D\) gives the common cover, the two homomorphisms from \(\Pi_D\) are injections, proving the kernel assertion on \(\Pi_C\). In this case \(X_0=Y_0=D\), and the chosen lifts give a component over these endpoints with score one.

After an étale change of endpoints the new joint normalizations are the components of \(D\times_{X\times Y}(X'\times Y')\). Indeed these are normal and generically the pullback of the joint image, and each pulled-back source component surjects onto its corresponding component. Thus the local indices over each endpoint persist. A component giving the same quotient on both sides forces the original \(D\) to be étale on both sides. The one-sided argument uses the same steps. The trace bound before taking the maximum is \((\operatorname{Tr}(P_f P_g)/2-1)_+\le b_Y/d_X\). Inclusion of kernels gives inclusion of the lifted character spaces in reverse order, so the first lifted joint degree is one. Hence \(D\to X\) is intermediate in an étale map. Conversely that étaleness makes \(\ker f_*\) the kernel of the map to \(\Pi_D\), contained in \(\ker g_*\), and gives \(X_0=D\).

## Uniformity on the tower

Now use the homomorphisms \(a:\Pi_D\to\Pi_X,\ b:\Pi_D\to\Pi_Y\) and put \(K_a=\ker a,\ K_b=\ker b\). Take conjugates \(U,V\) of the open subgroups of the endpoint covers corresponding to a chosen component. With \(A_0=a^{-1}U,\ B_0=b^{-1}V\) its degree over \(X'\) is
\[
  \frac{d_X[\Pi_D:A_0\cap B_0]}{[\Pi_X:U]}
    =\deg(D/X_0)\,[U:U\cap a(\Pi_D)]\,[A_0:A_0\cap B_0].
\]
The last index is at least \([b(K_a):b(K_a)\cap V]\). Interchange the two sides for the other degree. The formula proves the divisibilities, and passing through \(X_0,Y_0\) leaves the local indices unchanged. In particular each is at most the corresponding primitive degree.

If recovery fails, the two character spaces for \(X_0,Y_0\) on \(D\) differ. In one direction, say on \(Y_0\), some character is nonzero on \(b(K_a)\). Otherwise all characters on either side would factor through the other. The image of this character on \(b(K_a)\) is infinite. Thus for any prescribed bound one can make the displayed index larger by choosing a sufficiently small open normal subgroup of \(\Pi_Y\) and taking all \(V\) inside it. This proves uniform decay, even just by shrinking on that side. Conversely if \(D\) gives a common cover, pull the requested levels back to \(D\) and take a common connected étale refinement \(D'\). Use \(D'\) as both new endpoints and the diagonal lifts for the required component.

## Replacing the second map

An étale joint normalization through which \(C\) factors lies under \(T\) by maximality, and \(T\) is étale over it. Conversely use any étale map \(T\to Y\). Riemann–Hurwitz gives the degree and transitivity gives the asserted different. To compute \(T\), take the Galois closure over \(X\) and fix the subgroup generated by the stabilizer of \(k(C)\) and all inertia groups. The required degree of \(T\to Y\) is \(b_T/b_Y\). For integral degree this is a finite-type map problem, for example by graphs in the Hilbert scheme, and separability is open. A separable solution is automatically étale. Over a finite field closure existence is decidable by elimination. The intersection in the last assertion is open by finite generation and its cover dominates every possible first leg of the indicated degrees.
