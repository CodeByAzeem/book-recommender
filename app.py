import streamlit as st

st.set_page_config(
    page_title="Book Recommender",
    page_icon="📚",
    layout="wide"
)

st.markdown("""
<style>
[data-testid="stSidebar"] {
    background-color: #111827;
}

[data-testid="stSidebar"] * {
    color: #f9fafb;
}

[data-testid="stSidebarNav"] a {
    border-radius: 8px;
    margin: 4px 8px;
    padding: 10px;
}

[data-testid="stSidebarNav"] a:hover {
    background-color: #374151;
}

[data-testid="stSidebarNav"] a[aria-current="page"] {
    background-color: #374151;
    font-weight: 600;
}
</style>
""", unsafe_allow_html=True)

top50 = st.Page(
    "pages/1_Top_50_Books.py",
    title="Top 50 Books",
    icon="🏆",
    default=True
)

recommender = st.Page(
    "pages/2_Book_Recommender_System.py",
    title="Recommend",
    icon="📚"
)

pg = st.navigation([top50, recommender])
pg.run()