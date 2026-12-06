# Book Recommendation System

A book recommender system built with Python and Streamlit. It combines a **popularity-based** recommender (top-rated books) with an **item-based collaborative filtering** recommender that suggests five books similar to a book you select.

🔗 **[Live Demo](https://book-verse.streamlit.app/)**

## 🚀 Features

- **Popular Books:** Shows the top 50 highest-rated books among books with a large number of ratings.
- **Book Selection:** Pick a book from the dataset to get recommendations.
- **Similar Book Recommendations:** Recommends the five most similar books using collaborative filtering.
- **Book Covers:** Displays cover images, titles, and authors for the recommended books.
- **Fast Recommendations:** Uses a precomputed similarity matrix for quick results.
- **Interactive Web App:** Simple, user-friendly interface built with Streamlit.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Pickle

## 📊 Dataset

This project uses the **Book-Crossing dataset**, which has three files:

| File | Description |
| --- | --- |
| `Books.csv` | Book details (ISBN, title, author, year of publication, cover image URLs) |
| `Users.csv` | User details |
| `Ratings.csv` | User ratings for books (1,149,780 ratings) |

## ⚙️ How It Works

### 1. Popularity-Based Recommender

1. Merge the ratings with book details.
2. Calculate the number of ratings and the average rating for each book.
3. Keep only books with **more than 250 ratings**.
4. Sort by average rating and select the **top 50 books**.

### 2. Collaborative Filtering Recommender (Item-Based)

1. Keep only **active users** who have given more than 200 ratings.
2. Keep only **popular books** that have at least 50 ratings from those users. This reduces sparsity in the data.
3. Build a pivot table with books as rows and users as columns, with ratings as values (missing values filled with 0).
4. Calculate **cosine similarity** between all books.
5. For a selected book, return the **five most similar books**.

## 📂 Project Structure

```text
book-recommender/
│
├── app.py                  # Streamlit application (home page)
├── pages/
│   ├── 1_Top_50_Books.py                  # Top 50 popular books
│   └── 2_Book_Recommender_System.py       # Book recommendations
├── models/
│   ├── books.pkl           # Book details
│   ├── popular.pkl         # Top 50 popular books
│   ├── piv_tab.pkl         # Book-user rating pivot table
│   └── similarity.pkl      # Precomputed similarity matrix
├── requirements.txt        # Project dependencies
├── .gitignore              # Files excluded from Git
└── README.md               # Project documentation
```

## 📥 Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/CodeByAzeem/book-recommender.git
```

### 2. Navigate to the Project Directory

```bash
cd book-recommender
```

### 3. Create a Virtual Environment (Optional)

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

Activate it on macOS/Linux:

```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## 👨‍💻 Author

**Azeem Ahmad**

- GitHub: [CodeByAzeem](https://github.com/CodeByAzeem)
- LinkedIn: [azeemahmad2312](https://www.linkedin.com/in/azeemahmad2312/)

## 📄 License

This project is intended for educational and portfolio purposes. Please review the licenses and terms of use for the Book-Crossing dataset before redistributing it.
