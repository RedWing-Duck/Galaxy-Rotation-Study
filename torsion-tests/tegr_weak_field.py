import sympy as sp
t,x,y,z,eps=sp.symbols('t x y z epsilon'); X=[t,x,y,z]
Phi=sp.Function('Phi')(x,y,z); Psi=sp.Function('Psi')(x,y,z)
e=sp.diag(sp.sqrt(1+2*eps*Phi), sp.sqrt(1-2*eps*Psi), sp.sqrt(1-2*eps*Psi), sp.sqrt(1-2*eps*Psi))
eta=sp.diag(-1,1,1,1); g=e.T*eta*e; gi=g.inv(); E=e.inv()
R=range(4)
T=[[[sum(E[r,a]*(sp.diff(e[a,n],X[m])-sp.diff(e[a,m],X[n])) for a in R) for n in R] for m in R] for r in R]
Tl=[[[sum(g[r,s]*T[s][m][n] for s in R) for n in R] for m in R] for r in R]
Tuu=[[[sum(gi[m,a]*gi[n,b]*T[r][a][b] for a in R for b in R) for n in R] for m in R] for r in R]  # T^r_{..} with m,n raised
S1=sum(Tuu[r][m][n]*Tl[r][m][n] for r in R for m in R for n in R)
S2=sum(sum(gi[r,s]*Tuu[s][m][n] for s in R)*Tl[n][m][r] for r in R for m in R for n in R)
vec=[sum(T[r][r][m] for r in R) for m in R]
S3=sum(gi[m,n]*vec[m]*vec[n] for m in R for n in R)
def lead(ex): return sp.factor(sp.simplify(sp.series(ex,eps,0,3).removeO()))
print('T scalar =', lead(sp.Rational(1,4)*S1+sp.Rational(1,2)*S2-S3))
print('T_mu T^mu =', lead(S3))
