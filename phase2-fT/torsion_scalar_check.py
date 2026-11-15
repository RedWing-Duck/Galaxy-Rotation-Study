"""Re-derivation with a corrected contraction: T = 1/4 T^{rho mu nu} T_{rho mu nu} + 1/2 T^{rho mu nu} T_{nu mu rho} - T^rho_{rho mu} T_nu^{nu mu}.
(The earlier scripts raised the first index of T^{rho mu nu} twice in the second term.) Weak static field and flat FRW."""
import sympy as sp
def scalars(e, X, sub=None, series=None):
    R=range(4); eta=sp.diag(-1,1,1,1); g=e.T*eta*e; gi=g.inv(); E=e.inv()
    T=[[[sum(E[r,b]*(sp.diff(e[b,n],X[m])-sp.diff(e[b,m],X[n])) for b in R) for n in R] for m in R] for r in R]   # T^r_{mn}
    Tlow=[[[sum(g[r,s]*T[s][m][n] for s in R) for n in R] for m in R] for r in R]                                      # T_{rmn}
    Tup=[[[sum(gi[m,p]*gi[n,q]*T[r][p][q] for p in R for q in R) for n in R] for m in R] for r in R]                 # T^{rmn}
    S1=sum(Tup[r][m][n]*Tlow[r][m][n] for r in R for m in R for n in R)
    S2=sum(Tup[r][m][n]*Tlow[n][m][r] for r in R for m in R for n in R)
    v=[sum(T[r][r][m] for r in R) for m in R]
    S3=sum(gi[m,n]*v[m]*v[n] for m in R for n in R)
    Ts=sp.Rational(1,4)*S1+sp.Rational(1,2)*S2-S3
    if sub: Ts, S3 = Ts.subs(sub), S3.subs(sub)
    if series is not None: Ts, S3 = (sp.series(q, series, 0, 3).removeO() for q in (Ts, S3))
    return sp.factor(sp.simplify(Ts)), sp.factor(sp.simplify(S3))
t,x,y,z,eps=sp.symbols('t x y z epsilon'); X=[t,x,y,z]
Phi=sp.Function('Phi')(x,y,z); Psi=sp.Function('Psi')(x,y,z)
e=sp.diag(sp.sqrt(1+2*eps*Phi), sp.sqrt(1-2*eps*Psi), sp.sqrt(1-2*eps*Psi), sp.sqrt(1-2*eps*Psi))
Ts, TT = scalars(e, X, series=eps)
print('WEAK FIELD: T =', Ts); print('WEAK FIELD: T_mu T^mu =', TT)
P=sp.Symbol('P'); print('  with Psi=Phi (grad^2 -> P):', sp.simplify(Ts.subs(Psi,Phi).doit()))
a=sp.Function('a')(t); H=sp.Symbol('H')
Ts2, TT2 = scalars(sp.diag(1,a,a,a), X, sub={sp.diff(a,t): H*a})
print('FRW: T =', Ts2, '; T_mu T^mu =', TT2)
