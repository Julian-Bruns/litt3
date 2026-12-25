# Canonical tensors, Cartier operations, and markings

ID: `canonical_tensors`. Uses [base conventions](base_conventions.md)
and [correspondences](correspondences.md).

A weight-d regular canonical tensor on C is a section of omega_C^d,
d≥1. Etale maps identify the pullback canonical line bundle with that
of the source; all comparisons use this ACTUAL differential pullback.
Preserving a tensor means equality of pullbacks. Preserving its line
means equality up to a nonzero constant, not an arbitrary function.

Following [Krishnamoorthy, Definitions8.1 and8.6](https://msp.org/ant/2018/12-5/ant-v12-n5-p05-p.pdf#page=31),
an invariant line bundle is L=(L_X,L_Y,phi), with phi:f^*L_X≅g^*L_Y.
Its cohomology H^i(L) consists of pairs of endpoint classes whose
pullbacks agree under phi; H^0(L) is its space of invariant sections.
Its degree is the common pullback degree on Z. Write Ω for the
canonical invariant line bundle (omega_X,omega_Y,phi_can), and

    Pic0(X<-Z->Y)=ker(Pic0(X) x Pic0(Y) --f^*-g^*--> Pic0(Z)).

The canonical ring is R(C)=⊕_(d≥0)H^0(C,omega_C^d). Its intersection
A on the common cover equals ⊕_(d≥0)H0(Ω^d), embedded in R(Z) by the
actual pullbacks. If A=k[s], d=deg(s) is the primitive weight.
This polynomial-ring alternative is a theorem for coreless common covers.

For a tensor with uniform zero divisor eD, D reduced, e/d is the
zero-multiplicity/weight ratio. An *equal-weight-zero tensor* has
div(s)=dD. Its marking D has degree 2g(C)-2. A *canonically sized
marking* is any reduced divisor of that degree. This is a condition
on an actual finite point set, not an assertion that every common cover has one.
Write L_D=omega_C(-D).

If p|d, omega_C^d has the canonical Frobenius connection. In a local
frame e for omega_C^(d/p), nabla(ae^p)=e^p⊗da. A section is horizontal
when nabla(s)=0. If s is nonzero, eta=(nabla s)/s is a rational one-form.
Its regularity requires a separate argument (e.g. zeros divisible by p).

Ordinary Cartier C acts inverse-Frobenius-semilinearly on regular
one-forms. Relative Cartier is Katz's [Theorem7.2](https://web.math.princeton.edu/~nmk/old/nilpconn.pdf#page=27),
with relative Frobenius F:C→C^(p). The twisted operator C_n takes
weight pn+1 to weight n+1 by projection formula and inverse scalar twist;
locally, if a=Σ_(i=0)^(p-1)a_i^p t^i, then

    C_n(a(dt)^(pn+1))=a_(p-1)(dt)^(n+1).

An eigenform line is a one-dimensional subspace stable under Cartier;
its eigenvalue may be zero. Nonzero-eigenvalue and Cartier-zero cases
must not be conflated. A uniform zero divisor means the SAME positive
multiplicity at every zero, not merely equal total degree.

For an equal-weight-zero tensor, S_s and S_[s] denote the canonical
exact- and line-preserving quotients constructed by theorem
`canonical_marked_quotient`. Their existence is not a convention applied
to arbitrary higher-multiplicity tensors.
