from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

from .config import FIGURES_DIR
from .data_loader import load_transport_dataframe


def tidy_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    def normalise_col(name: str) -> str:
        name = name.strip()
        name = name.replace(" ", "_")
        name = name.replace("%", "percent")
        return name.lower()

    df.columns = [normalise_col(c) for c in df.columns]

    for col in df.columns:
        if df[col].dtype == "object":
            
            try_numeric = pd.to_numeric(df[col], errors="coerce")
            non_null_ratio = try_numeric.notna().mean()
            if non_null_ratio > 0.7:
                df[col] = try_numeric
        else:
            df[col] = pd.to_numeric(df[col], errors="ignore")

    return df


def basic_summary(df: pd.DataFrame) -> None:
    print("\n=== DataFrame shape ===")
    print(df.shape)

    print("\n=== Column dtypes ===")
    print(df.dtypes)

    print("\n=== Head ===")
    print(df.head())

    numeric_cols = df.select_dtypes(include="number").columns.tolist()
    if numeric_cols:
        print("\n=== Numeric summary ===")
        print(df[numeric_cols].describe().T)


def identify_columns(df: pd.DataFrame) -> tuple[str, list[str]]:
    obj_cols = df.select_dtypes(include="object").columns.tolist()
    if obj_cols:
        category_col = obj_cols[0]
    else:
        category_col = df.columns[0]

    numeric_cols = df.select_dtypes(include="number").columns.tolist()
    value_cols = [c for c in numeric_cols if c != category_col]

    if not value_cols:
        value_cols = [c for c in df.columns if c != category_col]

    return category_col, value_cols


def plot_by_connection(df: pd.DataFrame, out_dir: Path) -> None:
    
    out_dir.mkdir(parents=True, exist_ok=True)

    category_col, value_cols = identify_columns(df)
    if not value_cols:
        print("No numeric columns found for plotting.")
        return

    main_metric = value_cols[0]

    plt.figure(figsize=(8, 5))
    sns.barplot(data=df, x=category_col, y=main_metric)
    plt.title(f"{main_metric.replace('_', ' ').title()} by connection type")
    plt.xlabel(category_col.replace("_", " ").title())
    plt.ylabel(main_metric.replace("_", " ").title())
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()

    out_path = out_dir / "by_connection_bar.png"
    plt.savefig(out_path, dpi=300)
    plt.close()

    print(f"Saved bar chart to {out_path}")


def plot_heatmap(df: pd.DataFrame, out_dir: Path) -> None:
    
    out_dir.mkdir(parents=True, exist_ok=True)

    category_col, value_cols = identify_columns(df)
    if not value_cols:
        return

    long_df = df[[category_col] + value_cols].set_index(category_col)
    numeric_df = long_df.select_dtypes(include="number")

    if numeric_df.empty:
        return

    plt.figure(figsize=(8, 5))
    sns.heatmap(numeric_df, annot=True, fmt=".1f", cmap="viridis")
    plt.title("Passenger transport metrics by connection type")
    plt.xlabel("Metric")
    plt.ylabel("Connection type")
    plt.tight_layout()

    out_path = out_dir / "heatmap_connection_metrics.png"
    plt.savefig(out_path, dpi=300)
    plt.close()

    print(f"Saved heatmap to {out_path}")


def main() -> None:
    print("Fetching data from opendata.az API...")
    df_raw = load_transport_dataframe()
    df = tidy_dataframe(df_raw)

    basic_summary(df)
    plot_by_connection(df, FIGURES_DIR)
    plot_heatmap(df, FIGURES_DIR)


if __name__ == "__main__":
    main()
