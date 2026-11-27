# INSE 6120 Project

This folder contains the project source, course materials, processed datasets,
analysis outputs, and scripts. Raw HAR captures are not included.

## Run the project

Clone the repository, then change to this directory:

```bash
git clone https://github.com/gorantlamanoj02/Concordia-Graduate-Resources.git
cd "Concordia-Graduate-Resources/INSE 6120/INSE 6120 Project"
```

Create an isolated Python environment and install the pinned dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

The processed primary dataset and analysis outputs are included, so the
analysis and presentation can be regenerated without the raw captures. Run
these scripts from this directory, in order:

```bash
SCRIPTS="01_FINAL_PROJECT_FILES/03_Python_Scripts/scripts"
python "$SCRIPTS/03_domain_analysis.py"
python "$SCRIPTS/04_endpoint_analysis.py"
python "$SCRIPTS/05_status_analysis.py"
python "$SCRIPTS/06_domain_classification.py"
python "$SCRIPTS/09_generate_graphs.py"
python "$SCRIPTS/10_improve_graphs.py"
python "$SCRIPTS/11_generate_presentation.py"
```

On Windows, activate the environment with `.venv\Scripts\activate` and run the
same Python commands in PowerShell, setting `$SCRIPTS` to the scripts path.

The scripts locate project files relative to their own location, so they do not
depend on a specific clone location. They read the included 983-request primary
dataset and write outputs to the existing analysis folders under
`01_FINAL_PROJECT_FILES`.

## Data and reproducibility notes

- The raw HAR captures are intentionally excluded from this repository. The
  processed datasets and results are included. Steps 1, 2, 7, and 8 require
  those captures; place your authorized copies in
  `01_FINAL_PROJECT_FILES/02_Original_Captures/captures` to run them.
- Capture SHA-256 values in the checked-in manifests refer to the original
  source captures.
- Analysis datasets, figures, and the report are included as the submitted
  results. The commands above regenerate the analysis outputs that do not
  require raw captures.
