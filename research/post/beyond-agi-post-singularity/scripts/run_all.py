"""Run every experiment, then regenerate figures and the results manifest."""
import importlib.util
import json
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXPS = ["e01_rand_baseline", "e02_continuous_payoffs", "e05_repeated_games", "e06_verification", "e07_innovation_networks",
        "e08_concentration", "e09_externalities", "e10_constraints", "e11_governance", "e12_adaptation",
        "e13_empirical_diffusion", "e14_comparative_framework"]


def main():
    sys.path.insert(0, str(ROOT / "experiments"))
    timings = {}
    for name in EXPS:
        t0 = time.time()
        spec = importlib.util.spec_from_file_location(name, ROOT / "experiments" / f"{name}.py")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        mod.run()
        timings[name] = round(time.time() - t0, 2)
        print(f"{name}: {timings[name]}s")
    subprocess.run([sys.executable, str(ROOT / "scripts" / "generate_figures.py")], check=True)
    from _common import digest
    manifest = {"experiments": timings, "artifacts": {}}
    for p in sorted((ROOT / "results").glob("e*/*.json")):
        doc = json.loads(p.read_text())
        manifest["artifacts"][str(p.relative_to(ROOT))] = {"evidence_type": doc["evidence_type"], "sha256_results": digest(p)}
    (ROOT / "results" / "manifest.json").write_text(json.dumps(manifest, indent=2))
    print("manifest written:", len(manifest["artifacts"]), "artifacts")


if __name__ == "__main__":
    main()
