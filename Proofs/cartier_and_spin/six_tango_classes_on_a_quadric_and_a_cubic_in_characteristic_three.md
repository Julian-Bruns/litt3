# Proof by two logarithmic coordinates on a smooth quadric

[Statement](../../Theorems/cartier_and_spin/six_tango_classes_on_a_quadric_and_a_cubic_in_characteristic_three.md). In a local separating coordinate write a class as \(v\,dz\) and use the coefficient \(A=v'/v\) of its logarithmic derivative. Differences are intrinsic. For a triple the sum of these coefficients gives an intrinsic form, its trace in the following calculation. By the [triple construction](tango_triples_in_characteristic_three_give_artin_schreier_coordinates.md#triple-construction) it is nonzero, of the form \(h=d\log(t^3-t)\). The three original classes are exactly \([(t-j)dt]\) after ordering. Indeed those forms have the same trace and the same ordered differences after a permutation, and [a difference determines its ordered pair](tango_pairs_and_five_term_relations_in_characteristic_three.md).

## The surface

Two triples with opposite traces have parameters \(t,u\) as in the statement. Their cross differences are
\[
 d\log\frac{(t-j)dt}{(u-k)du}
                  =\big(1-(t-j)^2-(u-k)^2\big)h.
\]
Here \(dt=-(t^3-t)h,\ du=(u^3-u)h\). Within the triples the differences span \(h,th,uh\) together. The four indicated forms are independent. Indeed the relation with six plus signs is minimal. One with five entries would have four plus signs and one minus up to scaling, so subtracting would identify two classes. Shorter relations are impossible by the pair theorem. Independence over \(\mathbf F_3\) implies independence over \(k\) by Cartier fixedness.

Set \(Q=t^2+u^2\). The product \((t^3-t)(u^3-u)\) has zero differential, so is a cube. Subtracting \((tu)^3\) gives \(r^3=tu(1-Q)\). Multiplying by \(h^3\) proves regularity of \(rh\) and gives the surface equation.

For the converse we check the order condition in the triple construction. At a point where both parameters are finite, \(h\) is a unit by generation. Any finite zero of \(t-j\) or \(u-k\) has order divisible by three by regularity of the logarithmic forms. At a point with poles write \(m=\operatorname{ord}h\) and \(n\) for the larger pole order. Then \(m\ge 2n-1\) by the differential equations. Generation gives \(m\le 2n\). If \(m=2n\), every positive pole order \(l\) is divisible by three, since \(m-3l>-l-1\). If \(m=2n-1\), both poles have order \(n\) and the leading terms of their squares cancel. For \(n>1\) their next terms must fail to cancel for \(Qh\) to be a unit. Write
\[
         t=A z^{-n}(1+Bz+\cdots),\qquad
         u=C z^{-n}(1+Dz+\cdots).
\]
Then \(C^2=-A^2,\ B\ne D\). The second coefficient of \(h\) at order \(2n\), computed from either parameter, gives \((n-1)(B-D)=0\). Thus \(n\equiv1\bmod3\), also true for \(n=1\). In all cases \(t\,dt,u\,du\) have triple orders. The triple theorem now applies, and the cross differences and independence give distinctness.

## The ten points and the hyperplane sections

Use \(i^2=-1,\ z=t+i u,\ v=t-i u\). On the quadric \(\mathbf P^1\times\mathbf P^1\) the affine coordinates are \(z,v\), with \(d/a=zv\). The second equation becomes \(i(e/a)^3=G\) where
\[
                G=zv^3-vz^3+(v^2-z^2)/2=i\,tu(1-Q).
\]
The surface is finite over the quadric, integral since \(G\) is not a cube. Its singularities lie over the critical points of this section of \(\mathcal O(3,3)\). Differentiating its coefficient is intrinsic up to frame because all transitions are cubes. The partials \(v^3-z,v-z^3\) give the nine finite points. At \(z=\infty,\ v\) finite, the coefficient in \(1/z,v\) has \(v\)-derivative \(-1\) there, and likewise with roles exchanged up to sign. At the corner \((\infty,\infty)\) both derivatives vanish. This gives precisely the stated list.

A hyperplane \(e=L\) gives the divisor of \(F=G-iL(1,t,u,Q)^3\) on the quadric, with the very same derivatives. If smooth it is connected by intersection of bidegrees and has genus four and canonical line \(\mathcal O(1,1)\) by adjunction. The residue frame gives the regular forms \(h,zh,vh,zvh\) with
\[
                   h=\frac{dz}{v-z^3}=\frac{dv}{z-v^3}.
\]
In particular \(dt=(t-t^3)h,\ du=(u^3-u)h\), and the four forms in the statement are independent and generating. Both \(t,u\) separate since they are nonconstant and these equations hold with \(h\ne0\). The converse just proved gives the six classes and hence ordinariness. On any \(X\) with the linear relation, the map to this smooth curve is separable by \(t\). The pulled back canonical sections generate \(K_X\), so the different vanishes. Conversely pullback along an étale map preserves all these properties.

## Why this exhausts genus four

If there are six classes then the [ordered pair bound](tango_pairs_and_five_term_relations_in_characteristic_three.md) forces three-rank four. There is no dependence of length five. Indeed its parameter would have degree at most three since the differences span \(1,t,t^2\) times a regular form and \(K\) has degree six. It would have degree three since the four rational fibres have triple indices. The differences would then generate and the map would have different three at all four points and no other ramification.

Such a cubic has three-rank three. To see this, it cannot be cyclic since a wild cyclic cubic has different at least four. Its \(S_3\)-closure has quadratic resolvent branched at all four points, as the local inertia must also be \(S_3\). The resolvent is the supersingular elliptic curve \(y^2=x^3-x\), by Cartier. The closure has a cyclic cubic map to it with four jumps one, by transitivity of differents \((2\cdot3+1)-3=4\). Deuring–Shafarevich gives three-rank six for the closure. On the rational 3-adic Tate module of its Jacobian the \(C_3\)-invariants are zero by pullback and norm to the resolvent. Thus only the two-dimensional standard representation occurs, and the involution invariants have dimension three. Pullback and norm identify these with the rational Tate module of the original cubic.

The six classes must therefore have a minimal affine dependence, since they lie in affine dimension four. Its signs are either all equal or three of each. The curve is nonhyperelliptic. Otherwise the involution would fix the triple parameter, a ratio of regular differentials, hence fix \(h=d\log(t^3-t)\) although it negates all regular forms.

In the all-equal case the four differences give the full canonical series, so \(rh\) is a linear combination. The canonical image is a curve of bidegree \((3,3)\) on the smooth quadric, by degree six and genus four. Thus it equals the hyperplane section found above by equality of divisor classes. That section must be smooth.

In the mixed case the traces agree. The cross differences now give \(t^2-u^2\) in place of \(Q\). More explicitly \(dt=(t-t^3)h,\ du=(u-u^3)h\), and the four canonical coordinates are \(h\) times \(1,z,v,zv\) with \(z=t+u,\ v=t-u\). Again the image has bidegree \((3,3)\), with affine equation \(F(z,v)=0\). By adjunction \(dz/F_v=-dv/F_z\) is a scalar times \(h\), since both are the coordinate corresponding to \(1\) in these frames. Thus after rescaling \(F\),
\[
                 F_v=z-z^3,\qquad F_z=v^3-v .
\]
They hold as polynomial identities since the differences have bidegrees strictly smaller in one variable than \((3,3)\). Mixed partial derivatives contradict each other. Hence every six sum to zero. A seventh is impossible by subtracting two such relations.

## Counting the differences with two triple zeros

Call a pair good if its difference has two distinct zeros, necessarily both triple. Every other pair has a single zero of order six. If the bad pairs contain no triangle, there are at most nine bad pairs by Mantel's inequality. Indeed the endpoint degrees of each bad edge sum to at most six, so the sum of squared degrees is at most six times the edge count. Apply Cauchy.

Otherwise choose the first triple to be a triangle of bad pairs. In its coordinates write
\[
                e=Aa+Bb+Cc+Dd,\qquad D\ne0 .
\]
The three internal differences in the first triple have equations \(b=ja\), \(j\in\mathbf F_3\). On this conic put \(d'=d-j^2a\), so \(ad'=c^2\). The cubic equation reads \((e+jc)^3=0\) there. Thus the zero divisor is triple the line section
\[
              (A+Bj+Dj^2)a+(C+j)c+Dd'=0 .
\]
It is supported at one point precisely when
\((C+j)^2-D(A+Bj+Dj^2)=0\). Vanishing for all three \(j\) gives
\[
                 D^2=1,\quad C=-BD,\quad A=DB^2 .
\]
On \(a=1\) this says \(L+tu=D(t-Du-DB)^2\). Smoothness forces \(B\notin\mathbf F_3\).

For a cross pair put \(T=t-j,\ U=u-k,\ s=j-Dk,\ w=s-DB\). Its conic is \(T^2+U^2=1\). There the cubic cuts triple the line
\[
                  T-DU=w+w^{-1}.
\]
Indeed \((L+tu)^3=(T^3-T)(U^3-U)=(TU)^3\) on this conic, and \(L+tu-TU=D(1-w(T-DU)+w^2)\). These are identities on the affine chart of the conic. The section of the cube of the hyperplane line and the cube of the homogenized line therefore agree up to scale everywhere. The line cuts a double point exactly when \((w+w^{-1})^2=-1\), or \(w^4=-1\). This cannot hold at all three values of \(s\), since the remainder of \((s-DB)^4+1\) modulo \(s^3-s\) has quadratic coefficient one. Any successful \(s\) gives three good cross pairs.

The other internal triple is bad as well, by interchanging \(B,C\) in the test. A bad cross pair forces \(B\in\mathbf F_9\setminus\mathbf F_3\) since \(w^4=-1\). Negating \(u\) if needed makes \(D=-1\), and translations and simultaneous negation of \(t,u\) put \(B=i\) with \(i^2=-1\). These coordinate changes preserve the quadric and the product equation, hence identify the smooth curves. Now the ten points are avoided and the cross test fails exactly for \(s=\pm1\), leaving three good pairs.

For this unique case put \(x=t+u,\ P=x-x^3,\ y=t^3-t-P\). The product equation gives
\[
           y^2=P^2+(x+i)^6 .
\]
The critical values are \(-1,-1,i,-i\), giving smoothness and the stated coordinates. The map has degree at most three by the equation for \(t\), and translations \((t,u)\mapsto(t+1,u-1)\) over the base give equality. Riemann–Hurwitz gives étaleness.

## Cyclic cubics over genus two

Every class on such a cubic moves in a triple by [cubic descent](tango_triples_in_characteristic_three_give_artin_schreier_coordinates.md#cubic-descent). Its trace is the pullback of a nonzero fixed form on the base. The hyperelliptic involution of the base lifts, since it acts by inversion on the Jacobian and hence by minus one on the space of étale cyclic cubic characters. Equivalently its invariant part in \(H^1_{\rm et}(X,\mathbf F_3)\) vanishes by averaging down to the line. The lift negates the trace, so sends the triple to a disjoint orbit. There are exactly six classes by the genus-four bound.

By the [genus-two test](tango_triples_in_characteristic_three_give_artin_schreier_coordinates.md#genus-two) the cyclic case requires \(F_4^2=-F_6\), forcing ordinariness since \(F_2=1,F_5=0\). In a Cartier-fixed frame with the chosen form \(dx/y\), one has \(F_4=1\) and \(F_6\) is the critical value at infinity. All four rational directions are available. The [critical-value polynomial](../quotient_geometry/four_critical_values_classify_genus_two_curves_in_characteristic_three.md) has root \(-1\) exactly when \(u-v+w=1\). Conversely the criterion constructs a connected étale cyclic cubic with a class, so the count just proved applies.

## Prime-field sections

At the tenth point the coefficient of \(d\) in \(L\) must be nonzero. On the nine finite points require \(L(1,t,u,Q)+tu\ne0\). Over \(\mathbf F_3\) the quadratic part is \(\pm(t\mp u)^2\). A linear part independent of that direction would give a zero. Completing the square leaves precisely
\[
                 L+tu=\pm\big(1+(t\mp u+j)^2\big),
                         \qquad j\in\mathbf F_3 .
\]
All choices are identified by translating \(t\) and negating \(u\) as needed, since the equation is \((t^3-t)(u^3-u)=(L+tu)^3\).

Take \(L=-1-Q\) in affine coordinates. Set \(x=t+u,\ P=x-x^3,\ y=t^3-t-P\). The two factors on the left are \(P+y,P-y\), so
\[
             y^2=P^2+(1+x^2)^3=1+x^2+x^4-x^6 .
\]
This is the curve \(H_1\) by inverting the hyperelliptic coordinate in the [Artin–Schreier model](../quotient_geometry/fermat_quartic_and_quintic_in_characteristic_three_with_dense_jet_orbits.md). The equation \(t^3-t=P+y\) gives degree at most three. Degree at least three and étaleness at degree three follow from the following observation. Over the affine \(x\)-line the extension is étale. At infinity \(y=R x^3-x/R+O(1)\) with \(R^2=-1\), so the polar part of \(P+y\) is \(c^3 x^3-c x\) with \(c=1/R-1\). Hence it splits over each completion there. The map is everywhere étale, and the genus forces degree three.
