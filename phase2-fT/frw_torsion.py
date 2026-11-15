"""Torsion scalar T and vector-torsion contraction T_mu T^mu for a flat FRW tetrad (c=1), same definitions as torsion-tests/tegr_weak_field.py."""
import sympy as sp
t,x,y,z=sp.symbols('t x y z'); X=[t,x,y,z]; a=sp.Function('a')(t)
e=sp.diag(1,a,a,a); eta=sp.diag(-1,1,1,1); g=e.T*eta*e; gi=g.inv(); E=e.inv(); R=range(4)
T=[[[sum(E[r,b]*(sp.diff(e[b,n],X[m])-sp.diff(e[b,m],X[n])) for b in R) for n in R] for m in R] for r in R]
Tl=[[[sum(g[r,s]*T[s][m][n] for s in R) for n in R] for m in R] for r in R]
Tuu=[[[sum(gi[m,p]*gi[n,q]*T[r][p][q] for p in R for q in R) for n in R] for m in R] for r in R]
S1=sum(Tuu[r][m][n]*Tl[r][m][n] for r in R for m in R for n in R)
S2=sum(sum(gi[r,s]*Tuu[s][m][n] for s in R)*Tl[n][m][r] for r in R for m in R for n in R)
vec=[sum(T[r][r][m] for r in R) for m in R]
S3=sum(gi[m,n]*vec[m]*vec[n] for m in R for n in R)
H=sp.Symbol('H'); sub={sp.diff(a,t): H*a}
print('T scalar (FRW) =', sp.simplify((sp.Rational(1,4)*S1+sp.Rational(1,2)*S2-S3).subs(sub)))
print('T_mu T^mu (FRW) =', sp.simplify(S3.subs(sub)), '; T_mu =', [sp.simplify(v.subs(sub)) for v in vec])
