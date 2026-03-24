import streamlit as st
import requests
import pandas as pd
import plotly.express as px

API_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="M&A Dashboard", layout="wide")

st.title("📊 M&A Acquisitions Dashboard")

@st.cache_data
def load_data():
    res = requests.get(f"{API_URL}/acquisitions?limit=1000")
    return pd.DataFrame(res.json())

df = load_data()

df["category"] = df["category"].replace("-", None)
df["country"] = df["country"].replace("Unknown", None)

st.sidebar.header("Filter")

year = st.sidebar.selectbox(
    "Select Year",
    ["All"] + sorted(df["acquisition_year"].dropna().unique().tolist())
)

country = st.sidebar.selectbox(
    "Select Country",
    ["All"] + sorted(df["country"].dropna().unique().tolist())
)

if year != "All":
    df = df[df["acquisition_year"] == year]

if country != "All":
    df = df[df["country"] == country]

col1, col2, col3 = st.columns(3)

col1.metric("Total Deals", len(df))
col2.metric("Avg Price", f"${df['acquisition_price'].mean():,.0f}" if df['acquisition_price'].notna().any() else "N/A")
col3.metric("Countries", df['country'].nunique())

st.subheader("📌 Key Insights")

st.markdown("""
- 📈 Aktivitas M&A meningkat signifikan setelah tahun 2000 (era digital)
- 🏢 Perusahaan teknologi besar mendominasi akuisisi
- 🌍 Amerika Serikat menjadi pusat utama (berdasarkan data tersedia)
- 💰 Nilai akuisisi cenderung besar (high-value deals)
- ⚠️ Terdapat keterbatasan data pada kategori dan negara
""")

st.subheader("🧠 Dynamic Insights")

if not df.empty:

    top_company = df["parent_company_name"].value_counts().idxmax()
    st.write(f"🏢 Perusahaan paling aktif: **{top_company}**")

    if df["country"].notna().any():
        top_country = df["country"].value_counts().idxmax()
        st.write(f"🌍 Negara dominan: **{top_country}**")

    if df["acquisition_year"].notna().any():
        peak_year = df["acquisition_year"].value_counts().idxmax()
        st.write(f"📈 Tahun dengan akuisisi terbanyak: **{peak_year}**")

    if df["acquisition_price"].notna().any():
        avg_price = df["acquisition_price"].mean()
        st.write(f"💰 Rata-rata nilai akuisisi: **${avg_price:,.0f}**")

if (df["category"].isna().mean() > 0.5):
    st.warning("⚠️ Lebih dari 50% data kategori kosong atau tidak tersedia")

if (df["country"].isna().mean() > 0.5):
    st.warning("⚠️ Lebih dari 50% data negara tidak tersedia")

st.subheader("📅 Yearly Trend")
yearly = df.groupby("acquisition_year").size().reset_index(name="count")
fig = px.line(yearly, x="acquisition_year", y="count")
st.plotly_chart(fig, use_container_width=True)

st.subheader("🌍 Top Countries")
country_df = df["country"].value_counts().head(10).reset_index()
country_df.columns = ["country", "count"]
fig = px.bar(country_df, x="country", y="count")
st.plotly_chart(fig, use_container_width=True)

st.subheader("🏢 Top Acquirers")
top_acq = df["parent_company_name"].value_counts().head(10).reset_index()
top_acq.columns = ["company", "count"]
fig = px.bar(top_acq, x="company", y="count")
st.plotly_chart(fig, use_container_width=True)

st.subheader("📊 Category Distribution")
cat_df = df["category"].value_counts().head(10).reset_index()
cat_df.columns = ["category", "count"]
fig = px.pie(cat_df, names="category", values="count")
st.plotly_chart(fig, use_container_width=True)

st.subheader("📄 Data Preview")
st.dataframe(df.head(100))
