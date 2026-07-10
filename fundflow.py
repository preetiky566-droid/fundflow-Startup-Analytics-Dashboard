import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from streamlit_option_menu import option_menu
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(page_title="FundFlow : Startup Analytics Dashboard", page_icon="📊", layout="wide",initial_sidebar_state = "expanded")
# ============================================================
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
    return df
df = load_data()
# df = pd.read_csv("Indian_Startup_dataseti.csv")
# st.title("📊 FundFlow: Startup Analytics Dashboard")
total_funding = df["Amount_Usd"].sum()/1_000_000
startups =  df["Startup_Name"].nunique()
investors =  df["Investors_Name"].nunique()
industries = df["Industry_Category"].nunique()
city_location = df["City_location"].nunique()
st.markdown("""
<style>
section[data-testid="stSidebar"]{
    background:#071A43;
}
section[data-testid="stSidebar"] *{
    color:white;
}
.sidebar-title{
    padding-top:10px;
    padding-bottom:15px;
}
.sidebar-small{
    font-size:11px;
    color:#D1D5DB;
    margin-top:-8px;
}


# /* Remove top padding */

# .block-container{

#     padding-top:1rem;

# }

/* Sidebar Header */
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
    background:#F8FAFC;
    border-radius:18px;
    padding:25px;
    height:250px;
    box-shadow:0 6px 18px rgba(0,0,0,.08);
    border-top:5px solid #2563EB;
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
background:#ffffff;
padding:20px;
border-radius:18px;
text-align:center;
box-shadow:0 6px 15px rgba(0,0,0,.08);
}
.module h3{
color:#2563EB;
}
.module p{
color:#475569;
}
.badge{
display:inline-block;
background:#E8F1FF;
color:#2563EB;
padding:8px 14px;
margin:6px 5px;
border-radius:30px;
font-size:14px;
font-weight:600;
transition:.3s;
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
📊 FundFlow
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
                "padding":"0!important",
                "background-color":"#071A43"
            },
            "icon":{
                "color":"white",
                "font-size":"14px"
            },
            "nav-link":{
                "font-size":"13px",
                "text-align":"left",
                "margin":"2px",
                "padding":"8px",
                "--hover-color":"#163A82",
                "border-radius":"6px"
            },
            "nav-link-selected":{
                "background-color":"#2563EB",
                "font-weight":"600"
            },
            "menu-title":{
                "font-size":"12px",
                "font-weight":"700",
                "color":"#BFC8E2"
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
    # ============================================================
# APPLY FILTERS
# ============================================================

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
    st.subheader("📊 Dataset Summary")

    st.metric("Records", f"{len(df):,}")
    st.metric("Industries", df["Industry_Category"].nunique())
    st.metric("Cities", df["City_location"].nunique())
    st.metric("Years", f"{df['Year'].min()} - {df['Year'].max()}")
    st.divider()
    st.caption("🚀 FundFlow v1.0")

# elif page == "Data Explorer":
#     data_explorer()

# elif page == "Funding Analysis":
#     funding_analysis()

# elif page == "Industry Analysis":
#     industry_analysis()

# elif page == "City Analysis":
#     city_analysis()

# elif page == "Investor Analysis":
#     investor_analysis()

# elif page == "Startup Analysis":
#     startup_analysis()

# elif page == "Business Insights":
#     business_insights()   
def home():
    st.markdown("""
    <div class="hero">
    <h1>📊 FundFlow</h1>
    <h3>Startup Analytics Dashboard</h3>
    <p>Empowering Startup Intelligence Through Data Analytics</p>            
    </div>
    """,unsafe_allow_html=True)
    st.write("")
    c1,c2,c3,c4,c5= st.columns(5)
    with c1:
        st.markdown(f"""
        <div class="card">
        <div class="number">{total_funding:.2f} B</div>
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
                        <div class="number">{city_location}</div>
                        <div class = "title">📍Cities</div>
                        </div>
                        """,unsafe_allow_html=True)
        with c5:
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
    st.subheader("📊 Explore Dashboard")
    m1,m2=st.columns(2)
    with m1:
        st.markdown("""
    <div class="feature">
    <h3>💰 Funding Analytics</h3>
    <span class="badge">📈 Funding Trends</span>
    <span class="badge">💵 Distribution</span>
    <span class="badge">📅 Year Growth</span>
    <span class="badge">🏭 Industry Wise</span>
    <span class="badge">💼 Investment Types</span>
    </div>
    """,unsafe_allow_html=True)
        st.markdown("""
    <div class="feature">
    <h3>🏭 Industry Analytics</h3>
    <span class="badge">📊 Industry Share</span>
    <span class="badge">🔥 Heatmap</span>
    <span class="badge">🏆 Top Industries</span>
    <span class="badge">📈 Performance</span>
    </div>
    """,unsafe_allow_html=True)
    with m2:
        st.markdown("""
    <div class="feature">
    <h3>📍 City Analytics</h3>
    <span class="badge">🏙 Startup Hubs</span>
    <span class="badge">💰 City Funding</span>
    <span class="badge">📊 City Share</span>
    <span class="badge">🥇 Top Cities</span>
    </div>
    """,unsafe_allow_html=True)
        st.markdown("""
    <div class="feature">
    <h3>👨‍💼 Investor Analytics</h3>
    <span class="badge">🏆 Top Investors</span>
    <span class="badge">🔥 Active Investors</span>
    <span class="badge">📈 Activity</span>
    <span class="badge">🤝 Funding Network</span>
    </div>
    """,unsafe_allow_html=True)
    st.write("")
    st.write("")
    st.subheader("🛠 Technology Stack")
    t1,t2,t3,t4,t5=st.columns(5)
    techs=[
    ("🐍","Python","Programming"),
    ("🐼","Pandas","Data Analysis"),
    ("📊","Matplotlib","Visualization"),
    ("🎨","Seaborn","Statistical Charts"),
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
    st.subheader("📌 Dataset Snapshot")
    s1,s2,s3,s4=st.columns(4)
    cards=[
    ("📅",f"{df['Year'].min()} - {df['Year'].max()}","Years Covered"),
    ("💼",df["Investment_Type"].nunique(),"Investment Types"),
    ("🏭",df["Industry_Category"].nunique(),"Industries"),
    ("📄",f"{len(df):,}","Records")
    ]
    for col,(icon,value,title) in zip([s1,s2,s3,s4],cards):
        with col:
            st.markdown(f"""
    <div class="snapshot">
    <h1>{icon}</h1>
    <h2>{value}</h2>
    <p>{title}</p>
    </div>
    """,unsafe_allow_html=True)
    st.write("")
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
    Developed using Python• Pandas • Matplotlib • Seaborn • Streamlit
    """)
if page == "Home":
    home()
# ==========================================================
# DATA EXPLORER
# ==========================================================
def data_explorer():
    st.title("📁 Data Explorer")
    st.markdown("""
    Explore, inspect and understand the startup funding dataset before diving into
    the analytics. You can preview the data, search records, download the dataset,
    and examine its overall structure.
    """)
    st.divider()
    # DATASET SELECTION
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
        # Use the already filtered dataset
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
    # ==========================================================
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
    # # CATEGORICAL SUMMARY
    # with st.expander("View Categorical Summary", expanded=False):
    #     cat_df = explorer_df.select_dtypes(include=["object", "category"])
    # if not cat_df.empty:
    #     summary = pd.DataFrame({
    #         "Unique Values": cat_df.nunique(),
    #         "Missing Values": cat_df.isna().sum(),
    #         "Most Frequent": cat_df.mode().iloc[0] if not cat_df.mode().empty else "N/A",
    #         "Frequency": cat_df.apply(
    #             lambda x: x.value_counts().iloc[0] if not x.value_counts().empty else 0
    #         )
    #     })
    #     st.dataframe(
    #         summary,
    #         width="stretch"
    #     )
    # # else:
    #     st.info("No categorical columns found.")
# ==========================================================
# COLUMN EXPLORER
    st.divider()
    st.subheader("🔎 Column Explorer")
    selected_column = st.selectbox(
        "Select a column",
        explorer_df.columns
    )
    col = explorer_df[selected_column]
    # COLUMN ANALYSIS
    # -----------------------------
    if pd.api.types.is_numeric_dtype(col):
        st.markdown("### 📊 Numerical Analysis")
        c1, c2, c3 = st.columns(3)
        c1.metric("Minimum", f"{col.min():,.2f}")
        c2.metric("Maximum", f"{col.max():,.2f}")
        c3.metric("Mean", f"{col.mean():,.2f}")
        c4, c5 = st.columns(2)
        c4.metric("Median", f"{col.median():,.2f}")
        c5.metric("Std Dev", f"{col.std():,.2f}")
    else:
        st.markdown("### 📌 Top 10 Values")
        freq = (
            col[
                ~col.astype(str).str.strip().str.lower().isin([
                    "unknown",
                    "undisclosed",
                    "not available",
                    "nan"
                ])
            ]
            .value_counts()
            .head(10)
            .reset_index()
        )
        freq.columns = [selected_column, "Count"]
        freq["Percentage"] = (
            freq["Count"] / freq["Count"].sum() * 100
        ).round(1)
        st.dataframe(
            freq,
            width="stretch",
            hide_index=True
        )
        st.bar_chart(
            freq.set_index(selected_column)["Count"]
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
    # --------------------------------------------------
    # Handle empty filtered dataset
    if filtered_df.empty:
        st.warning("No records available for the selected filters.")
        return
    df = filtered_df.copy()
    # Ensure numeric
    df["Amount_Usd"] = pd.to_numeric(
        df["Amount_Usd"],
        errors="coerce"
    )
    df = df.dropna(subset=["Amount_Usd"])
    # --------------------------------------------------
    # KPI CARDS
    total_funding = df["Amount_Usd"].sum()
    avg_funding = df["Amount_Usd"].mean()
    max_funding = df["Amount_Usd"].max()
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
        f"${max_funding:,.0f}M"
    )
    c4.metric(
        "📅 Years Covered",
        years
    )
    st.divider()
    # --------------------------------------------------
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
    top7 = investment_df.head(10)
    others = pd.DataFrame({
        "Investment_Type": ["Others"],
        "Amount_Usd": [investment_df.iloc[7:]["Amount_Usd"].sum()],
        "Funding_Million": [investment_df.iloc[7:]["Funding_Million"].sum()]
    })
    investment_df = pd.concat(
        [top7, others],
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
# FUNDING AMOUNT DISTRIBUTION
    st.divider()
    st.subheader("📊 Funding Amount Distribution")
    distribution = st.radio(
        "Choose Visualization",
        ["📊 Histogram (Log Scale)", "📦 Box Plot"],
        horizontal=True,
        key="distribution_chart"
    )
    distribution_df = df.copy()
    # Remove missing values
    distribution_df = distribution_df[
        distribution_df["Amount_Usd"].notna()
    ]
    # Convert to Million USD
    distribution_df["Funding_Million"] = (
        distribution_df["Amount_Usd"] / 1_000_000
    )
    # HISTOGRAM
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
    # BOX PLOT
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
# TOP FUNDED STARTUPS
    st.divider()
    st.subheader("🚀 Top 10 Funded Startups")
    startup_df = (
        df[
            ~df["Startup_Name"].astype(str).str.lower().isin(
                ["unknown", "undisclosed", "not available"]
            )
        ]
        .groupby("Startup_Name", as_index=False)["Amount_Usd"]
        .sum()
        .sort_values("Amount_Usd", ascending=False)
        .head(10)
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
        height=600,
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
# FUNDING INSIGHTS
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
    c1, c2, c3, c4 = st.columns(4)
    c1.metric(
        "🏭 Industry Categories",
        f"{total_categories:,}"
    )
    c2.metric(
        "💰 Total Funding",
        f"{total_funding:,.0f} M"
    )
    c3.metric(
        "🏆 Highest Funded Industry",
        top_industry,
        f"{top_industry_funding:,.0f} M"
    )
    c4.metric(
        "📈 Avg Funding / Category",
        f"{avg_funding:,.1f} M"
    )
    st.divider()
    
    # TOP INDUSTRY CATEGORIES BY FUNDING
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

    # ----------------------------------------------------------
    # PREPARE DATA
    # ----------------------------------------------------------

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

    # ----------------------------------------------------------
    # LINE CHART
    # ----------------------------------------------------------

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

    # ----------------------------------------------------------
    # BAR CHART
    # ----------------------------------------------------------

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

    # ----------------------------------------------------------
    # COMMON LAYOUT
    # ----------------------------------------------------------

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

    # Show every year correctly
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
# TOP STARTUPS IN SELECTED INDUSTRY
    st.subheader("🚀 Top Funded Startups in Selected Industry")
    startup_df = (
        industry_df[
            industry_df["Industry_Category"] == selected_industry
        ]
        .copy()
    )
    # Remove invalid startup names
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
    # INDUSTRY LANDSCAPE (BUBBLE CHART)
    st.subheader("🫧 Industry Landscape")
    st.caption(
        "Bubble size represents the number of startups, while color indicates the average funding per startup."
    )
    # PREPARE DATA
    bubble_df = industry_df.copy()
    bubble_df = bubble_df.dropna(
        subset=[
            "Industry_Category",
            "Startup_Name",
            "Amount_Usd"
        ]
    )
    # Remove invalid values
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
    # BUBBLE CHART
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
# INDUSTRY INSIGHTS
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
    # ----------------------------------------------------------
    # EXECUTIVE SUMMARY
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
    Analyze how startup funding is distributed across different cities in India.
    Explore the leading startup hubs, compare funding patterns, and identify
    the cities driving innovation and investment.
    """)
    st.divider()
    city_df = df.copy()
    invalid = [
        "unknown",
        "undisclosed",
        "not available",
        "nan",
        ""
    ]
    city_df = city_df[
        ~city_df["City_location"]
            .astype(str)
            .str.strip()
            .str.lower()
            .isin(invalid)
    ]
    total_cities = city_df["City_location"].nunique()
    total_funding = city_df["Amount_Usd"].sum() / 1_000_000
    total_deals = len(city_df)
    avg_city = (
        city_df.groupby("City_location")["Amount_Usd"]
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
        "💰 Total Funding",
        f"{total_funding:,.0f} M"
    )
    c3.metric(
        "🤝 Funding Deals",
        f"{total_deals:,}"
    )
    c4.metric(
        "📈 Avg / City",
        f"{avg_city:,.1f} M"
    )
    st.divider()
    st.subheader("🌆 Funding by City")
    chart_type = st.radio(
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
        .groupby("City_location", as_index=False)["Amount_Usd"]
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
    if chart_type == "📊 Horizontal Bar":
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
        title="Top Cities by Startup Funding",
        title_x=0.02,
        height=600,
        xaxis_title="Funding (Million USD)",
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
        config={
            "displaylogo": False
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
    # STANDARDIZE CITY LOCATIONS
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
    city_mapping={
        "Delhi":"New Delhi",
        "Banglore":"Bangalore",
        "Bengaluru":"Bangalore",
        "Panaji":"Goa",
        "Trivandrum":"Thiruvananthapuram",
        "Andheri":"Mumbai",
        "Chembur":"Mumbai",
        "Kormangala":"Bangalore",
        "Taramani":"Chennai",
        "Haryana":"Gurgaon",
        "Karnataka":"Bangalore",
        "Kerala":"Kochi",
        "Uttar Pradesh":"Noida",
        "India":"India",
        "US":"USA",
        "Missourie":"Missouri"
    }
    df["City_location"]=df["City_location"].replace(city_mapping)
    invalid=[
        "Unknown",
        "Undisclosed",
        "Not Available",
        "Nan",
        ""
    ]
    df=df[
        ~df["City_location"]
        .isin(invalid)
    ]
    city_mapping.update({
    "SFO": "San Francisco",
    "Menlo Park": "Palo Alto",
    "Burnsville": "USA",
    "Tulangan": "Mumbai"
    })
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
    "Tulangan":(-7.4728,112.6508),
    "USA":(39.8283,-98.5795),
    "Udaipur":(24.5854,73.7125),
    "Udupi":(13.3409,74.7421),
    "Vadodara":(22.3072,73.1812),
    "Varanasi":(25.3176,82.9739)
    }
    city_df["Latitude"]=city_df["City_location"].map(
        lambda x: city_coordinates.get(x,(None,None))[0]
    )
    city_df["Longitude"]=city_df["City_location"].map(
        lambda x: city_coordinates.get(x,(None,None))[1]
    )
    city_df=city_df.dropna(subset=["Latitude","Longitude"])
    st.subheader("🌍 Startup Funding Map")
    map_df=(
        city_df.groupby(
            ["City_location","Latitude","Longitude"],
            as_index=False
        )
        .agg(
            Funding=("Amount_Usd","sum"),
            Deals=("Amount_Usd","count"),
            Startups=("Startup_Name","nunique")
        )
    )
    map_df["Funding_Million"]=map_df["Funding"]/1_000_000
    map_df["Avg_Funding"]=map_df["Funding_Million"]/map_df["Deals"]
    fig=px.scatter_geo(
        map_df,
        lat="Latitude",
        lon="Longitude",
        size="Funding_Million",
        color="Deals",
        hover_name="City_location",
        projection="natural earth",
        size_max=40,
        color_continuous_scale="Turbo"
    )
    fig.update_traces(
        hovertemplate="<b>%{hovertext}</b><br>"
                    "Funding : %{marker.size:.1f} Million USD<br>"
                    "Deals : %{marker.color}<br>"
                    "<extra></extra>"
    )
    fig.update_layout(
        title="Startup Funding Across Cities",
        title_x=0.02,
        height=650,
        geo=dict(
            showcountries=True,
            showland=True,
            landcolor="#F5F5F5",
            countrycolor="gray"
        ),
        coloraxis_colorbar_title="Deals"
    )
    st.plotly_chart(
        fig,
        use_container_width=True,
        config={"displaylogo":False}
    )
    st.divider()
if page == "City Analysis":
    city_analysis()



