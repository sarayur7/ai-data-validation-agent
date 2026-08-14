import re
import pandas as pd


def _is_numeric_dtype(data_type):
    """Check whether a column has a numeric data type."""
    return (
        "int" in data_type
        or "float" in data_type
        or "number" in data_type
    )


def _looks_like_email(column_name, values):
    """Detect email columns."""

    if "email" in column_name.lower():
        return True

    email_pattern = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"

    total_values = 0
    valid_emails = 0

    for value in values:

        if pd.isna(value):
            continue

        value = str(value).strip()

        if not value:
            continue

        total_values += 1

        if re.match(email_pattern, value):
            valid_emails += 1

    if total_values == 0:
        return False

    return valid_emails / total_values >= 0.5


def _looks_like_date(column_name):
    """Detect date columns using the column name."""

    date_keywords = [
        "date",
        "dob",
        "birth",
        "joining",
        "joined",
        "created",
        "updated",
        "start_date",
        "end_date"
    ]

    name = column_name.lower()

    return any(
        keyword in name
        for keyword in date_keywords
    )


def _looks_like_phone(column_name):
    """Detect phone number columns."""

    phone_keywords = [
        "phone",
        "mobile",
        "telephone",
        "contact_number",
        "phone_number"
    ]

    name = column_name.lower()

    return any(
        keyword in name
        for keyword in phone_keywords
    )


def _looks_like_id(column_name):
    """Detect ID columns."""

    name = column_name.lower()

    return (
        name == "id"
        or name.endswith("_id")
        or name.endswith("id")
        or "identifier" in name
    )


def recommend_rules(df, schema):
    """
    Dynamically recommend validation rules based on
    column names, data types and sample values.
    """

    validation_plan = {}

    for column, information in schema.items():

        rules = []

        column_name = column.lower()

        data_type = str(
            information.get("data_type", "")
        ).lower()

        sample_values = information.get(
            "sample_values",
            []
        )

        # ==========================================
        # REQUIRED
        # ==========================================

        rules.append("required")

        # ==========================================
        # ID COLUMNS
        # ==========================================

        if _looks_like_id(column_name):

            rules.append("unique")

            if _is_numeric_dtype(data_type):
                rules.append("numeric")

        # ==========================================
        # EMAIL
        # ==========================================

        elif _looks_like_email(
            column_name,
            sample_values
        ):

            rules.append("email_format")

        # ==========================================
        # PHONE
        # ==========================================

        elif _looks_like_phone(column_name):

            rules.append("phone_format")

        # ==========================================
        # AGE
        # ==========================================

        elif "age" in column_name:

            rules.append("age_range")

            if _is_numeric_dtype(data_type):
                rules.append("numeric")

        # ==========================================
        # CREDIT SCORE
        # ==========================================

        elif (
            "credit_score" in column_name
            or "creditscore" in column_name
        ):

            rules.append("credit_score_range")

            if _is_numeric_dtype(data_type):
                rules.append("numeric")

        # ==========================================
        # PERCENTAGE
        # ==========================================

        elif (
            "percentage" in column_name
            or "percent" in column_name
            or column_name.endswith("_pct")
        ):

            rules.append("percentage_range")

            if _is_numeric_dtype(data_type):
                rules.append("numeric")

        # ==========================================
        # RATING
        # ==========================================

        elif (
            "rating" in column_name
            or "score" in column_name
        ):

            rules.append("rating_range")

            if _is_numeric_dtype(data_type):
                rules.append("numeric")

        # ==========================================
        # DATE
        # ==========================================

        elif _looks_like_date(column_name):

            rules.append("date_format")

            # Date of birth should never be in the future
            if (
                "dob" in column_name
                or "birth" in column_name
            ):
                rules.append("not_future")

            else:
                rules.append("future_date")

        # ==========================================
        # NUMERIC COLUMNS
        # ==========================================

        elif _is_numeric_dtype(data_type):

            rules.append("numeric")

            non_negative_keywords = [
                "salary",
                "price",
                "amount",
                "balance",
                "cost",
                "income",
                "revenue",
                "fee",
                "expense",
                "payment",
                "quantity"
            ]

            if any(
                keyword in column_name
                for keyword in non_negative_keywords
            ):
                rules.append("non_negative")

        # ==========================================
        # REMOVE DUPLICATES
        # ==========================================

        rules = list(
            dict.fromkeys(rules)
        )

        validation_plan[column] = rules

    return validation_plan