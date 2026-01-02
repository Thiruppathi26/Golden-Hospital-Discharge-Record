Golden Hospital Discharge Record
📌 Project Overview

This project focuses on transforming fragmented and unstructured hospital Electronic Health Record (EHR) data into a Golden Discharge Record.
The final output is a single analytical dataset where each row represents one unique discharge event (IPID), suitable for reporting and analytics.

The data was sourced from multiple operational CSV files and cleaned, aggregated, and merged using Python (pandas).

📂 Input Datasets

The project uses three raw CSV files:

discharge_master.csv

Patient ID, admission & discharge dates

Department and billing summary details

discharge_details.csv

Procedure-level and charge-level transaction data

Multiple rows per IPID

clinical_findings.csv

Free-text clinical notes

Advised medicines and treatment details

🛠️ Data Cleaning & Transformation Steps

Handled missing values and blank cells across all datasets

Standardized date formats and derived a clean discharge date (DIS_DATE)

Normalized financial fields and validated charge consistency

Aggregated transaction-level discharge details into discharge-level summaries

Consolidated clinical notes and advised medicines into single discharge-level fields

Ensured one row per IPID in the final dataset

Automated the entire pipeline using Python

📊 Final Output

golden_discharge_record.csv

A clean analytical dataset

One row per discharge event (IPID)

Includes patient, billing, procedure, and clinical information

⚙️ Automation Script

golden_discharge_pipeline.py

Python script used to clean, aggregate, and merge all datasets

Ensures reproducibility of the golden dataset

🧰 Tools & Technologies

Python

Pandas

NumPy

CSV-based data processing

📁 Project Structure
Golden_Discharge_Record/
│
├── golden_discharge_record.csv
├── golden_discharge_pipeline.py
└── README.md

🎯 Key Outcome

Successfully created a gold-standard discharge-level analytical dataset from raw hospital EHR data, following best practices used in real-world healthcare data engineering projects.

👤 Author

Thiruppathi V