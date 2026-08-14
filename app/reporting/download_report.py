import json


def create_report_file(
    report,
    ai_summary,
    dataset_name
):
    """
    Create a downloadable text validation report.
    """

    lines = []

    lines.append("=" * 60)
    lines.append("AI DATA VALIDATION REPORT")
    lines.append("=" * 60)

    lines.append("")
    lines.append(f"Dataset: {dataset_name}")

    lines.append("")
    lines.append("DATA QUALITY SUMMARY")
    lines.append("-" * 60)

    lines.append(
        f"Status: {report['status']}"
    )

    lines.append(
        f"Quality Score: {report['quality_score']}%"
    )

    lines.append(
        f"Rules Checked: {report['total_rules_checked']}"
    )

    lines.append(
        f"Passed Rules: {report['passed_rules']}"
    )

    lines.append(
        f"Failed Rules: {report['failed_rules']}"
    )

    lines.append(
        f"Total Errors: {report['total_errors']}"
    )

    lines.append("")
    lines.append("AI DATA QUALITY EXPLANATION")
    lines.append("-" * 60)

    lines.append(ai_summary)

    lines.append("")
    lines.append("VALIDATION ISSUES")
    lines.append("-" * 60)

    if not report["issues"]:

        lines.append(
            "No validation issues were found."
        )

    else:

        for issue in report["issues"]:

            lines.append("")

            lines.append(
                f"Column: {issue['column']}"
            )

            lines.append(
                f"Rule: {issue['rule']}"
            )

            lines.append(
                f"Problem: {issue['message']}"
            )

            lines.append(
                f"Suggested Fix: "
                f"{issue.get('suggestion', 'Review and correct the invalid values.')}"
            )

            if issue["invalid_rows"]:

                lines.append(
                    "Invalid Values:"
                )

                for row in issue["invalid_rows"]:

                    lines.append(
                        f"  Row {row['row']} → "
                        f"{row['value']}"
                    )

    lines.append("")
    lines.append("=" * 60)
    lines.append("END OF REPORT")
    lines.append("=" * 60)

    return "\n".join(lines)