# Uniform avoidance of jet equations on every fibre

Over \(\overline{\mathbf F}_p\) suppose a hyperbolic curve in a common-cover class admits two pointed finite étale self-spans returning to a point. In odd characteristic assume their germs are [two incompatible tame rotations or two independent tangent returns](two_tame_rotations_force_dense_orbits_of_all_jets.md). For example this holds for the [three-mark classes](jet_dense_etale_correspondences_from_three_tame_fibres_in_every_odd_characteristic.md) of \(c^{q+2}=a(1-a)\) for every odd prime power \(q\ge5\).

More generally in any characteristic it suffices that the pointed generators give dense jet orbits after every pointed finite étale change of level and that one word in them and their reverses have a return of infinite order at that point. Count only the components through the chosen lifts for the density hypothesis.

Fix any ordered pair \(X,Y\) in this class, a jet order \(n\ge1\), a finite-dimensional space \(V\) of regular functions on the parametrized jet space \(P_n(Y)\), and \(\epsilon>0\). There exists **one connected finite étale span** \(X\xleftarrow{f}Z\xrightarrow{g}Y\) such that for every parametrized jet at every \(x\in X\) and every nonzero \(h\in V\), the transported jets \(v_z\) satisfy
\[
                \#\{z\in f^{-1}(x): h(v_z)=0\}<\epsilon\deg f .
\]
**One finite field suffices for all orders and spaces**, with \(X,Y,\epsilon\) fixed. The span may be taken jointly minimal. Its leg monodromies may be restricted to any class of finite groups closed under subgroups, quotients and extensions containing the starting leg monodromies and those of fixed bridges to \(X,Y\). Thus even after discarding any fixed fraction below one of the outputs on every fibre, the remaining evaluation maps can all be made injective. The same conclusion with the endpoints reversed permits a different span.

If the full common-cover question has a positive answer in this characteristic, this condition must hold for every ordered pair. The proof requires initial common covers to transfer the construction between curves.

[Proof](../../Proofs/actions/uniform_avoidance_of_jet_equations_on_every_fibre_in_odd_characteristic.md)
