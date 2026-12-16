"""Shallow consistency check for parallel-agent deliverable artifacts.

Each agent artifact carries internal exact controls. This check does not
re-run the expensive enumerations; it validates that every committed
results/agent_*.json parses and that any top-level pass-flag present is
truthy, and records which control sections each artifact carries.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "results" / "agent_artifacts_index.json"

PASS_FLAGS = ("all_pass", "all_controls_pass", "all_exact_checks_pass")


def main():
    rows = {}
    ok = True
    for path in sorted((ROOT / "results").glob("agent_*.json")):
        name = path.name
        try:
            data = json.loads(path.read_text())
        except Exception as exc:  # noqa: BLE001
            rows[name] = {"parse_ok": False, "error": str(exc)}
            ok = False
            continue
        flags = {k: bool(data.get(k)) for k in PASS_FLAGS if k in data}
        flags_ok = all(flags.values()) if flags else True
        rows[name] = {
            "parse_ok": True,
            "pass_flags": flags,
            "flags_ok": flags_ok,
            "top_level_keys": sorted(data.keys())[:12],
        }
        ok = ok and flags_ok
    result = {"all_pass": ok, "artifacts": rows, "mode": "shallow-agent-artifact-consistency"}
    OUT.write_text(json.dumps(result, indent=2))
    print(json.dumps({"all_pass": ok, "mode": result["mode"], "count": len(rows)}))
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
