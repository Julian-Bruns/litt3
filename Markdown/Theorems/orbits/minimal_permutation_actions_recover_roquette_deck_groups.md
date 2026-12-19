# The smallest noncyclic permutation action recovers the Roquette deck group

Let \(q=p^r\ge5\) be odd, \(k=\overline{\mathbf F}_p\), and \(R_q:y^2=x^q-x\). Let \(N_q\) be the étale fundamental group of \([R_q/\operatorname{Aut}(R_q)]\), equivalently the full normalizer of the geometric deck group in the maximal étale field. All finite group actions below are continuous.

* The maximal prosolvable quotient of \(N_q\) is cyclic of order \(d=\gcd(2(q-1),q+1)\). Its kernel is topologically perfect.
* The least size of a finite set on which \(N_q\) has noncyclic image is \(q+1\) for \(q>5\), and five for \(q=5\). In that degree the transitive action is unique up to relabeling, **over the fixed orbifold**, and its image is \(\operatorname{PGL}_2(\mathbf F_q)\). For \(q>5\) it is the projective-line action.
* More precisely, all transitive actions of noncyclic image and degree **below \(2q\)** factor through this projective quotient. Besides \(q+1\), the only degrees are five at \(q=5\) and twelve at \(q=9\). Killing the central involution of the wild inertia gives precisely the projective quotient.
* The kernel of the minimum action contains a unique torsion-free open subgroup of index two. This subgroup is \(\pi_1(R_q)\). Thus the profinite group \(N_q\) recovers the geometric deck subgroup by finite permutation data and torsion, without a chosen quotient map. In particular that subgroup is characteristic.

For \(q>9\) the perfect subgroup of index \(d\) has least nontrivial permutation degree at least \(q\), and exactly \(q+1\) if \(q\equiv1\bmod4\). In particular this degree is **126** at 125.

No noncompact open subgroup of the universal étale commensurator containing \(N_q\) admits a continuous action on a locally finite tree with compact vertex stabilizers and maximum valence at most \(q\) for \(q>9\). The same holds with bound six at \(q=9\) and four at \(q=5\). This applies to actions factoring through any quotient. In particular two actual finite étale legs \(B\leftarrow C\to R_{125}\) would generate, via the two endpoint normalizers, a group admitting no such action of valence at most 125.

[Proof](../../Proofs/orbits/minimal_permutation_actions_recover_roquette_deck_groups.md) · [Full orbifolds and their intersection indices](../towers/full_roquette_orbifolds_are_terminal.md)
