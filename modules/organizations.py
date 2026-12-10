

import streamlit as st
import pandas as pd

from database import add_organization, get_organizations


def organization_page():

    st.title("🏢 Organization Intelligence")

    st.write(
        "Register and investigate organizations "
        "that may contain exceptional executive talent."
    )

    st.divider()

    st.subheader("Register New Organization")

    with st.form("organization_form"):

        name = st.text_input("Organization Name")

        col1, col2 = st.columns(2)

        with col1:
            industry = st.selectbox(
                "Industry",
                [
                    "K-12 Education",
                    "EdTech",
                    "Higher Education",
                    "Education Technology",
                    "Learning & Development",
                    "Other"
                ]
            )

            headquarters = st.text_input("Headquarters")

            website = st.text_input("Official Website")

            organization_type = st.selectbox(
                "Organization Type",
                [
                    "Private Company",
                    "Public Company",
                    "Nonprofit",
                    "School Network",
                    "Education Institution",
                    "Other"
                ]
            )

        with col2:
            employee_range = st.selectbox(
                "Employee Range",
                [
                    "1-50",
                    "51-200",
                    "201-500",
                    "501-1000",
                    "1001-5000",
                    "5000+",
                    "Unknown"
                ]
            )

            geographic_market = st.selectbox(
                "Geographic Market",
                [
                    "North America",
                    "Europe",
                    "Asia-Pacific",
                    "India",
                    "Global",
                    "Other"
                ]
            )

            relevance = st.slider(
                "Strategic Relevance",
                0, 100, 50
            )

            status = st.selectbox(
                "Research Status",
                [
                    "Not researched",
                    "Research in progress",
                    "Verified"
                ]
            )

        source = st.text_input("Research Source URL")
        notes = st.text_area("Research Notes")

        submitted = st.form_submit_button(
            "Save Organization",
            use_container_width=True
        )

        if submitted:

            if not name.strip():
                st.error("Organization name is required.")

            else:

                data = (
                    name.strip(),
                    industry,
                    headquarters,
                    website,
                    organization_type,
                    employee_range,
                    geographic_market,
                    relevance,
                    status,
                    source,
                    notes
                )

                if add_organization(data):
                    st.success("Organization saved successfully!")
                else:
                    st.warning(
                        "This organization already exists."
                    )

    st.divider()

    st.subheader("Organization Intelligence Database")

    organizations = get_organizations()

    if organizations:

        columns = [
            "ID",
            "Organization",
            "Industry",
            "Headquarters",
            "Website",
            "Type",
            "Employees",
            "Market",
            "Relevance",
            "Status",
            "Source",
            "Notes",
            "Created"
        ]

        df = pd.DataFrame(
            organizations,
            columns=columns
        )

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

        st.metric(
            "Total Organizations",
            len(df)
        )

    else:
        st.info("No organizations registered yet.")
