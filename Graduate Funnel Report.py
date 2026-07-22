import pandas as pd

# ----------------------------
# File Paths
# ----------------------------

INPUT_FILE = r"C:\Users\Todd\Dropbox\Apps\Bin Status Project\Imports\Graduate Apps Fa26.csv"
OUTPUT_FILE = r"G:\My Drive\Application Bin Status\Graduate Programs Report.xlsx"

# ----------------------------
# Load the CSV
# ----------------------------

print("Loading CSV...")

df = pd.read_csv(INPUT_FILE)

print(f"Loaded {len(df)} records.\n")

# ----------------------------
# Drop unwanted columns
# ----------------------------

if "Element ID" in df.columns:
    df = df.drop(columns=["Element ID"])
    print("Dropped 'Element ID' column.\n")
else:
    print("'Element ID' column not found — skipping drop.\n")

# ----------------------------
# Preview the data
# ----------------------------

print("Columns found:")
print(df.columns.tolist())

print("\nFirst five rows:")
print(df.head())

# ----------------------------
# Group by Application Major
# ----------------------------

program_groups = dict(tuple(df.groupby("Application Major")))

print("\nPrograms found:")

for program in program_groups:
    print(f" - {program}")

# ----------------------------
# Convert Deposit Timestamp to Yes/No
# ----------------------------

if "Deposited Date" in df.columns:
    df["Deposit Exists"] = (
        df["Deposited Date"]
        .notna()
        .map({True: "Yes", False: "No"})
    )

    # Remove the original timestamp column
    df = df.drop(columns=["Deposited Date"])

    print("Converted 'Deposited Date' to 'Deposit Exists'.\n")
else:
    print("'Deposited Date' column not found — skipping conversion.\n")

# ----------------------------
# Export to Excel
# ----------------------------

print("\nCreating Excel workbook...")

with pd.ExcelWriter(OUTPUT_FILE, engine="openpyxl") as writer:

    # Full, unfiltered data — exactly as it came from the CSV
    df.to_excel(
        writer,
        sheet_name="All Data",
        index=False
    )
    for program, program_df in program_groups.items():

        # Excel sheet names cannot exceed 31 characters
        sheet_name = str(program)[:31]

        program_df.to_excel(
            writer,
            sheet_name=sheet_name,
            index=False
        )

print("\nDone!")
print(f"Workbook saved to:\n{OUTPUT_FILE}")
