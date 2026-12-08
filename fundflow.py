import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from streamlit_option_menu import option_menu
import plotly.express as px
import plotly.graph_objects as go
import re
import base64
st.set_page_config(page_title="FundFlow : Startup Analytics Dashboard", page_icon="📊", layout="wide",initial_sidebar_state = "expanded")
st.markdown("""
<style>
section[data-testid="stSidebar"]{
    width:330px !important;
}
</style>
""",unsafe_allow_html=True)
# LOAD DATA
@st.cache_data
def load_data():
    df = pd.read_csv("Indian_Startup_dataseti.csv")
    # Remove unwanted column
    df.drop(columns=["Sr_no","Remarks"], errors="ignore", inplace=True)
    # Remove null rows
    df.dropna(inplace=True)
    # Ensure funding amount is numeric
    df["Amount_Usd"] = pd.to_numeric(
        df["Amount_Usd"],
        errors="coerce"
    )
    df.dropna(subset=["Amount_Usd"], inplace=True)
    investor_df = df.copy()
    investor_df["Investors_Name"] = (
        investor_df["Investors_Name"]
        .astype(str)
        .str.replace(r"\band\b", ",", regex=True, case=False)
        .str.replace("&", ",", regex=False)
    )
    rows = []
    for _, row in investor_df.iterrows():
        investors = re.split(r"\s*,\s*", row["Investors_Name"])
        for investor in investors:
            investor = investor.strip()
            if investor != "":
                new_row = row.copy()
                new_row["Investor"] = investor
                rows.append(new_row)
    investor_df = pd.DataFrame(rows)
    investor_df["Investor"] = (
        investor_df["Investor"]
        .astype(str)
        .str.replace(r"\(.*?\)", "", regex=True)
        .str.replace(r"\.+$", "", regex=True)     
        .str.replace(r"\s+", " ", regex=True)
        .str.strip()
        .str.title()
    )
    official_case = {
        "Idg Ventures": "IDG Ventures",
        "Idg Ventures India": "IDG Ventures",
        "Saif Partners": "SAIF Partners",
        "Beenext": "BEENEXT",
        "Goqii": "GOQII",
        "Rb Investments": "RB Investments",
        "Tv Mohandas Pai": "TV Mohandas Pai",
        "3One4 Capital": "3One4 Capital",
        "91Springboard": "91SpringBoard",
        "Dsg Consumer Partners": "DSG Consumer Partners",
        "Cdc Group Plc": "CDC Group Plc",
    }
    investor_df["Investor"] = investor_df["Investor"].replace(official_case)
    investor_df["Investor"] = investor_df["Investor"].str.replace(
        r"\s*&\s*others?$",
        "",
        regex=True,
        case=False
    )
    investor_df["Investor"] = investor_df["Investor"].str.replace(
        r"\s*&\s*other hnis$",
        "",
        regex=True,
        case=False
    )
    investor_df["Investor"] = investor_df["Investor"].str.replace(
        r"\s*,\s*others?$",
        "",
        regex=True,
        case=False
    )
    investor_df["Investor"] = investor_df["Investor"].str.replace(
        r"\s*,\s*other hnis$",
        "",
        regex=True,
        case=False
    )
    mapping = {
        "Sequoia India":"Sequoia Capital",
        "Sequoia Capital.":"Sequoia Capital",
        "Sequoia":"Sequoia Capital",
        "Sequoia Capital India":"Sequoia Capital",
        "Accel":"Accel Partners",
        "Accel Partner":"Accel Partners",
        "Ajai Chowdhry":"Ajai Chowdhary",
        "Ant Financials":"Ant Financial",
        "Apurva Salapuria":"Apurva Salarpuria",
        "Saif Partners":"SAIF Partners",
        "Idg Ventures":"IDG Ventures",
        "Idg Ventures India":"IDG Ventures",
        "Beenext":"BEENEXT",
        "Letsventure":"LetsVenture",
        "Rb Investments":"RB Investments",
        "Tv Mohandas Pai":"TV Mohandas Pai",
        "Dsg Consumer Partners":"DSG Consumer Partners",
        "91springboard":"91SpringBoard",
        "Kalaari":"Kalaari Capital",
        "3one4 Capital":"3One4 Capital",
        "50k Ventures":"50K Ventures",
        "3one4 capital":"3One4 Capital",
        "3One4 Capital Advisors LLP":"3One4 Capital",
        "3ONE4 Capital Advisors":"3One4 Capital",
        "500 Start-Ups":"500 Startups",
        "500 Startups & Other HNIs":"500 Startups",
        "Indian Angel Network Fund":"Indian Angel Network",
        "Unknown Investor":"Unknown Investors",
        "Unknown investor":"Unknown Investors",
        "Undisclosed Investor":"Undisclosed Investors",
        "Undisclosed investors":"Undisclosed Investors",
        "Unknown": "Unknown Investors",
        "Unknown Investor": "Unknown Investors",
        "Unknown investor": "Unknown Investors",
        "Unknown Investors": "Unknown Investors",
        "Undisclosed": "Unknown Investors",
        "Undisclosed Investor": "Unknown Investors",
        "Undisclosed investors": "Unknown Investors",
        "Undisclosed Investors": "Unknown Investors",
        "Undisclosed HNIs": "Unknown Investors",
        "Undisclosed HNIs and Angels": "Unknown Investors",
        "Other Investors": "Unknown Investors",
        "Other Investor": "Unknown Investors",
        "Others": "Unknown Investors",
        "Other": "Unknown Investors",
        "Other HNIs": "Unknown Investors",
        "Other HNI": "Unknown Investors",
        "14 others": "Unknown Investors",
        "Group of HNIs": "Unknown Investors",
        "Unknown":"Unknown Investors",
        "Undisclosed":"Unknown Investors",
        "Undisclosed Investor":"Unknown Investors",
        "Undisclosed Investors":"Unknown Investors",
        "Other":"Unknown Investors",
        "Others":"Unknown Investors",
        "Other Investors":"Unknown Investors",
        "Other Hnis":"Unknown Investors",
        "Undisclosed Hnis":"Unknown Investors",
        "14 Others":"Unknown Investors",
        "9 Other Angel investors": "Unknown Investors",
        "Existing Investors": "Unknown Investors",
        "Existing Investor": "Unknown Investors",
        "Confidential Investors": "Unknown Investors",
        "Confidential Investor": "Unknown Investors",
        "Various Investors": "Unknown Investors",
        "CDC Group plc": "CDC Group Plc",
        "Various Investor": "Unknown Investors",
        "Multiple Investors": "Unknown Investors",
        "Several Investors": "Unknown Investors",
        "2 undisclosed investors": "Unknown Investors",
        "3 undisclosed investors": "Unknown Investors",
        "3 undisclosed HNIs": "Unknown Investors",
        "5 Angel Investors": "Unknown Investors",
        "5 HNIs": "Unknown Investors",
        "6 Investors": "Unknown Investors",
        "8 Investors": "Unknown Investors",
        "10 Investors": "Unknown Investors",
        "12 Investors": "Unknown Investors",
        "14 Other Investors": "Unknown Investors",
        "14 investors": "Unknown Investors",
        "HNIs": "Unknown Investors",
        "HNI": "Unknown Investors"
        }
    investor_df["Investor"] = investor_df["Investor"].replace(mapping)
    investor_df["Investor"] = investor_df["Investor"].replace(
    {
        r"^\d+\s+Undisclosed.*":"Unknown Investors",
        r"^\d+\s+Other.*":"Unknown Investors",
        r"^\d+\s+Investors.*":"Unknown Investors",
        r".*Undisclosed.*":"Unknown Investors"
    },
    regex=True
    )
    remove = [
        "",
        "Unknown",
        "Unknown Investors",
        "Undisclosed",
        "Undisclosed Investors",
        "Others",
        "Other",
        "Other Investors",
        "N/A",
        "NA",
        "-"
    ]
    investor_df = investor_df[
        ~investor_df["Investor"].isin(remove)
    ]
    investor_df = investor_df.drop_duplicates(
    subset=[
        "Startup_Name",
        "Investor",
        "Amount_Usd",
        "Date"
    ]
    )
    startup_mapping = {
    "Ola": "Ola Cabs",
    "Olacabs": "Ola Cabs",
    "Flipkart.com":"Flipkart",
    "AyeFinance": "Aye Finance",
    "Lendingkart": "LendingKart",
    "Blackbuck": "BlackBuck",
    "GOQii": "GOQii",
    "Goqii": "GOQii",
    "happay": "Happay",
    "OYO": "OYO Rooms",
    "Oyo Rooms": "OYO Rooms",
    "Zo Rooms": "ZO Rooms",
    "ZO Rooms": "ZO Rooms",
    "Curefit": "CureFit",
    "Urban Clap": "UrbanClap"
    }
    df["Startup_Name"] = df["Startup_Name"].replace(startup_mapping)
    investor_df["Startup_Name"] = investor_df["Startup_Name"].replace(startup_mapping)
    df["Industry_Category"] = (
        df["Industry_Category"]
        .astype(str)
        .str.strip()
    )
    investor_df["Industry_Category"] = (
        investor_df["Industry_Category"]
        .astype(str)
        .str.strip()
    )
    industry_mapping = {
    "Unknown": "Others",
    "unknown": "Others",
    "Other": "Others",
    "other": "Others"
    }
    df["Industry_Category"] = df["Industry_Category"].replace(industry_mapping)
    investor_df["Industry_Category"] = investor_df["Industry_Category"].replace(industry_mapping)
    invalid_industries = [
        "",
        "N/A",
        "NA",
        "-",
        "nan"
    ]
    df = df[
        ~df["Industry_Category"].isin(invalid_industries)
    ]
    investor_df = investor_df[
        ~investor_df["Industry_Category"].isin(invalid_industries)
    ]
    df = df[
        ~df["Industry_Category"].isin(invalid_industries)
    ]
    investor_df = investor_df[
        ~investor_df["Industry_Category"].isin(invalid_industries)
    ]
    df["City_location"] = (
        df["City_location"]
        .astype(str)
        .str.strip()
        .str.title()
    )
    invalid_cities = [
        "Unknown",
        "Others",
        "Other",
        "N/A",
        "Na",
        "-",
        "",
        "Nan"
    ]
    df = df[~df["City_location"].isin(invalid_cities)]
    return df, investor_df
df, investor_df = load_data()
TOTAL_FUNDING = round(df["Amount_Usd"].sum() / 1_000_000, 1)
TOTAL_DEALS = len(df)
startups = (
    df["Startup_Name"]
    .dropna()
    .nunique()
)
investors = (
    investor_df["Investor"]
    .dropna()
    .nunique()
)
industries = (
    df["Industry_Category"]
    .dropna()
    .nunique()
)
city_location = (
    df["City_location"]
    .dropna()
    .nunique()
)
st.markdown("""
<style>
section[data-testid="stSidebar"]{
    background:#071A43;
}
section[data-testid="stSidebar"] *{
    color:white;
}
.sidebar-header2{
    display:flex;
    justify-content:center;
    align-items:center;
    gap:8px;
    margin-top:10px;
}
.logo-inline{
    font-size:24px;
}
.brand-inline{
    font-size:30px;
    font-weight:800;
    color:white;
}
.brand-subtitle2{
    text-align:center;
    font-size:12px;
    color:#CBD5E1;
    margin-bottom:15px;
}
.sidebar-title span{
    font-size:32px;
    font-weight:800;
}
.sidebar-small{
    color:#C7D2FE;
    font-size:15px;
    margin-top:6px;
}
.sidebar-small{
    font-size:15px;
    text-align:center;
    color:#D1D5DB;
    margin-top:-8px;
}
.sidebar-header{
    background:linear-gradient(135deg,#2563EB,#1D4ED8);
    padding:18px;
    border-radius:15px;
    text-align:center;
    margin-bottom:15px;
}
.sidebar-header h2{
    margin:0;
}
.sidebar-header p{
    color:#E5E7EB;
    font-size:13px;
}
.block-container{
padding-top:2rem;
padding-bottom:2rem;
}
.hero{
background:linear-gradient(135deg,#0F172A,#1E40AF,#2563EB);
color:white;
padding:60px;
border-radius:25px;
border:1px solid rgba(255,255,255,.08);
position:relative;
overflow:hidden;
}
.hero h1{
font-size:58px;
font-weight:800;
letter-spacing:1px;
}
.hero h3{
    color:#BFDBFE;
    margin-top:0px;
}
.hero p{
    color:#E2E8F0;
    font-size:18px;
}
.card{
    background:white;
    padding:28px;
    min-height:140px;
    border-radius:18px;
    border-top:6px solid #2563EB;
    box-shadow:0 12px 30px rgba(37,99,235,.15);
    background:linear-gradient(white,#F8FAFC);
    text-align:center;
    transition:.3s;
}
.card:hover{
transform:translateY(-5px);
box-shadow:0px 10px 20px rgba(0,0,0,.15);
}
.number{
font-size:34px;
font-weight:bold;
color:#2563eb;
}
.title{
font-size:17px;
color:gray;
}
.feature{
    background:white;
    border-radius:22px;
    padding:30px;
    border-top:5px solid #2563EB;
    height:250px;              
    display:flex;
    flex-direction:column;
    justify-content:flex-start;
    margin-bottom:20px;
}
.feature h3{
    color:#1E3A8A;
    margin-bottom:15px;
}
.feature p{
    color:#334155;
    font-size:15px;
    line-height:1.7;
}
.module{
    background:linear-gradient(145deg,#FFFFFF,#F4F8FF);
    border-radius:22px;
    padding:28px 16px 20px 16px;
    text-align:center;
    height:270px;
    display:flex;
    flex-direction:column;
    justify-content:center;
    align-items:center;
    border:1px solid rgba(37,99,235,.08);
    box-shadow:0 10px 25px rgba(0,0,0,.12);
    transition:all .35s ease;
}
.module:hover{
    transform:translateY(-8px);
    box-shadow:0 18px 35px rgba(37,99,235,.25);
}
.module h1{
    font-size:42px;
    margin:0 0 12px 0;
    line-height:1;
}
.module h3{
    margin:0;
    font-size:24px;
    font-weight:700;
    color:#2563EB;
    line-height:1.25;
}
.module p{
    margin-top:10px;
    color:#5B6475;
    font-size:17px;
    line-height:1.7;
    font-weight:500;
}
.badge{
    display:inline-flex;
    align-items:center;
    justify-content:center;
    background:#E8F0FF;
    color:#2563EB;
    padding:8px 14px;
    border-radius:25px;
    margin:6px;
    font-size:14px;
    font-weight:600;
    white-space:nowrap;
}
.badge:hover{
background:#2563EB;
color:white;
}
.info-card{
background:linear-gradient(135deg,#0F172A,#1E3A8A);
padding:28px;
border-radius:20px;
color:white;
min-height:190px;
box-shadow:0 10px 25px rgba(0,0,0,.18);
transition:.35s;
}
.info-card:hover{
transform:translateY(-8px);
box-shadow:0 15px 35px rgba(37,99,235,.35);
}
.info-card h2{
margin-bottom:15px;
font-size:30px;
}
.info-card h3{
margin-bottom:12px;
color:white;
}
.info-card p{
font-size:16px;
line-height:1.7;
color:#E2E8F0;
}
.tech-card{
background:white;
padding:22px;
border-radius:18px;
text-align:center;
box-shadow:0 8px 20px rgba(0,0,0,.08);
transition:.35s;
border-top:5px solid #2563EB;
}
.tech-card:hover{
transform:translateY(-8px);
box-shadow:0 15px 30px rgba(37,99,235,.20);
}
.tech-card h1{
font-size:42px;
margin-bottom:10px;
}
.tech-card h3{
color:#2563EB;
margin-bottom:5px;
}
.tech-card p{
color:#64748B;
font-size:15px;
}
.snapshot{
background:var(--secondary-background-color);
color:var(--text-color);
padding:25px;
text-align:center;
border-radius:18px;
box-shadow:0 8px 20px rgba(0,0,0,.08);
border-left:5px solid #2563EB;
transition:.3s;
}
.snapshot:hover{
transform:translateY(-8px);
}
.snapshot h1{
color:#2563EB;
font-size:34px;
margin-bottom:8px;
}
.snapshot p{
color:var(--text-color);
opacity:.8;
font-size:16px;
}
</style>
""",unsafe_allow_html=True)
with st.sidebar:
    st.markdown("""
    <div class="sidebar-header2">
    <span class="logo-inline">📊</span>
    <span class="brand-inline">FundFlow</span>
    </div>
    <div class="brand-subtitle2">
    Startup Analytics Dashboard
    </div>
    """, unsafe_allow_html=True)
    page = option_menu(
        menu_title="NAVIGATION",
        options=[
            "Home",
            "Data Explorer",
            "Funding Analysis",
            "Industry Analysis",
            "City Analysis",
            "Investor Analysis",
            "Startup Analysis",
            "Business Insights"
        ],
        icons=[
            "house",
            "database",
            "graph-up",
            "building",
            "geo-alt",
            "people",
            "rocket",
            "lightbulb"
        ],
        default_index=0,
        styles={
        "container":{
            "padding":"8px",
            "background-color":"#071A43"
        },
        "icon":{
            "color":"white",
            "font-size":"18px"
        },
        "menu-title":{
            "font-size":"15px",
            "font-weight":"700",
            "color":"#DCE7FF",
            "padding":"6px 0px"
        },
        "nav-link":{
            "font-size":"17px",
            "text-align":"left",
            "padding":"14px 18px",
            "margin":"8px 0",
            "border-radius":"10px",
            "--hover-color":"#12336E",
            "color":"white"
        },
        "nav-link-selected":{
            "background-color":"#2563EB",
            "font-weight":"700",
            "color":"white"
        }
        }
    )
    st.divider()
    st.subheader("🔍 Global Filters")
    year = st.selectbox(
        "📅 Year",
        ["All"] + sorted(df["Year"].unique().tolist())
    )
    city = st.selectbox(
        "📍 City",
        ["All"] + sorted(df["City_location"].dropna().unique().tolist())
    )
    industry = st.selectbox(
        "🏭 Industry",
        ["All"] + sorted(df["Industry_Category"].dropna().unique().tolist())
    )
    investment = st.selectbox(
        "💰 Investment Type",
        ["All"] + sorted(df["Investment_Type"].dropna().unique().tolist())
    )
    filtered_df = df.copy()
    if year != "All":
        filtered_df = filtered_df[
            filtered_df["Year"] == year
        ]
    if city != "All":
        filtered_df = filtered_df[
            filtered_df["City_location"] == city
        ]
    if industry != "All":
        filtered_df = filtered_df[
            filtered_df["Industry_Category"] == industry
        ]
    if investment != "All":
        filtered_df = filtered_df[
            filtered_df["Investment_Type"] == investment
        ]
    st.divider()
    st.caption("🚀 FundFlow v1.0") 
def home():
    st.markdown("""
    <div class="hero">
    <h1>📊 FundFlow</h1>
    <h3>Startup Analytics Dashboard</h3>
    <p>Empowering Startup Intelligence Through Data Analytics</p>            
    </div>
    """,unsafe_allow_html=True)
    st.write("")
    c1,c2,c3,c4= st.columns(4)
    with c1:
        st.markdown(f"""
        <div class="card">
        <div class="number">{TOTAL_FUNDING:,.0f} M</div>
        <div class="title">💰Total Funding</div>
        </div>
        """,unsafe_allow_html=True)
    with c2:
        st.markdown(f"""
        <div class ="card">
        <div class ="number">{startups}</div>
        <div class ="title">🚀Startups</div>
        </div>
        """,unsafe_allow_html=True)
        with c3:
            st.markdown(f"""
            <div class="card">
            <div class="number">{investors}</div>
            <div class="title">👨‍💼Investors</div>
            </div>
            """,unsafe_allow_html=True)
        with c4:
            st.markdown(f"""
                        <div class="card">
                        <div class="number">{industries}</div>
                        <div class = "title">🏭Industries</div>
                        </div>
                        """,unsafe_allow_html=True)
    st.write("")
    st.write("")
    st.subheader("🌟 Why FundFlow Matters")
    f1,f2,f3=st.columns(3)
    with f1:
        st.markdown("""
    <div class="info-card">
    <h2>📈</h2>
    <h3>Smarter Analysis</h3>
    <p>
    Understand startup funding trends through interactive dashboards and meaningful visualizations.
    </p>
    </div>
    """,unsafe_allow_html=True)
    with f2:
        st.markdown("""
    <div class="info-card">
    <h2>🎯</h2>
    <h3>Better Decisions</h3>
    <p>
    Discover high-growth industries, leading investors and emerging startup ecosystems.
    </p>
    </div>
    """,unsafe_allow_html=True)
    with f3:
        st.markdown("""
    <div class="info-card">
    <h2>🚀</h2>
    <h3>Actionable Insights</h3>
    <p>
    Transform startup funding data into strategic business intelligence for smarter decisions.
    </p>
    </div>
    """,unsafe_allow_html=True)
    st.write("")
    st.write("")  
    st.subheader("🚀 Startup Analytics Journey")
    j1, j2, j3, j4, j5 = st.columns(5)
    with j1:
        st.markdown("""
        <div class="module">
            <h1>📂</h1>
            <h3>Raw Data</h3>
            <p>Startup Funding Dataset</p>
        </div>
        """, unsafe_allow_html=True)
    with j2:
        st.markdown("""
        <div class="module">
            <h1>🧹</h1>
            <h3>Cleaning</h3>
            <p>Cleaning & Standardization</p>
        </div>
        """, unsafe_allow_html=True)
    with j3:
        st.markdown("""
        <div class="module">
            <h1>📊</h1>
            <h3>EDA</h3>
            <p>Pattern Discovery</p>
        </div>
        """, unsafe_allow_html=True)
    with j4:
        st.markdown("""
        <div class="module">
            <h1>📈</h1>
            <h3>Visualization</h3>
            <p>Interactive Dashboard</p>
        </div>
        """, unsafe_allow_html=True)
    with j5:
        st.markdown("""
        <div class="module">
            <h1>💡</h1>
            <h3>Insights</h3>
            <p>Business Intelligence</p>
        </div>
        """, unsafe_allow_html=True)
    st.write("")
    st.write("")
    st.subheader("🛠 Technology Stack")
    t1,t2,t3,t4,t5=st.columns(5)
    techs=[
    ("🐍","Python","Programming"),
    ("🐼","Pandas","Data Processing"),
    ("📊","Matplotlib","Visualization"),
    ("📈", "Plotly", "Interactive Charts"),
    ("🚀","Streamlit","Dashboard UI")
    ]
    for col,(icon,name,desc) in zip([t1,t2,t3,t4,t5],techs):
        with col:
            st.markdown(f"""
    <div class="tech-card">
    <h1>{icon}</h1>
    <h3>{name}</h3>
    <p>{desc}</p>
    </div>
    """,unsafe_allow_html=True)
    st.write("")
    st.write("")
    st.subheader("🌟 Dashboard Highlights")
    h1, h2, h3 = st.columns(3)
    with h1:
        st.markdown("""
    <div class="snapshot">
    <h1>🚀</h1>
    <h3>Startup Ecosystem</h3>
    <p>Discover India's fastest growing startups and funding trends.</p>
    </div>
    """, unsafe_allow_html=True)
    with h2:
        st.markdown("""
    <div class="snapshot">
    <h1>💰</h1>
    <h3>Investment Insights</h3>
    <p>Explore funding rounds, investor activity and capital flow.</p>
    </div>
    """, unsafe_allow_html=True)
    with h3:
        st.markdown("""
    <div class="snapshot">
    <h1>🏭</h1>
    <h3>Industry Intelligence</h3>
    <p>Identify leading sectors, cities and emerging opportunities.</p>
    </div>
    """, unsafe_allow_html=True)
    st.divider()
    st.markdown("""
    <div style="text-align:center;">
    <h2 style="color:#2563EB;">
    "Turning Startup Data into Strategic Decisions."
    </h2>
    <p style="font-size:18px;color:gray;">
    — FundFlow
    </p>
    </div>
    """, unsafe_allow_html=True)
    st.divider()
    st.caption("""
    Developed using Python• Pandas • Matplotlib • Plotly • Seaborn • Streamlit
    """)
if page == "Home":
    home()
def data_explorer():
    explorer_df = filtered_df.copy()
    total_rows = len(explorer_df)
    total_columns = len(explorer_df.columns)
    missing_values = explorer_df.isna().sum().sum()
    if "Date" in explorer_df.columns:
        years = pd.to_datetime(
            explorer_df["Date"],
            errors="coerce"
        ).dt.year.dropna()
        if len(years):
            year_range = f"{int(years.min())} - {int(years.max())}"
        else:
            year_range = "-"
    else:
        year_range = "-"
    st.markdown("""
        <style>
        .block-container{
            padding-top:2rem;
            max-width:1450px;
        }
        .hero-card{
        background:linear-gradient(
        135deg,
        #162552 0%,
        #2440A5 55%,
        #3E6AF8 100%
        );
        border-radius:30px;
        padding:40px;
        box-shadow:
        0 0 35px rgba(62,106,248,.18),
        0 25px 55px rgba(0,0,0,.42);
        border:1px solid rgba(255,255,255,.08);
        }
        .hero-title{
        font-size:58px;
        font-weight:800;
        color:white;
        margin-bottom:14px;
        }
        .hero-desc{
        font-size:18px;
        line-height:1.9;
        color:#DCE7FF;
        background:linear-gradient(135deg,#16244A 0%,#2440A5 60%,#3F6BFF 100%);
        border-radius:28px;
        padding:35px;
        border:1px solid rgba(255,255,255,.08);
        box-shadow:0 0 25px rgba(63,107,255,.18),
            0 18px 45px rgba(0,0,0,.40);
        margin-bottom:20px;
        }
        .hero-chip{
        display:inline-block;
        padding:9px 18px;
        margin-right:10px;
        margin-bottom:10px;
        background:rgba(255,255,255,.12);
        border-radius:40px;
        color:white;
        font-size:14px;
        font-weight:500;
        }
        .stButton>button{
        background:#4B7BFF;
        color:white;
        font-weight:700;
        border:none;
        padding:.7rem 1.7rem;
        border-radius:14px;
        transition:.35s;
        }
        .stButton>button:hover{
        background:#6CFF;
        transform:translateY(-2px);
        box-shadow:0 0 20px rgba(75,123,255,.45);
        }
        .hero-image{
        border-radius:22px;
        box-shadow:
        0 0 25px rgba(62,106,248,.22);
        }
        [data-testid="stImage"]{
            padding-top:100px;
            padding-bottom:35px;
        }
        </style>
        """,unsafe_allow_html=True)
    import os
    HERO_IMAGE = "startup.png"
    hero = st.container()
    left, right = hero.columns([2.4,1.5], gap="large")
    with left:
        st.markdown("""
        <div class="hero-title">
        📁 Data Explorer
        </div>
        """, unsafe_allow_html=True)
        st.markdown("""
        <div class="hero-desc">
        Explore the complete startup funding ecosystem through an
        interactive analytics interface.
        Search startups, investors, industries, cities and funding
        rounds before moving into advanced visual analytics.
        </div>
        """, unsafe_allow_html=True)
        st.markdown("""
        <span class="hero-chip">✔ Cleaned Dataset</span>
        <span class="hero-chip">📊 Analytics Ready</span>
        <span class="hero-chip">🚀 Interactive Search</span>
        """, unsafe_allow_html=True)
        st.write("")
        st.button(
            "🚀 Explore Dataset",
            use_container_width=False
        )
        st.markdown("</div>", unsafe_allow_html=True)
    with right:
        img_container = st.container(border=False)
        with img_container:
            c1, c2, c3 = st.columns([0.08, 0.84, 0.08])
            with c2:
                st.image(
                    HERO_IMAGE,
                    width=450
                )
    st.markdown("""
    <style>
    .kpi-card{
    background:linear-gradient(145deg,#172448,#2440A5);
    padding:24px;
    border-radius:22px;
    box-shadow:
    0 0 18px rgba(52,99,242,.12);
    border:1px solid rgba(255,255,255,.05);
    transition:.35s;
    text-align:center;
    }
    .kpi-card:hover{
    transform:translateY(-6px);
    box-shadow:
    0 0 30px rgba(52,99,242,.35);
    }
    .kpi-icon{
    font-size:34px;
    margin-bottom:12px;
    }
    .kpi-number{
    font-size:34px;
    font-weight:700;
    color:white;
    }
    .kpi-label{
    font-size:15px;
    color:#DCE7FF;
    margin-top:8px;
    }
    .section-title{
    font-size:32px;
    font-weight:700;
    color:white;
    margin-top:15px;
    margin-bottom:5px;
    }
    .section-sub{
    font-size:16px;
    color:#BFD0FF;
    margin-bottom:25px;
    }
    .control-card{
    background:#162552;
    padding:28px;
    border-radius:24px;
    border:1px solid rgba(255,255,255,.05);
    box-shadow:
    0 0 18px rgba(63,106,248,.12);
    margin-bottom:30px;
    }
    .stTextInput>div>div>input{
    background:#162552;
    border:2px solid #2E5FFF;
    border-radius:15px;
    padding:14px;
    color:white;
    font-size:16px;
    }
    .stTextInput>div>div>input:focus{
    border:2px solid #5C86FF;
    box-shadow:0 0 18px rgba(62,106,248,.35);
    }
    .stSlider{
    padding-top:10px;
    padding-bottom:10px;
    }
    [data-testid="stDataFrame"]{
    border-radius:20px;
    border:2px solid rgba(62,106,248,.18);
    overflow:hidden;
    box-shadow:
    0 0 18px rgba(62,106,248,.12);
    }
    [data-testid="stAlert"]{
    border-radius:18px;
    }
    .search-title{
    font-size:28px;
    font-weight:700;
    color:white;
    margin-top:20px;
    margin-bottom:6px;
    }
    .search-sub{
    color:#BFD0FF;
    font-size:15px;
    margin-bottom:20px;
    }
    </style>
    """,unsafe_allow_html=True)
    c1,c2,c3,c4 = st.columns(4)
    with c1:
        st.markdown(f"""
        <div class="kpi-card">
        <div class="kpi-icon">📄</div>
        <div class="kpi-number">{total_rows:,}</div>
        <div class="kpi-label">
        Total Records
        </div>
        </div>
        """,unsafe_allow_html=True)
    with c2:
        st.markdown(f"""
        <div class="kpi-card">
        <div class="kpi-icon">🗂️</div>
        <div class="kpi-number">{total_columns}</div>
        <div class="kpi-label">
        Columns
        </div>
        </div>
        """,unsafe_allow_html=True)
    with c3:
        st.markdown(f"""
        <div class="kpi-card">
        <div class="kpi-icon">📅</div>
        <div class="kpi-number">{year_range}</div>
        <div class="kpi-label">
        Years Covered
        </div>
        </div>
        """,unsafe_allow_html=True)
    with c4:
        st.markdown(f"""
        <div class="kpi-card">
        <div class="kpi-icon">⚠️</div>
        <div class="kpi-number">{missing_values}</div>
        <div class="kpi-label">
        Missing Values
        </div>
        </div>
        """,unsafe_allow_html=True)
    st.write("")
    st.markdown("""
    <div class="section-title">
    📂 Dataset Controls
    </div>
    <div class="section-sub">
    Browse, search and inspect the cleaned startup funding dataset.
    </div>
    """,unsafe_allow_html=True)
    control_left, control_right = st.columns([3,1], gap="large")
    with control_left:
        st.info(
            "📊 Currently using the cleaned FundFlow dataset "
            "containing startup funding information from multiple industries."
        )
    with control_right:
        csv = explorer_df.to_csv(index=False).encode("utf-8")
        st.download_button(
            "⬇ Download Dataset",
            csv,
            file_name="FundFlow_Dataset.csv",
            mime="text/csv",
            use_container_width=True
        )
    st.divider()
    st.markdown("""
    <div class="search-title">
    🔍 Smart Search
    </div>
    <div class="search-sub">
    Quickly search startups, investors, cities or industries.
    </div>
    """, unsafe_allow_html=True)
    search = st.text_input(
        "",
        placeholder="Search Startup • Investor • Industry • City"
    )
    preview_df = explorer_df.copy()
    if search:
        preview_df = preview_df[
            preview_df.astype(str)
            .apply(
                lambda x: x.str.contains(
                    search,
                    case=False,
                    na=False
                )
            )
            .any(axis=1)
        ]
    rows = st.slider(
        "Rows to Display",
        min_value=5,
        max_value=100,
        value=15,
        step=5
    )
    c1,c2,c3 = st.columns(3)
    with c1:
        st.success(f"📄 {len(preview_df):,} Records")
    with c2:
        if search:
            st.info(f"🔍 Search : {search}")
        else:
            st.info("🔍 No Search Applied")
    with c3:
        st.warning(f"👁 Showing {rows} Rows")
    st.markdown("""
    <div class="search-title">
    📋 Dataset Preview
    </div>
    <div class="search-sub">
    Preview the cleaned startup funding dataset.
    </div>
    """, unsafe_allow_html=True)
    st.dataframe(
        preview_df.head(rows),
        use_container_width=True,
        height=500
    )
    st.caption(
        f"Showing {min(rows,len(preview_df))} of {len(preview_df):,} records."
    )
if page == "Data Explorer":
    data_explorer()
def funding_analysis():
    st.title("📊 Funding Analysis")
    st.markdown("""
    Analyze funding trends, investment growth, and funding distribution
    across Indian startups using interactive visualizations.
    """)
    st.divider()
    if filtered_df.empty:
        st.warning("No records available for the selected filters.")
        return
    df = filtered_df.copy()
    df["Year"] = df["Year"].astype(int)
    # Ensure numeric
    df["Amount_Usd"] = pd.to_numeric(
        df["Amount_Usd"],
        errors="coerce"
    )
    df = df.dropna(subset=["Amount_Usd"])
    total_funding = df["Amount_Usd"].sum() / 1_000_000
    avg_funding = df["Amount_Usd"].mean() / 1_000_000
    max_funding = df["Amount_Usd"].max() / 1_000_000
    years = df["Year"].nunique()
    c1, c2, c3, c4 = st.columns(4)
    c1.metric(
        "💰 Total Funding",
        f"${total_funding:,.0f}M"
    )
    c2.metric(
        "📈 Average Funding",
        f"${avg_funding:,.2f}M"
    )
    c3.metric(
        "🚀 Highest Funding",
        f"${max_funding:,.1f}M"
    )
    c4.metric(
        "📅 Years Covered",
        f"{int(df['Year'].min())} - {int(df['Year'].max())}",
        years
    )
    st.divider()
    # FUNDING TREND
    st.subheader("📈 Funding Trend")
    chart_type = st.radio(
        "Choose Visualization",
        ["Line Chart", "Bar Chart"],
        horizontal=True
    )
    funding_year = (
        df.groupby("Year", as_index=False)["Amount_Usd"]
          .sum()
          .sort_values("Year")
    )
    funding_year["Funding_Million"] = funding_year["Amount_Usd"] / 1_000_000
    if chart_type == "Line Chart":
        fig = px.line(
            funding_year,
            x="Year",
            y="Funding_Million",
            markers=True,
            template="plotly_white",
            title="Funding Trend Over Years"
        )
        fig.update_traces(
        hovertemplate="<b>Year:</b> %{x}<br>"
                      "<b>Funding:</b> %{y:.1f} Million USD"
                      "<extra></extra>",
        line=dict(width=4),
        marker=dict(size=9)
        )
    else:
        fig = px.bar(
            funding_year,
            x="Year",
            y="Funding_Million",
            text_auto=".1f",
            template="plotly_white",
            title="Funding Trend Over Years"
        )
        fig.update_traces(
            hovertemplate="<b>Year:</b> %{x}<br>"
                        "<b>Funding:</b> %{y:.1f} Million USD"
                        "<extra></extra>"
        )
    fig.update_layout(
        xaxis_title="Year",
        yaxis_title="Funding (Million USD)",
        hovermode="x unified",
        height=550,
        title_x=0.02,  
    )
    fig.update_yaxes(
        ticksuffix=" M",
        tickformat=".1f"
    )
    st.plotly_chart(
        fig,
        width="stretch",
    )
# FUNDING SHARE BY INVESTMENT TYPE
    st.divider()
    st.subheader("🥧 Funding Share by Investment Type")
    chart_type = st.radio(
        "Choose Visualization",
        ["🍩 Donut Chart", "🔻Funnel Chart"],
        horizontal=True,
        key="investment_type_chart"
    )
    investment_df = df.copy()
    investment_df = investment_df[
        ~investment_df["Investment_Type"]
        .astype(str)
        .str.strip()
        .str.lower()
        .isin([
            "unknown",
            "undisclosed",
            "not available",
            "nan",
            ""
        ])
    ]
    investment_df = (
        investment_df
        .groupby("Investment_Type", as_index=False)["Amount_Usd"]
        .sum()
    )
    investment_df["Funding_Million"] = investment_df["Amount_Usd"] / 1_000_000
    investment_df = investment_df.sort_values(
        "Funding_Million",
        ascending=False
    )
    top10 = investment_df.head(10)
    others = pd.DataFrame({
        "Investment_Type": ["Others"],
        "Amount_Usd": [investment_df.iloc[10:]["Amount_Usd"].sum()],
        "Funding_Million": [investment_df.iloc[10:]["Funding_Million"].sum()]
    })
    investment_df = pd.concat(
        [top10, others],
        ignore_index=True
    )
    distribution_df = (
        df[
            (df["Amount_Usd"] > 0)
            & (df["Amount_Usd"].notna())
        ][["Amount_Usd"]]
        .copy()
    )
    distribution_df["Funding_Million"] = (
        distribution_df["Amount_Usd"] / 1_000_000
    )
    if chart_type == "🍩 Donut Chart":
        fig = px.pie(
            investment_df,
            names="Investment_Type",
            values="Funding_Million",
            hole=0.45,
            template="plotly_dark",
            color_discrete_sequence=px.colors.qualitative.Bold
        )
        fig.update_traces(
            pull=[0.06]*len(investment_df),
            marker=dict(
                line=dict(
                    color="rgba(255,255,255,0.18)",
                    width=3
                )
            ),
            textinfo="none",
            hovertemplate=
            "<b>%{label}</b><br>"
            "Funding : %{value:.1f} Million USD<br>"
            "Share : %{percent}<extra></extra>"
        )
        fig.update_layout(
            height=650,
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            margin=dict(
                l=20,
                r=20,
                t=70,
                b=70
            ),
            legend=dict(
                orientation="h",
                y=-0.18,
                x=0.02,
                font=dict(size=12)
            ),
            annotations=[
                dict(
                    text="<b>Funding</b>",
                    showarrow=False,
                    font=dict(
                        size=22,
                        color="white"
                    )
                )
            ]
        )
    else:
        top = investment_df.nlargest(6, "Funding_Million")
        others = pd.DataFrame({
            "Investment_Type": ["Others"],
            "Funding_Million": [
                investment_df["Funding_Million"].sum() -
                top["Funding_Million"].sum()
            ]
        })
        plot_df = pd.concat([top, others], ignore_index=True)
        fig = px.funnel_area(
            plot_df,
            names="Investment_Type",
            values="Funding_Million",
            color="Investment_Type",
            template="plotly_dark",
            color_discrete_sequence=px.colors.qualitative.Bold
        )
        fig.update_layout(
            height=650,
            legend=dict(orientation="h", y=-0.15)
        )
    st.plotly_chart(
        fig,
        width="stretch",
        config={
            "displaylogo": False,
            "scrollZoom": True,
            "toImageButtonOptions": {
                "format": "png"
            }
        }
    )
    st.divider()
    top_n = st.slider(
    "Number of Startups",
    min_value=5,
    max_value=20,
    value=10,
    step=5,
    key="top_startups_slider"
    )
    st.subheader(f"🚀 Top {top_n} Funded Startups")
    startup_df = (
        df[
            ~df["Startup_Name"].astype(str).str.lower().isin(
                ["unknown", "undisclosed", "not available"]
            )
        ]
        .groupby("Startup_Name", as_index=False)["Amount_Usd"]
        .sum()
        .sort_values("Amount_Usd", ascending=False)
        .head(top_n)
    )
    startup_df["Funding_Million"] = startup_df["Amount_Usd"] / 1_000_000
    fig = px.bar(
        startup_df,
        x="Funding_Million",
        y="Startup_Name",
        orientation="h",
        text="Funding_Million",
        template="plotly_white",
        title="Top 10 Funded Startups"
    )
    fig.update_traces(
        texttemplate="%{text:.1f} M",
        hovertemplate="<b>%{y}</b><br>"
                    "Funding: %{x:.1f} Million USD"
                    "<extra></extra>"
    )
    fig.update_layout(
        xaxis_title="Funding (Million USD)",
        yaxis_title="",
        yaxis=dict(categoryorder="total ascending"),
        height=max(600, top_n * 35),
        title_x=0.02
    )
    fig.update_xaxes(
        ticksuffix=" M",
        tickformat=",.0f"
    )
    st.plotly_chart(
        fig,
        use_container_width=True,
        config={
            "displaylogo": False
        }
    )
    st.divider()
    st.subheader("💡 Funding Insights")
    startup_funding = (
        df.groupby("Startup_Name")["Amount_Usd"]
        .sum()
        .sort_values(ascending=False)
    )
    top_startup = startup_funding.index[0]
    top_startup_amount = startup_funding.iloc[0] / 1_000_000
    year_funding = (
        df.groupby("Year")["Amount_Usd"]
        .sum()
    )
    peak_year = year_funding.idxmax()
    peak_year_amount = year_funding.max() / 1_000_000
    avg_funding = df["Amount_Usd"].mean() / 1_000_000
    largest_idx = df["Amount_Usd"].idxmax()
    largest_startup = df.loc[largest_idx, "Startup_Name"]
    largest_deal = df.loc[largest_idx, "Amount_Usd"] / 1_000_000
    investment_type = (
        df.groupby("Investment_Type")["Amount_Usd"]
        .sum()
        .sort_values(ascending=False)
    )
    top_type = investment_type.index[0]
    total_funding = df["Amount_Usd"].sum() / 1_000_000
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.metric(
            "🏆 Highest Startup",
            f"{top_startup_amount:,.1f} M USD"
        )
        st.caption(top_startup)
    with c2:
        st.metric(
            "📅 Peak Year",
            str(peak_year),
            f"{peak_year_amount:,.1f} M USD"
        )
    with c3:
        st.metric(
            "💵 Average Funding",
            f"{avg_funding:,.2f} M USD"
        )
        st.caption("Per Startup")
    with c4:
        st.metric(
            "📊 Dominant Type",
            top_type
        )
        st.caption("Highest Total Funding")
    st.divider()
    c5, c6 = st.columns([1, 2])
    with c5:
        st.metric(
            "🚀 Largest Deal",
            f"{largest_deal:,.1f} M USD"
        )
        st.caption(largest_startup)
    with c6:
        st.markdown("### 📝 Executive Summary")
        st.markdown(f"""
    - **Total Funding:** **{total_funding:,.0f} Million USD**
    - **{top_type}** was the dominant investment type by total funding.
    - **{top_startup}** received the highest cumulative funding.
    - **{peak_year}** recorded the maximum annual funding activity.
    - Funding distribution is highly skewed, with a small number of startups attracting a significant share of investments.
    """)
if page == "Funding Analysis":
    funding_analysis()
def industry_analysis():
    st.title("🏭 Industry Analysis")
    st.markdown("""
    Gain insights into the Indian startup ecosystem by exploring funding across
    different industries. Identify the highest-funded sectors, compare industry
    performance, and discover where investment opportunities are concentrated.
    """)
    st.divider()
    industry_df = df.copy()
    industry_df = industry_df[
        ~industry_df["Industry_Category"]
        .astype(str)
        .str.strip()
        .str.lower()
        .isin([
            "unknown",
            "undisclosed",
            "not available",
            "nan",
            ""
        ])
    ]
    total_categories = industry_df["Industry_Category"].nunique()
    total_funding = industry_df["Amount_Usd"].sum() / 1_000_000
    industry_funding = (
        industry_df
        .groupby("Industry_Category")["Amount_Usd"]
        .sum()
        .sort_values(ascending=False)
    )
    top_industry = industry_funding.index[0]
    top_industry_funding = industry_funding.iloc[0] / 1_000_000
    avg_funding = industry_funding.mean() / 1_000_000
    c1, c2, c3 = st.columns(3)
    c1.metric(
        "🏭 Industry Categories",
        f"{total_categories:,}"
    )
    c2.metric(
        "💰 Total Funding",
        f"{total_funding:,.0f} M"
    )
    c3.metric(
        "📈 Avg Funding / Category",
        f"{avg_funding:,.1f} M"
    )
    st.divider()
    st.subheader("🏆 Top Industry Categories by Funding")
    chart_type = st.radio(
        "Choose Visualization",
        ["📊 Horizontal Bar", "🌳 Treemap"],
        horizontal=True,
        key="industry_chart"
    )
    industry_funding = (
        industry_df
        .groupby("Industry_Category", as_index=False)["Amount_Usd"]
        .sum()
    )
    industry_funding["Funding_Million"] = (
        industry_funding["Amount_Usd"] / 1_000_000
    )
    industry_funding = (
        industry_funding
        .sort_values("Funding_Million", ascending=False)
    )
    industry_funding = industry_funding.head(10)
    if chart_type == "📊 Horizontal Bar":
        fig = px.bar(
            industry_funding.sort_values("Funding_Million"),
            x="Funding_Million",
            y="Industry_Category",
            orientation="h",
            text="Funding_Million",
            color="Funding_Million",
            color_continuous_scale="Viridis",
            template="plotly_white"
        )
        fig.update_traces(
            texttemplate="%{text:,.1f} M",
            textposition="outside",
            hovertemplate=
            "<b>%{y}</b><br>"
            "Funding: %{x:,.1f} Million USD"
            "<extra></extra>"
        )
        fig.update_layout(
            title="Top Industry Categories by Funding",
            title_x=0.02,
            xaxis_title="Funding (Million USD)",
            yaxis_title="",
            height=620,
            coloraxis_showscale=False,
            font=dict(size=14)
        )
    else:
        fig = px.treemap(
            industry_funding,
            path=["Industry_Category"],
            values="Funding_Million",
            color="Funding_Million",
            color_continuous_scale="Viridis"
        )
        fig.update_traces(
            hovertemplate=
            "<b>%{label}</b><br>"
            "Funding: %{value:,.1f} Million USD"
            "<extra></extra>"
        )
        fig.update_layout(
            title="Industry Funding Share",
            title_x=0.02,
            height=620,
            margin=dict(t=60, l=10, r=10, b=10)
        )
    st.plotly_chart(
        fig,
        use_container_width=True,
        config={
            "displaylogo": False
        }
    )
    st.divider()
    # INDUSTRY FUNDING TREND
    st.subheader("📈 Industry Funding Trend")
    selected_industry = st.selectbox(
        "Select Industry Category",
        sorted(industry_df["Industry_Category"].dropna().unique()),
        key="industry_trend"
    )
    chart_type = st.radio(
        "Choose Visualization",
        ["📈 Line Chart", "📊 Bar Chart"],
        horizontal=True,
        key="industry_trend_chart"
    )
    trend_df = industry_df[
        industry_df["Industry_Category"] == selected_industry
    ].copy()
    # Remove missing values
    trend_df = trend_df.dropna(subset=["Year", "Amount_Usd"])
    # Convert Year safely
    trend_df["Year"] = trend_df["Year"].astype(float).astype(int)
    trend_df = (
        trend_df
        .groupby("Year", as_index=False)["Amount_Usd"]
        .sum()
        .sort_values("Year")
    )
    trend_df["Funding_Million"] = (
        trend_df["Amount_Usd"] / 1_000_000
    )
    if chart_type == "📈 Line Chart":
        fig = px.line(
            trend_df,
            x="Year",
            y="Funding_Million",
            markers=True,
            template="plotly_white"
        )
        fig.update_traces(
            line=dict(width=4),
            marker=dict(size=9),
            hovertemplate=
            "<b>Year:</b> %{x}<br>"
            "<b>Funding:</b> %{y:,.1f} Million USD"
            "<extra></extra>"
        )
    else:
        fig = px.bar(
            trend_df,
            x="Year",
            y="Funding_Million",
            text_auto=".1f",
            template="plotly_white",
            color="Funding_Million",
            color_continuous_scale="Viridis"
        )
        fig.update_traces(
            texttemplate="%{y:.1f} M",
            textposition="outside",
            hovertemplate=
            "<b>Year:</b> %{x}<br>"
            "<b>Funding:</b> %{y:,.1f} Million USD"
            "<extra></extra>"
        )
        fig.update_layout(
            coloraxis_showscale=False
        )
    fig.update_layout(
        title=f"Funding Trend • {selected_industry}",
        title_x=0.02,
        xaxis_title="Year",
        yaxis_title="Funding (Million USD)",
        hovermode="x unified",
        height=560,
        font=dict(size=14),
        margin=dict(
            l=20,
            r=20,
            t=70,
            b=20
        )
    )
    fig.update_xaxes(
        tickmode="array",
        tickvals=trend_df["Year"].tolist(),
        ticktext=trend_df["Year"].astype(str).tolist(),
        type="linear"
    )
    st.plotly_chart(
        fig,
        width="stretch",
        config={
            "displaylogo": False
        }
    )
    st.divider()
    st.subheader("🚀 Top Funded Startups in Selected Industry")
    startup_df = (
        industry_df[
            industry_df["Industry_Category"] == selected_industry
        ]
        .copy()
    )
    startup_df = startup_df[
        ~startup_df["Startup_Name"]
            .astype(str)
            .str.strip()
            .str.lower()
            .isin([
                "unknown",
                "undisclosed",
                "not available",
                "nan",
                ""
            ])
    ]
    startup_df = (
        startup_df
        .groupby("Startup_Name", as_index=False)["Amount_Usd"]
        .sum()
    )
    startup_df["Funding_Million"] = (
        startup_df["Amount_Usd"] / 1_000_000
    )
    startup_df = (
        startup_df
        .sort_values("Funding_Million", ascending=False)
        .head(10)
    )
    fig = px.bar(
    startup_df.sort_values("Funding_Million"),
    x="Funding_Million",
    y="Startup_Name",
    orientation="h",
    text="Funding_Million",
    color="Funding_Million",
    color_continuous_scale="Tealgrn",
    template="plotly_white"
)
    fig.update_traces(
        texttemplate="%{text:.1f} M",
        textposition="outside",
        hovertemplate=
        "<b>%{y}</b><br>"
        "Funding: %{x:,.2f} Million USD"
        "<extra></extra>"
    )
    fig.update_layout(
        title=f"Top 10 Funded Startups • {selected_industry}",
        title_x=0.02,
        xaxis_title="Funding (Million USD)",
        yaxis_title="",
        height=620,
        coloraxis_showscale=False,
        yaxis=dict(categoryorder="total ascending")
    )
    st.plotly_chart(
        fig,
        use_container_width=True,
        config={"displaylogo": False}
    )
    st.divider()
    st.subheader("🫧 Industry Landscape")
    st.caption(
        "Bubble size represents the number of startups, while color indicates the average funding per startup."
    )
    bubble_df = industry_df.copy()
    bubble_df = bubble_df.dropna(
        subset=[
            "Industry_Category",
            "Startup_Name",
            "Amount_Usd"
        ]
    )
    invalid = [
        "unknown",
        "undisclosed",
        "not available",
        "nan",
        ""
    ]
    bubble_df = bubble_df[
        ~bubble_df["Industry_Category"]
            .astype(str)
            .str.strip()
            .str.lower()
            .isin(invalid)
    ]
    bubble_df = bubble_df[
        ~bubble_df["Startup_Name"]
            .astype(str)
            .str.strip()
            .str.lower()
            .isin(invalid)
    ]
    bubble_summary = (
        bubble_df
        .groupby("Industry_Category")
        .agg(
            Total_Funding=("Amount_Usd", "sum"),
            Startup_Count=("Startup_Name", "nunique")
        )
        .reset_index()
    )
    bubble_summary["Funding_Million"] = (
        bubble_summary["Total_Funding"] / 1_000_000
    )
    bubble_summary["Average_Funding"] = (
        bubble_summary["Funding_Million"]
        / bubble_summary["Startup_Count"]
    )
    fig = px.scatter(
        bubble_summary,
        x="Funding_Million",
        y="Industry_Category",
        size="Startup_Count",
        color="Average_Funding",
        hover_name="Industry_Category",
        size_max=55,
        color_continuous_scale="Viridis",
        template="plotly_white"
    )
    fig.update_traces(
        marker=dict(
            line=dict(
                width=1,
                color="white"
            ),
            opacity=0.85
        ),
        hovertemplate=
        "<b>%{hovertext}</b><br><br>"
        "Total Funding : %{x:,.1f} Million USD<br>"
        "Startups : %{marker.size}<br>"
        "Average Funding : %{marker.color:,.2f} Million USD"
        "<extra></extra>"
    )
    fig.update_layout(
        title="Industry Funding vs Startup Count",
        title_x=0.02,
        xaxis_title="Total Funding (Million USD)",
        yaxis_title="",
        height=650,
        coloraxis_colorbar=dict(
            title="Avg Funding<br>(Million USD)"
        ),
        margin=dict(
            l=20,
            r=20,
            t=60,
            b=20
        )
    )
    st.plotly_chart(
        fig,
        use_container_width=True,
        config={
            "displaylogo": False
        }
    )
    st.divider()
    st.subheader("💡 Industry Insights")
    summary = (
        industry_df
        .groupby("Industry_Category")
        .agg(
            Total_Funding=("Amount_Usd", "sum"),
            Startups=("Startup_Name", "nunique"),
            Deals=("Startup_Name", "count")
        )
        .reset_index()
    )
    summary["Funding_Million"] = summary["Total_Funding"] / 1_000_000
    summary["Average_Funding"] = (
        summary["Funding_Million"] / summary["Startups"]
    )
    highest = summary.loc[summary["Funding_Million"].idxmax()]
    most_startups = summary.loc[summary["Startups"].idxmax()]
    highest_avg = summary.loc[summary["Average_Funding"].idxmax()]
    most_deals = summary.loc[summary["Deals"].idxmax()]
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.metric(
            "🏆 Highest Funding",
            highest["Industry_Category"].replace("Consumer Internet", "Consumer Net"),
            f"{highest['Funding_Million']:,.1f} M USD"
        )
    with c2:
        st.metric(
            "🚀 Most Startups",
            most_startups["Industry_Category"].replace("Consumer Internet", "Consumer Net"),
            f"{most_startups['Startups']} Startups"
        )
    with c3:
        st.metric(
            "💰 Highest Avg Funding",
            highest_avg["Industry_Category"].replace("Consumer Internet", "Consumer Net"),
            f"{highest_avg['Average_Funding']:,.1f} M USD"
        )
    with c4:
        st.metric(
            "📄 Maximum Deals",
            most_deals["Industry_Category"].replace("Consumer Internet", "Consumer Net"),
            f"{most_deals['Deals']} Deals"
        )
    st.divider()
    st.markdown("### 📝 Executive Summary")
    st.info(f"""
    - **{highest['Industry_Category']}** attracted the **highest total funding** with **{highest['Funding_Million']:,.1f} Million USD**.
    - **{most_startups['Industry_Category']}** has the **largest startup ecosystem**, comprising **{most_startups['Startups']} startups**.
    - **{highest_avg['Industry_Category']}** recorded the **highest average funding per startup** at **{highest_avg['Average_Funding']:,.1f} Million USD**.
    - **{most_deals['Industry_Category']}** witnessed the **highest investment activity** with **{most_deals['Deals']} funding deals**.
    """)
if page == "Industry Analysis":
    industry_analysis()
# CITY ANALYSI
def city_analysis():
    st.title("🏙️ City Analysis")
    st.markdown("""
    Analyze startup funding across different cities.
    Identify India's leading startup hubs, compare funding patterns,
    and explore how investment activity is geographically distributed.
    """)
    st.divider()
    city_df = df.copy()
    city_df["City_location"] = (
        city_df["City_location"]
        .astype(str)
        .str.strip()
    )
    city_mapping = {
        "Delhi": "New Delhi",
        "Banglore": "Bangalore",
        "Bengaluru": "Bangalore",
        "Panaji": "Goa",
        "Trivandrum": "Thiruvananthapuram",
        "Andheri": "Mumbai",
        "Chembur": "Mumbai",
        "Kormangala": "Bangalore",
        "Taramani": "Chennai",
        "Haryana": "Gurgaon",
        "Karnataka": "Bangalore",
        "Kerala": "Kochi",
        "Uttar Pradesh": "Noida",
        "US": "USA",
        "SFO": "San Francisco",
        "Menlo Park": "Palo Alto",
        "Burnsville": "USA",
        "Tulangan": "Mumbai",
        "Missourie": "Missouri",
        "Bangalore / Singapore": "Bangalore",
        "Bangalore, India": "Bangalore",
        "Delhi Ncr": "Delhi NCR",
        "Delhi / Ncr": "Delhi NCR",
        "Ncr": "Delhi NCR",
        "New Delhi": "Delhi NCR",
        "India": "India (Unspecified)",
        # "India/Singapore": "Multiple Locations",
        # "India / Singapore": "Multiple Locations",
        # "Singapore": "International",
        # "USA": "International",
        # "UK": "International",
        # "Dubai": "International",
        # "California": "International"
        
    }
    invalid = [
        "",
        # "Multiple Locations",
        # "International",
        "India (Unspecified)",
        "unknown",
        "undisclosed",
        "not available",
        "nan"
    ]
    city_df = city_df[
        ~city_df["City_location"]
        .str.lower()
        .isin(invalid)
    ]
    city_df["City_location"] = city_df["City_location"].replace(city_mapping)
    total_cities = city_df["City_location"].nunique()
    total_deals = len(city_df)
    total_funding = (
        city_df["Amount_Usd"].sum()
        / 1_000_000
    )
    avg_city = (
        city_df
        .groupby("City_location")["Amount_Usd"]
        .sum()
        .mean()
        / 1_000_000
    )
    c1, c2, c3, c4 = st.columns(4)
    c1.metric(
        "🏙️ Cities",
        f"{total_cities}"
    )
    c2.metric(
        "💰 Funding",
        f"{TOTAL_FUNDING:,.0f} M"
    )
    c3.metric(
        "🤝 Deals",
        f"{total_deals:,}"
    )
    c4.metric(
        "📈 Avg / City",
        f"{avg_city:,.1f} M"
    )
    st.divider()
    st.subheader("🏆 Top Startup Cities")
    chart = st.radio(
        "Choose Visualization",
        [
            "📊 Horizontal Bar",
            "🌳 Treemap"
        ],
        horizontal=True,
        key="city_chart"
    )
    city_summary = (
        city_df
        .groupby(
            "City_location",
            as_index=False
        )["Amount_Usd"]
        .sum()
        .sort_values(
            "Amount_Usd",
            ascending=False
        )
        .head(10)
    )
    city_summary["Funding_Million"] = (
        city_summary["Amount_Usd"]
        / 1_000_000
    )
    if chart == "📊 Horizontal Bar":
        fig = px.bar(
            city_summary.sort_values(
                "Funding_Million"
            ),
            x="Funding_Million",
            y="City_location",
            orientation="h",
            text="Funding_Million",
            color="Funding_Million",
            color_continuous_scale="Tealgrn",
            template="plotly_white"
        )
        fig.update_traces(
            texttemplate="%{text:.1f} M",
            textposition="outside",
            hovertemplate=
            "<b>%{y}</b><br>"
            "Funding : %{x:,.1f} Million USD"
            "<extra></extra>"
        )
        fig.update_layout(
            coloraxis_showscale=False
        )
    else:
        fig = px.treemap(
            city_summary,
            path=["City_location"],
            values="Funding_Million",
            color="Funding_Million",
            color_continuous_scale="Tealgrn"
        )
        fig.update_traces(
            hovertemplate=
            "<b>%{label}</b><br>"
            "Funding : %{value:,.1f} Million USD"
            "<extra></extra>"
        )
        fig.update_layout(
            coloraxis_showscale=False
        )
    fig.update_layout(
        title="Top 10 Cities by Startup Funding",
        title_x=0.02,
        height=600,
        margin=dict(
            l=20,
            r=20,
            t=60,
            b=20
        )
    )
    st.plotly_chart(
        fig,
        use_container_width=True,
        config={
            "displaylogo":False
        }
    )
    # ==========================================
    # CITY FUNDING LIFECYCLE
    # # ==========================================
    # st.divider()
    # st.subheader("📈 City Funding Lifecycle")
    city_trend = (
        df.groupby(["Year", "City_location"])["Amount_Usd"]
        .sum()
        .reset_index()
    )
    city_trend["Funding_M"] = city_trend["Amount_Usd"] / 1_000_000
    top_cities = (
        df.groupby("City_location")["Amount_Usd"]
        .sum()
        .nlargest(5)
        .index
    )
    city_trend = city_trend[
        city_trend["City_location"].isin(top_cities)
    ]
    colors = [
        "#4F8CFF",   # Blue
        "#00E5FF",   # Cyan
        "#7C4DFF",   # Purple
        "#00E676",   # Green
        "#FFB300"    # Amber
    ]
    fig = go.Figure()
    for i, city in enumerate(top_cities):
        temp = city_trend[
            city_trend["City_location"] == city
        ]
        fig.add_trace(
            go.Scatter(
                x=temp["Year"],
                y=temp["Funding_M"],
                mode="lines+markers+text",
                name=city,
                line=dict(
                    color=colors[i],
                    width=5,
                    shape="spline",
                    smoothing=1.25
                ),
                marker=dict(
                    size=11,
                    color=colors[i],
                    symbol="circle",
                    line=dict(color="white", width=2)
                ),
                hovertemplate=
                "<b>%{fullData.name}</b><br>"
                "Year : %{x}<br>"
                "Funding : %{y:,.0f} Million USD"
                "<extra></extra>",
                fill="tozeroy",
                fillcolor=f"rgba({[(79,140,255),(0,229,255),(124,77,255),(0,230,118),(255,179,0)][i][0]},"
                        f"{[(79,140,255),(0,229,255),(124,77,255),(0,230,118),(255,179,0)][i][1]},"
                        f"{[(79,140,255),(0,229,255),(124,77,255),(0,230,118),(255,179,0)][i][2]},0.08)"
            )
        )
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        height=600,
        hovermode="x unified",
        margin=dict(
            l=30,
            r=30,
            t=70,
            b=30
        ),
        xaxis=dict(
            title="Year",
            showgrid=False,
            tickmode="linear"
        ),
        yaxis=dict(
            title="Funding (Million USD)",
            gridcolor="rgba(255,255,255,.08)"
        ),
        legend=dict(
        orientation="h",
        yanchor="bottom",
        y=1.02,
        xanchor="center",
        x=0.5,
        bgcolor="rgba(0,0,0,0)",
        font=dict(size=12)
    ),
    showlegend=True,
    )
    fig.update_traces(
    opacity=0.95
    )
    st.markdown("## 📈 City Funding Lifecycle")
    st.caption(
        "Track how startup funding has evolved across India's top funding cities over the years."
    )
    st.plotly_chart(
        fig,
        use_container_width=True,
        config={"displayModeBar": False}
    )
    city_industry = (
        df.groupby(["City_location", "Industry_Category"])["Amount_Usd"]
        .sum()
        .reset_index()
    )
    city_industry = city_industry[
        ~city_industry["City_location"].isin([
            "Unknown","Others","Other","","N/A","NA","-","nan"
        ])
    ]
    top5 = (
        city_industry.groupby("City_location")["Amount_Usd"]
                    .sum()
                    .nlargest(5)
                    .index
    )
    city_industry = city_industry[
        city_industry["City_location"].isin(top5)
    ]
    # Total funding per city
    city_total = (
        city_industry.groupby("City_location")["Amount_Usd"]
                    .sum()
    )
    dominant = (
        city_industry.sort_values("Amount_Usd", ascending=False)
                    .groupby("City_location")
                    .first()
                    .reset_index()
    )
    dominant["Share"] = (
        dominant.apply(
            lambda x:
            x["Amount_Usd"] /
            city_total[x["City_location"]] * 100,
            axis=1
        )
    )
    dominant["Funding_M"] = dominant["Amount_Usd"] / 1_000_000
    fig = px.bar_polar(
        dominant,
        r="Share",
        theta="City_location",
        color="Industry_Category",
        color_discrete_sequence=px.colors.qualitative.Bold,
        hover_data={
            "Funding_M":":.0f",
            "Share":":.1f",
            "Industry_Category":True
        }
    )
    fig.update_traces(
        marker_line_color="white",
        marker_line_width=2,
        opacity=0.95,
       hovertemplate=
        "<b>%{theta}</b><br><br>"
        "🏆 Dominant Industry: %{customdata[2]}<br>"
        "💰 Funding: %{customdata[0]:,.0f} M USD<br>"
        "📊 Industry Share: %{r:.1f}%<extra></extra>"
    )
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        height=560,
        margin=dict(
            l=20,
            r=20,
            t=20,
            b=20
        ),
        showlegend=False,
        polar=dict(
            bgcolor="rgba(0,0,0,0)",
            radialaxis=dict(
                visible=True,
                ticksuffix="%",
                tickfont=dict(size=11),
                gridcolor="rgba(255,255,255,.08)"
            ),
            angularaxis=dict(
                tickfont=dict(size=13,color="white"),
                gridcolor="rgba(255,255,255,.08)"
            )
        )
    )
    st.subheader("🏙️ City Industry Dominance")
    st.caption("Dominant industry by funding share across the top startup cities.")
    st.plotly_chart(
            fig,
            use_container_width=True,
            config={"displayModeBar":False}
    )
    sun_df = investor_df.copy()
    sun_df = sun_df[
        ~sun_df["City_location"].isin([
            "Unknown",
            "Multiple Locations",
            "International",
            "India (Unspecified)",
            "",
            "-",
            "N/A"
        ])
    ]
    top_cities = (
        sun_df.groupby("City_location")["Amount_Usd"]
            .sum()
            .nlargest(5)
            .index
    )
    sun_df = sun_df[
        sun_df["City_location"].isin(top_cities)
    ]
    # Top investors within each city
    sun_df = (
        sun_df.groupby(
            ["City_location","Investor"],
            as_index=False
        )["Amount_Usd"]
        .sum()
    )
    sun_df["Funding_M"] = sun_df["Amount_Usd"]/1_000_000
    sun_df = (
        sun_df.sort_values(
            ["City_location","Funding_M"],
            ascending=[True,False]
        )
        .groupby("City_location")
        .head(8)
    )
    fig = px.sunburst(
        sun_df,
        path=[
            "City_location",
            "Investor"
        ],
        values="Funding_M",
        color="Funding_M",
        color_continuous_scale="Turbo",
        maxdepth=2
    )
    fig.update_traces(
        insidetextorientation="radial",
        hovertemplate=
        "<b>%{label}</b><br>" +
        "Funding : %{value:.0f} Million USD" +
        "<extra></extra>"
    )
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        margin=dict(
            l=10,
            r=10,
            t=10,
            b=10
        ),
        height=650,
        coloraxis_colorbar=dict(
            title="Funding (M USD)"
        )
    )
    st.subheader("🌇 Investor Dominance Across Cities")
    st.caption(
        "Explore which investors contribute the highest funding within India's leading startup cities."
    )
    st.plotly_chart(
        fig,
        use_container_width=True,
        config={"displayModeBar":False}
    )
    st.divider()
    st.subheader("📈 Funding Trend by City")
    selected_city=st.selectbox(
        "Select City",
        sorted(city_df["City_location"].dropna().unique()),
        key="city_trend"
    )
    chart_type=st.radio(
        "Choose Visualization",
        ["📈 Line Chart","📊 Bar Chart"],
        horizontal=True,
        key="city_trend_chart"
    )
    trend_df=(
        city_df[city_df["City_location"]==selected_city]
        .groupby("Year",as_index=False)["Amount_Usd"]
        .sum()
        .sort_values("Year")
    )
    trend_df["Year"]=trend_df["Year"].astype(int).astype(str)
    trend_df["Funding_Million"]=trend_df["Amount_Usd"]/1_000_000
    if chart_type=="📈 Line Chart":
        fig=px.line(
            trend_df,
            x="Year",
            y="Funding_Million",
            markers=True,
            template="plotly_white"
        )
        fig.update_traces(
            line=dict(width=4),
            marker=dict(size=9),
            hovertemplate="<b>Year:</b> %{x}<br><b>Funding:</b> %{y:,.1f} Million USD<extra></extra>"
        )
    else:
        fig=px.bar(
            trend_df,
            x="Year",
            y="Funding_Million",
            text_auto=".1f",
            color="Funding_Million",
            color_continuous_scale="Tealgrn",
            template="plotly_white"
        )
        fig.update_traces(
            texttemplate="%{y:.1f} M",
            hovertemplate="<b>Year:</b> %{x}<br><b>Funding:</b> %{y:,.1f} Million USD<extra></extra>"
        )
        fig.update_layout(coloraxis_showscale=False)
    fig.update_layout(
        title=f"Funding Trend • {selected_city}",
        title_x=0.02,
        xaxis_title="Year",
        yaxis_title="Funding (Million USD)",
        height=550,
        hovermode="x unified",
        xaxis=dict(
            type="category",
            categoryorder="array",
            categoryarray=trend_df["Year"].tolist()
        )
    )
    st.plotly_chart(
        fig,
        use_container_width=True,
        config={"displaylogo":False}
    )
    st.divider()
    df["City_location"]=df["City_location"].astype(str).str.strip()
    df["City_location"]=(
        df["City_location"]
        .str.replace("&","/",regex=False)
        .str.replace(" and ","/",regex=False)
        .str.replace(",","/",regex=False)
        .str.split("/")
        .str[0]
        .str.strip()
    )
    city_coordinates={
    "Agra":(27.1767,78.0081),
    "Ahmedabad":(23.0225,72.5714),
    "Amritsar":(31.6340,74.8723),
    "Bangalore":(12.9716,77.5946),
    "Belgaum":(15.8497,74.4977),
    "Bhopal":(23.2599,77.4126),
    "Bhubaneswar":(20.2961,85.8245),
    "Boston":(42.3601,-71.0589),
    "Burnsville":(44.7677,-93.2777),
    "California":(36.7783,-119.4179),
    "Chandigarh":(30.7333,76.7794),
    "Chennai":(13.0827,80.2707),
    "Coimbatore":(11.0168,76.58),
    "Dallas":(32.7767,-96.7970),
    "Faridabad":(28.4089,77.3178),
    "Gaya":(24.7914,85.0002),
    "Goa":(15.2993,74.1240),
    "Gurgaon":(28.45,77.0266),
    "Gwalior":(26.2183,78.1828),
    "Hubli":(15.3647,75.1240),
    "Hyderabad":(17.3850,78.4867),
    "India":(22.9734,78.6569),
    "Indore":(22.7196,75.8577),
    "Jaipur":(26.9124,75.7873),
    "Jodhpur":(26.2389,73.0243),
    "Kanpur":(26.4499,80.3319),
    "Karur":(10.9601,78.0766),
    "Kochi":(9.9312,76.2673),
    "Kolkata":(22.5726,88.3639),
    "Kozhikode":(11.2588,75.7804),
    "London":(51.5072,-0.1276),
    "Lucknow":(26.8467,80.9462),
    "Menlo Park":(37.4529,-122.1817),
    "Missouri":(38.5739,-92.6038),
    "Mumbai":(19.0760,72.8777),
    "Nagpur":(21.1458,79.0882),
    "Nairobi":(-1.2864,36.8172),
    "New Delhi":(28.6139,77.2090),
    "New York":(40.7128,-74.0060),
    "Noida":(28.5355,77.3910),
    "Palo Alto":(37.4419,-122.1430),
    "Pune":(18.5204,73.8567),
    "Rourkela":(22.2604,84.8536),
    "San Francisco":(37.7749,-122.4194),
    "San Jose":(37.3382,-121.8863),
    "Santa Monica":(34.01,-118.4912),
    "Seattle":(47.6062,-122.3321),
    "Siliguri":(26.7271,88.33),
    "Singapore":(1.3521,103.8198),
    "Srinagar":(34.0837,74.7973),
    "Surat":(21.1702,72.8311),
    "Thiruvananthapuram":(8.5241,76.9366),
    "USA":(39.8283,-98.57),
    "Udaipur":(24.5854,73.7125),
    "Udupi":(13.3409,74.7421),
    "Vadodara":(22.3072,73.1812),
    "Varanasi":(25.3176,82.9739)
    }
    city_df["City_location"] = city_df["City_location"].replace(city_mapping)
    city_df["Latitude"]=city_df["City_location"].map(
        lambda x: city_coordinates.get(x,(None,None))[0]
    )
    city_df["Longitude"]=city_df["City_location"].map(
        lambda x: city_coordinates.get(x,(None,None))[1]
    )
    city_df=city_df.dropna(subset=["Latitude","Longitude"])
    st.subheader("🌍 Geographic Distribution of Startup Funding")
    map_df = (
        city_df.groupby(
            ["City_location", "Latitude", "Longitude"],
            as_index=False
        )
        .agg(
            Funding=("Amount_Usd", "sum"),
            Deals=("Amount_Usd", "count"),
            Startups=("Startup_Name", "nunique")
        )
    )
    map_df["Funding_Million"] = map_df["Funding"] / 1_000_000
    map_df["Avg_Funding"] = (
        map_df["Funding_Million"] /
        map_df["Deals"]
    )
    # Logarithmic scaling so smaller cities remain visible
    map_df["Bubble_Size"] = np.log1p(map_df["Funding_Million"])
    fig = px.scatter_map(
        map_df,
        lat="Latitude",
        lon="Longitude",
        size="Bubble_Size",
        color="Deals",
        hover_name="City_location",
        hover_data={
            "Funding_Million":":,.1f",
            "Deals":True,
            "Startups":True,
            "Avg_Funding":":,.1f",
            "Latitude":False,
            "Longitude":False,
            "Bubble_Size":False
        },
        zoom=4.4,
        center={
            "lat":21.5,
            "lon":79
        },
        map_style="carto-positron",
        color_continuous_scale="Turbo",
        size_max=24,
        height=650
    )
    fig.update_traces(
        marker=dict(opacity=0.80),
        hovertemplate=
        "<b>%{hovertext}</b><br><br>"
        "💰 Total Funding : %{customdata[0]:,.1f} Million USD<br>"
        "🤝 Deals : %{customdata[1]}<br>"
        "🚀 Startups : %{customdata[2]}<br>"
        "📈 Avg Funding / Deal : %{customdata[3]:,.1f} Million USD"
        "<extra></extra>"
    )
    fig.update_layout(
        title="Geographic Distribution of Startup Funding",
        title_x=0.02,
        margin=dict(
            l=5,
            r=5,
            t=60,
            b=5
        ),
        coloraxis_colorbar=dict(
            title="Deals"
        )
    )
    st.plotly_chart(
        fig,
        use_container_width=True,
        config={
            "displaylogo":False
        }
    )
    st.subheader("💡 City Insights")
    city_funding = (
        city_df.groupby("City_location")["Amount_Usd"]
        .sum()
        .sort_values(ascending=False)
    )
    top_city = city_funding.index[0]
    top_city_amount = city_funding.iloc[0] / 1_000_000
    city_deals = (
        city_df.groupby("City_location")
        .size()
        .sort_values(ascending=False)
    )
    top_deal_city = city_deals.index[0]
    top_deals = city_deals.iloc[0]
    city_startups = (
        city_df.groupby("City_location")["Startup_Name"]
        .nunique()
        .sort_values(ascending=False)
    )
    startup_city = city_startups.index[0]
    startup_count = city_startups.iloc[0]
    avg_city = (
        city_df.groupby("City_location")["Amount_Usd"]
        .mean()
        .sort_values(ascending=False)
    )
    highest_avg_city = avg_city.index[0]
    city_investor = (
        investor_df.groupby(["City_location","Investor"])["Amount_Usd"]
        .sum()
        .reset_index()
    )
    city_investor = city_investor[
        city_investor["City_location"].isin(city_funding.index)
    ]
    dominant_investor = (
        city_investor.sort_values("Amount_Usd", ascending=False)
        .groupby("City_location")
        .first()
        .reset_index()
    )
    top_city_investor = dominant_investor[
        dominant_investor["City_location"] == top_city
    ].iloc[0]["Investor"]
    c1, c2 = st.columns(2)
    with c1:
        st.success(f"""
    ### 🏆 Highest Funded City
    **{top_city}**
    💰 **Funding Raised:** **{top_city_amount:,.1f} Million USD**
    """)
    with c2:
        st.info(f"""
    ### 🤝 Highest Deal Activity
    **{top_deal_city}**
    📈 **Funding Deals:** **{top_deals:,}**
    """)
    c3, c4 = st.columns(2)
    with c3:
        st.warning(f"""
    ### 🚀 Startup Hub
    **{startup_city}**
    🏢 **Funded Startups:** **{startup_count:,}**
    """)
    with c4:
        st.success(f"""
    ### 🌟 Dominant Investor
    **{top_city_investor}**
    🏙️ **Leading Investor in {top_city}**
    """)
st.divider()
if page == "City Analysis":
    city_analysis()
def investor_analysis():
    investor_clean = investor_df.copy()
    investor_clean = investor_clean[
        investor_clean["Investor"].notna()
    ]
    investor_clean["Investor"] = (
        investor_clean["Investor"]
        .astype(str)
        .str.strip()
    )
    investor_clean = investor_clean[
        ~investor_clean["Investor"].str.contains(
            r"unknown|undisclosed|other|others|n/?a|^-$",
            case=False,
            regex=True,
            na=False
        )
    ]
    investor_clean = investor_clean[
        investor_clean["Investor"] != ""
    ]
    st.title("👥 Investor Analysis")
    st.subheader("📊 Investor Rankings")
    col1, col2, col3 = st.columns(3)
    with col1:
        top_n = st.slider(
            "Top Investors",
            5,
            50,
            15,
            5,
            key="top_inv_slider"
        )
    with col2:
        rank_by = st.selectbox(
            "Rank By",
            [
                "Number of Deals",
                "Total Funding",
                "Average Deal Size"
            ],
            key="rankby_inv"
        )
    with col3:
        chart_type = st.selectbox(
            "Visualization",
            [
                "Horizontal Bar",
                "Treemap"
            ],
            key="charttype_inv"
        )
    chart_df = investor_clean.copy()
    if rank_by == "Number of Deals":
        chart_df = (
            chart_df
            .groupby("Investor")
            .size()
            .reset_index(name="Metric")
            .sort_values(
                "Metric",
                ascending=False
            )
            .head(top_n)
        )
        x_title = "Deals"
    elif rank_by == "Total Funding":
        chart_df = (
            chart_df
            .groupby(
                "Investor",
                as_index=False
            )["Amount_Usd"]
            .sum()
        )
        chart_df["Metric"] = (
            chart_df["Amount_Usd"]
            / 1_000_000
        )
        chart_df = (
            chart_df
            .sort_values(
                "Metric",
                ascending=False
            )
            .head(top_n)
        )
        x_title = "Funding (Million USD)"
    else:
        chart_df = (
            chart_df
            .groupby("Investor")
            .agg(
                Funding=("Amount_Usd", "sum"),
                Deals=("Amount_Usd", "count")
            )
            .reset_index()
        )
        chart_df["Metric"] = (
            chart_df["Funding"]
            / chart_df["Deals"]
            / 1_000_000
        )
        chart_df = (
            chart_df
            .sort_values(
                "Metric",
                ascending=False
            )
            .head(top_n)
        )
        x_title = "Average Deal Size (Million USD)"
    if chart_type == "Horizontal Bar":
        fig = px.bar(
            chart_df.sort_values("Metric"),
            x="Metric",
            y="Investor",
            orientation="h",
            text="Metric",
            color="Metric",
            color_continuous_scale="Turbo",
            template="plotly_white"
        )
        if rank_by == "Number of Deals":
            fig.update_traces(
                texttemplate="%{text:.0f}",
                textposition="outside"
            )
        else:
            fig.update_traces(
                texttemplate="%{text:.1f}",
                textposition="outside"
            )
        fig.update_layout(
            coloraxis_showscale=False
        )
    else:
        fig = px.treemap(
            chart_df,
            path=["Investor"],
            values="Metric",
            color="Metric",
            color_continuous_scale="Turbo"
        )
        fig.update_layout(
            coloraxis_showscale=False
        )
    fig.update_layout(
        title=f"Top {top_n} Investors • {rank_by}",
        title_x=0.02,
        height=650,
        margin=dict(
            l=20,
            r=20,
            t=60,
            b=20
        )
    )
    st.plotly_chart(
        fig,
        use_container_width=True,
        config={"displaylogo": False}
    )
    leader = chart_df.iloc[0]
    c1, c2 = st.columns(2)
    with c1:
        if rank_by == "Number of Deals":
            st.success(f"""
    ### 🏆 Market Leader
    **{leader['Investor']}**
    Completed **{leader['Metric']:.0f} investment deals**, making it the most active investor.
    """)
        elif rank_by == "Total Funding":
            st.success(f"""
    ### 💰 Largest Capital Provider
    **{leader['Investor']}**
    Invested **{leader['Metric']:,.1f} Million USD**, leading all investors by funding.
    """)
        else:
            st.success(f"""
    ### 📈 Highest Average Deal
    **{leader['Investor']}**
    Average investment size of **{leader['Metric']:,.1f} Million USD** per deal.
    """)
    with c2:
        st.info(f"""
    ### 📊 Dashboard Insight
    • Displaying **Top {top_n} Investors**
    • Compare investors using:
    ✅ Number of Deals
    ✅ Total Funding
    ✅ Average Deal Size
    to identify different investment strategies.
    """)
    st.divider()
    st.subheader("🔍 Investor Explorer")
    selected_investor = st.selectbox(
        "Choose Investor",
        sorted(investor_df["Investor"].unique()),
        key="investor_profile"
    )
    profile = investor_df[
        investor_df["Investor"] == selected_investor
    ].copy()
    total_deals = len(profile)
    total_funding = profile["Amount_Usd"].sum()/1_000_000
    avg_deal = profile["Amount_Usd"].mean()/1_000_000
    industries = profile["Industry_Category"].nunique()
    cities = profile["City_location"].nunique()
    c1,c2,c3,c4,c5 = st.columns(5)
    c1.metric(
        "🤝 Deals",
        total_deals
    )
    c2.metric(
        "💰 Funding",
        f"{total_funding:,.1f} M"
    )
    c3.metric(
        "📈 Avg Deal",
        f"{avg_deal:,.1f} M"
    )
    c4.metric(
        "🏭 Industries",
        industries
    )
    c5.metric(
        "🏙️ Cities",
        cities
    )
    st.divider()
    st.markdown("### 📈 Funding Timeline")
    timeline = (
        profile
        .groupby("Year")["Amount_Usd"]
        .sum()
        .reset_index()
    )
    timeline["Amount_Usd"] /= 1_000_000
    fig = px.line(
        timeline,
        x="Year",
        y="Amount_Usd",
        markers=True,
        template="plotly_white"
    )
    fig.update_traces(
        line_width=4
    )
    fig.update_layout(
        height=400,
        xaxis_title="Year",
        yaxis_title="Funding (Million USD)"
    )
    st.plotly_chart(
        fig,
        use_container_width=True
    )
    st.divider()
    left,right = st.columns(2)
    with left:
        st.markdown("### 🏭 Industry Distribution")
        industry = (
            profile["Industry_Category"]
            .value_counts()
            .reset_index()
        )
        industry.columns = [
            "Industry",
            "Deals"
        ]
        fig = px.pie(
            industry,
            names="Industry",
            values="Deals",
            hole=.55
        )
        fig.update_layout(height=450)
        st.plotly_chart(
            fig,
            use_container_width=True
        )
    with right:
        st.markdown("### 🏙️ City Distribution")
        city = (
            profile["City_location"]
            .value_counts()
            .head(10)
            .reset_index()
        )
        city.columns = [
            "City",
            "Deals"
        ]
        fig = px.bar(
            city.sort_values("Deals"),
            x="Deals",
            y="City",
            orientation="h",
            color="Deals",
            color_continuous_scale="Turbo",
            template="plotly_white"
        )
        fig.update_layout(
            coloraxis_showscale=False,
            height=450
        )
        st.plotly_chart(
            fig,
            use_container_width=True
        )
    st.divider()
    left,right = st.columns(2)
    with left:
        st.markdown("### 💳 Investment Types")
        inv = (
            profile["Investment_Type"]
            .value_counts()
            .reset_index()
        )
        inv.columns = [
            "Type",
            "Deals"
        ]
        fig = px.bar(
            inv,
            x="Type",
            y="Deals",
            color="Deals",
            color_continuous_scale="Turbo",
            template="plotly_white"
        )
        fig.update_layout(
            coloraxis_showscale=False,
            xaxis_title=""
        )
        st.plotly_chart(
            fig,
            use_container_width=True
        )
    with right:
        st.markdown("### 🚀 Top Funded Startups")
        startup = (
            profile
            .groupby("Startup_Name")["Amount_Usd"]
            .sum()
            .sort_values(ascending=False)
            .head(10)
            .reset_index()
        )
        startup["Amount_Usd"] /= 1_000_000
        fig = px.bar(
            startup.sort_values("Amount_Usd"),
            x="Amount_Usd",
            y="Startup_Name",
            orientation="h",
            color="Amount_Usd",
            color_continuous_scale="Turbo",
            template="plotly_white"
        )
        fig.update_layout(
            coloraxis_showscale=False,
            xaxis_title="Funding (Million USD)",
            yaxis_title=""
        )
        st.plotly_chart(
            fig,
            use_container_width=True
        )
    st.divider()
    st.success(f"""
    ### 💡 Investor Summary
    **{selected_investor}** has participated in **{total_deals} investments**, investing **{total_funding:,.1f} Million USD** across **{industries} industries** and **{cities} cities**, with an average deal size of **{avg_deal:,.1f} Million USD**.
    """)
    st.divider()
    st.subheader("🌊 Investor → Industry Investment Flow")
    col1, col2 = st.columns(2)
    with col1:
        top_inv = st.slider(
            "Top Investors",
            5,
            30,
            10,
            key="sankey_investor"
        )
    with col2:
        top_ind = st.slider(
            "Top Industries",
            5,
            20,
            10,
            key="sankey_industry"
        )
    top_investors = (
        investor_clean["Investor"]
        .value_counts()
        .head(top_inv)
        .index
    )
    top_industries = (
        investor_clean["Industry_Category"]
        .value_counts()
        .head(top_ind)
        .index
    )
    flow_df = investor_clean[
        (investor_clean["Investor"].isin(top_investors)) &
        (investor_clean["Industry_Category"].isin(top_industries))
    ]
    flow = (
        flow_df
        .groupby(
            ["Investor", "Industry_Category"]
        )
        .size()
        .reset_index(name="Deals")
    )
    labels = (
        list(flow["Investor"].unique()) +
        list(flow["Industry_Category"].unique())
    )
    source = [
        labels.index(i)
        for i in flow["Investor"]
    ]
    target = [
        labels.index(i)
        for i in flow["Industry_Category"]
    ]
    value = flow["Deals"]
    fig = go.Figure(
        go.Sankey(
            arrangement="snap",
            node=dict(
                pad=22,
                thickness=20,
                line=dict(
                    color="white",
                    width=0.5
                ),
                label=labels
            ),
            link=dict(
                source=source,
                target=target,
                value=value,
                color="rgba(0,120,255,0.35)"
            )
        )
    )
    fig.update_layout(
        title="Investment Flow : Investors → Industries",
        title_x=0.02,
        height=700,
        margin=dict(
            l=20,
            r=20,
            t=60,
            b=20
        )
    )
    st.plotly_chart(
        fig,
        use_container_width=True,
        config={"displaylogo":False}
    )
    st.info(f"""
    ### 🌟 Insight
    This Sankey diagram shows how the **Top {top_inv} investors**
    distribute their investments across the **Top {top_ind} industries**.
    • Thicker links represent more investment deals.
    • It quickly reveals which industries dominate each investor's portfolio and highlights common investment trends across the startup ecosystem.
    """)
    st.divider()
    st.subheader("🎯 Portfolio Diversification")
    col1, col2 = st.columns([1, 2])
    with col1:
        top_n = st.slider(
            "Top Diversified Investors",
            5,
            30,
            15,
            key="diversification_slider"
        )
    with col2:
        sort_order = st.radio(
            "Sort Order",
            ["Highest Diversification", "Lowest Diversification"],
            horizontal=True,
            key="diversification_order"
        )
    div_df = (
        investor_clean
        .groupby("Investor")
        .agg(
            Industries=("Industry_Category", "nunique"),
            Deals=("Startup_Name", "count"),
            Funding=("Amount_Usd", "sum")
        )
        .reset_index()
    )
    div_df["Funding"] /= 1_000_000
    if sort_order == "Highest Diversification":
        div_df = div_df.sort_values(
            "Industries",
            ascending=False
        )
    else:
        div_df = div_df.sort_values(
            "Industries",
            ascending=True
        )
    div_df = div_df.head(top_n)
    fig = px.bar(
        div_df.sort_values("Industries"),
        x="Industries",
        y="Investor",
        orientation="h",
        text="Industries",
        color="Industries",
        color_continuous_scale="Viridis",
        hover_data={
            "Deals": True,
            "Funding": ":,.1f"
        },
        template="plotly_white"
    )
    fig.update_traces(
        textposition="outside"
    )
    fig.update_layout(
        title="Investors Ranked by Portfolio Diversification",
        title_x=0.02,
        coloraxis_showscale=False,
        xaxis_title="Unique Industries",
        yaxis_title="",
        height=650
    )
    st.plotly_chart(
        fig,
        use_container_width=True,
        config={"displaylogo":False}
    )
    leader = div_df.iloc[0]
    avg_ind = div_df["Industries"].mean()
    c1, c2 = st.columns(2)
    with c1:
        st.success(f"""
    ### 🏆 Most Diversified
    **{leader['Investor']}**
    Invested across **{leader['Industries']} industries**.
    Portfolio includes **{leader['Deals']} startup investments**.
    """)
    with c2:
        st.info(f"""
    ### 📊 Insight
    Average diversification among displayed investors:
    **{avg_ind:.1f} industries**
    Higher diversification generally indicates broader market exposure and lower sector concentration.
    """)
    st.divider()
    st.subheader("🚀 Investment Stage Preference")
    col1, col2 = st.columns(2)
    with col1:
        top_inv = st.slider(
            "Top Investors",
            5,
            20,
            10,
            key="stage_top_inv"
        )
    with col2:
        chart_style = st.radio(
            "Chart",
            ["Stacked Bar", "100% Stacked"],
            horizontal=True,
            key="stage_chart"
        )
    stage_df = investor_clean.copy()
    stage_df = stage_df[
    ~stage_df["Investor"].str.contains(
        "unknown|undisclosed|other",
        case=False,
        na=False
    )
    ]
    top_investors = (
        stage_df["Investor"]
        .value_counts()
        .head(top_inv)
        .index
    )
    stage_df = stage_df[
        stage_df["Investor"].isin(top_investors)
    ]
    pivot = pd.pivot_table(
        stage_df,
        index="Investor",
        columns="Investment_Type",
        values="Startup_Name",
        aggfunc="count",
        fill_value=0
    )
    if chart_style == "100% Stacked":
        pivot = pivot.div(
            pivot.sum(axis=1),
            axis=0
        ) * 100
    fig = px.bar(
        pivot.reset_index(),
        x="Investor",
        y=pivot.columns,
        barmode="stack",
        template="plotly_white"
    )
    fig.update_layout(
        title="Investment Stage Preference by Investor",
        title_x=0.02,
        height=650,
        xaxis_title="",
        yaxis_title="Deals" if chart_style=="Stacked Bar"
        else "Percentage"
    )
    st.plotly_chart(
        fig,
        use_container_width=True,
        config={"displaylogo":False}
    )
    dominant = (
        stage_df["Investment_Type"]
        .value_counts()
        .idxmax()
    )
    st.success(f"""
    ### 💡 Insight
    Across the selected investors, **{dominant}** is the most preferred investment stage.
    Use **100% Stacked** to compare investor behaviour regardless of portfolio size, while **Stacked Bar** shows the absolute number of investments.
    """)
    st.divider()
if page == "Investor Analysis":
    investor_analysis()
def startup_analysis():
    st.title("🚀 Startup Analysis")
    st.subheader("🏆 Startup Rankings")
    col1, col2, col3 = st.columns(3)
    with col1:
        top_n = st.slider(
            "Top Startups",
            min_value=5,
            max_value=20,
            value=10,
            step=5,
            key="startup_rank_slider"
        )
    with col2:
        metric = st.selectbox(
            "Rank By",
            [
                "Total Funding",
                "Funding Rounds",
                "Average Funding"
            ],
            key="startup_rank_metric"
        )
    with col3:
        chart_type = st.selectbox(
            "Visualization",
            [
                "Horizontal Bar",
                "Treemap"
            ],
            key="startup_rank_chart"
        )
    chart_df = df.copy()
    if metric == "Total Funding":
        chart_df = (
            chart_df
            .groupby("Startup_Name", as_index=False)["Amount_Usd"]
            .sum()
        )
        chart_df["Metric"] = chart_df["Amount_Usd"] / 1_000_000
        x_title = "Funding (Million USD)"
    elif metric == "Funding Rounds":
        chart_df = (
            chart_df
            .groupby("Startup_Name")
            .size()
            .reset_index(name="Metric")
        )
        x_title = "Funding Rounds"
    else:
        chart_df = (
            chart_df
            .groupby("Startup_Name")
            .agg(
                Funding=("Amount_Usd","sum"),
                Deals=("Amount_Usd","count")
            )
            .reset_index()
        )
        chart_df["Metric"] = (
            chart_df["Funding"] /
            chart_df["Deals"] /
            1_000_000
        )
        x_title = "Average Funding (Million USD)"
    chart_df = (
        chart_df
        .sort_values("Metric", ascending=False)
        .head(top_n)
    )
    if chart_type == "Horizontal Bar":
        fig = px.bar(
            chart_df.sort_values("Metric"),
            x="Metric",
            y="Startup_Name",
            orientation="h",
            color="Metric",
            text="Metric",
            color_continuous_scale="Turbo",
            template="plotly_white"
        )
        if metric == "Funding Rounds":
            fig.update_traces(
                texttemplate="%{text:.0f}",
                textposition="outside"
            )
        else:
            fig.update_traces(
                texttemplate="%{text:.1f}",
                textposition="outside"
            )
        fig.update_layout(
            coloraxis_showscale=False
        )
    else:
        fig = px.treemap(
            chart_df,
            path=["Startup_Name"],
            values="Metric",
            color="Metric",
            color_continuous_scale="Turbo"
        )
        fig.update_layout(
            coloraxis_showscale=False
        )
    fig.update_layout(
        title=f"Top {top_n} Startups",
        title_x=0.02,
        height=650,
        margin=dict(
            l=20,
            r=20,
            t=60,
            b=20
        )
    )
    st.plotly_chart(
        fig,
        use_container_width=True,
        config={"displaylogo":False}
    )
    leader = chart_df.iloc[0]
    c1, c2 = st.columns(2)
    with c1:
        if metric == "Funding Rounds":
            st.success(f"""
    ### 🏆 Most Active Startup
    **{leader['Startup_Name']}**
    Raised funding **{leader['Metric']:.0f} times**.
    """)
        elif metric == "Total Funding":
            st.success(f"""
    ### 💰 Highest Funded Startup
    **{leader['Startup_Name']}**
    Raised **{leader['Metric']:,.1f} Million USD**.
    """)
        else:
            st.success(f"""
    ### 📈 Highest Average Funding
    **{leader['Startup_Name']}**
    Average funding per round:
    **{leader['Metric']:,.1f} Million USD**
    """)
    with c2:
        st.info(f"""
    ### 📊 Insight
    • Compare startups using different ranking metrics.
    • Switch between **Funding**, **Funding Rounds**, and **Average Funding**.
    • Treemap helps identify dominance, while the bar chart provides exact comparisons.
    """)
    st.divider()
    st.subheader("🌊 Startup Funding Journey")
    col1, col2 = st.columns(2)
    with col1:
        top_startups = st.slider(
            "Top Startups",
            min_value=5,
            max_value=20,
            value=10,
            step=5,
            key="startup_sankey_slider"
        )
    with col2:
        stage_order = [
            "Seed Funding",
            "Angel",
            "Pre-Series A",
            "Series A",
            "Series B",
            "Series C",
            "Series D",
            "Private Equity",
            "Debt Funding"
        ]
    top_names = (
        df.groupby("Startup_Name")["Amount_Usd"]
        .sum()
        .sort_values(ascending=False)
        .head(top_startups)
        .index
    )
    flow_df = df[
        df["Startup_Name"].isin(top_names)
    ].copy()
    flow_df = flow_df[
        flow_df["Investment_Type"].notna()
    ]
    flow_df = flow_df[
        flow_df["Investment_Type"].isin(stage_order)
    ]
    flow = (
        flow_df
        .groupby(
            ["Startup_Name","Investment_Type"]
        )
        .size()
        .reset_index(name="Count")
    )
    labels = (
        list(flow["Startup_Name"].unique())
        +
        stage_order
    )
    source = [
        labels.index(i)
        for i in flow["Startup_Name"]
    ]
    target = [
        labels.index(i)
        for i in flow["Investment_Type"]
    ]
    value = flow["Count"]
    fig = go.Figure(
        go.Sankey(
            arrangement="snap",
            node=dict(
                pad=18,
                thickness=18,
                label=labels
            ),
            link=dict(
                source=source,
                target=target,
                value=value
            )
        )
    )
    fig.update_layout(
        title="Funding Journey of Top Startups",
        title_x=0.02,
        height=700,
        margin=dict(
            l=20,
            r=20,
            t=60,
            b=20
        )
    )
    st.plotly_chart(
        fig,
        use_container_width=True,
        config={"displaylogo":False}
    )
    c1, c2 = st.columns(2)
    with c1:
        st.success("""
    ### 🌱 Funding Lifecycle
    Track how leading startups progressed from
    early-stage funding toward larger investment rounds.
    """)
    with c2:
        st.info("""
    ### 📊 Insight
    • Wider flows indicate more startup activity.
    • Easily identify which funding stages are most common.
    • Reveals how India's startup ecosystem evolves over time.
    """)
    st.divider()
    st.subheader("🤝 Investor Backing Analysis")
    col1, col2 = st.columns(2)
    with col1:
        top_n = st.slider(
            "Top Startups",
            5,
            20,
            10,
            key="startup_backing_slider"
        )
    with col2:
        selected_industry = st.selectbox(
            "Industry",
            ["All"] + sorted(df["Industry_Category"].dropna().unique()),
            key="startup_backing_industry"
        )
    backing_df = df.copy()
    if selected_industry != "All":
        backing_df = backing_df[
            backing_df["Industry_Category"] == selected_industry
        ]
    funding = (
        backing_df
        .groupby("Startup_Name")["Amount_Usd"]
        .sum()
        .reset_index(name="Funding")
    )
    funding["Funding_M"] = funding["Funding"] / 1_000_000
    rounds = (
        backing_df
        .groupby("Startup_Name")
        .size()
        .reset_index(name="Rounds")
    )
    investors = (
        backing_df
        .groupby("Startup_Name")["Investors_Name"]
        .nunique()
        .reset_index(name="Investors")
    )
    industry = (
        backing_df
        .groupby("Startup_Name")["Industry_Category"]
        .first()
        .reset_index()
    )
    chart_df = (
        funding
        .merge(rounds,on="Startup_Name")
        .merge(investors,on="Startup_Name")
        .merge(industry,on="Startup_Name")
    )
    chart_df = (
        chart_df
        .sort_values("Funding",ascending=False)
        .head(top_n)
    )
    # ----------------------------------------------------------
    fig = px.scatter(
        chart_df,
        x="Investors",
        y="Funding_M",
        size="Rounds",
        color="Industry_Category",
        hover_name="Startup_Name",
        hover_data={
            "Funding_M":":,.1f",
            "Rounds":True,
            "Investors":True,
            "Industry_Category":True
        },
        size_max=45,
        template="plotly_white"
    )
    fig.update_layout(
        title="Investor Confidence vs Funding",
        title_x=0.02,
        height=650,
        xaxis_title="Unique Investors",
        yaxis_title="Funding (Million USD)",
        margin=dict(
            l=20,
            r=20,
            t=60,
            b=20
        )
    )
    st.plotly_chart(
        fig,
        use_container_width=True,
        config={"displaylogo":False}
    )
    most_backed = chart_df.loc[
        chart_df["Investors"].idxmax()
    ]
    highest_funded = chart_df.loc[
        chart_df["Funding_M"].idxmax()
    ]
    c1, c2 = st.columns(2)
    with c1:
        st.success(f"""
    ### 🌟 Most Investor Backed
    **{most_backed['Startup_Name']}**
    👥 Investors : **{most_backed['Investors']}**
    💰 Funding : **{most_backed['Funding_M']:,.1f} Million USD**
    """)
    with c2:
        st.info(f"""
    ### 💰 Highest Funding
    **{highest_funded['Startup_Name']}**
    Raised
    **{highest_funded['Funding_M']:,.1f} Million USD**
    across
    **{highest_funded['Rounds']} funding rounds**
    """)
    st.divider()
    st.subheader("🏭 Industry Funding Heatmap")
    col1, col2 = st.columns(2)
    with col1:
        top_industries = st.slider(
            "Top Industries",
            min_value=5,
            max_value=15,
            value=10,
            step=1,
            key="industry_heatmap_slider"
        )
    with col2:
        metric = st.radio(
            "Metric",
            [
                "Total Funding",
                "Funding Rounds"
            ],
            horizontal=True,
            key="industry_heatmap_metric"
        )
    heatmap_df = df.copy()
    if metric == "Total Funding":
        top_ind = (
            heatmap_df
            .groupby("Industry_Category")["Amount_Usd"]
            .sum()
            .sort_values(ascending=False)
            .head(top_industries)
            .index
        )
        heatmap = (
            heatmap_df[
                heatmap_df["Industry_Category"].isin(top_ind)
            ]
            .pivot_table(
                index="Industry_Category",
                columns="Year",
                values="Amount_Usd",
                aggfunc="sum",
                fill_value=0
            )
        )
        heatmap = heatmap / 1_000_000
        color_title = "Funding (Million USD)"
    else:
        top_ind = (
            heatmap_df["Industry_Category"]
            .value_counts()
            .head(top_industries)
            .index
        )
        heatmap = (
            heatmap_df[
                heatmap_df["Industry_Category"].isin(top_ind)
            ]
            .pivot_table(
                index="Industry_Category",
                columns="Year",
                values="Amount_Usd",
                aggfunc="count",
                fill_value=0
            )
        )
        color_title = "Funding Rounds"
    fig = px.imshow(
        heatmap,
        text_auto=".1f" if metric=="Total Funding" else True,
        aspect="auto",
        color_continuous_scale="Turbo",
        labels=dict(
            x="Year",
            y="Industry",
            color=color_title
        )
    )
    fig.update_layout(
        title="Industry Funding Trends",
        title_x=0.02,
        height=650,
        margin=dict(
            l=20,
            r=20,
            t=60,
            b=20
        )
    )
    st.plotly_chart(
        fig,
        use_container_width=True,
        config={"displaylogo":False}
    )
    highest_industry = (
        heatmap.sum(axis=1)
        .sort_values(ascending=False)
    )
    leader = highest_industry.index[0]
    leader_value = highest_industry.iloc[0]
    # Fastest Growing Industry
    growth = heatmap.apply(
        lambda x: x.iloc[-1]-x.iloc[0],
        axis=1
    )
    growth_leader = growth.idxmax()
    growth_value = growth.max()
    c1, c2 = st.columns(2)
    with c1:
        if metric == "Total Funding":
            st.success(f"""
    ### 🏆 Highest Funded Industry
    **{leader}**
    Received
    **{leader_value:,.1f} Million USD**
    across all years.
    """)
        else:
            st.success(f"""
    ### 🏆 Most Active Industry
    **{leader}**
    Recorded
    **{leader_value:.0f} funding rounds**
    across all years.
    """)
    with c2:
        st.info(f"""
    ### 📈 Fastest Growing Industry
    **{growth_leader}**
    showed the largest increase
    during the observed period.
    Growth :
    **{growth_value:,.1f}**
    """)
    st.divider()
    st.subheader("⭐ Startup Ecosystem Score")
    col1, col2 = st.columns(2)
    with col1:
        top_n = st.slider(
            "Top Startups",
            min_value=5,
            max_value=20,
            value=10,
            step=5,
            key="ecosystem_slider"
        )
    with col2:
        sort_by = st.selectbox(
            "Sort By",
            [
                "Ecosystem Score",
                "Funding",
                "Investors"
            ],
            key="ecosystem_sort"
        )
    eco_df = df.copy()
    summary = (
        eco_df
        .groupby("Startup_Name")
        .agg(
            Funding=("Amount_Usd","sum"),
            Funding_Rounds=("Amount_Usd","count"),
            Investors=("Investors_Name","nunique"),
            Industries=("Industry_Category","nunique"),
            Cities=("City_location","nunique")
        )
        .reset_index()
    )
    summary["Funding_M"] = summary["Funding"] / 1_000_000
    summary["Funding_Score"] = (
        summary["Funding_M"] /
        summary["Funding_M"].max()
    )
    summary["Investor_Score"] = (
        summary["Investors"] /
        summary["Investors"].max()
    )
    summary["Round_Score"] = (
        summary["Funding_Rounds"] /
        summary["Funding_Rounds"].max()
    )
    summary["Industry_Score"] = (
        summary["Industries"] /
        summary["Industries"].max()
    )
    summary["City_Score"] = (
        summary["Cities"] /
        summary["Cities"].max()
    )
    summary["Ecosystem Score"] = (
        summary["Funding_Score"]*0.40
        + summary["Investor_Score"]*0.20
        + summary["Round_Score"]*0.20
        + summary["Industry_Score"]*0.10
        + summary["City_Score"]*0.10
    ) * 100
    if sort_by == "Funding":
        summary = summary.sort_values(
            "Funding_M",
            ascending=False
        )
    elif sort_by == "Investors":
        summary = summary.sort_values(
            "Investors",
            ascending=False
        )
    else:
        summary = summary.sort_values(
            "Ecosystem Score",
            ascending=False
        )
    summary = summary.head(top_n)
    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=summary["Ecosystem Score"],
            y=summary["Startup_Name"],
            mode="markers",
            marker=dict(
                size=14,
                color=summary["Ecosystem Score"],
                colorscale="Turbo",
                showscale=False
            ),
            hovertemplate=
            "<b>%{y}</b><br>"+
            "Score : %{x:.1f}<extra></extra>"
        )
    )
    for _, row in summary.iterrows():
        fig.add_shape(
            type="line",
            x0=0,
            x1=row["Ecosystem Score"],
            y0=row["Startup_Name"],
            y1=row["Startup_Name"],
            line=dict(
                color="lightgray",
                width=3
            )
        )
    fig.update_layout(
        title="Top Startup Ecosystem Scores",
        title_x=0.02,
        template="plotly_white",
        height=650,
        xaxis_title="Ecosystem Score",
        yaxis_title="",
        margin=dict(
            l=20,
            r=20,
            t=60,
            b=20
        )
    )
    st.plotly_chart(
        fig,
        use_container_width=True,
        config={"displaylogo":False}
    )
    leader = summary.iloc[0]
    avg_score = summary["Ecosystem Score"].mean()
    c1, c2 = st.columns(2)
    with c1:
        st.success(f"""
    ### 🏆 Strongest Startup
    **{leader['Startup_Name']}**
    ⭐ Ecosystem Score
    **{leader['Ecosystem Score']:.1f}/100**
    """)
    with c2:
        st.info(f"""
    ### 📊 Ecosystem Insight
    Average Score
    **{avg_score:.1f}/100**
    The score combines funding,
    investor confidence,
    funding rounds,
    industry diversity,
    and city presence.
    """)
    st.subheader("📋 Score Breakdown")
    display_df = summary[[
        "Startup_Name",
        "Ecosystem Score",
        "Funding_M",
        "Investors",
        "Funding_Rounds"
    ]].copy()
    display_df.columns = [
        "Startup",
        "Score",
        "Funding (M USD)",
        "Unique Investors",
        "Funding Rounds"
    ]
    st.dataframe(
        display_df,
        use_container_width=True,
        hide_index=True
    )
if page == "Startup Analysis":
    startup_analysis()
def business_insights():
    st.title("🚀 Business Insights")
    st.caption(
        """
        Executive dashboard summarising the complete startup funding ecosystem.
        This page presents the final business conclusions instead of detailed exploration.
        """
    )
    st.divider()
    total_funding = df["Amount_Usd"].sum()/1_000_000
    avg_funding = df["Amount_Usd"].mean()/1_000_000
    total_startups = df["Startup_Name"].nunique()
    total_investors = investor_df["Investor"].nunique()
    funding_score = min((total_funding / 50000) * 100, 100)
    startup_score = min((total_startups / 2000) * 100, 100)
    investor_score = min((total_investors / 1000) * 100, 100)
    industry_score = min((df["Industry_Category"].nunique() / 20) * 100, 100)
    city_score = min((df["City_location"].nunique() / 50) * 100, 100)
    eco_health = round(
        (
            funding_score +
            startup_score +
            investor_score +
            industry_score +
            city_score
        ) / 5,
        1
    )
    top5_share = (
        df.groupby("Industry_Category")["Amount_Usd"]
        .sum()
        .sort_values(ascending=False)
        .head(5)
        .sum()
        /
        df["Amount_Usd"].sum()
    )*100
    ecosystem_reach = (
        df["Industry_Category"].nunique()
        +
        df["City_location"].nunique()
    )
    avg_capital = total_funding / total_startups
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.metric(
            "🌍 Ecosystem Health",
            f"{eco_health:.1f}%",
            "Strong"
        )
    with c2:
        st.metric(
           "💰 Average Capital",
            f"${avg_capital:.1f}M",
            "per Startup"
        )
    with c3:
        st.metric(
            "🏆 Market Dominance",
            f"{top5_share:.1f}%",
             "Top 5 Industries"
        )
    with c4:
        st.metric(
            "🌍 Ecosystem Reach",
            ecosystem_reach,
            "Cities + Industries"
        )
    st.divider()
    st.markdown("## 📊 Executive Market Overview")
    st.caption(
        "A quick snapshot of ecosystem health and the funding contribution of India's leading startup sectors."
    )
    st.write("")
    st.markdown("### 🌟 Overall Ecosystem Health")
    gauge = go.Figure(go.Indicator(
        mode="gauge+number",
        value=eco_health,
        number={"suffix":"%"},
        title={
            "text":"Market Health Score",
            "font":{"size":24}
        },
        gauge={
            "axis":{"range":[0,100]},
            "bar":{"color":"#2AD6B9"},
            "steps":[
                {"range":[0,40],"color":"#2B3556"},
                {"range":[40,70],"color":"#335B99"},
                {"range":[70,100],"color":"#3D6AF7"}
            ],
            "threshold":{
                "line":{"color":"white","width":4},
                "value":eco_health
            }
        }
    ))
    gauge.update_layout(
        height=360,
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=20,r=20,t=70,b=20)
    )
    st.plotly_chart(
        gauge,
        use_container_width=True,
        config={"displayModeBar": False}
    )
    st.divider()
    st.markdown("### 🌹 Industry Funding Landscape")
    st.caption(
        "Funding distribution across the top industries. Larger petals indicate greater investment."
    )
    rose_df = (
        df.groupby("Industry_Category")["Amount_Usd"]
        .sum()
        .sort_values(ascending=False)
        .head(8)
        / 1_000_000
    )
    rose = go.Figure()
    rose.add_trace(
        go.Barpolar(
            r=rose_df.values,
            theta=rose_df.index,
            width=[45] * len(rose_df),
           marker=dict(
            color=rose_df.values,
                colorscale=[
                    [0.00, "#7C3AED"],   # Purple
                    [0.20, "#2563EB"],   # Royal Blue
                    [0.40, "#06B6D4"],   # Cyan
                    [0.60, "#10B981"],   # Emerald
                    [0.80, "#F59E0B"],   # Amber
                    [1.00, "#EF4444"]    # Red
                ],
                line=dict(
                    color="rgba(255,255,255,0.85)",
                    width=1.6
                )
            ),
            opacity=0.80,
            hovertemplate=
            "<b>%{theta}</b><br>%{r:,.0f} Million USD<extra></extra>"
        )
    )
    rose.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        height=520,
        margin=dict(l=20, r=20, t=10, b=10),
        polar=dict(
            bgcolor="rgba(0,0,0,0)",
            radialaxis=dict(
                showticklabels=True,
                ticks="",
                gridcolor="rgba(255,255,255,.12)",
                tickfont=dict(size=10)
            ),
            angularaxis=dict(
                direction="clockwise",
                rotation=90,
                tickfont=dict(size=12)
            )
        )
    )
    st.plotly_chart(
        rose,
        use_container_width=True,
        config={"displayModeBar": False}
    )
    st.divider()
    st.markdown("""
    <h2 style='text-align:center;color:white;font-weight:800;margin-bottom:8px;'>🧠 Business Intelligence Board</h2>
    <p style='text-align:center;color:#B8C7E6;font-size:16px;margin-bottom:30px;'>Executive interpretation of the Indian Startup Funding Ecosystem</p>
    """, unsafe_allow_html=True)
    total_funding = df["Amount_Usd"].sum()/1_000_000
    top_industry = (
        df.groupby("Industry_Category")["Amount_Usd"]
          .sum()
          .idxmax()
    )
    top_city = (
        df.groupby("City_location")["Amount_Usd"]
          .sum()
          .idxmax()
    )
    top_investor = (
        investor_df["Investor"]
          .value_counts()
          .idxmax()
    )
    avg_ticket = df["Amount_Usd"].mean()/1_000_000
    largest_round = df["Amount_Usd"].max()/1_000_000
    industry_share = (
        df.groupby("Industry_Category")["Amount_Usd"]
          .sum()
          .sort_values(ascending=False)
    )
    dominance = (
        industry_share.iloc[:5].sum()
        / industry_share.sum()
    ) * 100
    market_health = min(
        100,
        round(
            (
                (df["Startup_Name"].nunique()/2500)*25 +
                (investor_df["Investor"].nunique()/500)*25 +
                (industry_share.shape[0]/20)*20 +
                (total_funding/25000)*30
            )
        )
    )
    st.markdown("""
    <style>
    .intel-card{
    background:linear-gradient(145deg,#182552,#233E99);
    padding:24px;
    border-radius:22px;
    border:1px solid rgba(255,255,255,.08);
    box-shadow:0 10px 30px rgba(0,0,0,.35);
    height:240px;
    transition:.3s;
    }
    .intel-card:hover{
    transform:translateY(-6px);
    box-shadow:0 0 25px rgba(61,106,247,.35);
    }
    .intel-title{
    font-size:20px;
    font-weight:700;
    color:white;
    margin-bottom:18px;
    }
    .intel-item{
    font-size:15px;
    color:#DCE7FF;
    margin-bottom:14px;
    line-height:1.8;
    }
    .intel-highlight{
    color:#6FB5FF;
    font-weight:700;
    }
    </style>
    """, unsafe_allow_html=True)
    # ---------- Cards ----------
    c1,c2 = st.columns(2,gap="large")
    with c1:
        st.markdown(f"""
    <div class="intel-card">
    <div class="intel-title">
    📊 Executive Highlights
    </div>
    <div class="intel-item">
    🏆 Leading Industry :
    <span class="intel-highlight">{top_industry}</span>
    </div>
    <div class="intel-item">
    📍 Funding Hub :
    <span class="intel-highlight">{top_city}</span>
    </div>
    <div class="intel-item">
    🤝 Most Active Investor :
    <span class="intel-highlight">{top_investor}</span>
    </div>
    <div class="intel-item">
    <div class="intel-item">
    🚀 Largest Funding Round :
    <span class="intel-highlight">{largest_round:.0f} Million USD</span>
    </div>
    </div>
    """,unsafe_allow_html=True)
    with c2:
        st.markdown(f"""
    <div class="intel-card">
    <div class="intel-title">
    📈 Market Intelligence
    </div>
    # <div class="intel-item">
    # 📊 Market Health Score :
    # <span class="intel-highlight">{market_health}%</span>
    # </div>
    <div class="intel-item">
    🎯 Top 5 Industries capture
    <span class="intel-highlight">{dominance:.1f}%</span>
    of the total startup funding.
    </div>
    <div class="intel-item">
    🌱 Investment activity remains highly concentrated in a small group of high-growth sectors.
    </div>
    </div>
    """,unsafe_allow_html=True)
    st.divider()
    st.write("")
if page == "Business Insights":
    business_insights()
