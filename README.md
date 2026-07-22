# Application Bin Status Reports

This project contains Python scripts that convert CSV application status data into Excel reports grouped by program.

## Included scripts

- `Accelerated Funnel Report.py` — processes the Accelerated Apps CSV and writes an Excel report.
- `CE Funnel Report.py` — processes the CE Apps CSV and writes an Excel report.
- `Graduate Funnel Report.py` — processes the Graduate Apps CSV and writes an Excel report.

## What each script does

1. Loads a CSV file from a hard-coded `INPUT_FILE` path.
2. Drops the `Element ID` column if it exists.
3. Prints the loaded record count, column names, and first five rows.
4. Groups the data by `Application Major` and prints the program names found.
5. Converts `Deposited Date` to a new `Deposit Exists` column with values `Yes` or `No`, then removes the original timestamp column.
6. Writes the full dataset and one sheet per program into an Excel workbook at a hard-coded `OUTPUT_FILE` path.

## Requirements

- Python 3.x
- `pandas`
- `openpyxl`

Install dependencies with:

```powershell
python -m pip install pandas openpyxl
```

## Usage

Run the script you need from the project directory:

```powershell
python "Accelerated Funnel Report.py"
python "CE Funnel Report.py"
python "Graduate Funnel Report.py"
```

## Notes

- The scripts use fixed file paths for input and output. Update `INPUT_FILE` and `OUTPUT_FILE` in each script if your data is stored elsewhere.
- Each output workbook includes:
  - `All Data` sheet with the full dataset
  - individual program sheets named from `Application Major` values (truncated to 31 characters if needed)
- If `Deposited Date` is missing, the script skips the deposit conversion step.
- If `Element ID` is missing, the script skips dropping that column.

## Recommended improvements

- Parameterize input/output paths instead of using hard-coded values.
- Add command-line arguments for script selection and path configuration.
- Validate required columns before processing.
