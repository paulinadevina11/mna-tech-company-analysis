# 📊 M&A Tech Company Acquisitions Portfolio

A comprehensive end-to-end data engineering and analytics project focusing on Mergers and Acquisitions (M&A) data. This project covers the entire pipeline from data cleaning and exploration to database management, API development, and interactive dashboard visualization.

# Dataset
Link to dataset: https://www.kaggle.com/datasets/shivamb/company-acquisitions-7-top-companies 

## 🚀 Features

- **Data Exploration:** In-depth analysis using Jupyter Notebooks to uncover trends in M&A activities.
- **Automated Database Setup:** Scalable MySQL database implementation with automated data migration from CSV.
- **RESTful API:** A robust FastAPI backend to serve processed acquisition data and insights.
- **Interactive Dashboard:** Dynamic Streamlit dashboard with Plotly visualizations for real-time monitoring of M&A trends.
- **Search & Filter:** Capability to search for companies and filter acquisitions by year and country.

## 🛠 Tech Stack

- **Languange:** Python 🐍
- **Analysis:** Jupyter Notebook, Pandas, NumPy
- **Database:** MySQL, SQLAlchemy
- **Backend API:** FastAPI, Uvicorn
- **Frontend Dashboard:** Streamlit, Plotly
- **Data:** CSV processing

## 📁 Directory Structure

```text
MnA Portfolio/
├── api/                  # FastAPI implementation
│   └── main.py           # API endpoints and logic
├── dashboards/           # Streamlit dashboard implementation
│   └── dashboard.py      # Dashboard UI and visualizations
├── data/                 # Dataset storage
│   ├── clean_acquisitions.csv
│   └── acquisitions_update_2021.csv
├── database setup/       # MySQL database scripts
│   └── database.py       # Database schema and data insertion
└── notebook/             # Data analysis
    └── ExploratoryData.ipynb
```

## ⚙️ Setup & Installation

### 1. Prerequisites
- Python 3.8+
- MySQL Server installed and running

### 2. Install Dependencies
```bash
pip install pandas fastapi sqlalchemy pymysql streamlit plotly uvicorn
```

### 3. Database Setup
1. Update the database credentials in `database setup/database.py` and `api/main.py`.
2. Run the setup script to create the database and insert data:
```bash
python "database setup/database.py"
```

## 🏃 How to Run

### Run the API
```bash
cd api
python main.py
```
*The API will be available at `http://localhost:8000`*

### Run the Dashboard
```bash
cd dashboards
streamlit run dashboard.py
```
*The dashboard will open in your default browser.*

## 📈 Key Insights

- **Market Growth:** Significant increase in M&A activities post-2000, coinciding with the digital era.
- **Industry Leaders:** Domination of large tech companies in the acquisition space.
- **Geographic Focus:** The United States remains a central hub for major M&A deals based on the available data.
- **Investment Patterns:** High-value deals are frequently observed in the technology and industrial sectors.

---
*Created as part of the MnA Portfolio project.*
