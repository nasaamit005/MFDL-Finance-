# MFDL-Finance Streamlit Dashboard

A read-only interactive dashboard for exploring existing MFDL-Finance project artifacts.

## 1. Project layout

Place this dashboard in the MFDL-Finance project root, alongside the existing `data/`, `outputs/`, `logs/` and `notebooks/` folders.

```text
MFDL-Finance/
├── app.py
├── requirements.txt
├── README_DASHBOARD.md
├── .streamlit/
│   └── config.toml
├── data/
├── outputs/
│   ├── figures/
│   ├── tables/
│   ├── models/
│   ├── diagnostics/
│   ├── forecasts/
│   └── results/
├── logs/
└── notebooks/
```

The application recursively indexes CSV, Parquet and JSON files. It does not require the outputs to have one fixed filename convention. It uses filename and column-name heuristics to suggest suitable artifacts for each page. Review the selected artifact before interpreting a chart.

## 2. Install

Python 3.10 or newer is recommended.

### Windows PowerShell

```powershell
cd "C:\path\to\MFDL-Finance"
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### macOS / Linux

```bash
cd /path/to/MFDL-Finance
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## 3. Run

From the project root:

```bash
streamlit run app.py
```

Streamlit will print a local URL, normally `http://localhost:8501`.

## 4. Point to the project data directory

If `app.py` is inside the project root, the default root is the folder containing `app.py`.

To use a different data root:

### PowerShell

```powershell
$env:MFDL_DATA_ROOT = "D:\MFDL-Finance"
streamlit run app.py
```

### macOS / Linux

```bash
export MFDL_DATA_ROOT="/path/to/MFDL-Finance"
streamlit run app.py
```

You can also edit the **Project / data root** field in the dashboard sidebar.

## 5. Google Drive / Colab workflow

Your existing Colab project root is:

`/content/drive/MyDrive/MFDL-Finance`

For the simplest reliable deployment, download or synchronise the complete project folder from Google Drive to your computer, install the dashboard dependencies locally, and run Streamlit from that local copy.

A local Streamlit process cannot directly read the Colab runtime's `/content/drive` path. If you run Streamlit inside a Colab runtime, the application and data must both be accessible in that runtime, and you need a separately configured way to expose the Streamlit port. Do not expose a public tunnel without understanding its access controls.

## 6. Supported files

- `.csv`
- `.parquet` and `.pq`
- `.json`

The dashboard does not execute notebook files, load pickle objects, retrain models, or modify project artifacts.

## 7. Important interpretation notes

- Automatic artifact classification is heuristic, based on filenames and directory names. A file can be assigned to a broad category incorrectly.
- The dashboard displays the selected artifact's actual columns and values; it does not fabricate missing outputs.
- A chart is not proof that a model passed validation. Use the original section execution logs and validation manifests.
- Some project artifacts may have specialised schemas. Those may require a later, schema-specific dashboard adapter for exact domain visualisations.
- The dashboard is read-only with respect to the source files. Downloads are generated from the displayed table in memory.

## 8. Troubleshooting

### No artifacts found
Check the root path in the sidebar. Ensure the selected folder contains `outputs/`, `data/` or other folders with CSV, Parquet or JSON files.

### Parquet loading error
Install or upgrade PyArrow:

```bash
pip install --upgrade pyarrow
```

### Missing package
Activate the intended virtual environment and run:

```bash
pip install -r requirements.txt
```

### Refresh after generating new project outputs
Use **Refresh artifact index** in the sidebar.
