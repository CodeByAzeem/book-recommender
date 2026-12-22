# Book Recommender

Book Recommender is a simple web app for discovering books that might interest you. It is built with Python and Streamlit, and it offers two main experiences:

- A ranked list of popular books
- Personalized-style recommendations based on a book you already like

**Live app:** [book-verse.streamlit.app](https://book-verse.streamlit.app/)

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat&logo=streamlit&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat&logo=pandas&logoColor=white)

## Tech Stack

- **Python** for data processing and application logic
- **Streamlit** for the web interface and navigation
- **Pandas** and **NumPy** for data preparation
- **Scikit-learn** for cosine similarity
- **Pickle** for loading precomputed model files

## What You Can Do

- Browse the Top 50 books in a clean, card-style layout.
- View each book's cover, author, average rating, and number of ratings.
- Choose a book from the dropdown and get four related recommendations.
- Explore the app without installing a database or training a model at runtime.

## How Recommendations Work

The recommender uses item-based collaborative filtering:

1. It keeps users who have rated more than 200 books.
2. It removes books that received fewer than 50 ratings.
3. It creates a pivot table where rows are books and columns are users.
4. It calculates cosine similarity between books.
5. It returns the four books closest to the selected title.

The Top 50 view uses a separate popularity calculation. It considers books with more than 250 ratings and ranks them by average rating.

## Project Structure

```text
book-recommender/
├── app.py                                  # Streamlit entry point
├── pages/
│   ├── 1_Top_50_Books.py                  # Popular books page
│   └── 2_Book_Recommender_System.py       # Recommendation page
├── data/
│   ├── Books.csv
│   ├── Users.csv
│   └── Ratings.csv
├── models/
│   ├── books.pkl                          # Book metadata
│   ├── piv_tab.pkl                        # Book-user pivot table
│   ├── popular.pkl                        # Top 50 results
│   └── similarity.pkl                     # Cosine similarity matrix
├── src/
│   └── book-recommender.ipynb             # Data preparation and model-building notebook
├── requirements.txt
└── README.md
```

## Dataset

This project uses the [Book-Crossing dataset](https://www2.informatik.uni-freiburg.de/~cziegler/BX/), a collection of book titles, user profiles, and explicit ratings.

| Data file | What it contains |
| --- | --- |
| `Books.csv` | ISBN, title, author, publisher, publication year, and cover image URLs |
| `Users.csv` | User IDs, locations, and ages |
| `Ratings.csv` | User ratings for books |

## Run It Locally

### Prerequisites

- Python 3.9 or newer
- `pip`

### 1. Clone the repository

```bash
git clone https://github.com/CodeByAzeem/book-recommender.git
cd book-recommender
```

### 2. Create a virtual environment

**Windows:**

```powershell
python -m venv .venv
.venv\Scripts\activate
```

**macOS or Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 4. Start the app

Run this command from the project root:

```bash
streamlit run app.py
```

Streamlit will print a local address, usually `http://localhost:8501`. Open it in your browser to use the app.

## Using the App

1. Open the app.
2. Use the sidebar to move between **Top 50 Books** and **Recommend**.
3. On the recommendation page, select a book you like.
4. Click **Recommend Books**.
5. Review the four suggested books.

## Author

**Azeem Ahmad**

- GitHub: [CodeByAzeem](https://github.com/CodeByAzeem)
- LinkedIn: [azeemahmad2312](https://www.linkedin.com/in/azeemahmad2312/)
