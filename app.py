
import streamlit as st
import pandas as pd

from database import initialize_database, get_organizations
from modules.organizations import organization_page
from modules.executives import executive_page


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Talent Nexus | Strategic Intelligence",
    page_icon="🌐",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# DATABASE INITIALIZATION
# ==========================================

initialize_database()


# ==========================================
# CYBERPUNK DESIGN SYSTEM
# ==========================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Space+Grotesk:wght@400;500;600;700&display=swap');

.stApp {
    background:
        radial-gradient(ellipse at 15% 10%, #172554 0%, transparent 35%),
        radial-gradient(ellipse at 85% 15%, #301052 0%, transparent 35%),
        linear-gradient(135deg, #050816, #090d20 55%, #070b18);
    color: #e5e7eb;
    font-family: 'Inter', sans-serif;
}

h1, h2, h3 {
    font-family: 'Space Grotesk', sans-serif !important;
    color: #f8fafc !important;
}

p, label, span {
    color: #cbd5e1;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #080d20, #10102b, #080d20);
    border-right: 1px solid rgba(56, 189, 248, 0.25);
}

[data-testid="stSidebar"] h1 {
    color: #67e8f9 !important;
    font-size: 25px !important;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label {
    color: #dbeafe !important;
    font-weight: 600;
}

.hero {
    position: relative;
    overflow: hidden;
    padding: 35px;
    border-radius: 20px;
    margin-bottom: 28px;
    background: linear-gradient(
        120deg,
        rgba(15, 31, 68, 0.96),
        rgba(45, 20, 82, 0.92),
        rgba(8, 45, 64, 0.96)
    );
    border: 1px solid rgba(103, 232, 249, 0.35);
    box-shadow: 0 10px 40px rgba(0, 0, 0, 0.25);
}

.hero h1 {
    font-size: 38px;
    font-weight: 800;
    letter-spacing: 1px;
}

.hero p {
    color: #b9d9ff;
    font-size: 15px;
}

.laser {
    height: 2px;
    width: 100%;
    position: absolute;
    left: 0;
    bottom: 0;
    background: linear-gradient(
        90deg,
        transparent,
        #22d3ee,
        #a855f7,
        #22d3ee,
        transparent
    );
    box-shadow: 0 0 15px #22d3ee;
    animation: laser 4s linear infinite;
}

@keyframes laser {
    0% { transform: translateX(-100%); }
    100% { transform: translateX(100%); }
}

.panel {
    padding: 22px;
    border-radius: 16px;
    background: rgba(15, 23, 42, 0.78);
    border: 1px solid rgba(103, 232, 249, 0.20);
    min-height: 145px;
    box-shadow: 0 8px 25px rgba(0, 0, 0, 0.15);
}

.panel h3 {
    color: #67e8f9 !important;
    font-size: 17px;
}

.panel p {
    color: #aabbd4;
    font-size: 13px;
}

div[data-testid="stMetric"] {
    background: rgba(15, 23, 42, 0.85);
    padding: 18px;
    border-radius: 14px;
    border: 1px solid rgba(56, 189, 248, 0.25);
}

div[data-testid="stMetricValue"] {
    color: #67e8f9 !important;
}

.stButton > button,
.stDownloadButton > button {
    background: linear-gradient(100deg, #2563eb, #7c3aed);
    color: white;
    border: 1px solid #60a5fa;
    border-radius: 10px;
    font-weight: 700;
    transition: all 0.25s ease;
}

.stButton > button:hover,
.stDownloadButton > button:hover {
    border-color: #67e8f9;
    box-shadow: 0 0 18px rgba(34, 211, 238, 0.45);
    transform: translateY(-2px);
    color: white;
}

.stTextInput input,
.stNumberInput input,
.stTextArea textarea,
.stSelectbox div[data-baseweb="select"] {
    background-color: #111b33;
    color: white;
    border-color: #334b70;
}

[data-testid="stDataFrame"] {
    border: 1px solid rgba(56, 189, 248, 0.25);
    border-radius: 12px;
}

hr {
    border-color: rgba(103, 232, 249, 0.20);
}

footer {
    visibility: hidden;
}

#MainMenu {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# SIDEBAR NAVIGATION
# ==========================================

st.sidebar.markdown("""
<h1>🌐 TALENT NEXUS</h1>
<p style="color:#94a3b8;font-size:12px;letter-spacing:2px;">
INTELLIGENCE SYSTEM
</p>
<hr>
""", unsafe_allow_html=True)

page = st.sidebar.radio(
    "PLATFORM NAVIGATION",
    [
        "Dashboard",
        "Organization Intelligence",
        "Executive Discovery"
    ]
)

st.sidebar.markdown("---")

st.sidebar.markdown("""
<div style="
    padding:15px;
    border-radius:12px;
    background:rgba(15, 23, 42, 0.8);
    border:1px solid rgba(56, 189, 248, 0.25);">
    <p style="color:#67e8f9;font-weight:700;">
    SYSTEM STATUS
    </p>
    <p style="font-size:12px;color:#86efac;">
    ● PLATFORM ACTIVE
    </p>
    <p style="font-size:11px;color:#94a3b8;">
    Strategic Talent Intelligence
    </p>
</div>
""", unsafe_allow_html=True)


# ==========================================
# DASHBOARD
# ==========================================

if page == "Dashboard":

    organizations = get_organizations()

    try:
        from database import get_executives
        executives = get_executives()
    except Exception:
        executives = []

    st.markdown("""
    <div class="hero">
        <h1>STRATEGIC TALENT MARKET MAPPING ENGINE</h1>
        <p>
        Discover organizations. Identify exceptional executives.
        Build evidence-based leadership intelligence.
        </p>
        <div class="laser"></div>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Organizations Tracked",
            len(organizations)
        )

    with col2:
        st.metric(
            "Executives Identified",
            len(executives)
        )

    with col3:
        st.metric(
            "Intelligence Modules",
            "02"
        )

    st.markdown("## INTELLIGENCE COMMAND CENTER")

    card1, card2 = st.columns(2)

    with card1:
        st.markdown("""
        <div class="panel">
            <h3>🏢 ORGANIZATION INTELLIGENCE</h3>
            <p>
            Investigate companies, education networks,
            institutions and strategic organizations.
            </p>
            <p style="color:#67e8f9;">
            DATABASE MODULE — ACTIVE
            </p>
        </div>
        """, unsafe_allow_html=True)

    with card2:
        st.markdown("""
        <div class="panel">
            <h3>👤 EXECUTIVE DISCOVERY</h3>
            <p>
            Identify leadership talent, document achievements,
            assess experience and track research evidence.
            </p>
            <p style="color:#67e8f9;">
            DATABASE MODULE — ACTIVE
            </p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("## LATEST ORGANIZATION RECORDS")

    if organizations:
        org_df = pd.DataFrame([
            dict(org) for org in organizations
        ])

        display_columns = [
            "organization_name",
            "industry",
            "headquarters",
            "strategic_relevance",
            "research_status"
        ]

        st.dataframe(
            org_df[display_columns].head(5),
            use_container_width=True,
            hide_index=True
        )
    else:
        st.info(
            "No organizations registered yet. "
            "Open Organization Intelligence to add your first record."
        )

    st.markdown("## LATEST EXECUTIVE RECORDS")

    if executives:
        executive_df = pd.DataFrame([
            dict(executive) for executive in executives
        ])

        display_columns = [
            "full_name",
            "current_title",
            "organization_name",
            "leadership_score",
            "research_status"
        ]

        st.dataframe(
            executive_df[display_columns].head(5),
            use_container_width=True,
            hide_index=True
        )
    else:
        st.info(
            "No executive profiles registered yet. "
            "Open Executive Discovery to add your first profile."
        )


# ==========================================
# ORGANIZATION INTELLIGENCE
# ==========================================

elif page == "Organization Intelligence":

    organization_page()


# ==========================================
# EXECUTIVE DISCOVERY
# ==========================================

elif page == "Executive Discovery":

    executive_page()


# ==========================================
# FOOTER
# ==========================================

st.markdown("""
<hr>
<p style="
    text-align:center;
    color:#64748b;
    font-size:11px;
    letter-spacing:2px;">
TALENT NEXUS | STRATEGIC INTELLIGENCE PLATFORM
</p>
""", unsafe_allow_html=True)
