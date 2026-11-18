"""Post-processing for steep_switch.py (disclosed correction): the pre-registered pass rule 'Q2 <= 9e-27' was one-sided,
but Q2 can be negative for some switches; Cassini's 2 sigma interval is (3 +- 6)e-27, i.e. -3e-27 <= Q2 <= 9e-27
(3 sigma: -6e-27 <= Q2 <= 1.2e-26). A point passes only if both fitting shells pass (shell systematic)."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
r = json.load(open(os.path.join(HERE, "steep_switch_results.json")))
ok = lambda q, lo, hi: q is not None and lo <= q <= hi
for x in r["rows"]:
    x["cassini_2sigma_twosided"] = ok(x["Q2"], -3e-27, 9e-27)
    x["cassini_2sigma_both_shells"] = x["cassini_2sigma_twosided"] and ok(x["Q2_alt"], -3e-27, 9e-27)
    x["cassini_3sigma_twosided"] = ok(x["Q2"], -6e-27, 1.2e-26)
P = [x for x in r["rows"] if x["cassini_2sigma_twosided"]]; PB = [x for x in P if x["cassini_2sigma_both_shells"]]
post = dict(n_pass_2sigma_twosided=len(P), n_pass_2sigma_both_shells=len(PB),
            n_pass_3sigma_twosided=sum(x["cassini_3sigma_twosided"] for x in r["rows"]),
            rescue_twosided=[x for x in P if x["G1"] or x["G2"]],
            min_dchi2_among_pass=min(P, key=lambda x: x["dchi2_over_s"]) if P else None,
            min_dchi2_among_pass_both_shells=min(PB, key=lambda x: x["dchi2_over_s"]) if PB else None,
            G1_points=[{k: x[k] for k in ("gc", "n", "a0", "dchi2_over_s", "Q2", "Q2_alt")} for x in r["rows"] if x["G1"]],
            G2_Q2_range=[min(x["Q2"] for x in r["rows"] if x["G2"] and x["Q2"] is not None), max(x["Q2"] for x in r["rows"] if x["G2"] and x["Q2"] is not None)])
post["reading"] = "a steeper switch rescues the AQUAL form" if post["rescue_twosided"] else "no galaxy-acceptable switch passes Cassini"
r["post_twosided"] = post
json.dump(r, open(os.path.join(HERE, "steep_switch_results.json"), "w"), indent=1)
print(json.dumps({k: v for k, v in post.items() if k not in ("G1_points",)}, indent=1, default=str)[:2500]); print("G1", post["G1_points"])
