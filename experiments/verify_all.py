"""Consolidated machine-readable verification index.

Default mode validates the committed JSON artifacts and their negative-control fields.
Use --run to regenerate the expensive artifacts before checking them.
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ARTIFACTS = {
    "theorem_u": ("experiments/verify_theorem_u.py", "results/theorem_u_verification.json"),
    "invlim_state_controls": ("experiments/verify_invlim_state_controls.py", "results/invlim_state_controls.json"),
    "hardcore_repair": ("experiments/verify_hardcore_repair.py", "results/hardcore_repair_verification.json"),
    "exact_valuation_recursion": ("experiments/verify_exact_valuation_recursion.py", "results/exact_valuation_recursion.json"),
    "rho_invariance": ("experiments/verify_rho_invariance.py", "results/rho_invariance_verification.json"),
    "rho_mechanism": ("experiments/verify_rho_mechanism.py", "results/rho_mechanism_verification.json"),
    "unit_input_scaling": ("experiments/verify_unit_input_scaling.py", "results/unit_input_scaling_verification.json"),
    "inverse_limit_invariance": ("experiments/verify_invariance_proof.py", "results/invariance_proof_verification.json"),
    "norm_fourier_spectrum": ("experiments/verify_norm_fourier_spectrum.py", "results/norm_fourier_spectrum.json"),
    "joint_fourier_mixing": ("experiments/verify_joint_fourier_mixing.py", "results/joint_fourier_mixing.json"),
    "invlim2_qcompressed": ("experiments/invlim2_qcompressed_verify.py", "results/invlim2_qcompressed.json"),
    "invlim2_critical_ladder": ("experiments/verify_invlim2_critical_ladder.py", "results/invlim2_critical_ladder.json"),
    "invlim2_polar_lifting": ("experiments/verify_invlim2_polar_lifting.py", "results/invlim2_polar_lifting.json"),
    "invlim2_critical_states": ("experiments/verify_invlim2_critical_states.py", "results/invlim2_critical_states.json"),
    "invlim2_xor5_norm_law": ("experiments/verify_invlim2_xor5_norm_law.py", "results/invlim2_xor5_norm_law.json"),
    "invlim2_fixeda_completion": ("experiments/verify_invlim2_fixeda_completion.py", "results/invlim2_fixeda_completion.json"),
    "scaled_norm_xor": ("experiments/verify_scaled_norm_xor.py", "results/scaled_norm_xor.json"),
    "polar_binary_form": ("experiments/verify_polar_binary_form.py", "results/polar_binary_form.json"),
    "invlim2_triple_invariance": ("experiments/verify_invlim2_triple_invariance.py", "results/invlim2_triple_invariance.json"),
    "ternary_normunit_fourier": ("experiments/verify_ternary_normunit_fourier.py", "results/ternary_normunit_fourier.json"),
    "ternary_normunit_fourier_h45": ("experiments/verify_ternary_normunit_fourier_h45.py", "results/ternary_normunit_fourier_h45.json"),
    "nonunit_scaled_spectrum": ("experiments/verify_nonunit_scaled_spectrum.py", "results/nonunit_scaled_spectrum.json"),
    "nonunit_completion_classification": ("experiments/verify_nonunit_completion_classification.py", "results/nonunit_completion_classification.json"),
    "nonunit_signed_spectrum": ("experiments/verify_nonunit_signed_spectrum.py", "results/nonunit_signed_spectrum.json"),
    "critical_witness_fibers": ("experiments/verify_critical_witness_fibers.py", "results/critical_witness_fibers.json"),
    "critical_stripping": ("experiments/verify_critical_stripping.py", "results/critical_stripping.json"),
    "sixbit_refinement": ("experiments/verify_sixbit_refinement.py", "results/sixbit_refinement.json"),
    "input_spectrum": ("experiments/verify_input_spectrum.py", "results/input_spectrum.json"),
    "death_rank": ("experiments/verify_death_rank.py", "results/death_rank.json"),
    "regeneration_law": ("experiments/verify_regeneration_law.py", "results/regeneration_law.json"),
    "death_measure_exact": ("experiments/verify_death_measure_exact.py", "results/death_measure_exact.json"),
    "agent_artifacts": ("experiments/verify_agent_artifacts.py", "results/agent_artifacts_index.json"),
    "inner_sum": ("experiments/verify_inner_sum.py", "results/inner_sum.json"),
    "inner_sum_l4": ("experiments/verify_inner_sum_l4.py", "results/inner_sum_l4_exhaustive.json"),
    "rank_law": ("experiments/verify_rank_law.py", "results/rank_law.json"),
    "composition": ("experiments/verify_composition.py", "results/composition.json"),
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", action="store_true", help="regenerate artifacts before validation")
    args = ap.parse_args()
    rows = {}
    for name, (script, artifact) in ARTIFACTS.items():
        if args.run:
            proc = subprocess.run([sys.executable, str(ROOT / script)], cwd=ROOT)
            if proc.returncode != 0:
                rows[name] = {"artifact": artifact, "all_pass": False, "error": f"generator exited {proc.returncode}"}
                continue
        path = ROOT / artifact
        try:
            data = json.loads(path.read_text())
            rows[name] = {"artifact": artifact, "all_pass": bool(data.get("all_pass"))}
        except Exception as exc:
            rows[name] = {"artifact": artifact, "all_pass": False, "error": str(exc)}
    out = {
        "experiment": "consolidated verification index",
        "mode": "regenerated" if args.run else "cached-artifact-validation",
        "artifacts": rows,
        "all_pass": all(row["all_pass"] for row in rows.values()),
    }
    dest = ROOT / "results" / "verify_all.json"
    dest.write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps({"all_pass": out["all_pass"], "mode": out["mode"]}))
    return 0 if out["all_pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
