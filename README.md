# Retail Sales Batch Processing Pipeline

## Project Overview

This project demonstrates an end-to-end batch data processing pipeline built using Python, Pandas, YAML configuration, and Shell Scripting.

The pipeline ingests raw retail sales data, performs data profiling, validates business rules, cleans and standardizes the data, and generates a curated dataset for downstream analytics.

The objective of this project is to simulate real-world Data Engineering practices including data quality validation, rejected-record handling, configuration management, and automated batch execution.

⸻

Business Problem

Retail organizations receive large volumes of sales data from operational systems. Before the data can be used for analytics and reporting, it must be validated, standardized, and cleansed.

This project addresses that challenge by implementing a batch processing pipeline that performs data quality checks, separates invalid records, enriches business attributes, and produces a clean dataset ready for analysis.

⸻

## Architecture Diagram

![Architecture](drawio/retail_sales_pipeline_architecture.png.jpeg)
⸻

Technologies Used

* Python 3
* Pandas
* YAML
* Shell Scripting (Bash)
* Git
* GitHub
* Draw.io


Project Structure

retail-sales-pipeline
│
├── config
├── data
├── docs
├── drawio
├── logs
├── scripts
└── README.md


Pipeline Workflow

Step 1 – Data Profiling

Script: data_profiler.py

Checks performed:

* Row Count
* Column Count
* Data Types
* Null Analysis
* Duplicate Analysis

⸻

Step 2 – Data Validation

Script: validate_data.py

Validation Rules:

* Sales > 0
* Quantity > 0
* Ship Date >= Order Date

Outputs:

* valid_sales.csv
* rejected_sales.csv
* validation_report.txt

⸻

Step 3 – Data Cleaning & Transformation

Script: clean_data.py

Transformations:

* Date Standardization
* Text Standardization
* Uppercase Conversion
* Whitespace Removal

Derived Columns:

* ORDER_YEAR
* ORDER_MONTH
* ORDER_QUARTER
* PROFIT_MARGIN

Output:

* clean_sales.csv

⸻

Configuration Management

Pipeline configuration is externalized using:

config/config.yaml

Benefits:

* No hardcoded paths
* Easier maintenance
* Centralized configuration
* Improved portability

⸻

Pipeline Execution

Run the complete pipeline:
cd scripts
./run_pipeline.sh


Pipeline Steps:

1. Data Profiling
2. Data Validation
3. Data Cleaning
4. Output Generation

⸻

Key Features

* Configuration-driven design
* Automated batch execution
* Data quality framework
* Rejected-record handling
* Business transformations
* Modular code structure

⸻

Future Enhancements

* Snowflake Integration
* AWS S3 Integration
* Parquet Support
* PySpark Processing
* Apache Airflow Orchestration
* Monitoring & Alerting

⸻

Author

Neela Konda Reddy, Beeram
