import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from streamlit_option_menu import option_menu
import plotly.express as px
import plotly.graph_objects as go
import re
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
        .str.replace(r"\s+", " ", regex=True)
        .str.strip()
    )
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
    }
    investor_df["Investor"] = investor_df["Investor"].replace(mapping)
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
    # investor_df["Startup_Name"] = investor_df["Startup_Name"].replace(startup_mapping)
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
.sidebar-title{
    text-align:center;
    color:white;
    margin-top:10px;
    margin-bottom:25px;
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
    font-size:11px;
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
    background:white;
    border-radius:22px;
    padding:22px;
    text-align:center;
    height:300px;          /* Fixed height */
    display:flex;
    flex-direction:column;
    justify-content:center;
    align-items:center;
    transition:.3s;
    box-shadow:0 8px 18px rgba(0,0,0,.15);
}
.module h1{
    font-size:45px;
    margin-bottom:10px;
}
.module h3{
    margin:8px 0;
    color:#2563EB;
}
.module p{
    color:#555;
    font-size:17px;
    line-height:1.5;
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
# =====================================================
# SIDEBAR
with st.sidebar:
    st.markdown("""
<div class="sidebar-title">
📊 <span>FundFlow</span>
<div class="sidebar-small">
Startup Analytics Dashboard
</div>
</div>
""",unsafe_allow_html=True)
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
# APPLY FILTERS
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
    <h3>Preprocessing</h3>
    <p>Cleaning & Feature Engineering</p>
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
    <p>Business Decisions</p>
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
    # ("🎨","Seaborn","Statistical Charts"),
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
    st.title("📁 Data Explorer")
    st.markdown("""
    Explore, inspect and understand the startup funding dataset before diving into
    the analytics. You can preview the data, search records, download the dataset,
    and examine its statistical summary.
    """)
    st.divider()
    st.subheader("📂 Dataset")
    dataset_option = st.radio(
    "Choose Dataset",
    ["Use Default Dataset", "Upload Your Own Dataset"],
    horizontal=True
    )
    if dataset_option == "Upload Your Own Dataset":
        uploaded_file = st.file_uploader(
            "Upload CSV",
            type=["csv"]
        )
        if uploaded_file is not None:
            explorer_df = pd.read_csv(uploaded_file)
            st.success("✅ Dataset Uploaded Successfully")
        else:
            st.info("Upload a CSV file to continue.")
            st.stop()
    else:
        explorer_df = filtered_df.copy()
    # DATASET PREVIEW
    left, right = st.columns([3,1])
    with left:
        st.subheader("📋 Dataset Preview")
    with right:
        csv = explorer_df.to_csv(index=False).encode("utf-8")
        st.download_button(
            "⬇ Download CSV",
            csv,
            file_name="FundFlow_Dataset.csv",
            mime="text/csv",
            width="stretch"
        )
    st.write("")
    # SEARCH
    search = st.text_input(
        "🔍 Search Dataset",
        placeholder="Search Startup, Investor, City, Industry..."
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
    # ROW SLIDER
    rows = st.slider(
        "Rows to Display",
        min_value=5,
        max_value=100,
        value=10,
        step=5
    )
    st.dataframe(
        preview_df.head(rows),
        width='stretch',
        height=450
    )
    st.caption(f"Showing {min(rows, len(preview_df))} of {len(preview_df):,} records.")
    st.divider()
# STATISTICAL SUMMARY
    st.divider()
    st.subheader("📈 Statistical Summary")
    with st.expander("View Numerical Statistics", expanded=False):
        numeric_df = explorer_df.select_dtypes(include="number")
        if not numeric_df.empty:
            st.dataframe(
                numeric_df.describe().T.style.format("{:,.2f}"),
                width="stretch"
            )
        else:
            st.info("No numerical columns found in the dataset.")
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
        ["🍩 Donut Chart", "📊 Horizontal Bar"],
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
    if chart_type == "🍩 Donut Chart":
        fig = px.pie(
            investment_df,
            names="Investment_Type",
            values="Funding_Million",
            hole=0.55,
            template="plotly_white",
            color_discrete_sequence=px.colors.qualitative.Set2
        )
        fig.update_traces(
            textinfo="none",
            hovertemplate=
            "<b>%{label}</b><br>"
            "Funding : %{value:.1f} Million USD<br>"
            "Share : %{percent}"
            "<extra></extra>"
        )
        fig.update_layout(
            title={
                "text":"Funding Share by Investment Type",
                "x":0.02,
                "font":dict(size=22)
            },
            height=600,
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
            uniformtext_minsize=12,
            uniformtext_mode="hide"
        )
    else:
        fig = px.bar(
            investment_df.sort_values(
                "Funding_Million",
                ascending=True
            ),
            x="Funding_Million",
            y="Investment_Type",
            orientation="h",
            text="Funding_Million",
            color="Funding_Million",
            color_continuous_scale="Blues",
            template="plotly_white"
        )
        fig.update_traces(
            texttemplate="%{text:.1f} M",
            textposition="outside",
            hovertemplate=
            "<b>%{y}</b><br>"
            "Funding : %{x:.1f} Million USD"
            "<extra></extra>"
        )
        fig.update_layout(
            title={
                "text":"Funding by Investment Type",
                "x":0.02,
                "font":dict(size=22)
            },
            xaxis_title="Funding (Million USD)",
            yaxis_title="",
            height=600,
            margin=dict(
                l=20,
                r=40,
                t=70,
                b=20
            ),
            # plot_bgcolor="white",
            # paper_bgcolor="white",
            font=dict(size=13),
            coloraxis_showscale=False
        )
        fig.update_xaxes(
            ticksuffix=" M",
            tickformat=".1f"
        )
    st.plotly_chart(
        fig,
        use_container_width=True,
        config={
            "displaylogo": False,
            "scrollZoom": True,
            "toImageButtonOptions": {
                "format": "png"
            }
        }
    )
    st.divider()
    st.subheader("📊 Funding Amount Distribution")
    distribution = st.radio(
        "Choose Visualization",
        ["📊 Histogram (Log Scale)", "📦 Box Plot"],
        horizontal=True,
        key="distribution_chart"
    )
    distribution_df = df.copy()
    distribution_df = distribution_df[
        distribution_df["Amount_Usd"].notna()
    ]
    distribution_df["Funding_Million"] = (
        distribution_df["Amount_Usd"] / 1_000_000
    )
    if distribution == "📊 Histogram (Log Scale)":
        fig = px.histogram(
            distribution_df,
            x="Funding_Million",
            nbins=40,
            marginal="box",
            template="plotly_white",
            color_discrete_sequence=["#4F46E5"]
        )
        fig.update_xaxes(
            type="log",
            title="Funding Amount (Million USD - Log Scale)"
        )
        fig.update_traces(
            hovertemplate=
            "<b>Funding:</b> %{x:,.2f} Million USD<br>"
            "<b>Count:</b> %{y}"
            "<extra></extra>"
        )
    else:
        fig = px.box(
            distribution_df,
            y="Funding_Million",
            points="outliers",
            template="plotly_white",
            color_discrete_sequence=["#4F46E5"]
        )
        fig.update_yaxes(
            type="log",
            title="Funding Amount (Million USD - Log Scale)"
        )
        fig.update_traces(
            hovertemplate=
            "<b>Funding:</b> %{y:,.2f} Million USD"
            "<extra></extra>"
        )
    fig.update_layout(
        title={
            "text":"Distribution of Startup Funding",
            "x":0.02,
            "font":dict(size=22)
        },
        height=560,
        font=dict(size=14),
        # plot_bgcolor="white",
        # paper_bgcolor="white",
        margin=dict(
            l=20,
            r=20,
            t=70,
            b=20
        )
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
    invalid = [
        "",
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
        "Missourie": "Missouri"
    }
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
        .head(15)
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
        title="Top 15 Cities by Startup Funding",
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
    "Coimbatore":(11.0168,76.9558),
    "Dallas":(32.7767,-96.7970),
    "Faridabad":(28.4089,77.3178),
    "Gaya":(24.7914,85.0002),
    "Goa":(15.2993,74.1240),
    "Gurgaon":(28.4595,77.0266),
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
    "Santa Monica":(34.0195,-118.4912),
    "Seattle":(47.6062,-122.3321),
    "Siliguri":(26.7271,88.3953),
    "Singapore":(1.3521,103.8198),
    "Srinagar":(34.0837,74.7973),
    "Surat":(21.1702,72.8311),
    "Thiruvananthapuram":(8.5241,76.9366),
    "USA":(39.8283,-98.5795),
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
    st.divider()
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
    highest_avg = avg_city.iloc[0] / 1_000_000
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
    ### 💎 Highest Average Deal
    **{highest_avg_city}**
    💵 **Average Deal Size:** **{highest_avg:,.1f} Million USD**
    """)
    st.info(f"""
    ### 📌 Executive Summary
    • **{top_city}** attracted the highest overall startup funding.

    • **{top_deal_city}** recorded the maximum investment activity.

    • **{startup_city}** emerged as the largest startup ecosystem.

    • **{highest_avg_city}** received the highest average funding per investment, indicating larger deal sizes.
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

    # ----------------------------------------------------------
    # KPI INSIGHTS
    # ----------------------------------------------------------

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
    # ==========================================================
    # SECTION 4 : INDUSTRY FUNDING HEATMAP
    # ==========================================================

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

    # ---------------------------------------------------------
    # Prepare Data
    # ---------------------------------------------------------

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

    # ---------------------------------------------------------
    # Plot
    # ---------------------------------------------------------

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

    # ---------------------------------------------------------
    # KPI INSIGHTS
    # ---------------------------------------------------------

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
        # ==========================================================
    # SECTION 5 : STARTUP ECOSYSTEM SCORE
    # ==========================================================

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

    # ----------------------------------------------------------
    # PREPARE DATA
    # ----------------------------------------------------------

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

    # ----------------------------------------------------------
    # NORMALIZATION
    # ----------------------------------------------------------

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

    # ----------------------------------------------------------
    # ECOSYSTEM SCORE
    # ----------------------------------------------------------

    summary["Ecosystem Score"] = (

        summary["Funding_Score"]*0.40

        + summary["Investor_Score"]*0.20

        + summary["Round_Score"]*0.20

        + summary["Industry_Score"]*0.10

        + summary["City_Score"]*0.10

    ) * 100

    # ----------------------------------------------------------
    # SORTING
    # ----------------------------------------------------------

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
    st.title("📊 Business Insights")
    st.subheader("⭐ Executive Highlights")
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
    top_startup = (
        df.groupby("Startup_Name")["Amount_Usd"]
        .sum()
        .idxmax()
    )
    peak_year = (
        df.groupby("Year")["Amount_Usd"]
        .sum()
        .idxmax()
    )
    top_investment = (
        df["Investment_Type"]
        .value_counts()
        .idxmax()
    )
    c1, c2, c3 = st.columns(3)

    with c1:

        st.info(f"""
    ### 🏆 Highest Funded Industry

    **{top_industry}**
    """)

    with c2:

        st.info(f"""
    ### 🏙 Startup Capital

    **{top_city}**
    """)

    with c3:

        st.info(f"""
    ### 👥 Most Active Investor

    **{top_investor}**
    """)

    c4, c5, c6 = st.columns(3)

    with c4:

        st.info(f"""
    ### 🚀 Highest Funded Startup

    **{top_startup}**
    """)

    with c5:

        st.info(f"""
    ### 📈 Peak Funding Year

    **{int(peak_year)}**
    """)

    with c6:

        st.info(f"""
    ### 💳 Most Common Investment Type

    **{top_investment}**
    """)

    st.write("")

    st.success("""
    ### 📌 Executive Summary

    The analysis reveals a **technology-driven startup ecosystem** where funding is concentrated in a few high-growth industries and major metropolitan cities. Investor participation is strongest in early-stage funding, while a small group of leading investors has played a significant role in shaping the Indian startup landscape. These trends highlight both the maturity of established startup hubs and the emerging opportunities for future innovation.
    """)

    st.divider()
    st.subheader("📈 Key Business Insights")

    insight1=(
        df.groupby("Industry_Category")["Amount_Usd"]
        .sum()
        .sort_values(ascending=False)
    )

    top1=insight1.index[0]
    top2=insight1.index[1]

    city_share=(
        df.groupby("City_location")["Amount_Usd"]
        .sum()
        .sort_values(ascending=False)
    )

    city1=city_share.index[0]

    year_growth=(
        df.groupby("Year")["Amount_Usd"]
        .sum()
    )

    peak_year=year_growth.idxmax()

    investment=df["Investment_Type"].value_counts()

    common_type=investment.index[0]

    investor_activity=investor_df["Investor"].value_counts()

    leader=investor_activity.index[0]

    c1,c2=st.columns(2)

    with c1:

        st.success(f"""
    ### 💡 Funding Trend

    • **{top1}** attracted the highest investment among all industries.
    • This sectors continue to dominate India's startup ecosystem.
    """)

        st.info(f"""
    ### 🏙 Regional Insight

    • **{city1}** remains the primary startup hub.

    • Most startup funding is concentrated in major metropolitan cities.

    • Tier-2 cities still have significant growth potential.
    """)

        st.warning(f"""
    ### 💳 Investment Pattern

    • **{common_type}** is the most common investment type.

    • Investors continue to focus on early-stage startups.

    • Startup activity is driven by frequent smaller funding rounds.
    """)

    with c2:

        st.success(f"""
    ### 👥 Investor Behaviour

    • **{leader}** is the most active investor.

    • A small number of investors account for a large share of startup investments.

    • Investor concentration remains relatively high.
    """)

        st.info(f"""
    ### 📈 Funding Momentum

    • Startup funding reached its highest level in **{int(peak_year)}**.

    • This reflects the strongest period of ecosystem expansion.

    • Later years indicate changing investment patterns.
    """)

        st.warning("""
    ### 🚀 Business Opportunity

    • AI, SaaS and HealthTech continue to attract growing interest.

    • Expanding into emerging cities could unlock new opportunities.

    • Diversified investment strategies may reduce concentration risk.
    """)
    st.divider()
    st.subheader("🌱 Startup Ecosystem Score")
    funding_score=min((df["Amount_Usd"].sum()/1_000_000)/50000*100,100)
    startup_score=min(df["Startup_Name"].nunique()/2500*100,100)
    investor_score=min(investor_df["Investor"].nunique()/1500*100,100)
    industry_score=min(df["Industry_Category"].nunique()/20*100,100)
    city_score=min(df["City_location"].nunique()/80*100,100)
    overall_score=round(
    (
    funding_score+
    startup_score+
    investor_score+
    industry_score+
    city_score
    )/5,1)
    score_df=pd.DataFrame({
    "Metric":[
    "Funding Strength",
    "Startup Diversity",
    "Investor Participation",
    "Industry Coverage",
    "Geographical Reach"
    ],
    "Score":[
    round(funding_score,1),
    round(startup_score,1),
    round(investor_score,1),
    round(industry_score,1),
    round(city_score,1)
    ]
    })
    st.dataframe(
    score_df,
    use_container_width=True,
    hide_index=True
    )
    st.progress(overall_score/100)
    st.metric(
    "🌟 Overall Ecosystem Score",
    f"{overall_score}/100"
    )
    if overall_score>=90:
        st.success("""
    ### Excellent Ecosystem

    The startup ecosystem demonstrates outstanding maturity with strong funding, investor participation and industry diversification.
    """)
    elif overall_score>=75:
        st.info("""
    ### Healthy Ecosystem

    The ecosystem is well developed with good investment activity and strong growth potential.
    """)
    elif overall_score>=60:
        st.warning("""
    ### Growing Ecosystem

    The ecosystem is expanding steadily but still has room for greater diversification and investment.
    """)
    else:
        st.error("""
    ### Emerging Ecosystem

    The startup ecosystem is still developing and requires stronger funding support and wider participation.
    """)
    st.divider()
    st.subheader("📊 SWOT Analysis")
    c1,c2=st.columns(2)
    with c1:
        st.success("""
    ### 💪 Strengths

    ✔ Strong investor participation across multiple sectors.

    ✔ Healthy startup ecosystem with over 2,000 startups.

    ✔ Technology-driven industries dominate funding.

    ✔ Wide variety of investment types supporting innovation.

    ✔ Growing startup activity across multiple cities.
    """)
        st.warning("""
    ### ⚠ Weaknesses

    • Funding is concentrated in a few metro cities.

    • A limited number of investors dominate investments.

    • Several industries receive comparatively low funding.

    • Early-stage funding outweighs later-stage investments.

    • Ecosystem growth remains uneven across regions.
    """)
    with c2:
        st.info("""
    ### 🚀 Opportunities

    ✔ Expansion into Tier-2 and Tier-3 cities.

    ✔ Increasing investments in AI, SaaS and HealthTech.

    ✔ Rising government support for startups.

    ✔ Greater diversification of investors.

    ✔ Growing demand for technology-driven businesses.
    """)
        st.error("""
    ### 🚨 Threats

    • Global economic slowdown affecting investments.

    • Regulatory uncertainties.

    • High startup failure rates.

    • Increasing competition for funding.

    • Market saturation in highly funded industries.
    """)
    st.divider()
    st.subheader("💡 Strategic Recommendations")
    c1,c2=st.columns(2)
    with c1:
        st.success("""
    ### 👨‍💼 For Investors

    ✔ Diversify investments beyond FinTech into emerging sectors such as AI, HealthTech and Clean Energy.

    ✔ Increase investments in Tier-2 and Tier-3 startup ecosystems to discover high-growth opportunities.

    ✔ Focus on long-term strategic partnerships rather than only short-term funding.

    ✔ Encourage startups with scalable and sustainable business models.

    ✔ Support innovation through mentorship in addition to financial investment.
    """)
        st.info("""
    ### 🚀 For Startup Founders

    ✔ Focus on solving real business problems using technology.

    ✔ Build scalable products capable of serving national and global markets.

    ✔ Maintain strong financial discipline and sustainable growth.

    ✔ Explore funding opportunities from multiple investor groups.

    ✔ Expand beyond metro cities to capture untapped markets.
    """)
    with c2:
        st.warning("""
    ### 🏛 For Policy Makers

    ✔ Strengthen startup ecosystems in emerging cities.

    ✔ Increase incubation centres and accelerator programs.

    ✔ Simplify startup funding regulations.

    ✔ Promote industry-academia collaboration.

    ✔ Encourage sector-specific innovation through grants and incentives.
    """)
        st.error("""
    ### 📈 Future Outlook

    • India's startup ecosystem is expected to continue expanding.

    • AI, SaaS, ClimateTech and HealthTech are likely to attract higher investments.

    • Investor participation is expected to become more diversified.

    • Regional startup hubs will play a bigger role in future funding.

    • Data-driven decision making will become increasingly important for founders and investors.
    """)
    st.divider()
if page == "Business Insights":
    business_insights()
