import argparse
from pathlib import Path
import yaml
import json
from datetime import datetime


def load_cases(path: Path) -> list[dict]:
    with path.open("r", encoding="utf-8") as f:
        data = yaml.safe_load(f)
    if not data or "cases" not in data:
        raise ValueError("YAML must contain top-level key 'cases'.")
    if not isinstance(data["cases"], list):
        raise ValueError("'cases' must be a list.")
    return data["cases"]


def main() -> None:
    parser = argparse.ArgumentParser(description="Run case matrix (skeleton).")
    parser.add_argument("--cases", required=True, help="Path to YAML with case definitions.")
    parser.add_argument("--out", required=True, help="Output directory for results.")
    args = parser.parse_args()

    cases_path = Path(args.cases).expanduser().resolve()
    out_dir = Path(args.out).expanduser().resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    cases = load_cases(cases_path)

    run_manifest = {
        "timestamp_utc": datetime.utcnow().isoformat() + "Z",
        "cases_file": str(cases_path),
        "out_dir": str(out_dir),
        "cases": [],
    }

    for case in cases:
        name = case.get("name", "unnamed_case")
        case_dir = out_dir / name
        case_dir.mkdir(parents=True, exist_ok=True)

        # Placeholder for future OpenMC run:
        # - build model XMLs into case_dir
        # - call openmc.run(cwd=case_dir) or subprocess
        # For now, just write case metadata.
        (case_dir / "case.json").write_text(json.dumps(case, indent=2), encoding="utf-8")

        run_manifest["cases"].append({"name": name, "dir": str(case_dir)})

    (out_dir / "manifest.json").write_text(json.dumps(run_manifest, indent=2), encoding="utf-8")
    print(f"OK: prepared {len(cases)} case folders in {out_dir}")


if __name__ == "__main__":
    main()
