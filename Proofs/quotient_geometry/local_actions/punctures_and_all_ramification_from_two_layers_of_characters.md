# Proof by additive decomposition of the conductor

[Statement](../../../Theorems/quotient_geometry/local_actions/punctures_and_all_ramification_from_two_layers_of_characters.md)

## Local characters

Write \(S=X-U\), \(K_x=k((t_x))\) for the completed fields and \(\wp(a)=a^p-a\). There is an exact sequence
\[
 0\longrightarrow H^1(X,\mathbf F_p)\longrightarrow H^1(U,\mathbf F_p)
   \longrightarrow\bigoplus_{x\in S} K_x/\wp K_x
   \longrightarrow0 .
\]
The kernel assertion follows by filling the punctures. For surjectivity take the principal parts sequence
\[
 \mathcal O(U)\longrightarrow \bigoplus_{x\in S}K_x/k[[t_x]]
       \longrightarrow H^1(X,\mathcal O)\longrightarrow0 .
\]
On the last group \(F-1\) is surjective, being an additive map of vector groups with invertible differential over an algebraically closed field. Thus one may correct any list of parts by \(\wp\) of other parts to come from a global function. Regular series are in \(\wp k[[t_x]]\) by Hensel. This proves the assertion by Artin–Schreier theory. It also gives surjectivity for \(\mathbf Z/p^a\) at every \(a\), by lifting one digit at a time. Indeed characters lift globally since \(H^2(U,\mathbf F_p)=0\) by affineness and Artin–Schreier. At each step correct the difference by a character of order dividing \(p\).

Each local class has a unique reduced representative \(\sum_{p\nmid i,\ i>0} c_i t_x^{-i}\) with finite support. Its weight is the largest pole order present, zero for the zero class. This is the cyclic [Artin–Schreier break formula](https://arxiv.org/pdf/0807.4790#page=6). By the affine cohomology rank formula \(d_\ell(\Pi)-1=2g_X-2+|S|\). Riemann–Hurwitz on a cyclic order-\(p\) cover, adding the number of missing points on both sides, gives the displayed formula in the statement. A point of positive weight \(j\) contributes \((p-1)(j+1)+1-p=(p-1)j\).

Local weight is ultrametric. Thus two positive-weight classes have strict subadditivity exactly when their supports intersect. The direct sum description proves the characterization of punctures. For a character \(a\) of total weight less than \(M\), any class \(b\) supported only at \(x\) of weight \(M\) reads off the local weight as
\[
                    w_x(a)=w_U(a)+M-w_U(a+b).
\]
Use any \(M\) prime to \(p\) above the total weight. The genus follows from the rank formula and the \(p\)-rank is the dimension of the kernel.

## The quotient

For any open subgroup \(H\) put \(L(H)=\bigcap_{\psi:H\to\mathbf F_\ell}\ker\psi\) and
\[
                N(H)=\bigcap_{\chi:H\to\mathbf F_p} L(\ker\chi),
\]
using continuous characters including zero. The quotient \(H/N(H)\) has the claimed form since the intersection of the \(p\)-kernels modulo \(N(H)\) embeds in the product of the elementary abelian \(\ell\)-quotients. The ranks in the formula are unchanged. Restricting characters twice shows \(N(H)\subseteq N(J)\) for \(H\subseteq J\). Thus for an open normal \(H\) the single group \(\Pi/N(H)\) retains these calculations, restrictions and conjugations on all intermediate groups.

## Following each puncture

Let \(V\to U\) have degree \(d\) and smooth completion \(Y\to X\). At \(y\) above \(x\) let \(e_y\) be the index, \(\delta_y\) the different exponent and \(\epsilon_y=\delta_y-e_y+1\ge0\). Again by Riemann–Hurwitz
\[
  B=d_\ell(\pi_1 V)-1-d(d_\ell(\Pi)-1)=\sum_{y\in Y-V}\epsilon_y .
\]
Choose one character at each \(x\) supported there of weight \(j>B\) prime to \(p\). Its restriction has weight
\[
                         e_yj-\epsilon_y
\]
at every \(y\) above \(x\) and zero elsewhere. Indeed the derivative of the reduced representative after substitution has order \(-e_y(j+1)+\delta_y\). So the largest polar exponent prime to \(p\) is \(e_yj-\epsilon_y\). Reducing terms with exponent divisible by \(p\) introduces only exponents at most \(e_yj/p\), strictly smaller since either \(\epsilon_y=0\) or \(e_y\ge p\) and \(j>B\). This proves the formula. Its support recovers the fibre, and dividing by \(j\) and rounding up recovers \(e_y\), hence also \(\delta_y\).

For a Galois cover with group \(G\), the stabilizer of the recovered puncture \(y\) is the inertia group. For \(\sigma\ne1\) in it, the lower break is zero if its order is not a power of \(p\), since the first lower group is the kernel on the tangent line. Otherwise take \(A=\langle\sigma\rangle\) and use the local weight of the order-\(p\) character defining \(V/A^p\to V/A\) at the point below \(y\). This is the first break of the cyclic action, which is exactly the break of its generator. Indeed the first upper and lower breaks coincide, upper numbering passes to quotients and lower numbering restricts to subgroups. The [Herbrand change of numbering](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/Serre-Local.pdf#page=75) now gives all upper groups.

## The full local groups

Every finite Galois extension at one puncture occurs inside the completion of a global cover. With at least two punctures, first realize the tame part of degree \(m\) by extracting an \(m\)-th root of a function with divisor \(x-x'+mD\) using a second puncture \(x'\) and divisibility of the Jacobian. Follow a tower of cyclic \(p\)-extensions of the local field using the surjectivity above on successive global covers. Take a Galois closure if needed.

For a single puncture first obtain two or more, retaining a point of local degree one. In positive genus use a nontrivial connected étale cyclic cover of the projective curve of order prime to \(p\). For the affine line use \(z\mapsto z+z^{-p}\) on the multiplicative group and take infinity. Thus the local absolute Galois group embeds. The inverse system of boundary fibres recovers it as the stabilizer of a compatible lift, up to conjugacy, with its filtration by the finite calculations. Killing the closed normal subgroup generated by these stabilizers gives exactly the projective group.
