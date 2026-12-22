# Road Safety Analytics

## 1. Project Overview

This project focuses on analysing road traffic collision data in Great Britain, provided by Department for Transport (DfT).

The goal is to identify trends and patterns in road traffic collisions and factors associated with collision severity.

The project uses Python and PostgreSQL to build an ELT (Extract, Load, Transform) pipeline and analyse the data.

## 2. Data Source

## 2. Data Source

The data is provided by the Department for Transport (DfT).
It covers personal injury collisions on public roads in Great Britain that were reported to the police over the latest five years of available data.

Source: [Road Safety Open Data](https://www.gov.uk/government/statistical-data-sets/road-safety-open-data)

The dataset consists of three CSV files:

| Dataset | Description |
|---------|-------------|
| Collisions | Information about each collision, including date, time, location, weather and road surface conditions. |
| Vehicles | Information about each vehicle involved in a collision. |
| Casualties | Information about each casualty, including age, sex and injury severity. |

## 3. Project Structure

```text
road-safety-analytics/
├── data/
│   └── raw/                    # Raw CSV files (ignored by Git)
├── docs/
│   ├── ERD.drawio              # Editable ERD
│   ├── ERD.drawio.png          # Exported ERD
│   ├── data_dictionary.md      # Data dictionary
│   └── ...data-guide-2025.xlsx # Official DfT data guide
├── scripts/
│   ├── download_data.py        # Download raw datasets
│   ├── inspect_data.py         # Inspect raw datasets
│   ├── check_cardinality.py    # Check table cardinalities
│   ├── check_referential_integrity.py
│   └── generate_schema.py      # Generate staging DDL
├── sql/
│   ├── 00_setup.sql            # Set up the database
│   ├── 01_create_staging.sql   # Create staging tables
│   ├── 02_load_staging.sql     # Load raw datasets
│   ├── 03_validate_staging.sql # Validate imported row counts
│   └── tests/
│       ├── test_constraints.sql
│       └── test_staging.sql
├── .gitignore
├── requirements.txt
└── README.md
```

## 4. Requirements

This project was developed using the following environment:

- Python 3.14.3
- PostgreSQL client (psql) 18.6

Python dependencies are listed in [requirements.txt](requirements.txt).

## 5. Getting Started

Run the following commands from the project root directory after cloning the repository.

### 5.1. Clone the repository

```bash
git clone https://github.com/nkduyhcmus/road-safety-analytics.git
cd road-safety-analytics
```

### 5.2. Create and activate a virtual environment

```cmd
python -m venv .venv
.venv\Scripts\activate
```

### 5.3. Install dependencies

```bash
pip install -r requirements.txt
```

### 5.4. Download the datasets

```bash
python scripts/download_data.py
```

The raw CSV files will be saved in the `data/raw/` directory.

### 5.5. Set up the database

```bash
psql -U postgres -d postgres -f sql/00_setup.sql
```

This script creates the `road_safety` database if it does not exist,
connects to it and creates the staging schema and tables.

Run this script only during the initial setup.

### 5.6. Load the datasets

```bash
psql -U postgres -d road_safety -f sql/02_load_staging.sql
```

This script replaces the existing staging data with the raw CSV data
within a single transaction.

### 5.7. Validate the imported data

```bash
psql -U postgres -d road_safety -f sql/03_validate_staging.sql
```

Compare the row counts of the staging tables with those of the source CSV files.

## 6. Database Design

### 6.1. Entity Relationship Diagram

### 6.2. Data Dictionary

## 7. Data Quality

## 8. Key Findings

## 9. Technologies Used