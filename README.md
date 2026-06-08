# Movie Recommendation System — Content-Based Filtering

A content-based movie recommendation system built on the TMDB 5000 dataset that suggests similar movies based on metadata (genres, keywords, cast, crew) using cosine similarity, with a Streamlit web application for interactive recommendations.

> **Important:** `similarity.pkl` (176 MB) is excluded from this repo — it exceeds GitHub's 100 MB per-file limit. Run the notebook to regenerate it. Without this file, the Streamlit app cannot return recommendations.

---

## English

### About

This project builds a content-based movie recommendation engine using TMDB movie metadata. Movie features (genres, keywords, cast, director, overview) are combined into a single text "tag" for each movie, then TF-IDF + cosine similarity computes pairwise movie similarity. The user selects any movie and receives the top N most similar recommendations. The Streamlit app loads movies metadata from `movies.pkl` and the similarity matrix from `similarity.pkl`.

### Features

- Content-based filtering: genres, keywords, cast, director, overview combined into tags
- Recommends top N similar movies for a selected title
- Saved data: `movies.pkl` (2.32 MB), `tmdb_5000_movies.csv` (5.43 MB), `tmdb_5000_credits.csv` (38.19 MB)
- Streamlit web app for interactive movie recommendations
- `similarity.pkl` (176 MB) — excluded, must be regenerated

### Dataset

**Source:** [Kaggle — TMDB 5000 Movie Dataset](https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata)

| File | Size | Status |
|---|---|---|
| `tmdb_5000_movies.csv` | 5.43 MB | ✅ Included |
| `tmdb_5000_credits.csv` | 38.19 MB | ✅ Included |
| `movies.pkl` | 2.32 MB | ✅ Included |
| `similarity.pkl` | 176.22 MB | ❌ Excluded (exceeds GitHub limit) |

> Run one of the notebooks to regenerate `similarity.pkl`.

### Model Architecture / Tech Stack

```
Movie Metadata (genres, keywords, cast, crew, overview)
→ Feature Extraction + Tag Generation
→ TF-IDF Vectorization + Cosine Similarity
→ Top-N Movie Recommendations
```

**Tech Stack:** Python · scikit-learn · pandas · NumPy · ast · Streamlit

### How to Run

```bash
# 1. Clone the repo
git clone https://github.com/YOUR_USERNAME/movie-recommendation-system
cd movie-recommendation-system

# 2. Install dependencies
pip install -r requirements.txt

# 3. Generate the similarity matrix (required — one time only)
jupyter notebook "Movie Recommendation System with Machine Learning.ipynb"
# Run all cells — this creates similarity.pkl (~176 MB, not tracked by git)

# 4. Launch the app
streamlit run app.py
```

### Project Structure

```
├── Movie Recommendation System with Machine Learning.ipynb  # Main notebook (run this)
├── app.py                         # Streamlit web app
├── movies.pkl                     # Preprocessed movie data (2.32 MB)
├── tmdb_5000_movies.csv           # Movie metadata (5.43 MB)
├── tmdb_5000_credits.csv          # Cast & crew data (38.19 MB)
├── similarity.pkl                 # ❌ Not tracked — generate via notebook
├── experiments/                   # Alternative notebook implementations
│   ├── Content_Based_Movie_Recommendation_TMDB.ipynb
│   └── Movie_Recommendation_CleverProgrammer.ipynb
├── requirements.txt
└── README.md
```

### Requirements

```
numpy
pandas
scikit-learn
streamlit
```

---

## Türkçe

### Hakkında

Bu proje, TMDB film meta verilerini kullanarak içerik tabanlı bir film öneri motoru oluşturur. Film özellikleri (türler, anahtar kelimeler, oyuncular, yönetmen, genel bakış) her film için tek bir metin "etiketi"nde birleştirilir, ardından TF-IDF + kosinüs benzerliği ikili film benzerliğini hesaplar.

> **Önemli:** `similarity.pkl` (176 MB), GitHub'ın dosya başına 100 MB sınırını aştığından bu repodan hariç tutulmuştur. Yeniden oluşturmak için notebook'u çalıştırın. Bu dosya olmadan Streamlit uygulaması öneri döndüremez.

### Özellikler

- İçerik tabanlı filtreleme: türler, anahtar kelimeler, oyuncular, yönetmen, genel bakış etiketlere birleştirilir
- Seçilen bir başlık için en benzer N filmi önerir
- Kaydedilen veriler: `movies.pkl` (2,32 MB), `tmdb_5000_movies.csv` (5,43 MB), `tmdb_5000_credits.csv` (38,19 MB)
- Etkileşimli film önerileri için Streamlit web uygulaması
- `similarity.pkl` (176 MB) — hariç tutuldu, yeniden oluşturulmalı

### Veri Seti

**Kaynak:** [Kaggle — TMDB 5000 Film Veri Seti](https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata)

| Dosya | Boyut | Durum |
|---|---|---|
| `tmdb_5000_movies.csv` | 5,43 MB | ✅ Dahil |
| `tmdb_5000_credits.csv` | 38,19 MB | ✅ Dahil |
| `movies.pkl` | 2,32 MB | ✅ Dahil |
| `similarity.pkl` | 176,22 MB | ❌ Hariç tutuldu (GitHub limitini aşıyor) |

> `similarity.pkl` dosyasını yeniden oluşturmak için notebook'lardan birini çalıştırın.

### Model Mimarisi / Teknoloji Yığını

```
Film Meta Verisi (türler, anahtar kelimeler, oyuncular, ekip, genel bakış)
→ Özellik Çıkarımı + Etiket Oluşturma
→ TF-IDF Vektörleştirme + Kosinüs Benzerliği
→ En Benzer N Film Önerileri
```

**Teknoloji Yığını:** Python · scikit-learn · pandas · NumPy · ast · Streamlit

### Nasıl Çalıştırılır

```bash
# 1. Repoyu klonlayın
git clone https://github.com/YOUR_USERNAME/movie-recommendation-system
cd movie-recommendation-system

# 2. Bağımlılıkları yükleyin
pip install -r requirements.txt

# 3. Benzerlik matrisini oluşturun (bir kerelik — zorunlu)
jupyter notebook "Movie Recommendation System with Machine Learning.ipynb"
# Tüm hücreleri çalıştırın — bu similarity.pkl oluşturur (~176 MB, git tarafından takip edilmez)

# 4. Uygulamayı başlatın
streamlit run app.py
```

### Proje Yapısı

```
├── Movie Recommendation System with Machine Learning.ipynb  # Ana notebook (bunu çalıştırın)
├── app.py                         # Streamlit web uygulaması
├── movies.pkl                     # İşlenmiş film verisi (2,32 MB)
├── tmdb_5000_movies.csv           # Film meta verisi (5,43 MB)
├── tmdb_5000_credits.csv          # Oyuncu ve ekip verisi (38,19 MB)
├── similarity.pkl                 # ❌ Takip edilmez — notebook ile oluşturun
├── experiments/                   # Alternatif notebook uygulamaları
│   ├── Content_Based_Movie_Recommendation_TMDB.ipynb
│   └── Movie_Recommendation_CleverProgrammer.ipynb
├── requirements.txt
└── README.md
```

### Gereksinimler

```
numpy
pandas
scikit-learn
streamlit
```
