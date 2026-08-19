import argparse
import pandas as pd
import numpy as np

RAW_COLUMN_MAP = {
    "Year": "year",
    "State_UT": "state",
    "State_UT_Raw": "state_raw",
    "Row_Type": "row_type",
    "Crime_Head_Standardized": "crime_head",
    "Crime_Head_Raw": "crime_head_raw",
    "Is_Detailed_Subcategory": "is_detailed_subcategory",
    "Count": "cases",
}

STATE_NAME_FIXES = {
    "Orissa": "Odisha",
    "Delhi Ut": "Delhi",
    "Delhi (Ut)": "Delhi",
    "A & N Islands": "Andaman and Nicobar Islands",
    "Andaman & Nicobar Islands": "Andaman and Nicobar Islands",
    "D & N Haveli": "Dadra and Nagar Haveli",
    "Dadra & Nagar Haveli": "Dadra and Nagar Haveli",
    "Jammu & Kashmir": "Jammu and Kashmir",
    "Pondicherry": "Puducherry",
}


def load_raw(path: str) -> pd.DataFrame:

    if path.endswith(".xlsx") or path.endswith(".xls"):
        df = pd.read_excel(path)
    else:
        df = pd.read_csv(path)

    print(f"Loaded {len(df)} rows from {path}")

    return df

def standardize_columns(df: pd.DataFrame) -> pd.DataFrame:

    missing_raw = {
        col for col in RAW_COLUMN_MAP
        if col not in df.columns
    }

    if missing_raw:
        raise ValueError(
            f"Expected columns missing from input: {missing_raw}\n"
            f"Found columns: {list(df.columns)}"
        )

    df = df.rename(columns=RAW_COLUMN_MAP)

    required = {
        "year",
        "state",
        "crime_head",
        "cases",
    }

    missing = required - set(df.columns)

    if missing:
        raise ValueError(
            f"Required columns missing after mapping: {missing}"
        )

    return df


def clean_states(df: pd.DataFrame) -> pd.DataFrame:

    df["state"] = (
        df["state"]
        .astype(str)
        .str.strip()
    )

    df["state"] = df["state"].str.title()

    df["state"] = df["state"].replace(STATE_NAME_FIXES)

    before = len(df)

    df = df[
        ~df["state"].str.contains(
            r"all india|india \(total\)",
            case=False,
            na=False
        )
    ]

    removed = before - len(df)

    if removed:
        print(
            f"Removed {removed} All-India aggregate rows."
        )

    return df

def clean_crime_categories(df: pd.DataFrame) -> pd.DataFrame:

    df["crime_head"] = (
        df["crime_head"]
        .astype(str)
        .str.strip()
    )

    df["crime_head_raw"] = (
        df["crime_head_raw"]
        .astype(str)
        .str.strip()
    )

    df = df[
        df["crime_head"].notna()
        & (df["crime_head"] != "")
        & (df["crime_head"] != "nan")
    ]

    return df

def clean_values(df: pd.DataFrame) -> pd.DataFrame:

    df["cases"] = pd.to_numeric(
        df["cases"],
        errors="coerce"
    )

    df["year"] = pd.to_numeric(
        df["year"],
        errors="coerce"
    )

    before = len(df)

    df = df.dropna(
        subset=[
            "cases",
            "year",
            "state",
        ]
    ).copy()

    dropped = before - len(df)

    if dropped:
        print(
            f"Dropped {dropped} rows with "
            f"missing year/state/cases."
        )

    # Crime counts cannot be negative
    df["cases"] = (
        df["cases"]
        .clip(lower=0)
        .round()
        .astype(int)
    )

    df["year"] = df["year"].astype(int)

    return df

def add_population_and_rate(
    df: pd.DataFrame,
    population_path: str | None
) -> pd.DataFrame:

    if not population_path:

        df["population"] = np.nan

        df["crime_rate_per_100k"] = np.nan

        return df

    pop = pd.read_csv(population_path)

    pop.columns = [
        c.strip().lower()
        for c in pop.columns
    ]

    required_pop_columns = {
        "state",
        "population",
    }

    missing = (
        required_pop_columns
        - set(pop.columns)
    )

    if missing:
        raise ValueError(
            f"Population file is missing: {missing}. "
            f"Expected: state, population "
            f"(optionally year)."
        )

    pop["state"] = (
        pop["state"]
        .astype(str)
        .str.strip()
        .str.title()
        .replace(STATE_NAME_FIXES)
    )

    pop["population"] = pd.to_numeric(
        pop["population"],
        errors="coerce"
    )

    # Population available for each year
    if "year" in pop.columns:

        pop["year"] = pd.to_numeric(
            pop["year"],
            errors="coerce"
        )

        df = df.merge(
            pop[
                [
                    "state",
                    "year",
                    "population",
                ]
            ],
            on=["state", "year"],
            how="left",
        )

    else:

        df = df.merge(
            pop[
                [
                    "state",
                    "population",
                ]
            ],
            on="state",
            how="left",
        )

    df["crime_rate_per_100k"] = np.where(
        df["population"] > 0,
        (
            df["cases"]
            / df["population"]
        ) * 100000,
        np.nan,
    )

    return df

def finalize_dataframe(
    df: pd.DataFrame
) -> pd.DataFrame:


    preferred_columns = [
        "year",
        "state",
        "state_raw",
        "row_type",
        "crime_head",
        "crime_head_raw",
        "is_detailed_subcategory",
        "cases",
        "population",
        "crime_rate_per_100k",
    ]

    columns = [
        col
        for col in preferred_columns
        if col in df.columns
    ]

    df = df[columns]

    sort_columns = [
        col
        for col in [
            "year",
            "state",
            "crime_head",
        ]
        if col in df.columns
    ]

    df = (
        df
        .sort_values(sort_columns)
        .reset_index(drop=True)
    )

    return df

def main():

    parser = argparse.ArgumentParser(
        description=(
            "Clean NCRB Crime Against Women data."
        )
    )

    parser.add_argument(
        "--input",
        required=True,
        help="Path to raw NCRB CSV/XLSX",
    )

    parser.add_argument(
        "--output",
        required=True,
        help="Path to write cleaned CSV",
    )

    parser.add_argument(
        "--population",
        required=False,
        help=(
            "Optional population CSV. "
            "Columns: state, population "
            "(optionally year)"
        ),
    )

    args = parser.parse_args()

    df = load_raw(args.input)

    df = standardize_columns(df)

    df = clean_states(df)

    df = clean_crime_categories(df)

    df = clean_values(df)

    df = add_population_and_rate(
        df,
        args.population
    )

    df = finalize_dataframe(df)

    df.to_csv(
        args.output,
        index=False
    )

    print("\n" + "=" * 50)
    print("CLEANING COMPLETE")
    print("=" * 50)

    print(
        f"Rows written      : {len(df):,}"
    )

    print(
        f"Years covered     : "
        f"{df['year'].min()}–{df['year'].max()}"
    )

    print(
        f"States covered    : "
        f"{df['state'].nunique()}"
    )

    print(
        f"Crime categories  : "
        f"{df['crime_head'].nunique()}"
    )

    print(
        f"Output file       : "
        f"{args.output}"
    )

    print("=" * 50)


if __name__ == "__main__":
    main()