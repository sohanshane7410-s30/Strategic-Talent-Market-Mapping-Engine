
import streamlit as st
import time

from database import initialize_database, get_organizations
from modules.organizations import organization_page

st.set_page_config(
    page_title="Strategic Talent Intelligence",
    page_icon="🌌",
    layout="wide",
    initial_sidebar_state="expanded"
)

initialize_database()

# ---------------------------------------
# FUTURISTIC DESIGN SYSTEM
# ---------------------------------------

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Space+Grotesk:wght@400;500;600;700&display=swap');

:root {
    --bg: #070914;
    --panel: rgba(19, 23, 48, 0.82);
    --purple: #a78bfa;
    --cyan: #22d3ee;
    --blue: #6366f1;
    --text: #f1f5ff;
}

.stApp {
    background:
        radial-gradient(ellipse at 10% 0%, rgba(99,102,241,.17), transparent 38%),
        radial-gradient(ellipse at 90% 30%, rgba(34,211,238,.10), transparent 35%),
        linear-gradient(145deg, #070914, #0b1022 55%, #100a22);
    color: var(--text);
    font-family: 'Inter', sans-serif;
}

[data-testid="stHeader"] {
    background: transparent;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0d1025, #11112a, #090b18);
    border-right: 1px solid rgba(167,139,250,.25);
}

[data-testid="stSidebar"] * {
    color: #e8eaff;
}

h1, h2, h3 {
    font-family: 'Space Grotesk', sans-serif !important;
    color: #f5f3ff !important;
}

p, label {
    color: #b9c3df;
}

.hero {
    position: relative;
    overflow: hidden;
    padding: 38px;
    border-radius: 24px;
    border: 1px solid rgba(167,139,250,.35);
    background:
        linear-gradient(115deg, rgba(99,102,241,.20),
        rgba(34,211,238,.07), rgba(168,85,247,.15)),
        rgba(12,15,35,.85);
    box-shadow: 0 15px 55px rgba(0,0,0,.3);
    margin-bottom: 25px;
}

.hero:after {
    content: "";
    position: absolute;
    height: 2px;
    width: 100%;
    top: 0;
    left: -100%;
    background: linear-gradient(
        90deg,
        transparent,
        #22d3ee,
        #a78bfa,
        transparent
    );
    animation: laser 5s linear infinite;
    box-shadow: 0 0 15px #a78bfa;
}

@keyframes laser {
    0% { left: -100%; }
    100% { left: 100%; }
}

.hero-label {
    color: #67e8f9;
    font-size: 12px;
    font-weight: 800;
    letter-spacing: 4px;
    text-transform: uppercase;
}

.hero-title {
    font-family: 'Space Grotesk', sans-serif;
    font-size: clamp(27px, 4vw, 43px);
    font-weight: 800;
    line-height: 1.15;
    margin-top: 15px;
    background: linear-gradient(90deg, #ffffff, #a78bfa, #67e8f9);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.hero-description {
    font-size: 15px;
    color: #b9c3df;
    margin-top: 12px;
    line-height: 1.8;
}

.glass-card {
    background: linear-gradient(
        135deg,
        rgba(30,35,70,.85),
        rgba(13,17,39,.85)
    );
    border: 1px solid rgba(167,139,250,.25);
    border-radius: 18px;
    padding: 23px;
    box-shadow: 0 10px 30px rgba(0,0,0,.2);
    transition: all .3s ease;
    min-height: 135px;
}

.glass-card:hover {
    border-color: #22d3ee;
    transform: translateY(-4px);
    box-shadow: 0 12px 35px rgba(34,211,238,.12);
}

.card-label {
    color: #a5b4d8;
    font-size: 12px;
    letter-spacing: 1.5px;
    text-transform: uppercase;
}

.card-value {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 34px;
    font-weight: 800;
    color: #ffffff;
    margin-top: 12px;
}

.card-icon {
    font-size: 25px;
    margin-bottom: 12px;
}

.section-heading {
    color: #c4b5fd;
    font-family: 'Space Grotesk', sans-serif;
    font-size: 21px;
    font-weight: 700;
    margin-top: 30px;
    margin-bottom: 15px;
}

.stButton > button {
    background: linear-gradient(100deg, #6366f1, #9333ea);
    color: white !important;
    border: 1px solid rgba(196,181,253,.5);
    border-radius: 12px;
    padding: 11px 22px;
    font-weight: 700;
    transition: all .25s ease;
    box-shadow: 0 5px 20px rgba(99,102,241,.2);
}

.stButton > button:hover {
    transform: translateY(-3px);
    box-shadow: 0 0 25px rgba(167,139,250,.5);
    border-color: #67e8f9;
}

.stTextInput input, .stTextArea textarea,
.stSelectbox div[data-baseweb="select"] {
    background: #111831 !important;
    border: 1px solid rgba(167,139,250,.3) !important;
    border-radius: 10px !important;
    color: white !important;
}

[data-testid="stDataFrame"] {
    border: 1px solid rgba(167,139,250,.3);
    border-radius: 15px;
    overflow: hidden;
}

hr {
    border-color: rgba(167,139,250,.2);
}

[data-testid="stMetric"] {
    background: rgba(25,30,61,.7);
    padding: 17px;
    border: 1px solid rgba(167,139,250,.25);
    border-radius: 14px;
}

[data-testid="stMetricValue"] {
    color: #67e8f9;
}

#MainMenu, footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# ---------------------------------------
# SIDEBAR
# ---------------------------------------

with st.sidebar:

    st.markdown("""
    <div style="text-align:center;padding:20px 5px;">
        <div style="font-size:42px;">🌌</div>
        <div style="font-family:Space Grotesk;
                    font-size:21px;font-weight:800;
                    color:#c4b5fd;">
            TALENT NEXUS
        </div>
        <div style="font-size:10px;letter-spacing:3px;
                    color:#67e8f9;">
            INTELLIGENCE SYSTEM
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    page = st.radio(
        "NAVIGATION",
        [
            "Dashboard",
            "Organization Intelligence"
        ],
        label_visibility="visible"
    )

    st.divider()

    st.markdown("""
    <div style="padding:12px;background:rgba(99,102,241,.12);
                border:1px solid rgba(167,139,250,.2);
                border-radius:12px;">
        <div style="color:#67e8f9;font-size:11px;
                    letter-spacing:2px;">SYSTEM STATUS</div>
        <div style="color:#a7f3d0;margin-top:8px;">
            ● APPLICATION ACTIVE
        </div>
        <div style="font-size:11px;color:#9ca3c8;
                    margin-top:5px;">
            Executive Market Intelligence
        </div>
    </div>
    """, unsafe_allow_html=True)


# ---------------------------------------
# DASHBOARD
# ---------------------------------------

if page == "Dashboard":

    organizations = get_organizations()
    total = len(organizations)

    st.markdown("""
    <div class="hero">
        <div class="hero-label">EXECUTIVE INTELLIGENCE PLATFORM</div>
        <div class="hero-title">
            Strategic Talent<br>Market Mapping Engine
        </div>
        <div class="hero-description">
            Discover exceptional leaders. Map global education markets.
            Transform research into evidence-based executive intelligence.
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        '<div class="section-heading">◈ INTELLIGENCE OVERVIEW</div>',
        unsafe_allow_html=True
    )

    c1, c2, c3 = st.columns(3)

    metrics = [
        (c1, "🏢", "ORGANIZATIONS", total),
        (c2, "👥", "EXECUTIVES", "Coming soon"),
        (c3, "🌐", "MARKET COVERAGE", "Building")
    ]

    for col, icon, label, value in metrics:
        with col:
            st.markdown(f"""
            <div class="glass-card">
                <div class="card-icon">{icon}</div>
                <div class="card-label">{label}</div>
                <div class="card-value">{value}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown(
        '<div class="section-heading">◈ INTELLIGENCE MODULES</div>',
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="glass-card">
            <div class="card-icon">🏢</div>
            <h3>Organization Intelligence</h3>
            <p>Build a database of education organizations,
            record strategic relevance and track research.</p>
            <div style="color:#67e8f9;font-size:12px;">
                MODULE 01 · AVAILABLE
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="glass-card">
            <div class="card-icon">👥</div>
            <h3>Executive Discovery</h3>
            <p>Identify leadership teams, evaluate expertise
            and build executive talent profiles.</p>
            <div style="color:#a78bfa;font-size:12px;">
                MODULE 02 · UNDER DEVELOPMENT
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown(
        '<div class="section-heading">◈ LATEST ORGANIZATION RECORDS</div>',
        unsafe_allow_html=True
    )

    if organizations:
        st.dataframe(
            organizations[-5:][::-1],
            use_container_width=True,
            hide_index=True
        )
    else:
        st.info("Your intelligence database is ready. Add your first organization.")

    st.caption("TALENT NEXUS · STRATEGIC MARKET INTELLIGENCE")


# ---------------------------------------
# ORGANIZATION INTELLIGENCE
# ---------------------------------------

elif page == "Organization Intelligence":

    st.markdown("""
    <div class="hero">
        <div class="hero-label">MODULE 01 · MARKET RESEARCH</div>
        <div class="hero-title">
            Organization Intelligence
        </div>
        <div class="hero-description">
            Register, investigate and organize education companies
            to discover where exceptional executive talent develops.
        </div>
    </div>
    """, unsafe_allow_html=True)

    organization_page()
