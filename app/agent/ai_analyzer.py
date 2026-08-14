from app.agent.rule_recommender import recommend_rules


def generate_validation_plan(schema, df=None):
    """
    Generate validation rules dynamically based on
    the dataset schema and actual DataFrame.
    """

    if df is None:
        raise ValueError(
            "DataFrame is required for validation plan generation."
        )

    return recommend_rules(df, schema)


def generate_quality_explanation(validation_results):
    """
    Generate a human-readable explanation of the
    dataset quality based on validation results.
    """

    total_rules = len(validation_results)

    failed_results = [
        result
        for result in validation_results
        if not result["passed"]
    ]

    failed_rules = len(failed_results)

    total_errors = sum(
        result["error_count"]
        for result in failed_results
    )

    if total_rules == 0:
        return {
            "summary": "No validation rules were executed.",
            "severity": "Unknown",
            "recommendations": []
        }

    quality_score = round(
        (
            (total_rules - failed_rules)
            / total_rules
        ) * 100
    )

    # Determine quality level
    if quality_score >= 90:
        severity = "Excellent"
        emoji = "🟢"

    elif quality_score >= 75:
        severity = "Good"
        emoji = "🟢"

    elif quality_score >= 50:
        severity = "Moderate"
        emoji = "🟡"

    else:
        severity = "Poor"
        emoji = "🔴"

    # Build summary
    summary = (
        f"{emoji} {severity} data quality. "
        f"The dataset has a quality score of "
        f"{quality_score}% with "
        f"{failed_rules} failed validation rules "
        f"and {total_errors} total data errors."
    )

    recommendations = []

    for result in failed_results:

        column = result["column"]
        rule = result["rule"]
        error_count = result["error_count"]
        message = result["message"]

        if rule == "unique":

            recommendations.append(
                f"Check {column}: {message}. "
                f"Each value should be unique."
            )

        elif rule == "required":

            recommendations.append(
                f"Check {column}: {message}. "
                f"Missing values should be filled."
            )

        elif rule == "email_format":

            recommendations.append(
                f"Check {column}: {message}. "
                f"Correct the invalid email addresses."
            )

        elif rule == "phone_format":

            recommendations.append(
                f"Check {column}: {message}. "
                f"Correct the phone numbers to a valid format."
            )

        elif rule == "age_range":

            recommendations.append(
                f"Check {column}: {message}. "
                f"Age should normally be between 0 and 120."
            )

        elif rule == "credit_score_range":

            recommendations.append(
                f"Check {column}: {message}. "
                f"Credit scores should be between 300 and 900."
            )

        elif rule == "percentage_range":

            recommendations.append(
                f"Check {column}: {message}. "
                f"Percentage values should be between 0 and 100."
            )

        elif rule == "rating_range":

            recommendations.append(
                f"Check {column}: {message}. "
                f"Ratings should be between 1 and 5."
            )

        elif rule == "non_negative":

            recommendations.append(
                f"Check {column}: {message}. "
                f"Values should not be negative."
            )

        elif rule in ["future_date", "not_future"]:

            recommendations.append(
                f"Check {column}: {message}. "
                f"Dates should not be in the future."
            )

        elif rule == "date_format":

            recommendations.append(
                f"Check {column}: {message}. "
                f"Correct the invalid date values."
            )

        elif rule == "numeric":

            recommendations.append(
                f"Check {column}: {message}. "
                f"The column should contain numeric values."
            )

        else:

            recommendations.append(
                f"Check {column}: {message}."
            )

    return {
        "summary": summary,
        "severity": severity,
        "quality_score": quality_score,
        "failed_rules": failed_rules,
        "total_errors": total_errors,
        "recommendations": recommendations
    }