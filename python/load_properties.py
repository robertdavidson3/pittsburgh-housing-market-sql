
import requests
import pyodbc
import json
import time
from datetime import datetime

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

columns = [
    "_id", "PARID", "CARDNUMBER", "PROPERTYHOUSENUM",
    "PROPERTYADDRESS", "PROPERTYCITY", "PROPERTYSTATE",
    "PROPERTYZIP", "MUNICODE", "MUNIDESC", "NEIGHCODE",
    "NEIGHDESC", "CLASSDESC", "USECODE", "USEDESC",
    "YEARBLT", "STYLEDESC", "STORIES", "BEDROOMS",
    "FULLBATHS", "HALFBATHS", "FINISHEDLIVINGAREA",
    "LOTAREA", "ROOFDESC", "EXTFINISH_DESC",
    "HEATINGCOOLINGDESC", "CONDITIONDESC", "CDUDESC",
    "GRADEDESC", "BASEMENTDESC", "FAIRMARKETTOTAL",
    "COUNTYTOTAL", "HOMESTEADFLAG", "SALEDATE",
    "SALEPRICE", "LEGAL1", "LEGAL2", "LEGAL3"
]

# ==========================================
# SQL SERVER CONNECTION
# ==========================================

connection = pyodbc.connect(
    r"DRIVER={ODBC Driver 18 for SQL Server};"
    r"SERVER=localhost\SQLEXPRESS;"
    r"DATABASE=PittsburghHousing;"
    r"Trusted_Connection=yes;"
    r"TrustServerCertificate=yes;"
)

cursor = connection.cursor()

try:
    # Identify records already imported
    cursor.execute("SELECT [_id] FROM dbo.Properties_Raw")

    existing_ids = {row[0] for row in cursor}

    print(f"Existing SQL records: {len(existing_ids):,}")

    # Prepare SQL INSERT statement
    column_names = ", ".join(f"[{c}]" for c in columns)
    placeholders = ", ".join("?" for c in columns)

    insert_sql = f"""
    INSERT INTO dbo.Properties_Raw ({column_names})
    VALUES ({placeholders})
    """

    cursor.fast_executemany = True

    # ==========================================
    # DOWNLOAD AND IMPORT DATA
    # ==========================================

    offset = 0
    total_records = None
    total_inserted = 0
    start_time = time.time()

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
                print(f"Total API records: {total_records:,}")
                print("Beginning full import...\n")

            if not records:
                raise RuntimeError(
                    "API returned an empty page before import completed."
                )

            rows = []
            batch_ids = set()

            for record in records:

                record_id = int(record["_id"])

                if record_id in existing_ids or record_id in batch_ids:
                    continue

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
                batch_ids.add(record_id)

            if rows:
                cursor.executemany(insert_sql, rows)
                connection.commit()

                existing_ids.update(batch_ids)
                total_inserted += len(rows)

            offset += len(records)

            percent = offset / total_records * 100

            print(
                f"Processed: {offset:,} / {total_records:,} "
                f"({percent:.2f}%) | "
                f"SQL records: {len(existing_ids):,}",
                flush=True
            )

            time.sleep(0.5)

    # ==========================================
    # FINAL VALIDATION
    # ==========================================

    cursor.execute("SELECT COUNT(*) FROM dbo.Properties_Raw")
    final_count = cursor.fetchone()[0]

    elapsed_minutes = (time.time() - start_time) / 60

    print("\n==========================================")
    print("IMPORT SUMMARY")
    print("==========================================")
    print(f"Expected records: {total_records:,}")
    print(f"New records inserted: {total_inserted:,}")
    print(f"Total SQL records: {final_count:,}")
    print(f"Elapsed time: {elapsed_minutes:.2f} minutes")

    if final_count == total_records:
        print("SUCCESS: Record counts match!")
    else:
        print("WARNING: Record counts do not match.")

except Exception as error:
    connection.rollback()
    print(f"\nIMPORT ERROR: {error}")
    print("Previously committed batches remain saved.")
    raise

finally:
    cursor.close()
    connection.close()
