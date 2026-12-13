import requests
import pyodbc
import json
import time
import logging

from datetime import datetime
from pathlib import Path

# ==========================================
# API CONFIGURATION
# ==========================================

url = "https://data.wprdc.org/api/3/action/datastore_search"

resource_id = "65855e14-549e-4992-b5be-d629afc676fa"

page_size = 5000

filters = {
    "CLASS": "R",
    "USECODE": ["010", "020", "030", "040", "050", "070"]
}

# ==========================================
# SQL SERVER CONFIGURATION
# ==========================================

connection_string = (
    r"DRIVER={ODBC Driver 18 for SQL Server};"
    r"SERVER=localhost\SQLEXPRESS;"
    r"DATABASE=PittsburghHousing;"
    r"Trusted_Connection=yes;"
    r"TrustServerCertificate=yes;"
)

# ==========================================
# LOGGING CONFIGURATION
# ==========================================

project_folder = Path(__file__).resolve().parent

log_folder = project_folder / "Logs"

log_folder.mkdir(exist_ok=True)

log_file = log_folder / (
    f"refresh_{datetime.now():%Y%m%d_%H%M%S}.log"
)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.FileHandler(log_file),
        logging.StreamHandler()
    ]
)

# ==========================================
# PROPERTY COLUMN CONFIGURATION
# ==========================================

columns = [
    "_id",
    "PARID",
    "CARDNUMBER",
    "PROPERTYHOUSENUM",
    "PROPERTYADDRESS",
    "PROPERTYCITY",
    "PROPERTYSTATE",
    "PROPERTYZIP",
    "MUNICODE",
    "MUNIDESC",
    "NEIGHCODE",
    "NEIGHDESC",
    "CLASSDESC",
    "USECODE",
    "USEDESC",
    "YEARBLT",
    "STYLEDESC",
    "STORIES",
    "BEDROOMS",
    "FULLBATHS",
    "HALFBATHS",
    "FINISHEDLIVINGAREA",
    "LOTAREA",
    "ROOFDESC",
    "EXTFINISH_DESC",
    "HEATINGCOOLINGDESC",
    "CONDITIONDESC",
    "CDUDESC",
    "GRADEDESC",
    "BASEMENTDESC",
    "FAIRMARKETTOTAL",
    "COUNTYTOTAL",
    "HOMESTEADFLAG",
    "SALEDATE",
    "SALEPRICE",
    "LEGAL1",
    "LEGAL2",
    "LEGAL3"
]

# ==========================================
# DOWNLOAD DATA INTO STAGING TABLE
# ==========================================

def load_staging_data(connection):

    cursor = connection.cursor()

    try:
        logging.info("Clearing staging table.")

        cursor.execute("TRUNCATE TABLE dbo.Properties_Staging")
        connection.commit()

        column_names = ", ".join(f"[{c}]" for c in columns)
        placeholders = ", ".join("?" for c in columns)

        insert_sql = f"""
            INSERT INTO dbo.Properties_Staging
            ({column_names})
            VALUES ({placeholders})
        """

        cursor.fast_executemany = True

        offset = 0
        total_records = None

        with requests.Session() as session:

            while total_records is None or offset < total_records:

                response = session.get(
                    url,
                    params={
                        "resource_id": resource_id,
                        "filters": json.dumps(filters),
                        "fields": ",".join(columns),
                        "limit": page_size,
                        "offset": offset,
                        "sort": "_id asc"
                    },
                    timeout=300
                )

                response.raise_for_status()

                result = response.json()["result"]
                records = result["records"]

                if total_records is None:
                    total_records = result["total"]

                    logging.info(
                        f"Expected API records: {total_records:,}"
                    )

                    if total_records == 0:
                        raise RuntimeError("API returned zero records.")

                if result["total"] != total_records:
                    raise RuntimeError(
                        "API record count changed during download."
                    )

                if not records:
                    raise RuntimeError(
                        "API returned an unexpected empty page."
                    )

                rows = []

                for record in records:

                    values = []

                    for column in columns:

                        value = record[column]

                        if value == "":
                            value = None

                        if column == "SALEDATE" and value is not None:
                            value = datetime.strptime(
                                value, "%m-%d-%Y"
                            ).date()

                        values.append(value)

                    rows.append(tuple(values))

                cursor.executemany(insert_sql, rows)
                connection.commit()

                offset += len(records)

                percent = offset / total_records * 100

                logging.info(
                    f"Downloaded: {offset:,} / "
                    f"{total_records:,} ({percent:.2f}%)"
                )

                time.sleep(0.5)

        logging.info("Staging download completed.")

        return total_records

    except Exception:
        connection.rollback()
        logging.exception("Staging download failed.")
        raise

    finally:
        cursor.close()

# ==========================================
# VALIDATE STAGING DATA
# ==========================================

def validate_staging_data(connection, expected_records):

    cursor = connection.cursor()

    try:
        logging.info("Beginning staging data validation.")

        cursor.execute("""
            SELECT
                COUNT(*) AS TotalRecords,
                COUNT(DISTINCT [_id]) AS UniqueRecordIDs,
                COUNT(DISTINCT PARID) AS UniqueParcels,
                COUNT(DISTINCT MUNICODE) AS UniqueMunicipalities,
                COUNT(*) - COUNT(PARID) AS MissingParcelIDs
            FROM dbo.Properties_Staging
        """)

        result = cursor.fetchone()

        total_records = result[0]
        unique_ids = result[1]
        unique_parcels = result[2]
        unique_municipalities = result[3]
        missing_parcels = result[4]

        logging.info(f"Total records: {total_records:,}")
        logging.info(f"Unique record IDs: {unique_ids:,}")
        logging.info(f"Unique parcels: {unique_parcels:,}")
        logging.info(f"Unique municipalities: {unique_municipalities:,}")
        logging.info(f"Missing parcel IDs: {missing_parcels:,}")

        if total_records == 0:
            raise RuntimeError("Staging table is empty.")

        if total_records != expected_records:
            raise RuntimeError("API and SQL record counts do not match.")

        if unique_ids != total_records:
            raise RuntimeError("Duplicate record IDs detected.")

        if missing_parcels > 0:
            raise RuntimeError("Missing parcel IDs detected.")

        if unique_parcels != total_records:
            raise RuntimeError("Duplicate parcel IDs detected.")

        cursor.execute("""
            SELECT COUNT(*)
            FROM dbo.Properties_Raw
        """)

        previous_records = cursor.fetchone()[0]

        if previous_records > 0:

            change_percent = (
                (total_records - previous_records)
                / previous_records * 100
            )

            logging.info(
                f"Record count change: {change_percent:.2f}%"
            )

            if abs(change_percent) > 10:
                raise RuntimeError(
                    "Record count changed by more than 10%. "
                    "Manual review required."
                )

        logging.info("SUCCESS: All staging validation checks passed.")

    except Exception:
        logging.exception("Staging validation failed.")
        raise

    finally:
        cursor.close()

# ==========================================
# UPDATE WORKING SQL TABLES
# ==========================================

def update_working_tables(connection, expected_records):

    cursor = connection.cursor()

    try:
        logging.info("Beginning working table update.")

        column_names = ", ".join(f"[{c}]" for c in columns)

        logging.info("Clearing development table.")

        cursor.execute("""
            TRUNCATE TABLE dbo.Properties_Development
        """)

        logging.info("Clearing raw property table.")

        cursor.execute("""
            TRUNCATE TABLE dbo.Properties_Raw
        """)

        logging.info("Transferring validated staging records.")

        cursor.execute(f"""
            INSERT INTO dbo.Properties_Raw ({column_names})
            SELECT {column_names}
            FROM dbo.Properties_Staging
        """)

        logging.info("Rebuilding housing development data.")

        cursor.execute("""
            INSERT INTO dbo.Properties_Development
            (
                PARID,
                [Housing Development]
            )
            SELECT
                PARID,
                dbo.fnExtractDevelopmentName(LEGAL1)
            FROM dbo.Properties_Raw
        """)

        logging.info("Rebuilding Development IDs.")

        cursor.execute("""
            UPDATE D
            SET [Development ID] =
                CASE
                    WHEN D.[Housing Development] IS NULL
                         OR R.MUNICODE IS NULL
                    THEN NULL
                    ELSE CONCAT(
                        R.MUNICODE,
                        ' | ',
                        D.[Housing Development]
                    )
                END
            FROM dbo.Properties_Development AS D
            INNER JOIN dbo.Properties_Raw AS R
                ON D.PARID = R.PARID
        """)

        logging.info("Validating updated reporting data.")

        cursor.execute("""
            SELECT COUNT(*)
            FROM dbo.vw_Properties_PowerBI
        """)

        final_count = cursor.fetchone()[0]

        if final_count != expected_records:
            raise RuntimeError(
                "Final reporting record count does not match."
            )

        connection.commit()

        logging.info(
            f"SUCCESS: {final_count:,} reporting records updated."
        )

    except Exception:

        connection.rollback()

        logging.exception(
            "Working table update failed. "
            "Database changes rolled back."
        )

        raise

    finally:
        cursor.close()

# ==========================================
# MAIN REFRESH PROCESS
# ==========================================

def main():

    start_time = time.time()
    connection = None

    logging.info("=" * 50)
    logging.info("PITTSBURGH HOUSING DATABASE REFRESH")
    logging.info("=" * 50)

    try:

        logging.info("Connecting to SQL Server.")

        connection = pyodbc.connect(
            connection_string,
            autocommit=False
        )

        logging.info("SQL Server connection successful.")

        expected_records = load_staging_data(connection)

        validate_staging_data(connection, expected_records)

        update_working_tables(connection, expected_records)

        elapsed_minutes = (time.time() - start_time) / 60

        logging.info("=" * 50)
        logging.info("REFRESH COMPLETED SUCCESSFULLY")
        logging.info(f"Total records: {expected_records:,}")
        logging.info(f"Elapsed time: {elapsed_minutes:.2f} minutes")
        logging.info("=" * 50)

    except Exception:

        if connection is not None:
            connection.rollback()

        logging.exception("DATABASE REFRESH FAILED.")

        raise

    finally:

        if connection is not None:
            connection.close()

        logging.info("SQL Server connection closed.")


if __name__ == "__main__":
    main()