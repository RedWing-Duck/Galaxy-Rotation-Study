"""Step L2, controls added after the pre-registered runs (disclosed in L2-REPORT.md): direction-averaged (conservative)
binary control; D2 binary with e = 0.1; disc star with a larger vertical excursion. Usage: python3 l2_controls.py"""
import json, sys, numpy as np
sys.path.insert(0, "/home/user/HFT/phase2-fT")
import l2_gate as L
from multiprocessing import Pool
TH = np.linspace(0, np.pi, 801); W = np.sin(TH) / np.trapezoid(np.sin(TH), TH)
def nubar(g):  # direction-averaged nu(|g + g_e|): central, depends on |g| only -> conservative control
    return float(np.trapezoid(L.nu(np.sqrt(g * g + L.GNE**2 + 2 * g * L.GNE * np.cos(TH))) * W, TH))
def control(_):
    from scipy.integrate import solve_ivp
    from scipy.interpolate import interp1d
    gg = np.logspace(-13, -7, 400); nb = interp1d(np.log(gg), [nubar(x) for x in gg], fill_value="extrapolate")
    m1, m2 = 1.4 / 1.5 * L.MSUN, 1.4 * 0.5 / 1.5 * L.MSUN; M = m1 + m2; a = np.sqrt(L.G * M / 10**-10.15); e = 0.5; ra = a * (1 + e)
    vrel = np.sqrt(L.G * M * L.nu(L.G * M / a**2) * (1 - e) / ra)
    def rhs(t, s):
        d = s[:2]; r = np.hypot(*d)
        a1 = float(nb(np.log(L.G * m2 / r**2))) * L.G * m2 / r**2; a2 = float(nb(np.log(L.G * m1 / r**2))) * L.G * m1 / r**2
        return np.concatenate([s[2:], -(a1 + a2) * d / r])
    T = 1e8 * L.YR; ts = np.linspace(0, T, 40001)
    sol = solve_ivp(rhs, (0, T), [ra, 0, 0, vrel], method="DOP853", rtol=1e-10, atol=1e-3, t_eval=ts)
    r = np.hypot(*sol.y[:2]); n = len(ts) // 10
    return dict(kind="direction-averaged control, 100 Myr", mean_sep_change=float(np.mean(r[-n:]) / np.mean(r[:n]) - 1), unbound=bool(r.max() > 10 * a))
def lowe(phi):
    # same as L.binary but e = 0.1 and 100 Myr: patch via a local copy
    import types
    code = open("/home/user/HFT/phase2-fT/l2_gate.py").read()
    ns = {"__file__": "/home/user/HFT/phase2-fT/l2_gate.py", "__name__": "x"}
    exec(code.replace("gint = 10 ** -10.15; a = np.sqrt(G * M / gint); e = 0.5", "gint = 10 ** -10.15; a = np.sqrt(G * M / gint); e = 0.1").replace('if __name__ == "__main__":', "if False:"), ns)
    b = ns["binary"](phi, years=1e8)
    return dict(kind=f"D2, e=0.1, 100 Myr, field at {phi} deg", mean_sep_change=b["mean_sep_change"], unbound=b["unbound"], cm_drift_over_a=b["cm_drift_over_a"])
def disc_big(_):
    code = open("/home/user/HFT/phase2-fT/l2_gate.py").read()
    ns = {"__file__": "/home/user/HFT/phase2-fT/l2_gate.py", "__name__": "x"}
    exec(code.replace("vz0 = 0.05 * vc * 1.0", "vz0 = 0.25 * vc").replace('if __name__ == "__main__":', "if False:"), ns)
    return dict(kind="disc star, vz0 = 0.25 vc", law=ns["disc_star"]("law"), newton=ns["disc_star"]("newton"))
if __name__ == "__main__":
    with Pool(4) as p:
        jobs = [p.apply_async(control, (0,)), p.apply_async(lowe, (0,)), p.apply_async(lowe, (90,)), p.apply_async(disc_big, (0,))]
        res = [j.get() for j in jobs]
    for r in res: print(r)
    json.dump(res, open("/home/user/HFT/phase2-fT/l2_controls_results.json", "w"), indent=1, default=float)
