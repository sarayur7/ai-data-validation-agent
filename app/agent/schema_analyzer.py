import pandas as pd


def analyze_schema(df: pd.DataFrame) -> dict:
    """
    Analyze the structure and basic characteristics
    of a dataset.
    """

    schema = {}

    for column in df.columns:

        series = df[column]

        schema[column] = {
            "data_type": str(series.dtype),
            "total_values": len(series),
            "missing_values": int(series.isnull().sum()),
            "missing_percentage": round(
                (series.isnull().sum() / len(series)) * 100, 2
            ),
            "unique_values": int(series.nunique(dropna=True)),
            "sample_values": series.dropna().head(5).tolist()
        }

    return schema