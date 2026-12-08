# Descent of nilpotent coherent cohomology and the translation calculation

Étale descent for the torsor gives the five-term sequence
\[
 H^1(H,k\otimes M)\longrightarrow H^1(Y,E_M)
 \longrightarrow (H^1(W,\mathcal O_W)\otimes_{\mathbf F_p}M)^H
 \longrightarrow H^2(H,k\otimes M).
\]
Indeed its Čech nerve has disjoint copies of \(W\) indexed by tuples of group elements, giving the group-cohomology spectral sequence. The two outside groups have bijective semilinear Frobenius: compute by group cochains over \(\mathbf F_p\) and extend scalars. The stable-image and nilpotent decomposition on finite-dimensional spaces over a perfect field is functorial and exact. Thus the middle arrow induces an isomorphism on nilpotent summands. In particular pulling back nilpotent classes through any connected finite étale map is injective, by first passing to its Galois closure. Apply this to \(W\to R\), tensor with \(M\), take invariants and identify the middle nilpotent summands as above. For the unweighted case use the trivial one-dimensional module.

For \(R_q\), all coherent first cohomology is nilpotent by the [Roquette block formula](../../Theorems/cartier_and_spin/cartier_block_lengths_on_roquette_curves_and_their_separable_quotients.md). The action of the abscissa torsor on \(R_q\) is by translations of \(x\) by a subgroup \(H\subset\mathbf F_q\) of size \(d\). By duality the invariant dimension equals the dimension of coinvariants on regular forms, represented by polynomials of degree less than \((q-1)/2\) times the invariant \(dx/y\). The invariant monic polynomial \(P_H=\prod_{h\in H}(x-h)\) gives, by polynomial division, a direct decomposition into powers of \(P_H\) times polynomials of degree less than \(d\), with a final truncated block of dimension \((d-1)/2\). Each full block is the regular representation by evaluation on \(H\); their number is \((q/d-1)/2\).

For \(r>0\) the last block ends at \(m=(d-3)/2\). Its coinvariants have basis the monomials indexed by maximal elements under base-\(p\) digitwise comparison in \([0,m]\). Indeed translation differences of \(x^j\) have coefficients \(\binom jk h^{j-k}\) at \(x^k\), and interpolation at the \(d\) distinct elements isolates each power of \(h\) since \(j<d\). The binomial coefficient survives exactly for digitwise inclusion. Writing \(s=(p-1)/2\), the digits of \(m\) from high to low are \(s,\ldots,s,s-1\). Its maximal elements are \(m\) itself and the numbers obtained by lowering one digit above the units by one and filling all lower positions with \(p-1\). This gives \(r\) elements. For \(r=0\) the last block is empty. The upper bound on the five-rank (or \(p\)-rank in general) follows by the injection; the lower bound follows from the \(r\) independent étale additive characters of the connected torsor.

To identify the extension, take \(z=P_H(x)\). There is a monic additive polynomial \(Q\) of degree \(q/d\) with \(Q(P_H(x))=x^q-x\): its kernel is \(P_H(\mathbf F_q)\) and the two monic composites have the same simple roots. Thus \(S\) has equation \(y^2=Q(z)\) and genus \((q/d-1)/2\). Its cohomology has polar basis \([z^{i/2}]\) at the unique infinity, for positive odd \(i<q/d\): functions regular off infinity are polynomials in \(z,y\), with even pole orders and odd orders at least \(q/d\). Here and below half-powers denote local square roots. Under pullback these basis elements have distinct leading pole orders \(di\), still odd gaps on \(R_q\), which proves independence. The classes \(F^j e\) for \(0\le j<r\) are invariant since translating \(\sqrt{x}\) changes it by a regular germ. Their leading orders \(p^j<d\) give independence together with the lower basis: any nonzero combination has an odd leading pole order below \(q\). The dimension formula proves spanning. Locally \(\sqrt{P_H(x)}\) differs from \(t^{-d}\) by a regular germ: every lower term of the additive polynomial has degree at most \(d/p\), and the first possible correction to the square root has order at least \(d-2d/p>0\) for \(r>0\). For \(r=0\) the roots agree identically. Hence \(F^re\) is as stated. For \(d=q\) this last class vanishes since \(y\) has polar part \(t^{-q}\).

For the ranks, use local polar classes \(t^{-i}\) for odd \(1\le i\le q-2\), where \(x=t^{-2}\) and \(y=t^{-q}(1-t^{2q-2})^{1/2}\). They are a basis since the functions regular away from infinity are polynomials in \(x,y\) reduced to degree at most one in \(y\), giving precisely those odd gaps. Translation by \(h\) acts through \(t^{-i}(1+ht^2)^{i/2}\) on polar parts (choose the lift preserving \(y\)). For Frobenius, raise to the \(p\)-th power. To reduce a polar exponent \(k=pi\ge q\), expand \(t^{-k}=y t^{-(k-q)}(1-t^{2q-2})^{-1/2}\) and subtract all polynomial multiples of \(y\). The only possible remaining polar exponent is the first \(k-2j(q-1)<q\), if positive, with coefficient \(\binom{2j}{j}/4^j\). At 125, scalar multiplication by \(\mathbf F_{125}^\times\) is transitive on the lines and on the planes of the three-dimensional space: every plane is the kernel of a nonzero trace pairing. Such scaling lifts to an automorphism of the curve and commutes on cohomology with absolute Frobenius. One subgroup per rank suffices.

The following Sage calculation gives the rows in the statement, with a final zero appended to each. In the translation matrix an integer representative of \(i/2\bmod125\) gives the correct binomial coefficients through degree 61 since equal exponents modulo 125 give equal power series modulo degree 125 in characteristic five.

```sage
q=125
K=GF(q,'b',modulus='primitive')
b=K.gen()
g=(q-1)//2
F=matrix(K,g,g)
def T(h):
    A=identity_matrix(K,g)
    for j in range(g):
        i=2*j+1
        e=(i*inverse_mod(2,q))%q
        for s in range(1,j+1):
            A[j-s,j]=binomial(e,s)*h^s
    return A
for j in range(g):
    k=5*(2*j+1)
    s=0
    while k>=q:
        k-=2*(q-1);s+=1
    if k>0:
        F[(k-1)//2,j]=K(binomial(2*s,s))/K(4^s)
for r in range(4):
    V=K^g
    for i in range(r):
        V=V.intersection((T(b^i)-identity_matrix(K,g)).right_kernel())
    A=V.basis_matrix().transpose()
    dims=[A.rank()]
    for i in range(3):
        A=F*A.apply_map(lambda x:x^5)
        dims.append(A.rank())
    print(r,dims,flush=True)
```

The square-zero Singer bound excludes the nonzero second iterate in every row. On prime-to-five abelian Bolza levels the known equality of the \(a\)-number and the five-rank defect makes nilpotent Frobenius zero, giving the same conclusion. The [two polar classes](../../Theorems/jacobians/two_polar_classes_measure_additive_roquette_descent.md) determine which row is required from the marked data.

For the last defect improvement, normalized trace along a prime-to-five Bolza leg splits off \(N_B\) of dimension two with \(F=0\). Write \(U\subset N_Y\) for the forced invariant module. Then \(FU\) lies in the complementary summand, so \(U\cap N_B\) injects into \(\ker(F|U)/(\ker(F|U)\cap FU)\). Its dimension is bounded by the number of length-one blocks of \(U\), namely \(\dim U-2\operatorname{rank}F+\operatorname{rank}F^2\). The four rows give 8, 1, 1 and 0. Taking the dimension of \(U+N_B\) gives the displayed bounds.
