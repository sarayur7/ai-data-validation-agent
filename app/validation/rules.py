import re
import pandas as pd


def check_required(df, column):
    """Check for missing values."""

    invalid_rows = df[df[column].isnull()]

    return {
        "rule": "required",
        "column": column,
        "passed": bool(invalid_rows.empty),
        "error_count": len(invalid_rows),
        "invalid_rows": [
            {
                "row": int(index + 2),
                "value": None
            }
            for index in invalid_rows.index
        ],
        "message": (
            f"{len(invalid_rows)} missing values found"
            if not invalid_rows.empty
            else "No missing values"
        )
    }


def check_unique(df, column):
    """Check whether values are unique."""

    duplicate_mask = df[column].duplicated(keep=False)
    invalid_rows = df[duplicate_mask]

    return {
        "rule": "unique",
        "column": column,
        "passed": bool(invalid_rows.empty),
        "error_count": int(df[column].duplicated().sum()),
        "invalid_rows": [
            {
                "row": int(index + 2),
                "value": df.loc[index, column]
            }
            for index in invalid_rows.index
        ],
        "message": (
            f"{df[column].duplicated().sum()} duplicate values found"
            if not invalid_rows.empty
            else "All values are unique"
        )
    }


def check_numeric(df, column):
    """Check whether a column contains numeric values."""

    numeric_values = pd.to_numeric(df[column], errors="coerce")

    invalid_mask = (
        numeric_values.isnull()
        & df[column].notnull()
    )

    invalid_rows = df[invalid_mask]

    return {
        "rule": "numeric",
        "column": column,
        "passed": bool(invalid_rows.empty),
        "error_count": len(invalid_rows),
        "invalid_rows": [
            {
                "row": int(index + 2),
                "value": df.loc[index, column]
            }
            for index in invalid_rows.index
        ],
        "message": (
            f"{len(invalid_rows)} non-numeric values found"
            if not invalid_rows.empty
            else "All values are numeric"
        )
    }


def check_email(df, column):
    """Check whether values look like valid email addresses."""

    email_pattern = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"

    invalid_mask = (
        ~df[column]
        .fillna("")
        .astype(str)
        .str.match(email_pattern)
        & df[column].notnull()
    )

    invalid_rows = df[invalid_mask]

    return {
        "rule": "email_format",
        "column": column,
        "passed": bool(invalid_rows.empty),
        "error_count": len(invalid_rows),
        "invalid_rows": [
            {
                "row": int(index + 2),
                "value": df.loc[index, column]
            }
            for index in invalid_rows.index
        ],
        "message": (
            f"{len(invalid_rows)} invalid email addresses found"
            if not invalid_rows.empty
            else "All email addresses are valid"
        )
    }


def check_non_negative(df, column):
    """Check that numeric values are not negative."""

    values = pd.to_numeric(df[column], errors="coerce")

    invalid_mask = values < 0
    invalid_rows = df[invalid_mask]

    return {
        "rule": "non_negative",
        "column": column,
        "passed": bool(invalid_rows.empty),
        "error_count": len(invalid_rows),
        "invalid_rows": [
            {
                "row": int(index + 2),
                "value": df.loc[index, column]
            }
            for index in invalid_rows.index
        ],
        "message": (
            f"{len(invalid_rows)} negative values found"
            if not invalid_rows.empty
            else "No negative values"
        )
    }


def check_age_range(df, column):
    """Check whether ages are within a reasonable range."""

    values = pd.to_numeric(df[column], errors="coerce")

    invalid_mask = (values < 0) | (values > 120)

    invalid_rows = df[invalid_mask]

    return {
        "rule": "age_range",
        "column": column,
        "passed": bool(invalid_rows.empty),
        "error_count": len(invalid_rows),
        "invalid_rows": [
            {
                "row": int(index + 2),
                "value": df.loc[index, column]
            }
            for index in invalid_rows.index
        ],
        "message": (
            f"{len(invalid_rows)} ages outside the valid range (0-120)"
            if not invalid_rows.empty
            else "All ages are within the valid range"
        )
    }

def check_date_format(df, column):
    """Check whether values are valid dates."""

    parsed_dates = pd.to_datetime(
        df[column],
        errors="coerce"
    )

    invalid_mask = (
        parsed_dates.isnull()
        & df[column].notnull()
    )

    invalid_rows = df[invalid_mask]

    return {
        "rule": "date_format",
        "column": column,
        "passed": bool(invalid_rows.empty),
        "error_count": len(invalid_rows),
        "invalid_rows": [
            {
                "row": int(index + 2),
                "value": df.loc[index, column]
            }
            for index in invalid_rows.index
        ],
        "message": (
            f"{len(invalid_rows)} invalid date values found"
            if not invalid_rows.empty
            else "All date values are valid"
        )
    }


def check_future_date(df, column):
    """Check whether dates are in the future."""

    parsed_dates = pd.to_datetime(
        df[column],
        errors="coerce"
    )

    today = pd.Timestamp.today().normalize()

    invalid_mask = parsed_dates > today

    invalid_rows = df[invalid_mask]

    return {
        "rule": "future_date",
        "column": column,
        "passed": bool(invalid_rows.empty),
        "error_count": len(invalid_rows),
        "invalid_rows": [
            {
                "row": int(index + 2),
                "value": df.loc[index, column]
            }
            for index in invalid_rows.index
        ],
        "message": (
            f"{len(invalid_rows)} future dates found"
            if not invalid_rows.empty
            else "No future dates found"
        )
    }
def check_phone_format(df, column):
    """
    Check whether phone numbers have a valid format.
    """

    phone_pattern = r"^\+?[0-9\s\-()]{7,20}$"

    invalid_rows = []

    for index, value in df[column].items():

        # Ignore missing values here.
        # The required rule handles them.
        if pd.isna(value):
            continue

        value = str(value).strip()

        if not re.match(phone_pattern, value):

            invalid_rows.append({
                "row": int(index + 2),
                "value": value
            })

    return {
        "rule": "phone_format",
        "column": column,
        "passed": len(invalid_rows) == 0,
        "error_count": len(invalid_rows),
        "invalid_rows": invalid_rows,
        "message": (
            f"{len(invalid_rows)} invalid phone numbers found"
            if invalid_rows
            else "All phone numbers are valid"
        )
    }