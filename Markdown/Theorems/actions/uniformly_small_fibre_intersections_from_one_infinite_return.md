# Uniformly small fibre intersections from one infinite return

Let a finite connected collection of finite étale spans of smooth projective hyperbolic curves over an algebraic closure of a finite field have no finite point orbit. Assume one path returns to a point with a formal germ of infinite order.

Fix \(X,Y\) in the common-cover class and \(\epsilon>0\). There is **one finite field of definition** over which, for every \(N\ge1\), one can take a geometrically connected finite étale span \(X\xleftarrow{f} Z\xrightarrow{g}Y\) satisfying
\[
  \#\big(f^{-1}(E)\cap g^{-1}(y)\big)
      <\epsilon\min(\deg f,\deg g)
 \qquad(|E|\le N,\ E\subset X(k),\ y\in Y(k)).
\]
Here \(k\) is the algebraic closure. The span works simultaneously for every indicated set and point **and in both directions**, with the same bound after exchanging the two legs. One can take the joint normalization. The field can depend on \(\epsilon\).

One may restrict the geometric monodromy of both legs to any class of finite groups closed under subgroups, quotients and extensions, provided it contains the monodromies of the legs in the initial collection and in fixed bridges from \(X,Y\) to that collection.

In odd characteristic a return \(x\mapsto x+a x^2+b x^3+\cdots\) with \(a(b-a^2)\ne0\) has infinite order. Two tangent returns with independent vectors \((a,b-a^2)\) give such a return by taking a product of powers, since these coordinates add and two proper lines cannot exhaust \(\mathbf F_p^2\). The [two-rotation test](two_tame_rotations_force_dense_orbits_of_all_jets.md) gives both hypotheses, so the conclusion applies throughout the [three-mark classes](jet_dense_etale_correspondences_from_three_tame_fibres_in_every_odd_characteristic.md) for every odd \(q\ge5\).

The proof uses a connected sequence of path spaces and a finite exceptional set for the resulting transition probabilities. The infinite return itself need not give a clumpless span.

[Proof](../../Proofs/actions/uniformly_small_fibre_intersections_from_one_infinite_return.md)
