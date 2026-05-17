# ETL Pipeline Project

## Overview
This is a simple ETL pipeline project built using Python.

The project:
- Extracts currency exchange data from API
- Transforms data using Pandas
- Loads data into SQLite database

## Technologies Used
- Python
- Pandas
- Requests
- SQLite

## How to Run

### Activate Virtual Environment
```bash
venv\Scripts\activate
```

### Install Dependencies
```bash
pip install -r requirements.txt
```

### Run Project
```bash
python main.py
```

## Output
Data gets stored inside:
```bash
currency_data.db
```