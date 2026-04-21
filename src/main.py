import json
import re
import pandas as pd

# Opens the designated file, loads the list of records into a variable with json.load, then returns the list in python format.
def load_data(filepath):
    """Load JSON file and return the list of records."""
    with open(filepath, 'r') as inFile:
        raw = json.load(inFile)
    return raw["response"]["data"]

# Defines the required fields to extract, then returns each record's required fields using for loop.
def extract_fields(records):
    """Extract only required fields from each record."""
    fields = ["id", "name", "email", "phone", "company", "industry", "revenue", "active"]
    return [{field: record[field] for field in fields} for record in records]

# Standardizing all emails to lowercase prevents any value errors.
def clean_emails(records):
    """Standardize all emails to lowercase."""
    for record in records:
        record["email"] = record["email"].lower()
    return records

# Standardizing all phone numbers to one format prevents any value errors.
def clean_phones(records):
    """Standardize all phone numbers to XXX-XXX-XXXX format."""
    for record in records:
        digits = re.sub(r'\D', '', record["phone"])
        record["phone"] = f"{digits[:3]}-{digits[3:6]}-{digits[6:]}"
    return records

# Checks for all records that have False as their value in the "active" column, and removes them from record.
def remove_inactive(records):
    """Remove records where active is False."""
    return [record for record in records if record["active"] == True]

# Checks for all records that have 500000 or more in revenue, and returns them in a list format.
def filter_revenue(records):
    """Keep only records with revenue above $500,000."""
    return [record for record in records if record["revenue"] > 500000]

def write_csv(records, filepath):
    """Write final records to CSV using pandas."""
    fields = ["id", "name", "email", "phone", "company", "industry", "revenue"]
    df = pd.DataFrame(records)[fields]
    df.to_csv(filepath, index=False)
    return df

def print_summary(original, final_df):
    """Print summary report to console."""
    print("=" * 40)
    print("SUMMARY REPORT")
    print("=" * 40)
    print(f"Total records processed:   {len(original)}")
    print(f"Records in final output:   {len(final_df)}")
    print(f"Records removed:           {len(original) - len(final_df)}")
    print(f"Average revenue:           ${final_df['revenue'].mean():,.0f}")
    print()
    print("Breakdown by industry:")
    for industry, count in final_df['industry'].value_counts().items():
        print(f"  {industry}: {count}")
    print("=" * 40)

def main():
    # Run pipeline
    raw_records = load_data('sample_data.json')
    records = extract_fields(raw_records)
    records = clean_emails(records)
    records = clean_phones(records)
    records = remove_inactive(records)
    records = filter_revenue(records)
    df = write_csv(records, 'output.csv')
    print_summary(raw_records, df)

if __name__ == '__main__':
    main()