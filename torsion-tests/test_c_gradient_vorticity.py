"""Test C: what a gradient-vorticity coupling does to orbits. Rules: C-PREREGISTRATION.md.
Particle form L_h = kappa * m * grad(phi) . (r x v)/r^2 = kappa * m * v . A,  A = (grad(phi) x r)/r^2
=> a = -grad(Phi) + kappa * v x (curl A)   (magnetic-like: force perpendicular to v, does no work)."""
import json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
G = 4.30091e-6; M = 1e11; AMN, BMN = 3.0, 0.3
def Phi(p):
    x, y, z = p; return -G * M / np.sqrt(x * x + y * y + (AMN + np.sqrt(z * z + BMN * BMN)) ** 2)
def grad(f, p, h=1e-4):
    return np.array([(f(p + h * e) - f(p - h * e)) / (2 * h) for e in np.eye(3)])
VC8 = np.sqrt(8.0 * grad(Phi, np.array([8.0, 0, 0]))[0])
phi = lambda p: Phi(p) / VC8 ** 2                       # field shape: same flattened profile, dimensionless
def A(p):
    r2 = p @ p; return np.cross(grad(phi, p), p) / r2
def curlA(p, h=1e-3):
    J = np.array([(A(p + h * e) - A(p - h * e)) / (2 * h) for e in np.eye(3)])   # J[j] = dA/dx_j
    return np.array([J[1, 2] - J[2, 1], J[2, 0] - J[0, 2], J[0, 1] - J[1, 0]])
def acc(p, v, kappa):
    a = -grad(Phi, p)
    if kappa: a = a + kappa * np.cross(v, curlA(p))
    return a
def integrate(p, v, kappa, T, dt):
    out_p, out_v = [p.copy()], [v.copy()]
    for _ in range(int(T / dt)):
        k1p, k1v = v, acc(p, v, kappa); k2p, k2v = v + 0.5 * dt * k1v, acc(p + 0.5 * dt * k1p, v + 0.5 * dt * k1v, kappa)
        k3p, k3v = v + 0.5 * dt * k2v, acc(p + 0.5 * dt * k2p, v + 0.5 * dt * k2v, kappa); k4p, k4v = v + dt * k3v, acc(p + dt * k3p, v + dt * k3v, kappa)
        p = p + dt / 6 * (k1p + 2 * k2p + 2 * k3p + k4p); v = v + dt / 6 * (k1v + 2 * k2v + 2 * k3v + k4v); out_p.append(p.copy()); out_v.append(v.copy())
    return np.array(out_p), np.array(out_v)
out = {}
# 1. Spherical field: A is identically zero
sph = lambda p: -1.0 / np.sqrt(p @ p + 1.0)
pts = [np.array([8.0, 1.0, 2.0]), np.array([3.0, -4.0, 5.0])]
out["spherical_A"] = [float(np.linalg.norm(np.cross(grad(sph, q), q))) for q in pts]
# 2. Mid-plane circular orbit: force from the coupling, co vs counter
kap = 0.01 * VC8 * 8.0
mid = {}
for sense in (+1, -1):
    p0 = np.array([8.0, 0, 0]); v0 = np.array([0, sense * VC8, 0]); f = kap * np.cross(v0, curlA(p0))
    mid["co" if sense > 0 else "counter"] = dict(radial=float(f[0]), azimuthal=float(f[1]), vertical=float(f[2]), gravity_radial=float(-grad(Phi, p0)[0]))
out["midplane_force"] = dict(kappa=kap, **mid)
# 3. Inclined circular-start orbits: speed, and turning of the orbital plane, co vs counter, +kappa vs 0
period = 2 * np.pi * 8.0 / VC8; dt = period / 600; T = 8 * period
def run(inc_deg, sense, kappa):
    i = np.radians(inc_deg); p0 = np.array([8.0, 0, 0]); v0 = sense * VC8 * np.array([0, np.cos(i), np.sin(i)])
    P, V = integrate(p0, v0, kappa, T, dt); L = np.cross(P, V); Lh = L / np.linalg.norm(L, axis=1)[:, None]
    node = np.unwrap(np.arctan2(Lh[:, 1], Lh[:, 0]) if inc_deg > 0 else np.zeros(len(Lh)))
    t = np.arange(len(P)) * dt
    return dict(mean_speed=float(np.mean(np.linalg.norm(V, axis=1))), mean_R=float(np.mean(np.hypot(P[:, 0], P[:, 1]))),
                mean_z=float(np.mean(P[:, 2])), node_rate_rad_per_Gyr=float(np.polyfit(t, node, 1)[0] / 0.9778),
                incl_end_deg=float(np.degrees(np.arccos(abs(Lh[-1, 2])))), energy_drift=float(np.ptp(0.5 * np.sum(V ** 2, 1) + np.array([Phi(q) for q in P[::50]]).repeat(50)[:len(P)])))
orb = {}
for inc in (0, 30, 60, 90):
    for sense in (+1, -1):
        base = run(inc, sense, 0.0); withk = run(inc, sense, kap)
        key = f"inc{inc}_{'co' if sense > 0 else 'counter'}"
        orb[key] = dict(d_mean_speed=withk["mean_speed"] - base["mean_speed"], d_mean_R=withk["mean_R"] - base["mean_R"], d_mean_z=withk["mean_z"] - base["mean_z"],
                        d_node_rate=withk["node_rate_rad_per_Gyr"] - base["node_rate_rad_per_Gyr"], node_rate_base=base["node_rate_rad_per_Gyr"],
                        mean_speed_base=base["mean_speed"])
        o = orb[key]; print(f"{key:16s} d<|v|>={o['d_mean_speed']:+.4f} km/s  d<R>={o['d_mean_R']:+.4f}  d<z>={o['d_mean_z']:+.4f} kpc  d(node rate)={o['d_node_rate']:+.4f} rad/Gyr (base {o['node_rate_base']:+.3f})", flush=True)
out["orbits"] = orb; out["vc_8kpc"] = float(VC8); out["period_Gyr"] = float(period * 0.9778)
print("spherical |grad phi x r|:", out["spherical_A"]); print("midplane force:", out["midplane_force"])
json.dump(out, open(os.path.join(HERE, "test_c_results.json"), "w"), indent=1)
