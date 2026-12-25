
import pickle
import streamlit as st
import requests

# -------------------- PAGE CONFIG --------------------

st.set_page_config(
    page_title="MOVIE VIBES",
    page_icon="🎬",
    layout="wide"
)

# -------------------- CUSTOM CSS --------------------

st.markdown("""

<style>

.stApp{
    background-color:#f1f5f9;
}

/* Sidebar */
[data-testid="stSidebar"]{
    background-color:#e2e8f0;
    border-right:2px solid #cbd5e1;
}

/* Title */
.hero-title{
    text-align:center;
    font-size:58px;
    font-weight:800;
    color:#0f172a;
}

.hero-subtitle{
    text-align:center;
    color:#475569;
    font-size:18px;
    margin-bottom:30px;
}

/* Button */
div.stButton > button:first-child{
    width:100%;
    background:#2563eb;
    color:white;
    border:none;
    border-radius:10px;
    padding:12px;
    font-weight:600;
}

            
/* Recommendation Cards */
.movie-card{
    background:#dbeafe;
    border-radius:12px;
    padding:12px;
    text-align:center;
    border:1px solid #cbd5e1;
    box-shadow:0 2px 8px rgba(0,0,0,0.08);
}

/* Text */
.movie-name{
    color:#0f172a;
    font-weight:700;
}

.rank{
    color:#64748b;
}

.score{
    color:#16a34a;
    font-weight:600;
}

/* Metrics */
[data-testid="stMetric"]{
    background:white;
    padding:15px;
    border-radius:12px;
    border:1px solid #cbd5e1;
}

/* Selectbox */
[data-baseweb="select"]{
    background:white;
    border-radius:10px;
}

</style>

""", unsafe_allow_html=True)

# -------------------- LOAD DATA --------------------

@st.cache_resource
def load_data():
    movies = pickle.load(open("model/movies.pkl", "rb"))
    similarity = pickle.load(open("model/similarity.pkl", "rb"))
    return movies, similarity

movies, similarity = load_data()

# -------------------- TMDB API --------------------

API_KEY = "YOUR_REAL_TMDB_API_KEY"

def fetch_poster(movie_id):

    try:

        url = (
            f"YOUR_API_KEY"
            f"{movie_id}?api_key={API_KEY}&language=en-US"
        )

        response = requests.get(
            url,
            timeout=5
        )

        if response.status_code == 200:

            data = response.json()

            poster_path = data.get(
                "poster_path"
            )

            if poster_path:

                return (
                    "https://image.tmdb.org/t/p/w500"
                    + poster_path
                )

    except Exception:
        pass

    return None

# -------------------- RECOMMENDATION FUNCTION --------------------

def recommend(movie):

    index = movies[
        movies["title"] == movie
    ].index[0]

    distances = sorted(
        list(enumerate(similarity[index])),
        reverse=True,
        key=lambda x: x[1]
    )

    recommended_movies = []
    recommended_posters = []
    recommended_scores = []

    for i in distances[1:6]:

        movie_id = movies.iloc[i[0]].movie_id

        recommended_movies.append(
            movies.iloc[i[0]].title
        )

        recommended_posters.append(
            fetch_poster(movie_id)
        )

        recommended_scores.append(
            round(float(i[1]) * 100, 1)
        )

    return (
        recommended_movies,
        recommended_posters,
        recommended_scores
    )

# -------------------- SIDEBAR --------------------

st.sidebar.title("📊 Project Details")

st.sidebar.info("""
Movie Recommendation Engine

Algorithm:
Content-Based Filtering

Similarity Measure:
Cosine Similarity

Tech Stack:
• Python
• Pandas
• Scikit-Learn
• Streamlit
• TMDB API
""")

# -------------------- HEADER --------------------

st.markdown(
    '<h1 class="hero-title">MOVIE VIBES</h1>',
    unsafe_allow_html=True
)

st.markdown(
    "<p class='hero-subtitle'>Discover movies you'll love instantly</p>",
    unsafe_allow_html=True
)

# -------------------- MOVIE SELECTOR --------------------

col1, col2, col3 = st.columns([1, 2, 1])

with col2:

    selected_movie = st.selectbox(
        "Select a movie",
        movies["title"].values
    )

    recommend_btn = st.button(
        "🎬 Find Similar Movies"
    )

# -------------------- RESULTS --------------------

if recommend_btn:

    with st.spinner("Finding perfect matches..."):

        names, posters, scores = recommend(
            selected_movie
        )

    st.markdown("---")

    st.subheader("🎥 Recommended Movies")

    metric1, metric2, metric3 = st.columns(3)

    metric1.metric(
        "Selected Movie",
        selected_movie
    )

    metric2.metric(
        "Recommendations",
        "5"
    )

    metric3.metric(
        "Engine",
        "Cosine Similarity"
    )

    st.markdown(
        "<br>",
        unsafe_allow_html=True
    )

    cols = st.columns(5)

    for i in range(5):

        with cols[i]:

            if posters[i]:
                st.image(
                    posters[i],
                    use_container_width=True
                )

            st.markdown(
                f'''
                <div class="movie-card">
                    <div class="movie-name">{names[i]}</div>
                    <div class="rank">Rank #{i+1}</div>
                    <div class="score">
                        Match Score: {scores[i]}%
                    </div>
                </div>
                ''',
                unsafe_allow_html=True
            )

# -------------------- FOOTER --------------------

st.markdown(
    "<br><hr>",
    unsafe_allow_html=True
)

st.caption(
    "Built with Streamlit • Scikit-Learn • TMDB API"
)
