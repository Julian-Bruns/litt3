# Proof by moving the seven-point set and separating the two normal closures

[Statement](../../Theorems/examples/a_clumpless_finite_etale_correspondence_in_characteristic_two.md). Write \(C\leftarrow Z_0\to C\) for the [coreless correspondence](../quotient_geometry/a_coreless_etale_correspondence_preserving_seven_points_in_characteristic_two.md) with matched set \(S\) of size seven. This is its only nonempty finite matched pair by [clump uniqueness, Theorem 9.6](https://msp.org/ant/2018/12-5/ant-v12-n5-p05-p.pdf). Use the [bridge](../quotient_geometry/tame_covers/an_etale_triple_of_fermat_nine_covers_the_ordinary_genus_two_klein_partner.md) \(C\xleftarrow{a}A\xrightarrow{\pi}F_9\). Put
\[
                         M= Z_0\times_C A
\]
using the right leg and \(a\).

## The normal closures

The chosen \(Z_0\to C\) is a tower of Galois steps with groups in order from the base
\[
                         V_4,\quad S_4,\quad C_2 .
\]
Indeed in its construction first take the compositum with the adjacent Klein quartic over the parameter line \(t'\), of degree four over \(C\). Then pull back the degree-24 map from the genus-49 curve, still of full degree by independence of the quadratic characters. The remaining quadratic step is the other character.

The normal closure of such a tower is solvable and has no quotient of order three. This continues to hold for a compositum of normal closures of any number of such towers over one base. To see this, take the compositum \(L\) of their first stages and let \(N\) be the compositum of all conjugate second stages, indexed together with their first stages, including \(L\). In \(\operatorname{Gal}(N/L)\) the normal subgroup cut out by reduction of all \(S_4\) factors to \(S_3\) is a two-group. The subgroup \(J\) in \(\operatorname{Gal}(N/L)\) cut out by all signs is normal over the original base and has two-power index. After removing the normal two-group, \(J\) embeds in the sum of the order-three coordinates, permuted with possible signs by the base Galois group. This action uses the conjugation isomorphisms of the labelled Galois groups, which preserve the normal four-groups and the cyclic groups of order three in the quotients. On the stabilizer of each coordinate the sign is nontrivial since the full group over the corresponding first stage surjects onto its \(S_4\). Thus this sum has no invariant vectors. The ambient action can be taken through a two-group since \(J\) acts trivially on those coordinates. Semisimplicity excludes any invariant quotient of order three of the submodule as well. Final quadratic steps add only a normal two-group.

The closure of \(A/C\) is a three-group, so it is disjoint from the closure of \(Z_0/C\). This proves that \(M\) is connected and retains all three Galois steps over \(A\). The closure of \(M/F_9\) over the cyclic cubic \(A/F_9\) is a compositum of conjugate towers of this same type, so has no quotient of order three over \(A\). Consequently its only cyclic cubic subfield over \(F_9\) is \(A\). It has no quadratic subfield since \(F_9\) has two-rank zero and the closure is étale. Two such closures with different cubic subfields are disjoint since every nontrivial solvable common quotient would have a quotient of prime order, necessarily two or three.

## Moving both data

The Hermitian model \(y^8+y=x^9\) of \(F_9\) has a group \(P\) of order 512 fixing infinity and acting freely elsewhere. Its elements are
\[
            x\mapsto x+r,\quad y\mapsto y+r^8 x+s,
                  \qquad r\in\mathbf F_{64},\quad s^8+s=r^9 .
\]
Thus no set of 189 points is invariant under \(P\).

The cubic cover \(A\) cannot be invariant under this whole group either. Otherwise all those automorphisms lift and a Sylow two-subgroup of the group of lifts maps isomorphically to \(P\). On the three points over infinity the subgroup has either three fixed points or one fixed point and one orbit of size two, and there are no other short orbits. Deuring–Shafarevich then gives two-rank at least \(1-512+(512-1)+(512-2)=510\), impossible in genus 82.

There is at most one set \(S_F\) on \(F_9\) with \(\pi^{-1}S_F=a^{-1}S\). If it exists its size is \(81\cdot7/3=189\). Choose \(\gamma\in P\) moving the cubic cover and moving that set if present. A group is not the union of two proper subgroups.

## One connected product

Use two copies of \(M\), mapping to \(F_9\) by \(\pi\) on the \(A\)-factor and by \(\gamma\pi\) respectively. Their full product over \(F_9\) is connected by disjointness of the normal closures. Take the two maps to the outer copies of \(C\). All projections are étale, giving the stated degrees.

If finite nonempty endpoint sets were matched, then over each point of \(F_9\) every left choice would pair with every right choice. Membership would therefore descend to one finite nonempty set on \(F_9\). On each copy of \(M\), every choice over the inner \(C\) also occurs because the first product was connected. Thus membership descends again to a matched pair on \(Z_0\), necessarily \(S,S\). On the first copy of \(M\) this forces existence of \(S_F\), and on the other it forces \(\gamma S_F=S_F\), a contradiction.

A nonconstant common function would give matched fibres and matched positive-weight regular forms would give matched zero sets. This proves both final assertions.
