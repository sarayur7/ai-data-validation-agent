# 🤖 AI Data Validation Agent

An AI-powered data validation application that automatically analyzes CSV and Excel datasets, recommends validation rules, validates the data, calculates a data quality score, and generates actionable recommendations.

## 🚀 Features

- Upload CSV and Excel files
- Automatic dataset preview
- Schema analysis
- AI-based validation rule recommendation
- Automated data validation
- Data quality score
- Validation dashboard
- Errors grouped by column
- Failed rule details
- Affected rows
- AI-generated data quality explanation
- Recommended corrective actions
- Downloadable validation report

## 🏗️ Architecture

The application follows a modular architecture:

```text
User
  ↓
Streamlit UI
  ↓
File Loader
  ↓
Schema Analyzer
  ↓
AI Rule Recommender
  ↓
Validation Engine
  ↓
Report Generator
  ↓
Dashboard + AI Explanation + Recommendations