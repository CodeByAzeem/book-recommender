import streamlit as st
import pickle
import pandas as pd

st.markdown("""
<style>
[data-testid="stSidebar"] {
    background: #111827;
}
[data-testid="stSidebar"] * {
    color: #f9fafb;
}
[data-testid="stSidebarNav"] a {
    border-radius: 8px;
    padding: 10px;
}
[data-testid="stSidebarNav"] a:hover,
[data-testid="stSidebarNav"] a[aria-current="page"] {
    background: #374151;
}
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load_books():
    with open("./models/popular.pkl", "rb") as f:
        return pickle.load(f)

popular_books = load_books().reset_index(drop=True)

st.title("🏆 Top 50 Books")
st.caption("Explore popular books and their ratings.")
st.divider()

columns = st.columns(5)

for index, (_, book) in enumerate(popular_books.iterrows()):
    with columns[index % 5]:

        poster_url = book["Image-URL-M"]

        st.markdown(
            f"""
            <div style="height:300px; display:flex;
                        justify-content:center; align-items:center;
                        margin-bottom:15px;">
                <img src="{poster_url}"
                    style="width:100%; height:300px;
                            object-fit:contain;">
            </div>
            """,
            unsafe_allow_html=True
        )

        title = book["Book-Title"]
        author = book["Book-Author"]
        rating = book["Avg-Rating"]
        votes = book["Num-Rating"]

        st.markdown(
            f"<div style='height:40px; font-size:14px; "
            f"overflow-wrap:anywhere; overflow:hidden; margin-bottom:10px;'>"
            f"<b>{index + 1}. {title}</b></div>",
            unsafe_allow_html=True
        )

        st.markdown(
            f"<p style='font-size:13px; margin:2px 0; "
            f"height:35px; overflow:hidden;'>By {author}</p>",
            unsafe_allow_html=True
        )

        st.markdown(
            f"<p style='font-size:13px; margin:0px 0;'>"
            f"⭐ Rating: {float(rating):.2f}</p>",
            unsafe_allow_html=True
        )

        st.markdown(
            f"<p style='font-size:13px; margin:0px 0 25px 0;'>"
            f"🗳️ Votes: {int(votes):,}</p>",
            unsafe_allow_html=True
        )

st.divider()
st.caption("Built with Python, Pandas and Streamlit.")