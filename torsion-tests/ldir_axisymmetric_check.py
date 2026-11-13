import sympy as sp
t,x,y,z,eps=sp.symbols('t x y z epsilon',real=True); X=[t,x,y,z]
R=sp.sqrt(x**2+y**2)
P=sp.Function('P'); F=sp.Function('F'); w=sp.Function('w'); Q=sp.Function('Q')
Phi=P(R,z); Psi=Q(R,z); phi=F(R,z); om=w(R,z)          # axisymmetric gravity, field, angular speed
# vector torsion T_nu for static diagonal tetrad (from tegr_weak_field.py), leading order in eps
e=sp.diag(sp.sqrt(1+2*eps*Phi), sp.sqrt(1-2*eps*Psi), sp.sqrt(1-2*eps*Psi), sp.sqrt(1-2*eps*Psi)); E=e.inv(); Rg=range(4)
T=[[[sum(E[r,a]*(sp.diff(e[a,n],X[m])-sp.diff(e[a,m],X[n])) for a in Rg) for n in Rg] for m in Rg] for r in Rg]
Tv=[sp.series(sum(T[r][r][m] for r in Rg),eps,0,2).removeO() for m in Rg]
# steady rotating flow, covariant velocity to leading order: u_0 = -(1 + eps*(Phi + v^2/2)), u_i = v_i
vx,vy=-om*y, om*x
u=[-(1+eps*(Phi+(vx**2+vy**2)/2)), vx, vy, 0]
Om=[[sp.diff(u[n],X[m])-sp.diff(u[m],X[n]) for n in Rg] for m in Rg]
dphi=[sp.diff(phi,c) for c in X]
L=0
for m in Rg:
  for n in Rg:
    for r in Rg:
      for s in Rg:
        lc=sp.LeviCivita(m,n,r,s)
        if lc: L+=lc*dphi[m]*Tv[n]*Om[r][s]
print('L_dir (leading order) =', sp.simplify(sp.expand(L)))
