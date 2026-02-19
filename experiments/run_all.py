from pathlib import Path
import papermill as pm
import os

REPO_ROOT = Path(__file__).resolve().parents[1]
os.chdir(REPO_ROOT)

NOTEBOOKS = [
    REPO_ROOT / "notebooks/03b_building_datasets.ipynb",
    REPO_ROOT / "notebooks/04_modelling.ipynb",
]

OUT_DIR = REPO_ROOT / "results/run_notebooks"
OUT_DIR.mkdir(parents=True, exist_ok=True)

def main():
    for nb_path in NOTEBOOKS:
        if not nb_path.exists():
            raise FileNotFoundError(f"Missing notebook: {nb_path}")

        out_nb = OUT_DIR / f"{nb_path.stem}__executed.ipynb"
        print(f"Running {nb_path} -> {out_nb}")

        pm.execute_notebook(
            input_path=str(nb_path),
            output_path=str(out_nb),
            parameters={},
            log_output=True,
        )

if __name__ == "__main__":
    main()