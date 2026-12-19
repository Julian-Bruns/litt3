# Fixed point multiplicities as a measure

[Statement](../../Theorems/sections/the_ramification_measure_and_a_hilbert_space_of_etale_fields.md). The idea of using a directed volume increase to measure displacements comes from [Adelic comparison for tensors and Hodge filtrations, §§B2–B3, D7](https://raw.githubusercontent.com/openai/math/2c4c41bc28c6b9ea621a8ca587988cfff55c269c/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/paper.pdf). Here an actual measure realizes the volume differences. We construct it on the groups fixing the individual fields so no simultaneous Galois closure over a common lower field is needed.

## Cosets

The fields in question are finitely generated over \(k\) and any finite collection lies in a common finite extension of each. Thus the scale is independent of \(L\), the \(G_F\) are compact open, and \(G_F\cap G_G=G_{FG}\).

For finite Galois \(M/F\) and \(1\ne\sigma\in\operatorname{Gal}(M/F)\), give its coset in \(G_F\) mass
\[
        \frac{1}{2s(M)}
           \sum_{\sigma P=P} i_P(\sigma),
       \qquad i_P(\sigma)=\operatorname{ord}_P(\sigma u-u)
\]
where \(u\) is a uniformizer. These orders are intrinsic since the residue field is \(k\).

For a refinement \(N/M/F\) with \(N/F\) Galois, fix \(Q\) over a fixed point \(P\) of \(\sigma\). There are \(e=e(Q/P)\) lifts fixing \(Q\). Their local orders add up to \(e i_P(\sigma)\). Indeed let \(w\) be a uniformizer at \(Q\) and \(\Phi\) its monic minimal polynomial over the completed lower field at \(P\). It is Eisenstein of degree \(e\). Evaluate \(\Phi-\sigma\Phi\) at \(\tilde\sigma w\) for one lift fixing \(Q\). The constant coefficient difference has order \(e i_P(\sigma)\) and all higher terms have strictly larger order by integrality. The second polynomial vanishes there. Factoring the first gives the sum of orders over the lifts. Summing over all \(Q\) above \(P\) gives the factor \([N:M]\) canceled by the scale.

This constructs a Radon measure on each \(G_F\setminus\{1\}\) by compatibility on compact open sets. Equivalently integrate locally constant compactly supported functions first, then use uniform approximation on compact supports. The constructions agree on \(G_{FG}\setminus\{1\}\), by taking refinements Galois over \(F\) or over \(G\) separately in computing the measure internal to \(G_{FG}\). Thus they glue. A place fixed by an element gives positive mass on every sufficiently small coset around it. Conversely if all such cosets have positive mass, take the inverse limit of the nonempty finite fixed point sets over Galois quotients where the element is nonidentity. Finite compatibility follows by passing to a common refinement. A point of the limit is a fixed place.

## Directed differences

Summing the coset formula off the identity in a finite Galois quotient gives the degree of the different divided by \(2s(M)\), by the local different formula (equivalently, differentiate the uniformizer polynomial). Hurwitz gives \(h(M)-h(F)\). For \(K/F\) finite separable use a Galois closure \(M/F\) and subtract the formula for \(M/K\). Taking \(K=FG\) proves the stated formula. Since the set difference is open, it has mass zero precisely when it misses the support. This is equivalent to \(FG/F\) being étale, hence to \(G\subset F^{\rm ur}\). In this case every finite unramified extension of \(G\) pulls to one of \(FG\) by étale base change, so \(G^{\rm ur}\subset F^{\rm ur}\).

The formula for \(v_{FG}\) is the identity for indicators of an intersection. The squared distance is the measure of the symmetric difference, also the \(L^1\) distance. An automorphism fixing the root and moving some field must fix a parent field and move a child field. The union bound gives the tree inequality. For the alternating sum use inclusion-exclusion on the finite-measure sets \(G_B\setminus G_{F_i}\). It measures their intersection.

## Changing the embeddings

The ratio \(s(\gamma F)/s(F)\) is independent of \(F\) by passage to a compositum. The fixed point orders do not change under simultaneous transport. Thus conjugation scales \(\mu\) by \(1/s(\gamma k(t))\). Acting on functions by inverse conjugation followed by translation by \(v_{\gamma k(t)}\) gives the stated affine action. For \(h(F)\ne0\) a stabilizer must have squared scale one since equality of vectors forces equality of heights.

Every curve admits a separating function and hence an embedding of the required kind. All such embeddings of a given field are conjugate by extension to separable closures. A common étale cover embeds its two endpoint fields with étale compositum over both, by taking the intermediate curve. Conversely, after conjugating to equal vectors, both directed masses vanish and the smooth projective curve of the compositum gives the required connected source.
