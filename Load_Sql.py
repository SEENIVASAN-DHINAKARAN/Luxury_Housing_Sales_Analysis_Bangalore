# --------------------------------------------------------------
# Load_Sql.py  (FINAL FIXED VERSION)
# --------------------------------------------------------------
import os
import pandas as pd
import mysql.connector
from mysql.connector import Error
import warnings

warnings.filterwarnings('ignore')

# ------------------------------------------------------------------
# 1. SETTINGS
# ------------------------------------------------------------------
HOST     = "127.0.0.1"
USER     = "root"
PORT     = 1611
PASSWORD = "SEEni2003@"
DATABASE = "luxury_housing_db"

BASE_DIR     = os.path.dirname(os.path.abspath(__file__))
DATASET_DIR  = os.path.join(BASE_DIR, "Dataset")
CSV_FILE     = os.path.join(DATASET_DIR, "Luxury_Housing_Bangalore_Cleaned_Data.csv")
TABLE_NAME   = "luxury_properties"

# ------------------------------------------------------------------
# 2. LOAD & VALIDATE CSV
# ------------------------------------------------------------------
if not os.path.exists(CSV_FILE):
    raise FileNotFoundError(f"CSV not found: {CSV_FILE}")

print(f"Loading data from:\n  {CSV_FILE}")
cleaned_data = pd.read_csv(CSV_FILE)
cleaned_data['Purchase_Quarter'] = pd.to_datetime(cleaned_data['Purchase_Quarter'], errors='coerce')

print(f"Loaded {len(cleaned_data):,} rows with {len(cleaned_data.columns)} columns.\n")
print("Columns:", list(cleaned_data.columns))
print()

# ------------------------------------------------------------------
# 3. CREATE DATABASE
# ------------------------------------------------------------------
def create_db():
    conn = mysql.connector.connect(host=HOST, user=USER, port=PORT, password=PASSWORD)
    cur = conn.cursor()
    cur.execute(f"CREATE DATABASE IF NOT EXISTS `{DATABASE}`;")
    cur.close()
    conn.close()
    print(f"Database `{DATABASE}` ready.\n")

create_db()

# ------------------------------------------------------------------
# 4. EXACT COLUMN ORDER (MUST MATCH CSV!)
# ------------------------------------------------------------------
# This list MUST match the CSV column order EXACTLY
COLUMNS = [
    'Property_ID', 'Micro_Market', 'Project_Name', 'Developer_Name',
    'Unit_Size_Sqft', 'Configuration', 'Ticket_Price_Cr', 'Transaction_Type',
    'Buyer_Type', 'Purchase_Quarter', 'Connectivity_Score', 'Amenity_Score',
    'Possession_Status', 'Sales_Channel', 'NRI_Buyer', 'Locality_Infra_Score',
    'Avg_Traffic_Time_Min', 'Buyer_Comments', 'Price_per_Sqft',
    'Quarter_Number', 'Booking_Flag'
]

# Validate all columns exist
missing = [c for c in COLUMNS if c not in cleaned_data.columns]
if missing:
    raise ValueError(f"Missing columns in CSV: {missing}")

# Reorder DataFrame to match column list
cleaned_data = cleaned_data[COLUMNS]

# ------------------------------------------------------------------
# 5. TABLE SCHEMA (Exact match with COLUMNS)
# ------------------------------------------------------------------
CREATE_TABLE_SQL = f"""
CREATE TABLE IF NOT EXISTS `{TABLE_NAME}` (
    `Property_ID`           VARCHAR(20)   PRIMARY KEY,
    `Micro_Market`         VARCHAR(50),
    `Project_Name`         VARCHAR(100),
    `Developer_Name`       VARCHAR(100),
    `Unit_Size_Sqft`       DECIMAL(10,2),
    `Configuration`        VARCHAR(20),
    `Ticket_Price_Cr`      DECIMAL(10,2),
    `Transaction_Type`     VARCHAR(20),
    `Buyer_Type`           VARCHAR(50),
    `Purchase_Quarter`     DATE,
    `Connectivity_Score`   DECIMAL(6,2),
    `Amenity_Score`        DECIMAL(6,2),
    `Possession_Status`    VARCHAR(30),
    `Sales_Channel`        VARCHAR(30),
    `NRI_Buyer`            VARCHAR(10),
    `Locality_Infra_Score` DECIMAL(6,2),
    `Avg_Traffic_Time_Min` INT,
    `Buyer_Comments`       TEXT,
    `Price_per_Sqft`       DECIMAL(12,2),
    `Quarter_Number`       INT,
    `Booking_Flag`         INT
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
"""

# ------------------------------------------------------------------
# 6. INSERT WITH EXACT 21 PLACEHOLDERS
# ------------------------------------------------------------------
try:
    print("Connecting to MySQL...")
    conn = mysql.connector.connect(
        host=HOST, user=USER, port=PORT, password=PASSWORD, database=DATABASE, autocommit=False
    )
    cursor = conn.cursor()
    print("Connected!\n")

    # Create table
    print("Creating table...")
    cursor.execute(CREATE_TABLE_SQL)
    print("Table ready.\n")

    # Prepare data
    print("Preparing rows...")
    rows = [
        tuple(None if pd.isna(val) else val for val in row)
        for row in cleaned_data.itertuples(index=False, name=None)
    ]

    # EXACT 21 placeholders
    placeholders = ",".join(["%s"] * len(COLUMNS))
    insert_sql = f"""
    INSERT IGNORE INTO `{TABLE_NAME}` ({", ".join([f"`{c}`" for c in COLUMNS])})
    VALUES ({placeholders});
    """

    # Batch insert
    BATCH = 1000
    total = len(rows)
    print(f"Inserting {total:,} rows in batches of {BATCH}...")
    for i in range(0, total, BATCH):
        batch = rows[i:i + BATCH]
        cursor.executemany(insert_sql, batch)
        conn.commit()
        print(f"  → {min(i + BATCH, total):,}/{total:,} inserted")

    print("\nData inserted successfully!\n")

    # ------------------------------------------------------------------
    # 7. VALIDATION QUERIES
    # ------------------------------------------------------------------
    print("="*60)
    print("VALIDATION RESULTS")
    print("="*60)

    # Total count
    cursor.execute(f"SELECT COUNT(*) FROM `{TABLE_NAME}`")
    print(f"Total rows: {cursor.fetchone()[0]:,}")

    # Group by Possession_Status
    cursor.execute(f"""
        SELECT Possession_Status, COUNT(*) 
        FROM `{TABLE_NAME}` 
        GROUP BY Possession_Status 
        ORDER BY COUNT(*) DESC
    """)
    print("\nBy Possession Status:")
    for status, cnt in cursor.fetchall():
        print(f"  {status:20}: {cnt:,}")

    # Avg price per developer
    cursor.execute(f"""
        SELECT Developer_Name, 
               ROUND(AVG(Ticket_Price_Cr), 2), 
               COUNT(*)
        FROM `{TABLE_NAME}`
        GROUP BY Developer_Name
        ORDER BY AVG(Ticket_Price_Cr) DESC
    """)
    print("\nAvg Ticket Price per Developer:")
    for dev, avg, n in cursor.fetchall():
        print(f"  {dev:25}: ₹{avg:>6} Cr (n={n:,})")

    print("\nAll operations completed successfully!")

except Error as e:
    print(f"\nERROR: {e}")
finally:
    if 'conn' in locals() and conn.is_connected():
        cursor.close()
        conn.close()
        print("\nConnection closed.")