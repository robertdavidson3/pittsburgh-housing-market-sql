# Installation and Setup Guide

## 1. Prerequisites

Install the following software:

- Microsoft SQL Server Express
- SQL Server Management Studio (SSMS)
- Microsoft ODBC Driver 18 for SQL Server
- Python 3.13
- Power BI Desktop

The project was developed and tested on a Windows laptop

with 8 GB of RAM using a local SQL Server Express instance.

No paid cloud infrastructure is required.

## 2. Python Dependencies

Open Command Prompt in the repository root and execute:

```bash
python -m pip install -r requirements.txt
```

## 3. SQL Server Configuration

The default connection settings are:

- Server: localhost\SQLEXPRESS
- Database: PittsburghHousing
- Authentication: Windows Authentication

If your SQL Server instance has a different name, update

the connection settings in both Python scripts.

The scripts use TrustServerCertificate for local development.

Production environments should use properly validated

server certificates.

## 4. Create the Database

Open SQL Server Management Studio and connect to your

SQL Server instance.

Execute the following scripts in order:

| Script | Purpose |
|---|---|
| 01_Create_Database.sql | Create the project database |
| 02_Create_Raw_Table.sql | Create the raw property table |
| 03_Create_Development_Function.sql | Create the development extraction function |

## 5. Initial Data Load

From the repository root, execute:

```bash
python python/load_properties.py
```

This retrieves residential property assessment records

from the WPRDC API and inserts them into SQL Server.

The initial December 2026 dataset contained 427,084 records.

Record counts may change as the source dataset is updated.

## 6. Create the Reporting Layer

Execute the following SQL scripts in order:

| Script | Purpose |
|---|---|
| 04_Data_Validation.sql | Validate imported records |
| 05_Create_Housing_Age_View.sql | Calculate housing age |
| 06_Create_Housing_Classification_View.sql | Create housing classifications |
| 07_Create_Development_Table.sql | Create the development table |
| 08_Populate_Development_Table.sql | Extract development names |
| 09_Update_Development_ID.sql | Generate development identifiers |
| 10_Create_PowerBI_View.sql | Create the final reporting view |
| 11_Create_Staging_Table.sql | Create the staging table |
| 12_Add_Staging_Primary_Key.sql | Enforce unique staging records |
| 13_Validate_Staging_Table.sql | Validate staging table |
| 14_Validate_Reporting_Tables.sql | Validate reporting tables |

The staging table will initially contain zero records.

This is expected before the first automated refresh.

The creation and initial population scripts are intended

for a new database. Do not rerun them indiscriminately

against an existing working database.

## 7. Test the Automated Refresh

Execute:

```bash
python python/refresh_properties.py
```

The script will:

- Download a fresh property dataset.
- Populate the staging table.
- Perform data quality checks.
- Update the working SQL tables.
- Rebuild housing development information.
- Validate the final reporting dataset.
- Commit successful changes or roll back failed changes.
- Generate a timestamped execution log.

Execution logs are stored in the Logs folder alongside

the refresh script.

## 8. Configure Power BI

Open the workbook located in the powerbi folder.

If necessary, update the SQL Server connection through:

Home > Transform Data > Data Source Settings

Configure the connection to your SQL Server instance

and PittsburghHousing database.

The reporting view is:

dbo.vw_Properties_PowerBI

Refresh the workbook and verify the dashboard results.

The workbook uses Import mode, so the saved data can

be explored without an active SQL Server connection.

## 9. Optional Scheduled Automation

Windows Task Scheduler can execute the Python refresh

script automatically.

The original implementation uses:

- Frequency: Semiannual
- Months: January and July
- Day: First day of the month
- Time: 8:00 AM
- Missed execution recovery: Enabled
- Automatic retries: Three
- Retry interval: 30 minutes
- Execution timeout: One hour
- Overlapping scheduled executions: Disabled

Configure the scheduled action using the full path to

your Python executable and refresh_properties.py script.

Use a Windows account with appropriate SQL Server

permissions and access to the API.

Test the scheduled task manually and verify its log

before relying on unattended execution.

Do not manually execute the refresh script while a

scheduled refresh is running.

Power BI refreshes separately from the scheduled

database update.

## 10. Troubleshooting

### SQL Server connection failure

Verify that the SQL Server service is running,

the instance name is correct, and the Windows

account has database access.

### Python dependency errors

Run:

```bash
python -m pip install -r requirements.txt
```

### API download failure

Check the internet connection and API availability.

Review the timestamped execution log.

### Data validation failure

Review the staging table and execution log before

attempting another refresh.

A record count change greater than 10 percent

requires manual review.

### Power BI refresh failure

Verify the SQL Server connection, database name,

credentials, and availability of the reporting view.

## 11. Reproducibility Notes

The original environment was successfully tested,

including scheduled execution, transaction rollback,

data validation, and Power BI refresh.

A clean installation on a separate computer has not

yet been independently tested.

Performance and record counts may vary depending on

hardware, network conditions, and source data updates.

## Author

Robert Davidson
