import pandas as pd
import nltk
from nltk.corpus import stopwords
from sklearn.model_selection import train_test_split
import os

nltk.download('stopwords', quiet=True)

DATA_DIR = "steam_dataset_2025"
BASE_OUTPUT_DIR = "processed_data"
CF_OUTPUT_DIR = os.path.join(BASE_OUTPUT_DIR, "CF")
CBF_OUTPUT_DIR = os.path.join(BASE_OUTPUT_DIR, "CBF")

STOPWORDS = set(stopwords.words('english'))


os.makedirs(CF_OUTPUT_DIR, exist_ok=True)
os.makedirs(CBF_OUTPUT_DIR, exist_ok=True)


def prep_cf_data():
    print("Memproses data CF...")
    reviews = pd.read_csv(os.path.join(DATA_DIR, "reviews.csv"), low_memory=False)
    reviews = reviews.rename(columns={'author_steamid': 'user_id', 'appid': 'app_id'})
    reviews = reviews.dropna(subset=['user_id', 'app_id'])

    if 'voted_up' in reviews.columns:
        reviews['rating'] = reviews['voted_up'].astype(int)
    else:
        reviews['rating'] = 1

    min_user_ratings = 5
    min_item_ratings = 10
    user_counts = reviews['user_id'].value_counts()
    item_counts = reviews['app_id'].value_counts()

    active_users = user_counts[user_counts >= min_user_ratings].index
    popular_items = item_counts[item_counts >= min_item_ratings].index

    filtered_reviews = reviews[reviews['user_id'].isin(active_users) & reviews['app_id'].isin(popular_items)].copy()
    filtered_reviews['user_idx'] = filtered_reviews['user_id'].astype('category').cat.codes
    filtered_reviews['item_idx'] = filtered_reviews['app_id'].astype('category').cat.codes

    user_mapping = filtered_reviews[['user_id', 'user_idx']].drop_duplicates()
    item_mapping = filtered_reviews[['app_id', 'item_idx']].drop_duplicates()

    train_data, test_data = train_test_split(filtered_reviews, test_size=0.2, random_state=42)

    train_data.to_csv(os.path.join(CF_OUTPUT_DIR, "cf_train.csv"), index=False)
    test_data.to_csv(os.path.join(CF_OUTPUT_DIR, "cf_test.csv"), index=False)
    user_mapping.to_csv(os.path.join(CF_OUTPUT_DIR, "user_mapping.csv"), index=False)
    item_mapping.to_csv(os.path.join(CF_OUTPUT_DIR, "item_mapping.csv"), index=False)

    print(f"Data CF selesai: {len(filtered_reviews)} baris.")


def prep_cbf_data():
    print("Memproses data CBF...")
    apps = pd.read_csv(os.path.join(DATA_DIR, "applications.csv"), low_memory=False)
    if 'appid' in apps.columns:
        apps = apps.rename(columns={'appid': 'app_id'})

    text_cols = ['name', 'short_description', 'about_the_game']
    available_cols = [col for col in text_cols if col in apps.columns]
    apps['combined_text'] = apps[available_cols].fillna('').agg(' '.join, axis=1)

    try:
        genres = pd.read_csv(os.path.join(DATA_DIR, "genres.csv"), low_memory=False)
        app_genres = pd.read_csv(os.path.join(DATA_DIR, "application_genres.csv"), low_memory=False)
        if 'appid' in app_genres.columns:
            app_genres = app_genres.rename(columns={'appid': 'app_id'})

        genre_id_col = 'genre_id' if 'genre_id' in app_genres.columns else 'id'
        if genre_id_col in app_genres.columns and 'id' in genres.columns:
            app_genres = app_genres.merge(genres, left_on=genre_id_col, right_on='id', how='left')
        elif genre_id_col in app_genres.columns and genre_id_col in genres.columns:
            app_genres = app_genres.merge(genres, on=genre_id_col, how='left')

        target_col = 'name_y' if 'name_y' in app_genres.columns else 'name'
        genre_text = app_genres.groupby('app_id')[target_col].agg(' '.join).reset_index()
        genre_text = genre_text.rename(columns={target_col: 'genres_text'})

        apps = apps.merge(genre_text, on='app_id', how='left')
        apps['combined_text'] = apps['combined_text'] + ' ' + apps['genres_text'].fillna('')
    except Exception:
        pass

    print("Membersihkan teks...")
    apps['combined_text'] = apps['combined_text'].fillna('')
    apps['clean_text'] = apps['combined_text'].str.lower()
    apps['clean_text'] = apps['clean_text'].str.replace(r'<.*?>', ' ', regex=True)
    apps['clean_text'] = apps['clean_text'].str.replace(r'http\S+|www\S+|https\S+', ' ', regex=True)
    apps['clean_text'] = apps['clean_text'].str.replace(r'[^\w\s]', ' ', regex=True)
    apps['clean_text'] = apps['clean_text'].str.replace(r'\d+', ' ', regex=True)

    apps['clean_text'] = apps['clean_text'].apply(
        lambda x: ' '.join([word for word in x.split() if word not in STOPWORDS]) if isinstance(x, str) else ""
    )

    apps = apps[apps['clean_text'].str.len() > 10]
    cbf_data = apps[['app_id', 'clean_text']].copy()

    cbf_data.to_csv(os.path.join(CBF_OUTPUT_DIR, "cbf_data.csv"), index=False)
    print(f"Data CBF selesai: {len(cbf_data)} baris.")


if __name__ == "__main__":
    if not os.path.exists(os.path.join(DATA_DIR, "reviews.csv")) or not os.path.exists(
            os.path.join(DATA_DIR, "applications.csv")):
        print("File dataset tidak ditemukan.")
    else:
        prep_cf_data()
        prep_cbf_data()