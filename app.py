
import streamlit as st

from database import initialize_database
from modules.organizations import organization_page

st.set_page_config(
    page_title="Strategic Talent Market Mapping Engine",
    page_icon="🌐",
    layout="wide"
)

initialize_database()

st.sidebar.title("🌐 Talent Intelligence")
st.sidebar.caption("Executive Search Platform")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Organization Intelligence"
    ]
)

if page == "Dashboard":

    st.title("Strategic Talent Market Mapping Engine")

    st.subheader("Executive Search & Market Intelligence")

    st.write(
        "Discover organizations, investigate leadership talent, "
        "and build evidence-based executive talent maps."
    )

    st.success("Organization Intelligence module connected.")

    st.info(
        "Select Organization Intelligence from the sidebar "
        "to register and investigate organizations."
    )

elif page == "Organization Intelligence":

    organization_page()
