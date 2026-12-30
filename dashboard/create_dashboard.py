"""Create the static business dashboard from verified SQL result exports."""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.ticker import FuncFormatter
from matplotlib.patches import FancyBboxPatch


PROJECT_ROOT = Path(__file__).resolve().parents[1]
RESULTS_DIR = PROJECT_ROOT / "sql" / "query_results"
OUTPUT_PATH = PROJECT_ROOT / "dashboard" / "sales_dashboard.png"


def _read_result(name: str) -> pd.DataFrame:
    path = RESULTS_DIR / f"{name}.csv"
    if not path.is_file():
        raise FileNotFoundError(
            f"Missing query result {path}. Run sql/run_queries.py first."
        )
    return pd.read_csv(path)


def _compact(value: float) -> str:
    if value >= 1_000_000:
        return f"{value / 1_000_000:.1f}M"
    if value >= 1_000:
        return f"{value / 1_000:.1f}K"
    return f"{value:,.0f}"


def _revenue_axis(value: float, _position: int) -> str:
    return f"{value / 1_000_000:.0f}M"


def create_dashboard() -> Path:
    """Create and return the high-resolution dashboard image path."""
    overview = _read_result("q01_sales_overview").iloc[0]
    category = _read_result("q02_category_performance").sort_values(
        "total_revenue", ascending=True
    )
    products = _read_result("q03_product_performance")
    cities = _read_result("q04_city_performance").sort_values(
        "total_revenue", ascending=True
    )
    monthly = _read_result("q05_monthly_trend")
    gender = _read_result("q06_gender_comparison")

    background = "#f3f6fa"
    navy = "#17324d"
    blue = "#3478a8"
    green = "#39816b"
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9})
    figure = plt.figure(figsize=(18, 11), facecolor=background)
    figure.text(0.06, 0.962, "SALES PERFORMANCE", fontsize=23, weight="bold", color=navy)
    figure.text(
        0.06,
        0.928,
        "ApexPlanet Data Analytics Internship · row-level sales records · revenue units/currency unspecified",
        fontsize=10,
        color="#536579",
    )

    cards = [
        ("TOTAL REVENUE", _compact(float(overview["total_revenue"]))),
        ("QUANTITY SOLD", f"{int(overview['total_quantity']):,}"),
        ("UNIQUE CUSTOMERS", f"{int(overview['distinct_customer_count']):,}"),
        ("PRODUCTS", f"{int(overview['product_count']):,}"),
        ("CATEGORIES", f"{int(overview['category_count']):,}"),
        ("AVG SALES / RECORD", _compact(float(overview["average_sales_per_record"]))),
    ]
    card_left = 0.06
    card_width = 0.139
    card_gap = 0.009
    card_y = 0.785
    card_height = 0.11
    for index, (label, value) in enumerate(cards):
        x = card_left + index * (card_width + card_gap)
        card = FancyBboxPatch(
            (x, card_y),
            card_width,
            card_height,
            boxstyle="round,pad=0.008,rounding_size=0.012",
            transform=figure.transFigure,
            facecolor="white",
            edgecolor="#dbe3ec",
            linewidth=0.8,
        )
        figure.add_artist(card)
        figure.text(x + 0.012, card_y + 0.073, label, fontsize=8, color="#607386")
        figure.text(
            x + 0.012,
            card_y + 0.027,
            value,
            fontsize=17,
            weight="bold",
            color=navy,
        )

    grid = figure.add_gridspec(
        2,
        3,
        left=0.06,
        right=0.98,
        bottom=0.09,
        top=0.735,
        wspace=0.30,
        hspace=0.43,
    )
    axes = [figure.add_subplot(grid[row, column]) for row in range(2) for column in range(3)]
    for axis in axes:
        axis.set_facecolor("white")
        axis.grid(axis="x", color="#e9eef4", linewidth=0.8)
        axis.set_axisbelow(True)
        for spine in axis.spines.values():
            spine.set_color("#e0e7ef")

    axis = axes[0]
    axis.barh(category["Category"], category["total_revenue"], color=blue)
    axis.set_title("Revenue by category", loc="left", weight="bold", color=navy)
    axis.xaxis.set_major_formatter(FuncFormatter(_revenue_axis))
    axis.set_xlabel("Revenue (millions of dataset units)")

    axis = axes[1]
    product_revenue = products.sort_values("total_revenue", ascending=True)
    axis.barh(product_revenue["Product"], product_revenue["total_revenue"], color=green)
    axis.set_title("Revenue by product", loc="left", weight="bold", color=navy)
    axis.xaxis.set_major_formatter(FuncFormatter(_revenue_axis))
    axis.set_xlabel("Revenue (millions of dataset units)")

    axis = axes[2]
    axis.barh(cities["city"], cities["total_revenue"], color=blue)
    axis.set_title("Revenue by city", loc="left", weight="bold", color=navy)
    axis.xaxis.set_major_formatter(FuncFormatter(_revenue_axis))
    axis.set_xlabel("Revenue (millions of dataset units)")

    axis = axes[3]
    axis.plot(monthly["sales_month"], monthly["total_revenue"], color=blue, marker="o")
    axis.set_title("Monthly revenue trend", loc="left", weight="bold", color=navy)
    axis.yaxis.set_major_formatter(FuncFormatter(_revenue_axis))
    axis.set_ylabel("Revenue (millions of dataset units)")
    axis.tick_params(axis="x", labelrotation=35)
    axis.annotate(
        "Partial month\n(5 records)",
        xy=(len(monthly) - 1, monthly["total_revenue"].iloc[-1]),
        xytext=(-38, 24),
        textcoords="offset points",
        fontsize=8,
        arrowprops={"arrowstyle": "->", "color": "#697d90"},
    )

    axis = axes[4]
    gender_plot = gender.sort_values("total_revenue", ascending=True)
    bars = axis.barh(gender_plot["Gender"], gender_plot["total_revenue"], color=green)
    axis.set_title("Revenue by gender", loc="left", weight="bold", color=navy)
    axis.xaxis.set_major_formatter(FuncFormatter(_revenue_axis))
    axis.set_xlabel("Revenue (millions of dataset units)")
    for bar, count in zip(bars, gender_plot["sales_record_count"]):
        axis.text(
            bar.get_width(),
            bar.get_y() + bar.get_height() / 2,
            f"  {int(count)} records",
            va="center",
            fontsize=8,
            color="#536579",
        )

    axis = axes[5]
    product_quantity = products.sort_values("total_quantity", ascending=True)
    axis.barh(product_quantity["Product"], product_quantity["total_quantity"], color=blue)
    axis.set_title("Quantity sold by product", loc="left", weight="bold", color=navy)
    axis.set_xlabel("Quantity (units)")

    figure.text(
        0.06,
        0.035,
        "Average sales is per worksheet row, not per order. Order_ID is not a reliable unique order key.",
        fontsize=8,
        color="#536579",
    )
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    figure.savefig(OUTPUT_PATH, dpi=300, facecolor=background, bbox_inches="tight")
    plt.close(figure)
    print(f"Saved dashboard: {OUTPUT_PATH.relative_to(PROJECT_ROOT)}")
    return OUTPUT_PATH


if __name__ == "__main__":
    create_dashboard()
