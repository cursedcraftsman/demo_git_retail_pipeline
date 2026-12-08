import pandas as pd

def clean_sales(df):
    # Remove duplicate rows
    df = df.drop_duplicates().copy()

    # Convert quantity and price to numeric values
    df["quantity"] = pd.to_numeric(
        df["quantity"], errors="coerce"
    )
    df["price"] = pd.to_numeric(
        df["price"], errors="coerce"
    )

    # Remove rows with missing values
    df = df.dropna(subset=["quantity", "price"])

    # Remove invalid sales records
    df = df[
        (df["quantity"] > 0) &
        (df["price"] >= 0)
    ]

    return df