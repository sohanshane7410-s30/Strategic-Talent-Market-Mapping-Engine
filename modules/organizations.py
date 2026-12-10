
import streamlit as st
import pandas as pd
import plotly.express as px

from database import add_organization, get_organizations


def organization_page():

    st.markdown("""
    <div style="padding:20px 0 12px 0;">
        <div style="color:#67e8f9;letter-spacing:3px;
                    font-size:11px;font-weight:800;">
            TALENT NEXUS / MODULE 01
        </div>
        <h1 style="font-size:32px;">
            Organization Intelligence
        </h1>
        <p style="color:#a5b4d8;">
            Build and analyze your strategic education-sector
            organization intelligence database.
        </p>
    </div>
    """, unsafe_allow_html=True)

    # LOAD DATABASE

    organizations = get_organizations()

    columns = [
        "ID", "Organization", "Industry", "Headquarters",
        "Website", "Type", "Employees", "Market",
        "Relevance", "Status", "Source", "Notes", "Created"
    ]

    df = pd.DataFrame(organizations, columns=columns)

    # TOP METRICS

    total = len(df)

    verified = (
        len(df[df["Status"] == "Verified"])
        if total else 0
    )

    average_relevance = (
        round(df["Relevance"].mean(), 1)
        if total else 0
    )

    c1, c2, c3 = st.columns(3)

    metrics = [
        (c1, "TOTAL ORGANIZATIONS", total),
        (c2, "VERIFIED RECORDS", verified),
        (c3, "AVERAGE RELEVANCE", f"{average_relevance}/100")
    ]

    for col, label, value in metrics:
        with col:
            st.markdown(f"""
            <div class="glass-card">
                <div class="card-label">{label}</div>
                <div class="card-value">{value}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("---")

    # REGISTRATION FORM

    st.markdown(
        '<div class="section-heading">✦ REGISTER AN ORGANIZATION</div>',
        unsafe_allow_html=True
    )

    with st.expander("＋ Add New Organization", expanded=True):

        with st.form("organization_form", clear_on_submit=True):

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
                    "Strategic Relevance Score",
                    min_value=0,
                    max_value=100,
                    value=50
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

            notes = st.text_area(
                "Research Notes",
                placeholder="Record important organizational findings..."
            )

            submitted = st.form_submit_button(
                "SAVE ORGANIZATION",
                use_container_width=True
            )

            if submitted:

                if not name.strip():
                    st.error("Organization name is required.")

                elif website and not website.startswith(("https://", "http://")):
                    st.error("Enter a valid website URL beginning with http:// or https://.")

                elif source and not source.startswith(("https://", "http://")):
                    st.error("Enter a valid research source URL.")

                else:

                    data = (
                        name.strip(),
                        industry,
                        headquarters.strip(),
                        website.strip(),
                        organization_type,
                        employee_range,
                        geographic_market,
                        relevance,
                        status,
                        source.strip(),
                        notes.strip()
                    )

                    if add_organization(data):
                        st.success(
                            f"{name} successfully added to the intelligence database!"
                        )
                        st.rerun()

                    else:
                        st.warning(
                            "This organization already exists in the database."
                        )

    st.markdown("---")

    # ORGANIZATION DATABASE

    st.markdown(
        '<div class="section-heading">◈ ORGANIZATION DATABASE</div>',
        unsafe_allow_html=True
    )

    if df.empty:

        st.info(
            "Your database is empty. Register your first organization above."
        )

        return

    search = st.text_input(
        "🔎 Search organizations",
        placeholder="Search by organization name or headquarters..."
    )

    col1, col2 = st.columns(2)

    with col1:
        industry_filter = st.selectbox(
            "Filter by Industry",
            ["All"] + sorted(df["Industry"].dropna().unique().tolist())
        )

    with col2:
        status_filter = st.selectbox(
            "Filter by Research Status",
            ["All"] + sorted(df["Status"].dropna().unique().tolist())
        )

    filtered = df.copy()

    if search:
        filtered = filtered[
            filtered["Organization"].str.contains(
                search, case=False, na=False
            )
            | filtered["Headquarters"].str.contains(
                search, case=False, na=False
            )
        ]

    if industry_filter != "All":
        filtered = filtered[
            filtered["Industry"] == industry_filter
        ]

    if status_filter != "All":
        filtered = filtered[
            filtered["Status"] == status_filter
        ]

    st.caption(f"Displaying {len(filtered)} of {total} organizations")

    st.dataframe(
        filtered,
        use_container_width=True,
        hide_index=True
    )

    # ANALYTICS

    st.markdown("---")

    st.markdown(
        '<div class="section-heading">◈ MARKET INTELLIGENCE ANALYTICS</div>',
        unsafe_allow_html=True
    )

    chart1, chart2 = st.columns(2)

    with chart1:

        industry_data = (
            df.groupby("Industry")
            .size()
            .reset_index(name="Organizations")
        )

        fig = px.bar(
            industry_data,
            x="Industry",
            y="Organizations",
            title="Organization Distribution by Industry",
            color="Organizations",
            color_continuous_scale=["#6366f1", "#22d3ee"]
        )

        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_color="#e5e7eb"
        )

        st.plotly_chart(fig, use_container_width=True)

    with chart2:

        status_data = (
            df.groupby("Status")
            .size()
            .reset_index(name="Organizations")
        )

        fig = px.pie(
            status_data,
            names="Status",
            values="Organizations",
            title="Research Verification Status",
            hole=0.55,
            color_discrete_sequence=[
                "#a78bfa", "#22d3ee", "#6366f1"
            ]
        )

        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)",
            font_color="#e5e7eb"
        )

        st.plotly_chart(fig, use_container_width=True)

    # STRATEGIC PRIORITY

    st.markdown(
        '<div class="section-heading">✦ STRATEGIC PRIORITY ORGANIZATIONS</div>',
        unsafe_allow_html=True
    )

    priority = df.sort_values(
        by="Relevance",
        ascending=False
    ).head(5)

    st.dataframe(
        priority[
            ["Organization", "Industry", "Relevance", "Status"]
        ],
        use_container_width=True,
        hide_index=True
    )

    # EXPORT

    st.markdown("---")

    csv = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "⬇ DOWNLOAD ORGANIZATION DATABASE",
        data=csv,
        file_name="organization_intelligence.csv",
        mime="text/csv",
        use_container_width=True
    )

    st.caption(
        "TALENT NEXUS · ORGANIZATION INTELLIGENCE SYSTEM"
    )
