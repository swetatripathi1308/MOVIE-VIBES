# 🎬 Movie Vibes – Movie Recommendation System

## 📌 About
Movie Vibes is a content-based movie recommendation system built using Python and Streamlit. It recommends five similar movies based on the user's selected movie using Cosine Similarity.

## ✨ Features
- Search and select movies.
- Get five similar movie recommendations.
- Display movie posters using TMDB API.
- Show recommendation match scores.
- Interactive Streamlit interface.

## 🛠️ Technologies Used
- Python
- Pandas & NumPy
- Scikit-Learn
- NLTK
- Streamlit
- Matplotlib
- TMDB API

## 🤖 Machine Learning
- Content-Based Filtering
- CountVectorizer
- Porter Stemmer
- Cosine Similarity

## 📂 Project Structure
```text
Movie-Vibes/
│
├── app.py
├── model/
│   ├── movies.pkl
│   └── similarity.pkl
└── README.md
```
## SCREENSHOTS
<img width="1910" height="847" alt="image" src="https://github.com/user-attachments/assets/86ed21a0-1ebb-48bd-a888-50eba63b77f3" />


## ⚙️ How to Run
```bash
pip install -r requirements.txt
streamlit run app.py
```

## 📊 Dataset
TMDB 5000 Movies Dataset and TMDB 5000 Credits Dataset.

## 🔑 API Configuration
Add your TMDB API key in `app.py` to fetch movie posters.

## 👩‍💻 Author
**Sweta Tripathi**

*Discover movies you'll love!* 🍿
