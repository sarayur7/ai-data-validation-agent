import re
import pandas as pd


def validate_required(df, column):
    invalid_rows = []

    for index, value in df[column].items():
        if pd.isna(value) or str(value).strip() == "":
            invalid_rows.append({
                "row": index + 2,
                "value": None
            })

    return invalid_rows


def validate_unique(df, column):
    duplicated = df[column].duplicated(keep=False)

    invalid_rows = []

    for index, value in df.loc[duplicated, column].items():
        invalid_rows.append({
            "row": index + 2,
            "value": value
        })

    duplicate_count = df[column].duplicated().sum()

    return invalid_rows, int(duplicate_count)


def validate_numeric(df, column):
    invalid_rows = []

    converted = pd.to_numeric(
        df[column],
        errors="coerce"
    )

    for index, original_value in df[column].items():

        if pd.isna(original_value):
            continue

        if pd.isna(converted.loc[index]):
            invalid_rows.append({
                "row": index + 2,
                "value": original_value
            })

    return invalid_rows


def validate_email_format(df, column):
    invalid_rows = []

    pattern = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"

    for index, value in df[column].items():

        if pd.isna(value):
            continue

        value = str(value).strip()

        if not re.match(pattern, value):
            invalid_rows.append({
                "row": index + 2,
                "value": value
            })

    return invalid_rows


def validate_phone_format(df, column):
    invalid_rows = []

    for index, value in df[column].items():

        if pd.isna(value):
            continue

        value = str(value).strip()

        digits = re.sub(r"\D", "", value)

        if len(digits) < 10 or len(digits) > 15:
            invalid_rows.append({
                "row": index + 2,
                "value": value
            })

    return invalid_rows


def validate_age_range(df, column):
    invalid_rows = []

    values = pd.to_numeric(
        df[column],
        errors="coerce"
    )

    for index, value in values.items():

        if pd.isna(value):
            continue

        if value < 0 or value > 120:
            invalid_rows.append({
                "row": index + 2,
                "value": value
            })

    return invalid_rows


def validate_credit_score_range(df, column):
    invalid_rows = []

    values = pd.to_numeric(
        df[column],
        errors="coerce"
    )

    for index, value in values.items():

        if pd.isna(value):
            continue

        if value < 300 or value > 900:
            invalid_rows.append({
                "row": index + 2,
                "value": value
            })

    return invalid_rows


def validate_percentage_range(df, column):
    invalid_rows = []

    values = pd.to_numeric(
        df[column],
        errors="coerce"
    )

    for index, value in values.items():

        if pd.isna(value):
            continue

        if value < 0 or value > 100:
            invalid_rows.append({
                "row": index + 2,
                "value": value
            })

    return invalid_rows


def validate_rating_range(df, column):
    invalid_rows = []

    values = pd.to_numeric(
        df[column],
        errors="coerce"
    )

    for index, value in values.items():

        if pd.isna(value):
            continue

        if value < 1 or value > 5:
            invalid_rows.append({
                "row": index + 2,
                "value": value
            })

    return invalid_rows


def validate_non_negative(df, column):
    invalid_rows = []

    values = pd.to_numeric(
        df[column],
        errors="coerce"
    )

    for index, value in values.items():

        if pd.isna(value):
            continue

        if value < 0:
            invalid_rows.append({
                "row": index + 2,
                "value": value
            })

    return invalid_rows


def validate_date_format(df, column):
    invalid_rows = []

    converted = pd.to_datetime(
        df[column],
        errors="coerce"
    )

    for index, original_value in df[column].items():

        if pd.isna(original_value):
            continue

        if pd.isna(converted.loc[index]):
            invalid_rows.append({
                "row": index + 2,
                "value": original_value
            })

    return invalid_rows


def validate_future_date(df, column):
    invalid_rows = []

    dates = pd.to_datetime(
        df[column],
        errors="coerce"
    )

    today = pd.Timestamp.today().normalize()

    for index, value in dates.items():

        if pd.isna(value):
            continue

        if value > today:
            invalid_rows.append({
                "row": index + 2,
                "value": str(value.date())
            })

    return invalid_rows


def validate_not_future(df, column):
    """
    Used for dates such as date_of_birth.
    The date must not be in the future.
    """

    invalid_rows = []

    dates = pd.to_datetime(
        df[column],
        errors="coerce"
    )

    today = pd.Timestamp.today().normalize()

    for index, value in dates.items():

        if pd.isna(value):
            continue

        if value > today:
            invalid_rows.append({
                "row": index + 2,
                "value": str(value.date())
            })

    return invalid_rows


def validate_rule(df, column, rule):
    """
    Run the appropriate validation function
    for a given rule.
    """

    if rule == "required":

        invalid_rows = validate_required(
            df,
            column
        )

        return invalid_rows, (
            f"{len(invalid_rows)} missing values found"
            if invalid_rows
            else "No missing values"
        )

    elif rule == "unique":

        invalid_rows, duplicate_count = validate_unique(
            df,
            column
        )

        return invalid_rows, (
            f"{duplicate_count} duplicate values found"
            if duplicate_count
            else "All values are unique"
        )

    elif rule == "numeric":

        invalid_rows = validate_numeric(
            df,
            column
        )

        return invalid_rows, (
            f"{len(invalid_rows)} non-numeric values found"
            if invalid_rows
            else "All values are numeric"
        )

    elif rule == "email_format":

        invalid_rows = validate_email_format(
            df,
            column
        )

        return invalid_rows, (
            f"{len(invalid_rows)} invalid email addresses found"
            if invalid_rows
            else "All email addresses are valid"
        )

    elif rule == "phone_format":

        invalid_rows = validate_phone_format(
            df,
            column
        )

        return invalid_rows, (
            f"{len(invalid_rows)} invalid phone numbers found"
            if invalid_rows
            else "All phone numbers are valid"
        )

    elif rule == "age_range":

        invalid_rows = validate_age_range(
            df,
            column
        )

        return invalid_rows, (
            f"{len(invalid_rows)} ages outside the valid range (0-120)"
            if invalid_rows
            else "All ages are within the valid range"
        )

    elif rule == "credit_score_range":

        invalid_rows = validate_credit_score_range(
            df,
            column
        )

        return invalid_rows, (
            f"{len(invalid_rows)} credit scores outside the valid range (300-900)"
            if invalid_rows
            else "All credit scores are within the valid range"
        )

    elif rule == "percentage_range":

        invalid_rows = validate_percentage_range(
            df,
            column
        )

        return invalid_rows, (
            f"{len(invalid_rows)} percentages outside the valid range (0-100)"
            if invalid_rows
            else "All percentages are within the valid range"
        )

    elif rule == "rating_range":

        invalid_rows = validate_rating_range(
            df,
            column
        )

        return invalid_rows, (
            f"{len(invalid_rows)} ratings outside the valid range (1-5)"
            if invalid_rows
            else "All ratings are within the valid range"
        )

    elif rule == "non_negative":

        invalid_rows = validate_non_negative(
            df,
            column
        )

        return invalid_rows, (
            f"{len(invalid_rows)} negative values found"
            if invalid_rows
            else "All values are non-negative"
        )

    elif rule == "date_format":

        invalid_rows = validate_date_format(
            df,
            column
        )

        return invalid_rows, (
            f"{len(invalid_rows)} invalid date values found"
            if invalid_rows
            else "All date values are valid"
        )

    elif rule == "future_date":

        invalid_rows = validate_future_date(
            df,
            column
        )

        return invalid_rows, (
            f"{len(invalid_rows)} future dates found"
            if invalid_rows
            else "No future dates found"
        )

    elif rule == "not_future":

        invalid_rows = validate_not_future(
            df,
            column
        )

        return invalid_rows, (
            f"{len(invalid_rows)} future dates found"
            if invalid_rows
            else "No future dates found"
        )

    else:

        return [], "Rule not implemented"


def run_validation(df, validation_plan):
    """
    Run all validation rules from the AI validation plan.
    """

    results = []

    for column, rules in validation_plan.items():

        for rule in rules:

            invalid_rows, message = validate_rule(
                df,
                column,
                rule
            )

            results.append({
                "rule": rule,
                "column": column,
                "passed": len(invalid_rows) == 0,
                "error_count": len(invalid_rows),
                "invalid_rows": invalid_rows,
                "message": message
            })

    return results