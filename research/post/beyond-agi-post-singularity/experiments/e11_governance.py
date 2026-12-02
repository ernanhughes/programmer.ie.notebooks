"""E11 - Governance mechanisms on the diffusion-adjusted repeated game.

Each mechanism moves one lever; we report delta* (perfect and imperfect monitoring) against the
available delta. Baseline parameters are chosen so restraint is NOT sustainable without
intervention; the experiment asks which levers restore it. Illustrative comparative statics.
"""
import math
from dataclasses import asdict
from _common import save
from post_singularity import governance as gv

BASE = gv.GovParams(x=0.2, a=40.0, tau=3.0, lam=math.log(2) / 6, gamma=0.06, r=0.01, hazard=-math.log(0.95) / 3.0,
                    c_rate=25.0, detect=0.6, false_alarm=0.08)


def run():
    res = {}
    for name, prm in gv.mechanisms(BASE).items():
        res[name] = {"params": asdict(prm), **gv.evaluate(prm)}
    # sensitivity of baseline to gamma
    gam_sweep = []
    for g in [0.0, 0.02, 0.04, 0.06, 0.08, 0.1, 0.12]:
        from dataclasses import replace
        gam_sweep.append({"gamma": g, **gv.evaluate(replace(BASE, gamma=g))})
    save("e11", "governance", {"mechanisms": res, "gamma_sweep": gam_sweep}, asdict(BASE), "illustrative")
    return res


if __name__ == "__main__":
    for k, v in run().items():
        print(f"{k:24s} delta={v['delta']:.3f} d*perf={v['delta_star_perfect']:.3f} d*noisy={v['delta_star_noisy']:.3f} ok={v['sustainable_noisy']}")
