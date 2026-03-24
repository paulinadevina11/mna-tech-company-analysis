import pandas as pd
from sqlalchemy import create_engine, text
import numpy as np
import gc

username = "root"
password = "ataaci234!"
host = "localhost"
db_name = "mna_acquisitions"
csv_path = "/Users/paulinadevinawijaya/Desktop/MnA Portfolio/data/clean_acquisitions.csv"

engine = create_engine(f"mysql+pymysql://{username}:{password}@{host}/{db_name}")

drop_tables_sql = "DROP TABLE IF EXISTS acquisitions, companies;"

create_companies_sql = """
CREATE TABLE companies (
    company_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255) UNIQUE
);
"""

create_acquisitions_sql = """
CREATE TABLE acquisitions (
    acquisition_id INT AUTO_INCREMENT PRIMARY KEY,
    parent_company_name VARCHAR(255),
    acquired_company_name VARCHAR(255),
    acquisition_year INT,
    acquisition_month INT,
    acquisition_price DOUBLE,
    business TEXT,
    country VARCHAR(100),
    category VARCHAR(255),
    derived_products TEXT
);
"""

with engine.connect() as conn:
    print("🧹 Dropping old tables...")
    conn.execute(text(drop_tables_sql))

    print("🏗️ Creating tables...")
    conn.execute(text(create_companies_sql))
    conn.execute(text(create_acquisitions_sql))
    conn.commit()

print("✅ Database ready.")

print("📥 Inserting data...")

cols_mapping = {
    "parent_company": "parent_company_name",
    "acquired_company": "acquired_company_name",
    "acquisition_year": "acquisition_year",
    "acquisition_month": "acquisition_month",
    "acquisition_price": "acquisition_price",
    "business": "business",
    "country": "country",
    "category": "category",
    "derived_products": "derived_products"
}

for chunk in pd.read_csv(csv_path, chunksize=1000, low_memory=False):

    chunk['acquisition_year'] = pd.to_numeric(chunk['acquisition_year'], errors='coerce')
    chunk['acquisition_month'] = pd.to_numeric(chunk['acquisition_month'], errors='coerce')
    chunk['acquisition_price'] = pd.to_numeric(chunk['acquisition_price'], errors='coerce')

    acq_chunk = chunk[list(cols_mapping.keys())].copy()
    acq_chunk = acq_chunk.rename(columns=cols_mapping)
    acq_chunk = acq_chunk.where(pd.notnull(acq_chunk), None)

    acq_chunk.to_sql("acquisitions", engine, if_exists="append", index=False)

    parent = chunk[['parent_company']].rename(columns={'parent_company': 'name'})
    acquired = chunk[['acquired_company']].rename(columns={'acquired_company': 'name'})

    comp_chunk = pd.concat([parent, acquired])
    comp_chunk = comp_chunk.dropna(subset=['name']).drop_duplicates()

    for _, row in comp_chunk.iterrows():
        try:
            with engine.connect() as conn:
                conn.execute(text("""
                    INSERT IGNORE INTO companies (name)
                    VALUES (:name)
                """), {"name": row['name']})
                conn.commit()
        except:
            continue

    del chunk, acq_chunk, comp_chunk
    gc.collect()

print("\n🎉 INSERT SUCCESS")
