import streamlit as st
import pandas as pd
import altair as alt

st.set_page_config(page_title="James Qu | Interactive Resume", page_icon="📄", layout="wide")

# -----------------------
# Data (from your resume)
# -----------------------
PROFILE = {
    "name": "Zhuoyi (James) Qu",
    "headline": "Aspiring Management Consultant | Data-driven decision making",
    "phone": "+1 437-684-8663",
    "email": "james.qu@rotman.utoronto.ca",
    "linkedin": "www.linkedin.com/in/jamesqu226",
    "summary": (
        "Aspiring Management Consultant with expertise in leveraging data to deliver actionable business recommendations. "
        "Spearheaded delivery of the 2024 Mercer Total Remuneration Survey Report by validating and analyzing 200,000 records."
    ),
}

skills_df = pd.DataFrame(
    [
        {"Category": "Programming", "Skill": "Python"},
        {"Category": "Programming", "Skill": "R"},
        {"Category": "Programming", "Skill": "SQL"},
        {"Category": "Tools", "Skill": "Excel"},
        {"Category": "Tools", "Skill": "RStudio"},
        {"Category": "Tools", "Skill": "PyCharm"},
        {"Category": "Tools", "Skill": "MySQL"},
        {"Category": "Core Competencies", "Skill": "Stakeholder Management"},
        {"Category": "Core Competencies", "Skill": "Cross-functional Collaboration"},
        {"Category": "Core Competencies", "Skill": "Data Storytelling"},
        {"Category": "Core Competencies", "Skill": "Getting Buy-In"},
    ]
)

education_df = pd.DataFrame(
    [
        {
            "Program": "Master of Management Analytics (Candidate)",
            "School": "Rotman School of Management, University of Toronto",
            "Location": "Toronto, ON",
            "Year": "2026",
            "Highlights": "Member, Rotman Management Consulting Association (2025–2026)",
        },
        {
            "Program": "Honors BSc (Mathematics and Statistical Science)",
            "School": "University of Toronto",
            "Location": "Toronto, ON",
            "Year": "2025",
            "Highlights": "GPA 3.8/4.0; Dean’s List (2023–2025); FRM Level 1 passed (2024)",
        },
    ]
)

experience_df = pd.DataFrame(
    [
        {
            "Role": "Statistical Research Analyst",
            "Company": "Center for Industrial Relations and HR (University of Toronto)",
            "Location": "Toronto, ON",
            "Start": "2024-09",
            "End": "2025-04",
            "Impact": "Delivered data-driven recommendations to optimize graduate job offer rates; identified 40+ predictors; presented to executive leadership.",
            "Methods": "Excel, RStudio, random forest, lasso",
        },
        {
            "Role": "Business Analyst Intern",
            "Company": "Mercer",
            "Location": "Shanghai, China",
            "Start": "2024-05",
            "End": "2024-08",
            "Impact": "Ensured on-time delivery of Mercer Total Remuneration Survey; validated/analyzed 200,000 records; resolved anomalies across 150,000+ employees.",
            "Methods": "Excel Macros, data QA, client comms",
        },
    ]
)

projects_df = pd.DataFrame(
    [
        {
            "Project": "Predicting Alzheimer’s Disease Incidence (US Population)",
            "When": "Sep 2024 – Dec 2024",
            "Stack": "R, DA/SVM/RF; ROC-AUC validation",
            "Outcome": "Selected best predictors from 30+ variables; final RF achieved ~92% accuracy.",
        },
        {
            "Project": "Survival Analysis on Telco Customer Churn",
            "When": "Sep 2024 – Dec 2024",
            "Stack": "R; KM, log-rank, AFT, Cox PH (stratified)",
            "Outcome": "Actionable churn timing insights; model selection via LRT + residual analysis.",
        },
    ]
)

leadership_df = pd.DataFrame(
    [
        {
            "Activity": "University of Toronto Chinese Volunteer Association",
            "When": "2022–2023",
            "Impact": "Hosted fundraising event delivering $2000 to children in poverty in China.",
        },
        {
            "Activity": "Social Chair Leader, New College House Committee",
            "When": "2021–2022",
            "Impact": "Led 6+ events for 40 students; top-3 ranking among 15 house committees.",
        },
    ]
)

# -----------------------
# Sidebar controls (interactive widgets)
# -----------------------
st.sidebar.title("Controls")

section = st.sidebar.selectbox(
    "Navigate",
    ["Overview", "Skills", "Experience", "Projects", "Education", "Leadership"],
)

show_contact = st.sidebar.checkbox("Show contact details", value=True)

detail = st.sidebar.slider(
    "Detail level",
    min_value=1,
    max_value=3,
    value=2,
    help="1 = compact, 3 = very detailed bullets",
)

skill_categories = sorted(skills_df["Category"].unique().tolist())
selected_categories = st.sidebar.multiselect(
    "Filter skills by category",
    options=skill_categories,
    default=skill_categories,
)

# A small interactive "skill confidence" control for the chart
st.sidebar.markdown("---")
st.sidebar.caption("Skills chart settings")
base_proficiency = st.sidebar.slider("Base proficiency (for visualization)", 1, 10, 7)

# -----------------------
# Header
# -----------------------
left, right = st.columns([3, 2])
with left:
    st.title(f"{PROFILE['name']}")
    st.write(f"**{PROFILE['headline']}**")
    st.write(PROFILE["summary"])
with right:
    if show_contact:
        st.markdown("### Contact")
        st.write(f"📞 {PROFILE['phone']}")
        st.write(f"✉️ {PROFILE['email']}")
        st.write(f"🔗 {PROFILE['linkedin']}")

st.markdown("---")

# -----------------------
# Helpers
# -----------------------
def bullets(text: str, level: int) -> str:
    """Turn a semicolon-separated string into bullets; truncates based on detail level."""
    parts = [p.strip() for p in text.split(";") if p.strip()]
    if level == 1:
        parts = parts[:1]
    elif level == 2:
        parts = parts[:2]
    return "\n".join([f"- {p}" for p in parts])

# -----------------------
# Pages
# -----------------------
if section == "Overview":
    st.subheader("What I do")
    st.markdown(
        """
- Turn messy data into decisions executives can act on  
- Combine statistical rigor with clear stakeholder communication  
- Strong bias toward shipping deliverables on time
"""
    )
    st.subheader("Quick highlights")
    st.metric("Mercer survey records validated/analyzed", "200,000")
    st.metric("Employees covered in client data fixes", "150,000+")
    st.metric("Bootcamp participants analyzed", "140+")

elif section == "Skills":
    st.subheader("Skills")
    filtered_skills = skills_df[skills_df["Category"].isin(selected_categories)].copy()
    st.dataframe(filtered_skills, use_container_width=True)

    st.subheader("Skills proficiency (visual)")
    # Create a simple proficiency model for visualization:
    # programming slightly higher, tools medium, competencies medium-high
    category_boost = {
        "Programming": 1,
        "Tools": 0,
        "Core Competencies": 1,
    }
    chart_df = (
        filtered_skills.assign(
            Proficiency=lambda d: d["Category"].map(category_boost).fillna(0) + base_proficiency
        )
        .assign(Proficiency=lambda d: d["Proficiency"].clip(1, 10))
        .groupby(["Category", "Skill"], as_index=False)["Proficiency"]
        .mean()
    )

    chart = (
        alt.Chart(chart_df)
        .mark_bar()
        .encode(
            x=alt.X("Proficiency:Q", scale=alt.Scale(domain=[0, 10])),
            y=alt.Y("Skill:N", sort="-x"),
            tooltip=["Category", "Skill", "Proficiency"],
        )
        .properties(height=380)
    )
    st.altair_chart(chart, use_container_width=True)

elif section == "Experience":
    st.subheader("Professional Experience")
    # Table view
    st.dataframe(
        experience_df[["Role", "Company", "Location", "Start", "End", "Methods"]],
        use_container_width=True,
    )

    # Detail cards
    for _, row in experience_df.iterrows():
        with st.expander(f"{row['Role']} — {row['Company']} ({row['Start']} to {row['End']})", expanded=False):
            st.markdown("**Impact**")
            st.markdown(bullets(row["Impact"], detail))
            st.markdown("**Methods**")
            st.markdown(f"- {row['Methods']}")

    st.subheader("Experience timeline")
    # Convert YYYY-MM to datetime for chart
    tl = experience_df.copy()
    tl["StartDate"] = pd.to_datetime(tl["Start"] + "-01")
    tl["EndDate"] = pd.to_datetime(tl["End"] + "-01")
    tl["Label"] = tl["Role"] + " @ " + tl["Company"]

    timeline = (
        alt.Chart(tl)
        .mark_bar()
        .encode(
            y=alt.Y("Label:N", sort="-x"),
            x=alt.X("StartDate:T", title=""),
            x2="EndDate:T",
            tooltip=["Role", "Company", "Location", "Start", "End"],
        )
        .properties(height=180)
    )
    st.altair_chart(timeline, use_container_width=True)

elif section == "Projects":
    st.subheader("Technical Projects")
    st.dataframe(projects_df, use_container_width=True)

    st.subheader("Project focus selector")
    chosen = st.selectbox("Pick a project to expand", projects_df["Project"].tolist())
    row = projects_df[projects_df["Project"] == chosen].iloc[0]
    st.markdown(f"**When:** {row['When']}")
    st.markdown(f"**Stack:** {row['Stack']}")
    st.markdown(f"**Outcome:** {row['Outcome']}")

elif section == "Education":
    st.subheader("Education")
    st.dataframe(education_df, use_container_width=True)

    st.subheader("What I’m optimizing for")
    st.markdown(
        """
- Consulting-style problem framing + analytics execution  
- Clear storytelling: so models become decisions  
- Practical business impact
"""
    )

elif section == "Leadership":
    st.subheader("Community Leadership & Interests")
    st.dataframe(leadership_df, use_container_width=True)
    st.markdown("**Interests:** Reading business memoirs, fitness, basketball, coffee brewing.")