
import streamlit as st
import pandas as pd
import plotly.express as px

from database import add_executive, get_executives, get_organizations


def executive_page():

    st.markdown("""
    <div style="
        padding:25px;
        border-radius:18px;
        background:linear-gradient(120deg,#101b3b,#25134d,#082b3c);
        border:1px solid #405b91;
        margin-bottom:25px;">
        <h1 style="color:#ffffff;">EXECUTIVE DISCOVERY</h1>
        <p style="color:#a9c9ff;">
        Identify, investigate and evaluate exceptional leadership talent.
        </p>
    </div>
    """, unsafe_allow_html=True)

    executives = get_executives()
    organizations = get_organizations()

    total = len(executives)

    verified = sum(
        1 for e in executives
        if e["research_status"] == "Verified"
    )

    average_score = (
        sum(e["leadership_score"] for e in executives) / total
        if total else 0
    )

    c1, c2, c3 = st.columns(3)

    c1.metric("Executives Identified", total)
    c2.metric("Verified Profiles", verified)
    c3.metric("Average Leadership Score", f"{average_score:.1f}/100")

    st.divider()

    # ADD EXECUTIVE FORM

    with st.expander("＋ ADD NEW EXECUTIVE PROFILE", expanded=True):

        with st.form("executive_form"):

            st.subheader("Personal & Professional Information")

            col1, col2 = st.columns(2)

            with col1:
                full_name = st.text_input("Full Name *")
                current_title = st.text_input("Current Job Title")
                industry = st.text_input("Industry")

                years_experience = st.number_input(
                    "Years of Experience",
                    min_value=0,
                    max_value=70,
                    value=10
                )

            with col2:
                organization_names = [
                    org["organization_name"] for org in organizations
                ]

                organization_options = ["Not linked"] + organization_names

                organization_name = st.selectbox(
                    "Current Organization",
                    organization_options
                )

                leadership_scope = st.text_input(
                    "Leadership Scope",
                    placeholder="Example: Leads 300 employees across 4 regions"
                )

                geographic_experience = st.text_input(
                    "Geographic Experience",
                    placeholder="Example: India, Europe, North America"
                )

            st.divider()

            st.subheader("Achievements & Expertise")

            key_achievement = st.text_area(
                "Major Leadership Achievement",
                placeholder="Describe a significant achievement."
            )

            measurable_impact = st.text_area(
                "Measurable Business or Organizational Impact",
                placeholder="Include verified numbers, outcomes and timeframe."
            )

            expertise = st.text_area(
                "Areas of Expertise",
                placeholder="Example: Strategy, AI, education technology"
            )

            st.divider()

            st.subheader("Research & Evaluation")

            col3, col4 = st.columns(2)

            with col3:
                leadership_score = st.slider(
                    "Leadership Evidence Score",
                    min_value=0,
                    max_value=100,
                    value=50
                )

                research_status = st.selectbox(
                    "Research Status",
                    [
                        "Not researched",
                        "Research in progress",
                        "Verified"
                    ]
                )

            with col4:
                evidence_source = st.text_input(
                    "Evidence Source URL",
                    placeholder="https://..."
                )

                research_notes = st.text_area(
                    "Research Notes",
                    placeholder="Record evidence, uncertainties and findings."
                )

            submitted = st.form_submit_button(
                "SAVE EXECUTIVE PROFILE",
                use_container_width=True
            )

            if submitted:

                if not full_name.strip():
                    st.error("Full Name is required.")

                elif evidence_source.strip() and not evidence_source.startswith(
                    ("https://", "http://")
                ):
                    st.error("Evidence Source must start with http:// or https://.")

                else:

                    selected_organization = (
                        None if organization_name == "Not linked"
                        else organization_name
                    )

                    data = (
                        full_name.strip(),
                        current_title.strip(),
                        selected_organization,
                        industry.strip(),
                        years_experience,
                        leadership_scope.strip(),
                        key_achievement.strip(),
                        measurable_impact.strip(),
                        expertise.strip(),
                        geographic_experience.strip(),
                        leadership_score,
                        evidence_source.strip(),
                        research_status,
                        research_notes.strip()
                    )

                    if add_executive(data):
                        st.success("Executive profile saved successfully!")
                        st.rerun()
                    else:
                        st.error("Could not save the executive profile.")

    st.divider()

    # EXECUTIVE DIRECTORY

    st.subheader("EXECUTIVE TALENT DIRECTORY")

    executives = get_executives()

    if not executives:
        st.info("No executive profiles have been added yet.")
        return

    df = pd.DataFrame([dict(e) for e in executives])

    search = st.text_input(
        "Search by name, title or organization"
    )

    filtered = df.copy()

    if search:
        mask = (
            filtered["full_name"].astype(str).str.contains(
                search, case=False, na=False
            )
            |
            filtered["current_title"].astype(str).str.contains(
                search, case=False, na=False
            )
            |
            filtered["organization_name"].astype(str).str.contains(
                search, case=False, na=False
            )
        )

        filtered = filtered[mask]

    status_filter = st.selectbox(
        "Filter by Research Status",
        ["All statuses", "Not researched", "Research in progress", "Verified"]
    )

    if status_filter != "All statuses":
        filtered = filtered[
            filtered["research_status"] == status_filter
        ]

    display_columns = [
        "full_name",
        "current_title",
        "organization_name",
        "industry",
        "years_experience",
        "leadership_score",
        "research_status"
    ]

    st.dataframe(
        filtered[display_columns],
        use_container_width=True,
        hide_index=True
    )

    # ANALYTICS

    st.divider()
    st.subheader("EXECUTIVE INTELLIGENCE ANALYTICS")

    chart1, chart2 = st.columns(2)

    with chart1:
        score_chart = px.bar(
            filtered,
            x="full_name",
            y="leadership_score",
            title="Leadership Evidence Scores",
            color="leadership_score",
            color_continuous_scale="Viridis"
        )

        st.plotly_chart(score_chart, use_container_width=True)

    with chart2:
        status_chart = px.pie(
            filtered,
            names="research_status",
            title="Research Verification Status",
            hole=0.55
        )

        st.plotly_chart(status_chart, use_container_width=True)

    # EXPORT

    csv = filtered.to_csv(index=False).encode("utf-8")

    st.download_button(
        "DOWNLOAD EXECUTIVE DIRECTORY CSV",
        data=csv,
        file_name="executive_directory.csv",
        mime="text/csv"
    )

    # DELETE PROFILE

    st.divider()
    st.subheader("PROFILE MANAGEMENT")

    executive_options = {
        f'{row["full_name"]} — ID {row["id"]}': row["id"]
        for _, row in df.iterrows()
    }

    selected_profile = st.selectbox(
        "Select an executive profile to delete",
        list(executive_options.keys())
    )

    if st.button("DELETE SELECTED PROFILE"):
        from database import delete_executive

        delete_executive(executive_options[selected_profile])
        st.success("Executive profile deleted.")
        st.rerun()

