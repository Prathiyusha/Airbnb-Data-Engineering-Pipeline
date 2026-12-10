# Airbnb Data Engineering Pipeline Using Python

## 1. Project Overview

This project implements an end-to-end data engineering pipeline using Python and MySQL to process NYC Airbnb listing data.

The pipeline ingests raw CSV data, validates records, handles rejected data, performs cleaning and transformations, and loads the processed records into a MySQL database.

It also includes execution logging, data quality checks, automated testing, and SQL analytics to demonstrate practical data engineering concepts.

## 2. Technology Stack

- **Programming Language:** Python 3.11
- **Data Processing:** Pandas
- **Database:** MySQL
- **Database Connectivity:** MySQL Connector
- **Configuration Management:** YAML
- **Logging:** Python Logging
- **Testing:** PyTest
- **SQL Analytics:** MySQL

## 3. Dataset

**Source:** [NYC Airbnb Open Data – Kaggle](https://www.kaggle.com/datasets/dgomonov/new-york-city-airbnb-open-data)

The dataset contains Airbnb listing information, including:

- Listing and host details
- Neighbourhood information
- Room types
- Prices
- Minimum nights
- Reviews
- Availability

**Dataset statistics:**
- Total input records: 48,895
- Valid records: 48,884
- Rejected records: 11

## 4. Project Architecture

```text
                 NYC Airbnb CSV
                        |
                        v
                 Data Ingestion
                        |
                        v
                 Data Validation
                   /         \
                  v           v
           Valid Records   Rejected Records
                  |           |
                  v           v
             Data Cleaning  Rejection CSV
                  |
                  v
             Transformation
                  |
                  v
           Processed CSV File
                  |
                  v
               MySQL
                  |
                  v
             SQL Analytics

       Logging and Data Quality Checks
          Support Pipeline Execution
```

## 5. Pipeline Workflow

### Step 1: Data Ingestion
- Reads the raw Airbnb CSV file using Pandas.
- Checks whether the source file exists.
- Handles empty or invalid CSV files.

### Step 2: Data Validation
- Checks missing IDs and duplicate IDs.
- Validates room types and neighbourhood groups.
- Identifies invalid prices and minimum-night values.
- Checks geographical coordinate ranges.
- Separates valid and rejected records.

### Step 3: Rejected Record Handling
- Saves invalid records into a separate CSV file.
- Stores rejection reasons for traceability.

### Step 4: Data Cleaning
- Removes unnecessary whitespace.
- Handles empty text values.
- Converts review dates into date format.
- Standardizes geographical coordinate precision.

### Step 5: Data Transformation
Creates additional analytical columns:

- `price_category`
- `stay_type`
- `host_type`
- `has_reviews`

### Step 6: Data Loading
- Connects Python to MySQL.
- Loads transformed records into the `airbnb_listings` table.
- Uses batch insertion and transaction handling.

### Step 7: Data Quality Checks
- Calculates valid and rejected record counts.
- Calculates rejection percentage.
- Checks record reconciliation.
- Verifies that loaded records match valid records.

### Step 8: SQL Analytics
Uses SQL aggregation, grouping, filtering, and conditional logic to analyse Airbnb listings.

## 6. Data Quality Results

| Metric | Result |
|---|---:|
| Total input records | 48,895 |
| Valid records | 48,884 |
| Rejected records | 11 |
| Loaded records | 48,884 |
| Rejection percentage | 0.02% |
| Reconciliation status | PASSED |

## 7. SQL Analytics

Seven SQL analytical queries were developed:

1. Airbnb listings by neighbourhood group.
2. Average price by room type.
3. Top 10 expensive neighbourhoods.
4. Top 10 hosts managing multiple listings.
5. Listings by price category.
6. Review activity by room type.
7. Availability analysis by neighbourhood group.

All queries are available in `sql/analytics_queries.sql`.

## 8. Testing

PyTest is used to test individual pipeline components.

The project currently includes nine tests covering:

- Data ingestion
- Data validation
- Data cleaning
- Data transformation
- Database connectivity
- Data loading
- Rejected record handling
- Data quality reporting

**Test result: 9 tests passed.**

Run the tests using:

```bash
python -m pytest -v
```

## 9. Project Structure

```text
Python Data Engineering Pipeline/
│
├── config/
├── data/
│   ├── raw/
│   ├── processed/
│   └── rejected/
│
├── logs/
│
├── src/
│   ├── audit/
│   ├── ingestion/
│   ├── loading/
│   ├── transformation/
│   └── validation/
│
├── tests/
├── sql/
│   └── analytics_queries.sql
│
├── main.py
├── requirements.txt
└── README.md
```

## Setup and Execution

### 1. Clone the Repository

```bash
git clone <your-github-repository-url>
cd Python-Data-Engineering-Pipeline
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Download the Dataset

Download the NYC Airbnb Open Data dataset from Kaggle:

https://www.kaggle.com/datasets/dgomonov/new-york-city-airbnb-open-data

Place `AB_NYC_2019.csv` inside:

```text
data/raw/
```

### 5. Configure MySQL

- Install and start MySQL.
- Open `config/config.example.yaml`.
- Create a copy named `config.yaml`.
- Update the MySQL credentials in `config.yaml`.

### 6. Create the Database and Table

Open MySQL Workbench and execute:

```text
sql/create_tables.sql
```

### 7. Run Unit Tests

From the project root, execute:

```bash
python -m pytest -v
```

### 8. Execute the Pipeline

Run:

```bash
python main.py
```

The pipeline reads the raw dataset, validates and transforms records, saves rejected and processed records, and loads valid records into MySQL.

**Note:** The current loader uses INSERT operations and is not designed for repeated full loads into a table that already contains the same primary keys. Use a fresh or empty target table for a new full execution.

## 10. Key Learnings

- Building modular Python ETL pipelines.
- Implementing data validation and cleansing rules.
- Handling rejected records and logging.
- Performing data transformations using Pandas.
- Connecting Python applications to MySQL.
- Implementing batch database loading.
- Writing automated tests using PyTest.
- Performing data quality and reconciliation checks.
- Writing SQL queries for analytical reporting.

## 11. Future Enhancements

- Implement safe incremental or upsert-based loading.
- Improve database audit tracking.
- Add automated pipeline scheduling.
- Extend data quality monitoring.

---

**Project:** Airbnb Data Engineering Pipeline Using Python  
**Dataset:** NYC Airbnb Open Data  
**Focus:** Python ETL, MySQL, SQL Analytics, Data Quality and Testing