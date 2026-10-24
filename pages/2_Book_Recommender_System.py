import streamlit as st
import pickle
import pandas as pd
import numpy as np

@st.cache_resource
def load_data():
    with open("models/books.pkl", "rb") as f:
        books = pickle.load(f)

    with open("models/similarity.pkl", "rb") as f:
        similarity = pickle.load(f)

    with open("models/piv_tab.pkl", "rb") as f:
        piv_tab = pickle.load(f)

    books = books.reset_index(drop=True)

    return books, similarity, piv_tab

books, similarity, piv_tab = load_data()

def recommend(book_name):
    index = np.where(piv_tab.index == book_name)[0][0]
    similar_items = sorted(list(enumerate(similarity[index])), key=lambda x: x[1], reverse=True)[1:5]

    data = []

    for i in similar_items:
        item = []
        temp_df = books[books['Book-Title'] == piv_tab.index[i[0]]]
        item.extend(list(temp_df.drop_duplicates('Book-Title')['Book-Title'].values))
        item.extend(list(temp_df.drop_duplicates('Book-Title')['Book-Author'].values))
        item.extend(list(temp_df.drop_duplicates('Book-Title')['Image-URL-L'].values))

        data.append(item)

    return data

st.title("📚 Book Recommender System")
st.caption("Discover your next favorite book based on your interests.")

st.divider()

book_list = piv_tab.index.tolist()

selected_book = st.selectbox(
    "Choose a book you like",
    book_list
)

if st.button("🔍 Recommend Books", type="primary"):

    recommendations = recommend(selected_book)
    
    st.subheader("✨ Books You Might Enjoy")

    cols = st.columns(4)

    for number, item in enumerate(recommendations):
        title = item[0]
        author = item[1]
        image = item[2]

        with cols[number]:
            st.image(image, use_container_width=True, width=180)
            st.write(f"**{title}**")
            st.caption(f"By {author}")

st.divider()
st.caption("Built with Python, Pandas and Streamlit.")