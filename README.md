
# 🎬 Movie Recommendation System  

![Dashboard Visualization](dashboard_visualization.png)  
*(Sample Tableau dashboard showing movie trends, genres, and ratings.)*  

---

## 📘 Description  
The **Movie Recommendation System** is a machine learning–based project that recommends movies to users based on content similarity and collaborative filtering techniques.  
It uses **Python**, **Pandas**, **NumPy**, and **Scikit-learn** to analyze movie metadata and generate personalized movie suggestions.  

Additionally, a **Tableau dashboard** visualizes:  
- Top-rated genres  
- Viewer preferences  
- Popularity and rating trends  

This project demonstrates the integration of data preprocessing, machine learning, and visualization to provide meaningful insights into user movie preferences.

---

## 🧠 Tech Stack
- **Languages:** Python  
- **Libraries:** Pandas, NumPy, Scikit-learn  
- **Algorithms:** Cosine Similarity, User–Item Matrix  
- **Visualization:** Tableau  

---

## ⚙️ Features
✅ Content-based and collaborative filtering approaches  
✅ Cosine similarity for movie matching  
✅ Clean data preprocessing using Pandas  
✅ Interactive Tableau dashboard for visual insights  
✅ Simple Python CLI for getting recommendations  

---

## 💻 Installation

### 1️⃣ Clone the repository
```bash
git clone https://github.com/your-username/Movie-Recommendation-System.git
cd Movie-Recommendation-System
````

### 2️⃣ Create and activate a virtual environment (optional)

```bash
# Create a virtual environment
python -m venv venv

# Activate it
# For Windows
venv\Scripts\activate

# For macOS/Linux
source venv/bin/activate
```

### 3️⃣ Install dependencies

```bash
pip install pandas numpy scikit-learn
```

### 4️⃣ Ensure datasets are available

Make sure the following files are in your project folder:

```bash
tmdb_5000_movies.csv
u.data
u.item
movies_for_tableau.csv
```

---

## ▶️ Usage

### Run the recommendation system

```bash
python main.py
```

### Enter a movie name when prompted

```bash
Enter a movie name: Avatar
```

### Example Output

```bash
===== Movie Recommendation System =====
Enter a movie name: Avatar

🎬 Top 5 movies similar to 'Avatar':

- Guardians of the Galaxy
- Star Trek
- Star Wars: The Force Awakens
- The Fifth Element
- John Carter
```

---

## 📊 Tableau Visualization

1. Open the file in Tableau:

   ```bash
   movies_for_tableau.csv
   ```

2. Create dashboards to visualize:

   * Top-rated genres
   * Popularity vs Rating trend
   * Viewer preference patterns

---

## 📁 Project Structure

```bash
Movie-Recommendation-System/
│
├── main.py
├── tmdb_5000_movies.csv
├── u.data
├── u.item
├── movies_for_tableau.csv
├── Recommendation.ipynb
├── dashboard_visualization.png
└── README.md
```

---

## 🧾 License

This project is licensed under the **MIT License** — you are free to use, modify, and distribute it for educational or personal use.

---

## ✨ Author

**Chaitra T.M**
Beginner Data Science & AI Enthusiast
Exploring ML, Data Analysis, and Visualization

🌐 *GitHub:* [your-username](https://github.com/ChaitraTM)

---

> 💡 *“Because every movie deserves its perfect audience.”*

```

---

Would you like me to add **badges** (Python 🐍 | Scikit-learn 🤖 | MIT License | Tableau 📊) at the top of your README for a professional GitHub look?  
They make your repo stand out visually and look great for your portfolio.
```
