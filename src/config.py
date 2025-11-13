from pathlib import Path

# This is the configuration file for the project
ROOT_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT_DIR / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
REPORTS_DIR = ROOT_DIR / "reports"
FIGURES_DIR = REPORTS_DIR / "figures"

PACKAGE_SHOW_URL = "https://admin.opendata.az/api/3/action/package_show"
DATASET_ID = "passenger-transportation-by-type-of-connection--in---compared-to-the-previous-year"
