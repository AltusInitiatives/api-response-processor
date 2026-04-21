# API Response Processor
Adjustment for Branch A

A Python data pipeline that ingests a JSON dataset, cleans and transforms 
the records, filters by multiple criteria, and outputs structured CSV.

## Features
- Parses nested JSON structures and extracts targeted fields
- Cleans data: standardizes phone formats, validates emails, categorizes by industry
- Filters records based on configurable criteria
- Outputs a sorted, formatted CSV file
- Full error handling with named exceptions

## Tech Stack
- Python 3.13
- pandas
- uv (package manager)

## Setup
\```bash
git clone https://github.com/AltusInitiatives/api-response-processor.git
cd api-response-processor
uv sync
\```

## Usage
\```bash
uv run python src/main.py
\```
Output is written to `data/output.csv`.

## Sample Output
| company | industry | email | phone |
|---------|----------|-------|-------|
| Acme Corp | Technology | contact@acme.com | (555) 123-4567 |