
import streamlit as st
import pandas as pd
import plotly.express as px

from database import (
    add_executive,
    get_executives,
    get_organizations,
    get_executive,
    update_executive,
    delete_executive,
    add_evidence,
    get_evidence,
    delete_evidence
)


STATUSES = [
    "Not researched",
    "Research in progress",
    "Verified"
]


# ==========================================
# HELPER FUNCTIONS
# ==========================================

def valid_url(url):
    return not url or url.startswith(("https://", "http://"))


def executive_data_tuple(
    name, title, organization, industry, experience,
    scope, achievement, impact, expertise, geography,
    score, source, status, notes
):
    return (
        name.strip(),
        title.strip(),
        organization,
        industry.strip(),
        int(experience),
        scope.strip(),
        achievement.strip(),
        impact.strip(),
        expertise.strip(),
        geography.strip(),
        int(score),
        source.strip(),
        status,
        notes.strip()
    )


# ==========================================
# MAIN EXECUTIVE PAGE
# ==========================================

def executive_page():

    st.markdown("""
    <style>
    .executive-banner {
        padding: 30px;
        border-radius: 20px;
        background: linear-gradient(120deg,#101b3b,#25134d,#082b3c);
        border: 1px solid #405b91;
        margin-bottom: 25px;
        box-shadow: 0 8px 30px rgba(40,80,180,0.15);
    }
    .executive-banner h1 {
        color: white;
        letter-spacing: 2px;
    }
    .executive-banner p {
        color: #a9c9ff;
    }
    </style>

    <div class="executive-banner">
        <h1>EXECUTIVE DISCOVERY</h1>
        <p>
        Discover, investigate, evaluate and manage exceptional
        leadership talent through evidence-based research.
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
        sum(e["leadership_score"] or 0 for e in executives) / total
        if total else 0
    )

    # ======================================
    # DASHBOARD METRICS
    # ======================================

    c1, c2, c3 = st.columns(3)

    c1.metric("EXECUTIVES IDENTIFIED", total)
    c2.metric("VERIFIED PROFILES", verified)
    c3.metric("AVERAGE EVIDENCE SCORE", f"{average_score:.1f}/100")

    st.divider()

    organization_names = [
        org["organization_name"] for org in organizations
    ]

    organization_options = ["Not linked"] + organization_names

    # ======================================
    # ADD EXECUTIVE
    # ======================================

    with st.expander("＋ ADD NEW EXECUTIVE PROFILE", expanded=False):

        with st.form("add_executive_form"):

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
                organization_name = st.selectbox(
                    "Current Organization",
                    organization_options
                )

                leadership_scope = st.text_input("Leadership Scope")

                geographic_experience = st.text_input(
                    "Geographic Experience"
                )

            st.divider()

            st.subheader("Achievements & Expertise")

            key_achievement = st.text_area("Major Leadership Achievement")
            measurable_impact = st.text_area("Measurable Organizational Impact")
            expertise = st.text_area("Areas of Expertise")

            st.divider()

            st.subheader("Research & Evaluation")

            col3, col4 = st.columns(2)

            with col3:
                leadership_score = st.slider(
                    "Leadership Evidence Score",
                    0, 100, 50
                )

                research_status = st.selectbox(
                    "Research Status",
                    STATUSES
                )

            with col4:
                evidence_source = st.text_input("Evidence Source URL")
                research_notes = st.text_area("Research Notes")

            submitted = st.form_submit_button(
                "SAVE EXECUTIVE PROFILE",
                use_container_width=True
            )

            if submitted:

                if not full_name.strip():
                    st.error("Full Name is required.")

                elif not valid_url(evidence_source.strip()):
                    st.error("Enter a valid HTTP or HTTPS URL.")

                else:

                    selected_org = (
                        None if organization_name == "Not linked"
                        else organization_name
                    )

                    data = executive_data_tuple(
                        full_name,
                        current_title,
                        selected_org,
                        industry,
                        years_experience,
                        leadership_scope,
                        key_achievement,
                        measurable_impact,
                        expertise,
                        geographic_experience,
                        leadership_score,
                        evidence_source,
                        research_status,
                        research_notes
                    )

                    if add_executive(data):
                        st.success("Executive profile created successfully!")
                        st.rerun()
                    else:
                        st.error("Unable to save executive profile.")

    # ======================================
    # EXECUTIVE DIRECTORY
    # ======================================

    st.divider()
    st.subheader("EXECUTIVE TALENT DIRECTORY")

    executives = get_executives()

    if not executives:
        st.info("No executive profiles available. Add your first executive.")
        return

    df = pd.DataFrame([dict(e) for e in executives])

    search = st.text_input(
        "Search executives by name, title or organization",
        key="executive_search"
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
        "Research Status Filter",
        ["All statuses"] + STATUSES
    )

    if status_filter != "All statuses":
        filtered = filtered[
            filtered["research_status"] == status_filter
        ]

    st.caption(f"{len(filtered)} executive profiles found.")

    display_columns = [
        "id",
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

    # ======================================
    # PROFILE VIEWER
    # ======================================

    st.divider()
    st.subheader("INDIVIDUAL EXECUTIVE PROFILES")

    executive_options = {
        f'{row["full_name"]} — ID {row["id"]}': row["id"]
        for _, row in df.iterrows()
    }

    selected_label = st.selectbox(
        "Select Executive",
        list(executive_options.keys()),
        key="profile_viewer"
    )

    selected_id = executive_options[selected_label]

    profile = get_executive(selected_id)

    if profile:

        with st.container(border=True):

            st.markdown(f"## {profile['full_name']}")

            st.caption(
                f"{profile['current_title'] or 'Title not provided'} | "
                f"{profile['organization_name'] or 'Organization not linked'}"
            )

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Experience",
                f"{profile['years_experience']} years"
            )

            col2.metric(
                "Leadership Score",
                f"{profile['leadership_score']}/100"
            )

            col3.metric(
                "Research Status",
                profile["research_status"]
            )

            st.markdown("**Industry**")
            st.write(profile["industry"] or "Not provided")

            st.markdown("**Leadership Scope**")
            st.write(profile["leadership_scope"] or "Not provided")

            st.markdown("**Major Achievement**")
            st.write(profile["key_achievement"] or "Not provided")

            st.markdown("**Measurable Impact**")
            st.write(profile["measurable_impact"] or "Not provided")

            st.markdown("**Expertise**")
            st.write(profile["expertise"] or "Not provided")

            st.markdown("**Geographic Experience**")
            st.write(profile["geographic_experience"] or "Not provided")

            st.markdown("**Research Notes**")
            st.write(profile["research_notes"] or "No research notes.")

            if profile["evidence_source"]:
                st.markdown(
                    f"[Open Primary Evidence Source]({profile['evidence_source']})"
                )

    # ======================================
    # EDIT EXECUTIVE PROFILE
    # ======================================

    st.divider()
    st.subheader("EDIT EXECUTIVE PROFILE")

    with st.expander("OPEN PROFILE EDITOR"):

        with st.form("edit_executive_form"):

            edit_name = st.text_input(
                "Full Name",
                value=profile["full_name"] or ""
            )

            edit_title = st.text_input(
                "Current Job Title",
                value=profile["current_title"] or ""
            )

            edit_industry = st.text_input(
                "Industry",
                value=profile["industry"] or ""
            )

            current_org = profile["organization_name"]

            org_index = (
                organization_options.index(current_org)
                if current_org in organization_options else 0
            )

            edit_org = st.selectbox(
                "Organization",
                organization_options,
                index=org_index
            )

            edit_experience = st.number_input(
                "Years of Experience",
                min_value=0,
                max_value=70,
                value=int(profile["years_experience"] or 0)
            )

            edit_scope = st.text_area(
                "Leadership Scope",
                value=profile["leadership_scope"] or ""
            )

            edit_achievement = st.text_area(
                "Major Achievement",
                value=profile["key_achievement"] or ""
            )

            edit_impact = st.text_area(
                "Measurable Impact",
                value=profile["measurable_impact"] or ""
            )

            edit_expertise = st.text_area(
                "Expertise",
                value=profile["expertise"] or ""
            )

            edit_geography = st.text_input(
                "Geographic Experience",
                value=profile["geographic_experience"] or ""
            )

            edit_score = st.slider(
                "Leadership Evidence Score",
                0, 100,
                int(profile["leadership_score"] or 0)
            )

            edit_status = st.selectbox(
                "Research Status",
                STATUSES,
                index=(
                    STATUSES.index(profile["research_status"])
                    if profile["research_status"] in STATUSES else 0
                )
            )

            edit_source = st.text_input(
                "Primary Evidence URL",
                value=profile["evidence_source"] or ""
            )

            edit_notes = st.text_area(
                "Research Notes",
                value=profile["research_notes"] or ""
            )

            update_button = st.form_submit_button(
                "UPDATE EXECUTIVE PROFILE",
                use_container_width=True
            )

            if update_button:

                if not edit_name.strip():
                    st.error("Name cannot be empty.")

                elif not valid_url(edit_source.strip()):
                    st.error("Enter a valid HTTP or HTTPS URL.")

                else:

                    selected_org = (
                        None if edit_org == "Not linked"
                        else edit_org
                    )

                    update_data = executive_data_tuple(
                        edit_name,
                        edit_title,
                        selected_org,
                        edit_industry,
                        edit_experience,
                        edit_scope,
                        edit_achievement,
                        edit_impact,
                        edit_expertise,
                        edit_geography,
                        edit_score,
                        edit_source,
                        edit_status,
                        edit_notes
                    )

                    if update_executive(selected_id, update_data):
                        st.success("Executive profile updated!")
                        st.rerun()
                    else:
                        st.error("Profile update failed.")

    # ======================================
    # EVIDENCE MANAGEMENT
    # ======================================

    st.divider()
    st.subheader("EXECUTIVE EVIDENCE INTELLIGENCE")

    st.caption(
        "Maintain multiple research sources for each executive. "
        "Verification status records researcher assessment, not automatic proof."
    )

    evidence_records = get_evidence(selected_id)

    with st.expander("＋ ADD EVIDENCE RECORD"):

        with st.form("add_evidence_form"):

            evidence_title = st.text_input("Evidence Title *")

            evidence_url = st.text_input("Evidence URL")

            evidence_type = st.selectbox(
                "Evidence Type",
                [
                    "Official Organization Source",
                    "Annual Report",
                    "Interview",
                    "News Article",
                    "Research Publication",
                    "Professional Profile",
                    "Other"
                ]
            )

            evidence_summary = st.text_area(
                "Evidence Summary",
                placeholder="What does this source establish?"
            )

            reliability_score = st.slider(
                "Researcher-assessed Source Reliability",
                0, 100, 50
            )

            verification_status = st.selectbox(
                "Verification Status",
                ["Unverified", "Under review", "Verified"]
            )

            evidence_submitted = st.form_submit_button(
                "SAVE EVIDENCE",
                use_container_width=True
            )

            if evidence_submitted:

                if not evidence_title.strip():
                    st.error("Evidence title is required.")

                elif not valid_url(evidence_url.strip()):
                    st.error("Enter a valid HTTP or HTTPS URL.")

                else:

                    evidence_data = (
                        selected_id,
                        evidence_title.strip(),
                        evidence_url.strip(),
                        evidence_type,
                        evidence_summary.strip(),
                        reliability_score,
                        verification_status
                    )

                    if add_evidence(evidence_data):
                        st.success("Evidence record saved!")
                        st.rerun()
                    else:
                        st.error("Could not save evidence.")

    evidence_records = get_evidence(selected_id)

    st.markdown("### EVIDENCE REGISTER")

    if evidence_records:

        evidence_df = pd.DataFrame(
            [dict(record) for record in evidence_records]
        )

        st.dataframe(
            evidence_df[
                [
                    "id",
                    "evidence_title",
                    "evidence_type",
                    "reliability_score",
                    "verification_status"
                ]
            ],
            use_container_width=True,
            hide_index=True
        )

        for record in evidence_records:

            with st.expander(record["evidence_title"]):

                st.write("Type:", record["evidence_type"])
                st.write("Summary:", record["evidence_summary"])
                st.write("Reliability:", record["reliability_score"], "/100")
                st.write("Verification:", record["verification_status"])

                if record["evidence_url"]:
                    st.markdown(
                        f"[Open Source]({record['evidence_url']})"
                    )

        evidence_delete_options = {
            f'{record["evidence_title"]} — ID {record["id"]}':
            record["id"]
            for record in evidence_records
        }

        with st.expander("REMOVE EVIDENCE RECORD"):

            selected_evidence = st.selectbox(
                "Select evidence",
                list(evidence_delete_options.keys()),
                key="delete_evidence_select"
            )

            confirm_evidence_delete = st.checkbox(
                "Confirm evidence deletion",
                key="confirm_evidence_delete"
            )

            if st.button("DELETE EVIDENCE RECORD"):

                if confirm_evidence_delete:

                    if delete_evidence(
                        evidence_delete_options[selected_evidence]
                    ):
                        st.success("Evidence deleted.")
                        st.rerun()

                else:
                    st.warning("Please confirm deletion first.")

    else:
        st.info("No evidence records have been added for this executive.")

    # ======================================
    # ANALYTICS
    # ======================================

    st.divider()
    st.subheader("EXECUTIVE INTELLIGENCE ANALYTICS")

    analytics_df = pd.DataFrame([dict(e) for e in filtered])

    if not analytics_df.empty:

        chart1, chart2 = st.columns(2)

        with chart1:

            score_chart = px.bar(
                analytics_df,
                x="full_name",
                y="leadership_score",
                color="leadership_score",
                title="Leadership Evidence Scores",
                color_continuous_scale="Viridis"
            )

            st.plotly_chart(
                score_chart,
                use_container_width=True
            )

        with chart2:

            status_chart = px.pie(
                analytics_df,
                names="research_status",
                title="Research Verification Distribution",
                hole=0.55
            )

            st.plotly_chart(
                status_chart,
                use_container_width=True
            )

    else:
        st.info("No profiles match the selected filters.")

    # ======================================
    # EXPORT
    # ======================================

    st.divider()
    st.subheader("EXPORT EXECUTIVE INTELLIGENCE")

    csv = filtered.to_csv(index=False).encode("utf-8")

    st.download_button(
        "DOWNLOAD EXECUTIVE DIRECTORY CSV",
        data=csv,
        file_name="executive_directory.csv",
        mime="text/csv"
    )

    # ======================================
    # SAFE PROFILE DELETION
    # ======================================

    st.divider()
    st.subheader("PROFILE MANAGEMENT")

    with st.expander("DELETE EXECUTIVE PROFILE"):

        delete_confirmation = st.checkbox(
            f"I understand that deleting {profile['full_name']} "
            "will also delete their evidence records.",
            key="confirm_profile_delete"
        )

        if st.button(
            "DELETE SELECTED EXECUTIVE",
            type="primary"
        ):

            if delete_confirmation:

                if delete_executive(selected_id):
                    st.success("Executive profile deleted.")
                    st.rerun()

                else:
                    st.error("Could not delete the profile.")

            else:
                st.warning("Please confirm before deleting.")
