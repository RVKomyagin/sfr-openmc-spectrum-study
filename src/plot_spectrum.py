import argparse
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


def main() -> None:
    parser = argparse.ArgumentParser(description="Plot spectrum (placeholder).")
    parser.add_argument("--in", dest="inp", required=True, help="Input run directory (e.g., results/demo).")
    args = parser.parse_args()

    run_dir = Path(args.inp).expanduser().resolve()
    summary_csv = run_dir / "summary.csv"
    if not summary_csv.exists():
        raise FileNotFoundError(f"summary.csv not found in {run_dir}. Run postprocess first.")

    df = pd.read_csv(summary_csv)

    # Placeholder figure: counts of cases per coolant type
    counts = df["coolant"].value_counts()

    fig_path = run_dir / "spectrum_placeholder.png"
    plt.figure()
    plt.bar(counts.index.astype(str), counts.values)
    plt.xlabel("coolant")
    plt.ylabel("number of cases")
    plt.title("Placeholder plot (will be replaced by real OpenMC spectrum plot)")
    plt.tight_layout()
    plt.savefig(fig_path, dpi=200)
    print(f"OK: wrote {fig_path}")


if __name__ == "__main__":
    main()
