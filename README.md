🎬 Movie Recommendation System

A Machine Learning-based Movie Recommendation System built using Python and Streamlit. This application recommends movies similar to the user's selected movie using Content-Based Filtering.

🌐 Live Demo

🚀 Live Application:

"Click Here to Try the Movie Recommendation System" (YOUR_STREAMLIT_APP_URL_HERE)

«Replace "YOUR_STREAMLIT_APP_URL_HERE" with your deployed Streamlit application URL.»

📌 Project Overview

The Movie Recommendation System helps users discover movies based on their interests. It analyzes movie genres and calculates similarity between movies to recommend the most relevant results.

The project uses TF-IDF Vectorization and Cosine Similarity to generate movie recommendations.

✨ Features

- Interactive Streamlit web interface.
- Search and select movies.
- Content-Based Movie Filtering.
- TF-IDF Vectorization.
- Cosine Similarity calculation.
- Top 5 similar movie recommendations.
- Movie information and ratings display.
- Simple and user-friendly interface.

🛠️ Technologies Used

Technology| Purpose
Python| Core programming
Streamlit| Web application
Pandas| Data processing
Scikit-learn| Machine Learning
TF-IDF| Feature extraction
Cosine Similarity| Movie similarity calculation

🧠 Machine Learning Workflow

1. Load movie datasets.
2. Clean and preprocess movie information.
3. Extract movie genres.
4. Convert genre information into numerical features using TF-IDF.
5. Calculate similarity using Cosine Similarity.
6. Find movies with the highest similarity scores.
7. Display the top 5 recommended movies.

📂 Project Structure

recommendation-system/
│
├── app.py
├── recommender.py
├── movies_metadata.csv
├── links_small.csv
├── ratings_small.csv
├── requirements.txt
└── README.md

⚙️ Installation and Setup

1. Clone the Repository

git clone https://github.com/Rakesh07Dev/recommendation-system.git

2. Navigate to Project Folder

cd recommendation-system

3. Install Dependencies

pip install -r requirements.txt

4. Run the Streamlit Application

streamlit run app.py

5. Open in Browser

http://localhost:8501

📊 Application Output

The application provides:

- Movie selection.
- Recommended movies.
- Movie genres.
- Movie ratings.
- Similarity scores.

🎯 Project Objective

The main objective of this project is to develop an interactive movie recommendation application using Machine Learning techniques to help users discover movies based on their preferences.

🔮 Future Improvements

- Implement Collaborative Filtering.
- Develop a Hybrid Recommendation System.
- Improve movie search functionality.
- Add more movie information and filters.
- Deploy the application online.

👨‍💻 Author

Rakesh Singh

- GitHub: "Rakesh07Dev" (https://github.com/Rakesh07Dev)
- Project Repository: "Movie Recommendation System" (https://github.com/Rakesh07Dev/recommendation-system)

---

⭐ If you like this project, consider giving it a star on GitHub!
