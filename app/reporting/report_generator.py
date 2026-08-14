def generate_report(results):
    """
    Generate a summary report from validation results.
    """

    total_rules = len(results)

    failed_results = [
        result
        for result in results
        if not result["passed"]
    ]

    passed_results = [
        result
        for result in results
        if result["passed"]
    ]

    failed_rules = len(failed_results)

    total_errors = sum(
        result["error_count"]
        for result in results
        if not result["passed"]
    )

    # Calculate data quality score
    if total_rules > 0:
        score = round(
            (len(passed_results) / total_rules) * 100
        )
    else:
        score = 100

    # Overall status
    status = "PASSED" if failed_rules == 0 else "FAILED"

    # Prepare issue details
    issues = []

    for result in failed_results:

        issues.append({
            "rule": result["rule"],
            "column": result["column"],
            "message": result["message"],
            "invalid_rows": result.get(
                "invalid_rows",
                []
            )
        })

    return {
        "status": status,
        "total_rules_checked": total_rules,
        "passed_rules": len(passed_results),
        "failed_rules": failed_rules,
        "total_errors": total_errors,
        "quality_score": score,
        "issues": issues
    }