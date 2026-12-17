import pandas as pd
import streamlit as st

# Page settings (this must be the first Streamlit command)
st.set_page_config(page_title="Software Projects Dashboard", layout="wide")

# Small style changes: title size, sidebar colour and intro note.
# Text colours are set next to light backgrounds so they stay readable in dark mode.
st.markdown(
    """
    <style>
    h1 {
        font-size: 1.8rem !important;
        border-bottom: 3px solid #FF4E2B;
    }
    [data-testid="stSidebar"] {
        background-color: #FFE7E3;
    }
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] label p {
        color: #2B2B2B;
    }
    .intro {
        background-color: #F9E5FF;
        color: #2B2B2B;
        padding: 0.7rem 1rem;
        border-left: 4px solid #FF4E2B;
        margin-bottom: 1.2rem;
        max-width: 720px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# Title and short description
st.title("Software Projects Dashboard")
st.markdown(
    '<div class="intro">An overview of five major open-source software projects: '
    "their main language, type and development status. "
    "Use the sidebar to filter by language.</div>",
    unsafe_allow_html=True,
)

# Project data
data = {
    "Project Name": ["Linux Kernel", "Django", "React", "Kubernetes", "TensorFlow"],
    "Main Language": ["C", "Python", "JavaScript", "Go", "C++"],
    "Project Type": [
        "Operating system kernel",
        "Web framework",
        "User interface library",
        "Container orchestration",
        "Machine learning framework",
    ],
    "Development Status": ["Active", "Active", "Active", "Active", "Active"],
}
projects = pd.DataFrame(data)

# Sidebar filter
st.sidebar.header("Filter projects")
languages = ["All"] + sorted(projects["Main Language"].unique().tolist())
selected_language = st.sidebar.selectbox("Main Language", languages)

# Keep every row for "All", otherwise only the matching language
if selected_language == "All":
    filtered_projects = projects
else:
    filtered_projects = projects[projects["Main Language"] == selected_language]

# Results
st.write(f"Showing {len(filtered_projects)} of {len(projects)} projects")
st.dataframe(filtered_projects, hide_index=True)
