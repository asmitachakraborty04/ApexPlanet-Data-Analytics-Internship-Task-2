"""Functions for loading the project source workbook."""

from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_DATASET_PATH = (
    PROJECT_ROOT / "dataset" / "ApexPlanet_DataAnalytics_Dataset.xlsx"
)
DEFAULT_SHEET_NAME = "Sales_Dataset"


def load_sales_dataset(
    path: str | Path = DEFAULT_DATASET_PATH,
    sheet_name: str = DEFAULT_SHEET_NAME,
) -> pd.DataFrame:
    """Load the requested sales worksheet without modifying the source workbook."""
    dataset_path = Path(path)
    if not dataset_path.is_file():
        raise FileNotFoundError(f"Dataset workbook not found: {dataset_path}")

    with pd.ExcelFile(dataset_path) as workbook:
        if sheet_name not in workbook.sheet_names:
            available = ", ".join(workbook.sheet_names)
            raise ValueError(
                f"Worksheet {sheet_name!r} not found in {dataset_path}. "
                f"Available worksheets: {available}"
            )

        return pd.read_excel(workbook, sheet_name=sheet_name)
