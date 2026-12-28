from pathlib import Path
import os

APP_NAME = "MFDL-Finance"

APP_SUBTITLE = (
    "Mathematical Foundations of Distributional Learning "
    "for Financial Markets"
)

APP_DESCRIPTION = (
    "Regime Detection, Volatility and Quantitative Risk"
)

PROJECT_ROOT = Path(
    os.getenv("MFDL_DATA_ROOT", Path(__file__).resolve().parents[1])
).expanduser().resolve()

MARKETS = [
    "Australia",
    "Brazil",
    "China",
    "Germany",
    "India",
    "Japan",
    "United Kingdom",
    "United States",
]

CORE_RETURNS_FILE = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "mfdl03_all_markets_processed_returns.csv"
)

OUTPUTS_ROOT = PROJECT_ROOT / "outputs"
FIGURES_ROOT = OUTPUTS_ROOT / "figures"
METADATA_ROOT = PROJECT_ROOT / "data" / "metadata"

NAVIGATION = [
    "Executive Overview",
    "Global Market Explorer",
    "Distributional Analytics",
    "Wasserstein Geometry",
    "Regime Detection",
    "Volatility Forecasting",
    "Quantitative Risk",
    "Model Benchmarking",
    "Validation & Data Centre",
]

COLORS = {
    "background": "#0B1020",
    "surface": "#121A2B",
    "surface_alt": "#182338",
    "border": "#26344B",
    "text": "#E8EEF8",
    "muted": "#91A0B8",
    "accent": "#67B7FF",
    "success": "#36C995",
    "warning": "#F4B860",
    "danger": "#F07878",
}
