from fastapi import FastAPI
import pandas as pd
import json
from sqlalchemy import create_engine, text
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

username = "root"
password = "ataaci234!"
host = "localhost"
database = "mna_acquisitions"

DATABASE_URL = f"mysql+pymysql://{username}:{password}@{host}/{database}"
engine = create_engine(DATABASE_URL)

app = FastAPI(title="M&A Acquisitions API", version="2.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def clean_df(df):
    return json.loads(df.to_json(orient="records"))

@app.get("/")
def home():
    return {"message": "M&A Acquisitions API Running 🚀"}

@app.get("/acquisitions")
def get_acquisitions(limit: int = 50, offset: int = 0):
    query = text("""
        SELECT * FROM acquisitions
        ORDER BY acquisition_id DESC
        LIMIT :limit OFFSET :offset
    """)
    df = pd.read_sql(query, engine, params={"limit": limit, "offset": offset})
    return clean_df(df)

@app.get("/acquisitions/{id}")
def get_by_id(id: int):
    query = text("""
        SELECT * FROM acquisitions
        WHERE acquisition_id = :id
    """)
    df = pd.read_sql(query, engine, params={"id": id})
    return clean_df(df)

@app.get("/search/company/{name}")
def search_company(name: str):
    query = text("""
        SELECT * FROM acquisitions
        WHERE LOWER(parent_company_name) LIKE :name
        OR LOWER(acquired_company_name) LIKE :name
    """)
    df = pd.read_sql(query, engine, params={"name": f"%{name.lower()}%"})
    return clean_df(df)

@app.get("/insights/category")
def category_distribution():
    query = text("""
        SELECT category, COUNT(*) as total
        FROM acquisitions
        WHERE category IS NOT NULL
        GROUP BY category
        ORDER BY total DESC
    """)
    df = pd.read_sql(query, engine)
    return clean_df(df)

@app.get("/insights/top-acquirers")
def top_acquirers():
    query = text("""
        SELECT parent_company_name, COUNT(*) as total_acquisitions
        FROM acquisitions
        GROUP BY parent_company_name
        ORDER BY total_acquisitions DESC
        LIMIT 10
    """)
    df = pd.read_sql(query, engine)
    return clean_df(df)

@app.get("/insights/country")
def country_distribution():
    query = text("""
        SELECT country, COUNT(*) as total
        FROM acquisitions
        WHERE country IS NOT NULL
        GROUP BY country
        ORDER BY total DESC
        LIMIT 10
    """)
    df = pd.read_sql(query, engine)
    return clean_df(df)

@app.get("/insights/avg-price")
def avg_price():
    query = text("""
        SELECT country, AVG(acquisition_price) as avg_price
        FROM acquisitions
        WHERE acquisition_price IS NOT NULL
        GROUP BY country
        ORDER BY avg_price DESC
        LIMIT 10
    """)
    df = pd.read_sql(query, engine)
    return clean_df(df)

@app.get("/insights/yearly")
def yearly_trend():
    query = text("""
        SELECT acquisition_year, COUNT(*) as total
        FROM acquisitions
        GROUP BY acquisition_year
        ORDER BY acquisition_year
    """)
    df = pd.read_sql(query, engine)
    return clean_df(df)

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
