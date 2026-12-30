"""Reusable descriptive-analysis helpers."""

from collections.abc import Sequence

import pandas as pd


def numeric_summary(
    data: pd.DataFrame, columns: Sequence[str] | None = None
) -> pd.DataFrame:
    """Calculate descriptive statistics and Tukey IQR flags for numeric columns."""
    selected = list(columns) if columns is not None else list(
        data.select_dtypes(include="number").columns
    )
    rows = []

    for column in selected:
        if column not in data.columns:
            raise ValueError(f"Column not found: {column}")
        if not pd.api.types.is_numeric_dtype(data[column]):
            raise TypeError(f"Column is not numeric: {column}")

        values = data[column].dropna()
        if values.empty:
            rows.append(
                {
                    "Variable": column,
                    "Non-missing": 0,
                    "Mean": float("nan"),
                    "Median": float("nan"),
                    "Mode": "No non-missing values",
                    "Std. deviation": float("nan"),
                    "Variance": float("nan"),
                    "Minimum": float("nan"),
                    "Maximum": float("nan"),
                    "Range": float("nan"),
                    "Q1": float("nan"),
                    "Q3": float("nan"),
                    "IQR": float("nan"),
                    "IQR outliers": 0,
                }
            )
            continue

        frequencies = values.value_counts()
        maximum_frequency = int(frequencies.max())
        if maximum_frequency == 1 and len(frequencies) > 1:
            mode = "No repeated value"
        else:
            modes = frequencies[frequencies == maximum_frequency].index
            mode = ", ".join(f"{value:g}" for value in modes)

        q1 = float(values.quantile(0.25))
        q3 = float(values.quantile(0.75))
        iqr = q3 - q1
        lower_bound = q1 - 1.5 * iqr
        upper_bound = q3 + 1.5 * iqr

        rows.append(
            {
                "Variable": column,
                "Non-missing": int(values.count()),
                "Mean": float(values.mean()),
                "Median": float(values.median()),
                "Mode": mode,
                "Std. deviation": float(values.std()),
                "Variance": float(values.var()),
                "Minimum": float(values.min()),
                "Maximum": float(values.max()),
                "Range": float(values.max() - values.min()),
                "Q1": q1,
                "Q3": q3,
                "IQR": iqr,
                "IQR outliers": int(
                    ((values < lower_bound) | (values > upper_bound)).sum()
                ),
            }
        )

    return pd.DataFrame(rows)


def categorical_frequency_summary(
    data: pd.DataFrame, columns: Sequence[str]
) -> pd.DataFrame:
    """Return counts and within-column percentages without exposing other fields."""
    rows = []

    for column in columns:
        if column not in data.columns:
            raise ValueError(f"Column not found: {column}")

        counts = data[column].value_counts(dropna=False)
        total = int(counts.sum())
        for value, count in counts.items():
            label = "(Missing)" if pd.isna(value) else str(value)
            rows.append(
                {
                    "Variable": column,
                    "Category": label,
                    "Count": int(count),
                    "Percentage": float(count / total * 100) if total else 0.0,
                }
            )

    return pd.DataFrame(rows)
