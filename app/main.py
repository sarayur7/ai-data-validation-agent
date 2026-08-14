import pandas as pd

from app.reporting.report_generator import generate_report
from app.agent.schema_analyzer import analyze_schema
from app.agent.ai_analyzer import generate_validation_plan
from app.validation.validator import run_validation


# Load dataset
df = pd.read_csv("data/employees.csv")


# Step 1: Analyze the dataset
schema = analyze_schema(df)

print("\n================ SCHEMA ================\n")

for column, information in schema.items():
    print(column, "→", information)


# Step 2: Generate validation plan
print("\n================ AI VALIDATION PLAN ================\n")

validation_plan = generate_validation_plan(schema)

print(validation_plan)


# Step 3: Execute validation plan
print("\n================ VALIDATION RESULTS ================\n")

results = run_validation(df, validation_plan)

report = generate_report(results)

print("\n================ VALIDATION REPORT ================\n")

print(f"Status: {report['status']}")
print(f"Rules checked: {report['total_rules_checked']}")
print(f"Failed rules: {report['failed_rules']}")
print(f"Total errors: {report['total_errors']}")

print("\n================ ISSUES ================\n")

for issue in report["issues"]:
    print(
        f"{issue['column']} → "
        f"{issue['rule']} → "
        f"{issue['message']}"
    )

    for row in issue["invalid_rows"]:
        print(
            f"   Row {row['row']}: "
            f"{row['value']}"
        )


# Step 4: Display results
for result in results:
    print(result)