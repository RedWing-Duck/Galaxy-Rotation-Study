"""R8-5 Part B: CMB TT, Planck 2018 LCDM vs the same universe with no dark matter (the candidate at recombination = GR + baryons,
per Part A: G_eff/G = 1 at z = 1100). Pre-registration: R8-5-PREREGISTRATION.md (Part B). Run after John approved installing CAMB.
Data: data/planck_TT_binned.txt (83 bins). Overall amplitude fitted to each model; diagonal errors. Usage: python3 r8_5b_cmb.py"""
import json, os
import numpy as np
import camb
HERE = os.path.dirname(os.path.abspath(__file__))


def spectrum(omch2):
    p = camb.CAMBparams()
    p.set_cosmology(H0=67.4, ombh2=0.0224, omch2=omch2, tau=0.054, omk=0)
    p.InitPower.set_params(As=2.1e-9, ns=0.965)
    p.set_for_lmax(2600, lens_potential_accuracy=1)
    r = camb.get_results(p)
    cl = r.get_cmb_power_spectra(p, CMB_unit="muK")["total"][:, 0]        # D_l = l(l+1)C_l/2pi, lensed
    return cl, dict(age_Gyr=float(r.get_derived_params()["age"]), zstar=float(r.get_derived_params()["zstar"]),
                    theta_star_100=float(r.get_derived_params()["thetastar"]), omega_lambda=float(r.omega_de))


def main():
    d = np.loadtxt(os.path.join(HERE, "data", "planck_TT_binned.txt"))
    l, Dl, em, ep, best = d[:, 0], d[:, 1], d[:, 2], d[:, 3], d[:, 4]
    err = 0.5 * (em + ep)
    out = dict(n_bins=len(l))
    models = {}
    for lab, omc in (("LCDM (Planck 2018)", 0.120), ("baryons only (no dark matter)", 0.0)):
        cl, info = spectrum(omc)
        m = np.interp(l, np.arange(len(cl)), cl)
        A = float(np.sum(m * Dl / err**2) / np.sum(m * m / err**2))          # best amplitude
        chi2 = float(np.sum(((Dl - A * m) / err) ** 2)); chi2_A1 = float(np.sum(((Dl - m) / err) ** 2))
        ipk = int(np.argmax(cl[50:500])) + 50
        models[lab] = dict(chi2_amp_fitted=chi2, amplitude=A, chi2_amp_1=chi2_A1, first_peak_l=ipk, first_peak_Dl=float(cl[ipk]),
                           Dl_at_l_220=float(cl[220]), Dl_at_l_540=float(cl[540]), Dl_at_l_810=float(cl[810]), **info,
                           binned_model=(A * m).tolist())
        print(lab, {k: (round(v, 3) if isinstance(v, float) else v) for k, v in models[lab].items() if k != "binned_model"}, flush=True)
    out["models"] = models
    out["sanity_LCDM_vs_file_bestfit_max_rel_diff"] = float(np.max(np.abs(np.array(models["LCDM (Planck 2018)"]["binned_model"]) - best) / best))
    dchi2 = models["baryons only (no dark matter)"]["chi2_amp_fitted"] - models["LCDM (Planck 2018)"]["chi2_amp_fitted"]
    out["dchi2_baryons_minus_LCDM"] = dchi2
    out["reading"] = "baryons-only (the candidate at recombination) excluded" if dchi2 > 100 else "reported as found (not excluded by the rule)"
    out["data"] = dict(l=l.tolist(), Dl=Dl.tolist(), err=err.tolist())
    print("sanity max rel diff vs Planck best fit: %.3f" % out["sanity_LCDM_vs_file_bestfit_max_rel_diff"])
    print("dchi2 = %.1f ->" % dchi2, out["reading"])
    json.dump(out, open(os.path.join(HERE, "r8_5b_results.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
