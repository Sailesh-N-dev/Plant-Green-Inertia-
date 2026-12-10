# Student Performance Dashboard
## Project Introduction
Interactive academic analytics demonstration for Guru Nanak College, Chennai.
## Problem Statement and Objectives
Present attendance and exam outcomes clearly; explore pass rates, departments, subjects, profiles and feedback patterns.
## Data Collection
The performance CSV contains 35 synthetic students with four exam attempts each (140 attempts). Sailesh N. is included. Feedback simulates form responses for failed subject attempts. These are not actual college records or collected Forms submissions.
## Data Cleaning
Run python Data_Cleaning/data_cleaning.py. It removes duplicates, standardizes attendance and IDs, validates numeric marks, recalculates outcomes, and matches feedback to failed subject attempts. Cleaned CSVs are saved separately.
## Data Analysis
Run python Data_Analysis/analysis.py for computed counts, pass rates, department/subject summaries and feedback analysis. SQL is in Data_Analysis/analysis.sql.
## Data Visualization
Dashboard/app.py provides responsive Streamlit/Plotly charts, filters, KPIs, individual profiles, and five random students stable for the session until the refresh button is clicked.
## Technologies
Python, Pandas, NumPy, SQLite, Streamlit, Plotly and CSV.
## Key Findings
The generated data contain 35 distinct students, 140 subject attempts, 130 attended attempts, 10 absences, 90 passes and 40 failures. Pass rate among attended attempts is 69.23%. Commerce has the strongest department pass rate (87.0%); the highest subject average is Thermal Physics (72.3). The most common failure feedback reason is low class attendance (11 responses). These are synthetic-data findings, not actual college results. Exam metrics count subject attempts; total students count distinct IDs. Absent attempts are excluded from the pass-rate denominator.
## How to Run
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python Data_Cleaning/data_cleaning.py
python Database/database.py
python Data_Analysis/analysis.py
streamlit run Dashboard/app.py
SQLite is saved at Database/student_performance.db. All non-Sailesh student identities and all marks are synthetic.
