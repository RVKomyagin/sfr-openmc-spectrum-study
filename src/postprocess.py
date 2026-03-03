import argparse
import json
from pathlib import Path

import pandas as pd


def main() -> None:
    parser = argparse.ArgumentParser(description="Postprocess run folders (skeleton).")
    parser.add_argument("--in", dest="inp", required=True, help="Input run directory (e.g., results/demo).")
    args = parser.parse_args()

    run_dir = Path(args.inp).expanduser().resolve()
    manifest_path = run_dir / "manifest.json"
    if not manifest_path.exists():
        raise FileNotFoundError(f"manifest.json not found in {run_dir}")

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))

    rows = []
    for item in manifest.get("cases", []):
        case_dir = Path(item["dir"])
        case_json = case_dir / "case.json"
        if not case_json.exists():
            continue
        case = json.loads(case_json.read_text(encoding="utf-8"))

        # Placeholder fields for future OpenMC results:
        # later we'll add keff, std_dev, beta_eff, etc.
        rows.append(
            {
                "name": case.get("name"),
                "state": case.get("state"),
                "coolant": case.get("coolant"),
                "cladding": case.get("cladding"),
            }
        )

    df = pd.DataFrame(rows).sort_values(["state", "cladding", "coolant", "name"])
    out_csv = run_dir / "summary.csv"
    df.to_csv(out_csv, index=False)
    print(f"OK: wrote {out_csv} with {len(df)} rows")


if __name__ == "__main__":
    main()
