# Marketing Campaign Performance Analysis

Reproducible portfolio case study using **entirely synthetic data**. Prepared for Ishaan Dhanda. These are educational results, not client work or demonstrated business impact.

## View immediately
Open `outputs/report.html` in a browser. The charts are embedded, so the report works offline. Outputs include PNG charts, CSV summaries, SQL query results and a machine-readable `summary.json`.

## Run the project
Use Python 3.12 (tested on 3.12.14). Open a terminal in this folder:
```bash
python -m venv .venv
# macOS/Linux: source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python analysis.py
```
The CSV inputs are already included. To regenerate the same synthetic inputs, run `python generate_data.py` and then `python analysis.py`. Generation overwrites only the supplied synthetic CSVs.

For the notebook, install Jupyter with `python -m pip install jupyter`, launch `jupyter notebook analysis.ipynb`, and select this environment. Start Jupyter in this project directory so relative imports resolve. The notebook contains the same analysis in staged cells, with saved execution output.

## Files and methods
- `data/`: CSV inputs; see `DATA_DICTIONARY.md` for row grain, fields and assumptions.
- `generate_data.py`: deterministic generator with a fixed random seed.
- `analysis.py`: cleaning, validation, metrics, charts, recommendations and reports.
- `analysis.ipynb`: staged, executed notebook version.
- `analysis.sql`: SQLite queries executed by the Python analysis against cleaned in-memory tables. Derived fields such as month and net revenue are created by Python first.
- `utils.py`: report/chart generation and SQL runner.
- `outputs/`: actual generated artifacts; existing named outputs are overwritten on rerun.

Key metric definitions, findings, decisions and limitations are in the report. Assertions reconcile independent SQL and Python calculations and stop on invalid inputs. This is descriptive analysis; recommendations are proposed experiments, not claims of implemented improvements.
