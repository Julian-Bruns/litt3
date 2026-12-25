# Proof by completing the three sheets together

[Statement](../../Theorems/tango/a_digit_test_for_one_moving_remainder_on_artin_schreier_cubics_and_their_involution_quotients.md)

The cubic is unramified on the affine line with jump \(d\) at infinity. Thus \(\operatorname{div}_Y(dx)=(2d-4)\infty\), and \(Y\) has three-rank zero by Deuring–Shafarevich. The involution when present fixes infinity and \((0,0)\), giving the stated genera.

Conversely, consider a trigonal map as in the scope assertion. Its Galois closure \(Y\) is cyclic cubic over a line. In the non-Galois case every transposition acts by \(-1\) on the space of regular Cartier-fixed forms on \(Y\). Indeed invariants descend by tame trace to the corresponding copy of \(X\), which has [three-rank zero](a_moving_single_remainder_and_the_last_nonzero_cartier_power.md). Hence the cyclic group acts trivially on these forms.

If the cyclic cubic branched at two or more points, take two of them at zero and infinity, and an Artin–Schreier coordinate \(y\) with reduced poles. Then \(y\,dx/x\) is regular. At a pole of order \(j\) downstairs the different \(2j+2\) pays for a pole of order \(j\) of \(y\) upstairs and at most three more. Its translate differs by \(dx/x\), a nonzero Cartier-fixed form. This difference persists under every Cartier power, contradicting trivial action on the eventual image, which is spanned by fixed forms by semilinear descent. Thus there is one branch point. Put the unique branch at infinity and choose the base involution \(x\mapsto-x\). Taking the odd part of \(y\) preserves the translation action after normalizing the sign. Subtracting odd Artin–Schreier coboundaries gives the stated model. In the cyclic case three-rank zero gives one pole directly.

## What the three remainders require

The degree condition gives \(d\equiv1\bmod3\). Take a general nonzero \(s\) on the line with coordinate \(x\) or \(x^2\), respectively. Suppose the three points in this fibre carry their singleton classes. Pull one to \(Y\) and translate by \(y\mapsto y+1\). These three distinct classes have a [unique triple coordinate](../../Theorems/tango/tango_pairs_and_five_term_relations_in_characteristic_three.md#every-triple-and-the-first-dependence) \(t\), with representatives \((t-j)dt\). Label so \(t\mapsto t+1\) under translation. In the quotient case take the pulled-back class as label zero. Then the involution sends \(t\) to \(-t\). Hence \(t=y-g(x)\), with \(g\) odd in that case.

Translation permutes the remainders over the general fibre, as required in the cyclic case, and the involution fixes the pulled-back class in the other case. The sum of the three logarithmic derivatives in the \(dx\) frame is \(d\log(t^3-t)\). For \(k=1\) its residues are one above \(s\), zero elsewhere. For \(k=2\) they are one over \(x^2=s\) and over \(x=0\). Indeed the three translated degree 2 approximate covers (not unramified) contribute the three different points over zero and three times infinity to the remainders. There are no other residues. Since \(Y\) has three-rank zero, equality of residues gives equality of these logarithmic forms. Thus
\[
 t^3-t=w_s(x) T(x)^3,\qquad
 w_s=\begin{cases}x-s&k=1,\\ x^3-sx&k=2.\end{cases}
\]
The ratio is a cube already on the line by separability. The function \(T\) is even for \(k=2\). It has no finite pole. A pole of order \(l\) gives a term of order \(-(3l-1)\) with nonzero coefficient since \(w_s'\) is a nonzero constant. But \(F-g^3+g\) then has \(g\) of pole order at most \(l\), which is impossible. In particular \(g\) is polynomial too.

Conversely suppose this identity can be achieved by polynomials \(T,g\). The coordinate \(t=y-g\) has \(dt\) a nonzero constant times \(T^3dx\), so \(t\,dx\) is exact. At each finite zero of \(t\) its order equals that of \(w_s T^3\). In the cyclic case translate \(t\) by a constant in \(\mathbf F_3\) to pick any desired sheet over \(s\). Its pole order at infinity is \(d\) since the right side is a polynomial of degree one modulo three representing the same Artin–Schreier class as \(F\). Thus the remainder of \(t\,dx\) is the desired singleton.

For \(k=2\) take \(g\) odd by adjusting its constant. Then \(t\,dx\) descends and is exact downstairs by trace. The degree of \(w_s T^3\) is \(d+2\), since after subtracting \((xT)^3-xT\) its top term has degree \(1+3\deg T=d>1\). Hence \(t\,dx\) has order \(d-6\equiv1\) at infinity and has a remainder at \((0,0)\). Both disappear in descent, leaving one point over \(s\). For any chosen sheet at \(x^2=s\) one may add \(c x\) to \(t\), where \(s c^3=c\). This changes \(T\) to \(T+c\) and the three choices realize all sheets. In both cases an infinite set of points suffices by the moving-remainder theorem.

## Which terms survive reduction

Reduce polynomials modulo \(g^3-g\) and constants. Each monomial of \(T\) gives one pair of terms
\[
          B_n x^n-\tau B_n x^{h(n)},\qquad
          n=3i+1,\quad i\ge0,\quad
          (h(n),\tau)=
          \begin{cases}
             (n-1,s)&k=1,\\
             (n+2,1/s)&k=2.
          \end{cases}
\]
Here \(i\) is even for \(k=2\), and \(B_n\) is an arbitrary scalar, the cube of the coefficient at \(x^i\) multiplied by \(1\) or by \(-s\). Drop constant terms. A positive \(h(n)=3^v j\), \(3\nmid j\), sends \(-(\tau B_n)^{1/3^v}\) to exponent \(j\). Always \(j<n\) except for the loop \(n=1,\ k=2\), which gives a surjective additive equation over the ground field.

Thus starting from each nonzero \(c_n\), follow the successive reduced exponents. Every visited exponent must be one modulo three, and this condition suffices by descending substitution. For necessity at a general \(\tau\), no two contributions to a forbidden exponent cancel identically. A chain has a coefficient times a power of \(\tau\) whose exponent is the sum of \(3^{-v}\) over the successive **suffix sums** \(v\) of its positive valuations, including the last valuation itself. The ternary digits recover all these valuations, and from the endpoint they recover the chain backwards by \(h(n)=3^v j\). The direct coefficient has exponent zero.

For \(k=1\) a step deletes the lowest one and following zeros. For \(k=2\) it adds two to a units digit one and carries across the following twos, then removes trailing zeros. The next digit must have been zero, allowing leading zeros. These are precisely the two claimed rules.

## Last Cartier power

The monomial basis on \(Y\) consists of
\[
 x^i dx\quad(3i\le2d-4),\qquad y x^j dx\quad(3j\le d-4)
\]
for nonnegative indices, by the orders at infinity and the genus. For \(k=2\) retain odd \(i\), even \(j\). At the \(b\)-th Cartier power put \(N=3^b\). Only exponents \(N-1\bmod N\) survive, with \(x^{Na+N-1}dx\) giving \(x^a dx\). Expand \(y=y^N-\sum_{\ell=0}^{b-1} F^{3^\ell}\).

Write \(Q=3^e\). In case one, \(Q+1\le d\le(3Q-1)/2\). At \(N=Q\) neither \(i\) nor \(j\) reaches \(Q-1\), and \(j+(3^\ell n\bmod Q)\le (Q-3)/2+(Q-1)/2\) for all supported \(n\). In case two, \(2Q+1\le d\le3Q-2\), so \(i\le2Q-3,\ j\le Q-2\). The sum of \(j\) and the reduced digit block is odd and below \(2Q-1\), excluding \(Q-1\) as well. The power vanishes.

Now take \(N=Q/3\). The pure monomials give precisely \(1,x\) times \(dx\) or \(x,x^3\) times \(dx\), and \(j=N-1\) gives \(y\,dx\). For each term from \(F^{3^\ell}\) put \(v=e-1-\ell\), write \(n=3^v a+r\), \(0<r<3^v\). The unique allowed \(j\) is
\[
                        j=kN-1-3^\ell r .
\]
Indeed for \(k=1\) the next possibility exceeds the bound on \(j\), and for \(k=2\) parity chooses the displayed one. These indices distinguish \((v,r)\) since \(3\nmid r\). The resulting form has coefficients \(-c_n^{1/3^v}\) at \(x^{a+k-1}dx\). The first two monomial outputs already account for \(a=0,k\), the only possibilities up to \(k\). This proves the formula. For each \(v\) the column containing \(c_d\) has highest row \(\lfloor d/3^v\rfloor>k\), distinct for the \(e-1\) choices. This proves the bound and the monomial assertion.
