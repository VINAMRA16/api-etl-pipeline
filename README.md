# API ETL Pipeline

A modular Python ETL pipeline that extracts data from public REST APIs, transforms and filters the data using Pandas, and loads the processed records into a MySQL database with automated scheduling support.

---

## Project Overview

This project demonstrates a complete end-to-end ETL (Extract, Transform, Load) workflow commonly used in data engineering pipelines.

The pipeline:

* Extracts user and post data from REST APIs
* Cleans and transforms raw JSON data
* Merges relational datasets using Pandas
* Filters records based on business logic
* Stores transformed data into MySQL
* Generates Excel backup files
* Runs automatically on a scheduled interval

---

## Architecture

```text
REST APIs
    ↓
Extraction Layer
    ↓
Transformation Layer
    ↓
Data Validation & Filtering
    ↓
MySQL Database
    ↓
Excel Backup Storage
```

---

## Tech Stack

| Technology    | Purpose                          |
| ------------- | -------------------------------- |
| Python        | Core programming language        |
| Pandas        | Data transformation & processing |
| Requests      | API communication                |
| MySQL         | Relational database storage      |
| Schedule      | Task automation                  |
| OpenPyXL      | Excel export support             |
| Python Dotenv | Environment variable management  |

---

## Project Structure

```bash
api-etl-pipeline/
│
├── backups/
│   └── user_posts_backup.xlsx
│
├── extractor.py
├── transformer.py
├── loader.py
├── main.py
├── scheduler.py
│
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---

## ETL Workflow

### 1. Extract

Data is fetched from external APIs with:

* retry handling
* timeout protection
* HTTP error management

### 2. Transform

The transformation layer:

* normalizes raw JSON
* converts data into DataFrames
* merges datasets
* filters records
* generates backup files

### 3. Load

Processed data is loaded into MySQL using:

* automated database creation
* table creation
* batch insertion
* duplicate protection

### 4. Schedule

The scheduler automatically executes the pipeline every 12 hours.

---

## Features

* Modular ETL architecture
* Retry mechanism for failed API requests
* MySQL integration
* Automated scheduling
* Environment variable configuration
* Excel backup generation
* Duplicate-safe SQL insertion
* Clean project structure

---

## Installation

### Clone Repository

```bash
git clone https://github.com/VINAMRA16/api-etl-pipeline.git
cd api-etl-pipeline
```

---

### Create Virtual Environment

#### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

#### Mac/Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

---

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file in the root directory.

Example:

```env
API_USERS_URL=https://jsonplaceholder.typicode.com/users
API_POSTS_URL=https://jsonplaceholder.typicode.com/posts

DB_HOST=localhost
DB_USER=root
DB_PASSWORD=yourpassword
```

---

## Running The Pipeline

### Run Once

```bash
python main.py
```

### Run Scheduled Automation

```bash
python scheduler.py
```

---

## Database Schema

### Database

```sql
etl_pipeline_db
```

### Table

```sql
user_posts
```

| Column    | Type    |
| --------- | ------- |
| Post_ID   | INT     |
| User_Name | VARCHAR |
| Email     | VARCHAR |
| Title     | VARCHAR |
| Content   | TEXT    |

---

## Sample Output

| Post_ID | User_Name     | Email       | Title       |
| ------- | ------------- | ----------- | ----------- |
| 1       | Leanne Graham | example.net | Sample Post |

---

## Future Improvements

* Docker containerization
* Airflow orchestration
* Logging framework
* Unit testing
* CI/CD integration
* Cloud database deployment
* Data quality validation
* API authentication support

---

## Learning Objectives

This project was built to practice:

* ETL pipeline development
* API integration
* Data transformation
* Relational databases
* Python automation
* Modular software design
* Production-style project structuring

---

## Author

### Vinamra

GitHub:
https://github.com/VINAMRA16

---
