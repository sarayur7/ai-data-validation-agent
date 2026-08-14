def generate_ai_summary(report):
    """
    Generate a natural-language explanation
    of the dataset quality.
    """

    score = report["quality_score"]
    failed_rules = report["failed_rules"]
    total_errors = report["total_errors"]

    # Quality description
    if score == 100:
        quality = "excellent"
    elif score >= 80:
        quality = "good"
    elif score >= 60:
        quality = "moderate"
    else:
        quality = "poor"

    # If there are no issues
    if failed_rules == 0:

        return (
            f"The dataset has {quality} data quality "
            f"with a score of {score}%. "
            "All validation rules passed successfully. "
            "No data quality issues were detected."
        )

    # Collect issue descriptions
    issue_descriptions = []

    for issue in report["issues"]:

        column = issue["column"]
        rule = issue["rule"]
        message = issue["message"]

        issue_descriptions.append(
            f"{column} ({rule}: {message})"
        )

    issues_text = "; ".join(
        issue_descriptions
    )

    summary = (
        f"The dataset has {quality} data quality "
        f"with a score of {score}%. "
        f"The validation process found "
        f"{failed_rules} failed rules and "
        f"{total_errors} total data errors. "
        f"The main issues detected are: "
        f"{issues_text}. "
        "These issues should be reviewed and "
        "corrected before the dataset is used "
        "for reporting or downstream processing."
    )

    return summary