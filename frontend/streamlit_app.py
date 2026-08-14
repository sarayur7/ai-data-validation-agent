# ==========================================
# IMPORTS
# ==========================================

import sys
import os

# Add project root to Python path
sys.path.append(
    os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )
)

import pandas as pd
import streamlit as st
import plotly.express as px

from app.services.file_loader import load_file
from app.agent.schema_analyzer import analyze_schema
from app.agent.ai_analyzer import (
    generate_validation_plan,
    generate_quality_explanation
)
from app.validation.validator import run_validation


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="AI Data Validation Agent",
    page_icon="🤖",
    layout="wide"
)


# ==========================================
# TITLE
# ==========================================

st.title("🤖 AI Data Validation Agent")

st.write(
    "Upload a CSV or Excel dataset and our agent "
    "will analyze its data quality."
)


# ==========================================
# FILE UPLOADER
# ==========================================

uploaded_file = st.file_uploader(
    "Upload your dataset",
    type=["csv", "xlsx"]
)


if uploaded_file is not None:

    try:

        # ==========================================
        # LOAD DATASET
        # ==========================================

        df = load_file(uploaded_file)

        st.success("File uploaded successfully!")


        # ==========================================
        # DATASET PREVIEW
        # ==========================================

        st.subheader("📄 Dataset Preview")

        st.dataframe(
            df,
            use_container_width=True
        )


        # ==========================================
        # DATASET INFORMATION
        # ==========================================

        st.subheader("📊 Dataset Information")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Rows",
                df.shape[0]
            )

        with col2:
            st.metric(
                "Columns",
                df.shape[1]
            )

        with col3:
            st.metric(
                "Missing Values",
                int(df.isnull().sum().sum())
            )


        # ==========================================
        # SCHEMA ANALYSIS
        # ==========================================

        st.subheader("🔍 Schema Analysis")

        schema = analyze_schema(df)

        for column, information in schema.items():

            with st.expander(
                f"📊 {column}"
            ):

                st.write(
                    f"**Data Type:** "
                    f"{information['data_type']}"
                )

                st.write(
                    f"**Missing Values:** "
                    f"{information['missing_values']} "
                    f"({information['missing_percentage']}%)"
                )

                st.write(
                    f"**Unique Values:** "
                    f"{information['unique_values']}"
                )

                st.write(
                    f"**Sample Values:** "
                    f"{information['sample_values']}"
                )


        # ==========================================
        # AI VALIDATION PLAN
        # ==========================================

        st.subheader(
            "🤖 AI Validation Plan"
        )

        st.write(
            "The agent analyzed the dataset and "
            "selected validation rules for each column."
        )

        validation_plan = generate_validation_plan(
            schema,
            df
        )

        for column, rules in validation_plan.items():

            st.write(
                f"**{column}:** "
                f"{', '.join(rules)}"
            )


        # ==========================================
        # RUN VALIDATION
        # ==========================================

        st.subheader(
            "🔎 Running Validation"
        )

        validation_results = run_validation(
            df,
            validation_plan
        )


        # ==========================================
        # VALIDATION SUMMARY
        # ==========================================

        total_rules = len(
            validation_results
        )

        passed_rules = sum(
            1
            for result in validation_results
            if result["passed"]
        )

        failed_rules = sum(
            1
            for result in validation_results
            if not result["passed"]
        )

        total_errors = sum(
            result["error_count"]
            for result in validation_results
        )


        # ==========================================
        # QUALITY SCORE
        # ==========================================

        if total_rules > 0:

            quality_score = round(
                (passed_rules / total_rules) * 100
            )

        else:

            quality_score = 100


        # ==========================================
        # VALIDATION SUMMARY
        # ==========================================

        st.subheader(
            "📊 Validation Summary"
        )

        col1, col2, col3, col4 = st.columns(4)

        with col1:

            st.metric(
                "Rules Checked",
                total_rules
            )

        with col2:

            st.metric(
                "Passed Rules",
                passed_rules
            )

        with col3:

            st.metric(
                "Failed Rules",
                failed_rules
            )

        with col4:

            st.metric(
                "Total Errors",
                total_errors
            )


        # ==========================================
        # QUALITY SCORE DISPLAY
        # ==========================================

        st.metric(
            "Quality Score",
            f"{quality_score}%"
        )

        st.progress(
            quality_score / 100
        )


        if quality_score >= 90:

            st.success(
                "🟢 Excellent data quality."
            )

        elif quality_score >= 75:

            st.success(
                "🟢 Good data quality. "
                "Only minor issues need attention."
            )

        elif quality_score >= 50:

            st.warning(
                "🟡 Moderate data quality. "
                "Some issues need attention."
            )

        else:

            st.error(
                "🔴 Poor data quality. "
                "Several issues need attention."
            )


        # ==========================================
        # DATA QUALITY DASHBOARD
        # ==========================================

        st.subheader(
            "📈 Data Quality Dashboard"
        )


        # ==========================================
        # DASHBOARD METRICS
        # ==========================================

        col1, col2, col3 = st.columns(3)

        with col1:

            st.metric(
                "✅ Passed Rules",
                passed_rules
            )

        with col2:

            st.metric(
                "❌ Failed Rules",
                failed_rules
            )

        with col3:

            st.metric(
                "⚠️ Total Errors",
                total_errors
            )


        # ==========================================
        # ERRORS BY COLUMN
        # ==========================================

        st.write(
            "### 🚨 Errors by Column"
        )

        errors_by_column = {}

        for result in validation_results:

            if result["error_count"] > 0:

                column = result["column"]

                if column not in errors_by_column:

                    errors_by_column[column] = 0

                errors_by_column[column] += (
                    result["error_count"]
                )


        if errors_by_column:

            column_chart_data = pd.DataFrame(
                {
                    "Column": list(
                        errors_by_column.keys()
                    ),
                    "Errors": list(
                        errors_by_column.values()
                    )
                }
            )

            column_chart_data = (
                column_chart_data
                .sort_values(
                    "Errors",
                    ascending=True
                )
            )


            fig = px.bar(
                column_chart_data,
                x="Errors",
                y="Column",
                orientation="h",
                text="Errors",
                title="Data Errors by Column"
            )


            fig.update_traces(
                textposition="outside"
            )


            fig.update_layout(
                height=350,
                xaxis_title="Number of Errors",
                yaxis_title="Column",
                showlegend=False
            )


            st.plotly_chart(
                fig,
                use_container_width=True
            )

        else:

            st.success(
                "🎉 No errors found in the dataset!"
            )


        # ==========================================
        # FAILED RULES
        # ==========================================

        st.write(
            "### ❌ Failed Rules"
        )

        failed_rule_data = {}

        for result in validation_results:

            if not result["passed"]:

                rule = result["rule"]

                if rule not in failed_rule_data:

                    failed_rule_data[rule] = 0

                failed_rule_data[rule] += (
                    result["error_count"]
                )


        if failed_rule_data:

            rule_chart_data = pd.DataFrame(
                {
                    "Rule": list(
                        failed_rule_data.keys()
                    ),
                    "Errors": list(
                        failed_rule_data.values()
                    )
                }
            )

            rule_chart_data = (
                rule_chart_data
                .sort_values(
                    "Errors",
                    ascending=True
                )
            )


            fig = px.bar(
                rule_chart_data,
                x="Errors",
                y="Rule",
                orientation="h",
                text="Errors",
                title="Failed Validation Rules"
            )


            fig.update_traces(
                textposition="outside"
            )


            fig.update_layout(
                height=400,
                xaxis_title="Number of Errors",
                yaxis_title="Validation Rule",
                showlegend=False
            )


            st.plotly_chart(
                fig,
                use_container_width=True
            )

        else:

            st.success(
                "🎉 All validation rules passed!"
            )


        # ==========================================
        # AI DATA QUALITY EXPLANATION
        # ==========================================

        st.subheader(
            "🧠 AI Data Quality Explanation"
        )

        explanation = generate_quality_explanation(
            validation_results
        )


        # Handle explanation safely
        if isinstance(
            explanation,
            dict
        ):

            summary = explanation.get(
                "summary",
                ""
            )

            recommendations = explanation.get(
                "recommendations",
                []
            )

        else:

            summary = str(
                explanation
            )

            recommendations = []


        st.write(
            summary
        )


        # ==========================================
        # RECOMMENDED ACTIONS
        # ==========================================

        st.subheader(
            "💡 Recommended Actions"
        )


        if recommendations:

            for recommendation in recommendations:

                st.write(
                    f"• {recommendation}"
                )

        else:

            st.info(
                "No additional recommendations."
            )


        # ==========================================
        # DOWNLOAD VALIDATION REPORT
        # ==========================================

        st.subheader(
            "📥 Download Validation Report"
        )

        report_rows = []

        for result in validation_results:

            report_rows.append(
                {
                    "Column": result["column"],
                    "Rule": result["rule"],
                    "Status": (
                        "PASSED"
                        if result["passed"]
                        else "FAILED"
                    ),
                    "Error Count": result[
                        "error_count"
                    ],
                    "Message": result[
                        "message"
                    ]
                }
            )


        report_df = pd.DataFrame(
            report_rows
        )


        csv_report = report_df.to_csv(
            index=False
        )


        st.download_button(
            label="📥 Download CSV Report",
            data=csv_report,
            file_name="validation_report.csv",
            mime="text/csv"
        )


        # ==========================================
        # VALIDATION ISSUES
        # ==========================================

        st.subheader(
            "🚨 Validation Issues"
        )


        failed_results = [
            result
            for result in validation_results
            if not result["passed"]
        ]


        if failed_results:

            for result in failed_results:

                st.error(
                    f"❌ {result['column']} — "
                    f"{result['rule']}"
                )


                st.write(
                    f"**Message:** "
                    f"{result['message']}"
                )


                invalid_rows = result.get(
                    "invalid_rows",
                    []
                )


                if invalid_rows:

                    with st.expander(
                        "View affected rows"
                    ):

                        for row in invalid_rows:

                            st.write(
                                f"**Row {row['row']}:** "
                                f"{row['value']}"
                            )

        else:

            st.success(
                "🎉 No validation issues found!"
            )


    # ==========================================
    # ERROR HANDLING
    # ==========================================

    except Exception as e:

        st.error(
            f"Error processing file: {e}"
        )

        st.exception(e)