"""Eliminate the sign-free v-coordinate on the Raynaud theta chart."""
base = GF(5)
L.<z> = PolynomialRing(base)
f0 = z^5 + z^3 + 2*z + 2
K.<a> = GF(5^5, modulus=f0)
R.<s,t> = PolynomialRing(K, order='degrevlex')
W.<w> = PolynomialRing(R)
P.<x> = PolynomialRing(W)
f = x^5 + x^3 + 2*x + 2
u = x^2-s*x+t

def block(poly, residue):
    return sum(poly[j]*x^((j-residue)//5)
               for j in range(residue, poly.degree()+1, 5))

def theta_polynomial(v):
    ps = [x^j*f^2 for j in range(7)]
    rows = [[block(q,4)[j] for q in ps] for j in range(3)]
    for i in range(4):
        r = [block(q,i) % u for q in ps]
        rows.append([v[1]*z[0] - v[0]*z[1] for z in r])
    return matrix(W,rows).det()

theta = theta_polynomial(x+w)
rem = f % u
A, B, C = R(rem[1]), R(-2*rem[0]), R(-t*rem[1]-s*rem[0])
KU = A*w^2+B*w+C
# Pseudoreduce theta modulo KU, keeping only a common A-power denominator.
rest = theta
while rest.degree()>=2:
    rest = A*rest - rest.leading_coefficient()*KU*w^(rest.degree()-2)
D,E = rest[1],rest[0]
g = gcd(D,E)
while g.degree()>0 and g.divides(A^3):
    D,E = D//g,E//g
    g=gcd(D,E)
projection = A*E^2-B*E*D+C*D^2
print('Degree and factors of theta projection:', projection.degree(), [(p.degree(),e) for p,e in projection.factor()],flush=True)
print('gcd(D,E) factors:', [(p.degree(),e) for p,e in g.factor()],flush=True)
print('Frob: branch factors',[(p.degree(),e) for p,e in A.factor()],flush=True)
P2.<xx> = PolynomialRing(R)
f2 = xx^5+xx^3+2*xx+2
u2 = xx^2-s*xx+t
boundary = A*D*(s*D-2*E)*u2.resultant(f2)

def translated_equation(d, comp):
    cmp = comp.parent().ideal(comp).groebner_basis()
    def red(q):
        return R(q).reduce(cmp)
    def powers(p, m):
        out = [R(1)]
        for _ in range(m):
            out.append(red(p*out[-1]))
        return out
    ds = d % u2
    rd = red(ds[0]*(ds[0]+s*ds[1])+t*ds[1]^2)
    if not rd:
        return None
    invnum = ds[0]+s*ds[1]-ds[1]*xx
    b = d * (((D*xx-E)*invnum) % u2)
    q = ((s*D-2*E)*D*rd^2*f2 - A*b^2) // (u2*d)
    q0, q1, q2 = map(red, (q[0], q[1], q[2]))
    if not q2:
        return None
    v0 = red(-b[0]*q2^2 + b[2]*q0*q2 - b[3]*q0*q1)
    v1 = red(-b[1]*q2^2 + b[2]*q1*q2 - b[3]*(q1^2-q0*q2))
    b2_f = red((q2*xx^2+q1*xx+q0).resultant(f2))
    if not b2_f:
        return None
    terms = [(i,j,c,coeff) for c, coeffs in enumerate(theta.list())
             for (i,j), coeff in R(coeffs).dict().items()]
    m = max(i+j for i,j,c,_ in terms)
    sn,tn,stden = powers(-q1,m), powers(q0,m), powers(q2,m)
    u0,u1 = powers(v0,4), powers(v1,4)
    output = sum(coeff*red(red(sn[i]*tn[j])*red(stden[m-i-j]*red(u0[c]*u1[4-c])))
                 for (i,j,c,coeff) in terms)
    return red(output), (rd,q2,b2_f)

comps = [comp for comp,mult in projection.factor() if not comp.divides(boundary)]
assert len(comps) == 1 and comps[0].degree() == 8
print('Projection chart component degrees:',[p.degree() for p in comps],flush=True)
