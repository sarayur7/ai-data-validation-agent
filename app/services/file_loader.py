import pandas as pd


def load_file(file):
    """
    Load CSV or Excel file into a Pandas DataFrame.
    """

    file_name = file.name.lower()

    if file_name.endswith(".csv"):
        return pd.read_csv(file)

    elif file_name.endswith(".xlsx"):
        return pd.read_excel(file)

    else:
        raise ValueError("Unsupported file format. Please upload CSV or Excel.")