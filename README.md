# Tugas Besar Sistem Rekomendasi

Repositori ini berisi implementasi sistem rekomendasi menggunakan dataset Steam. Proyek ini dibuat untuk memenuhi tugas besar mata kuliah Sistem Rekomendasi (RSM).

## Anggota Kelompok

| Nama                        | NIM          |
|:----------------------------|:-------------|
| Siti Zahrah Alysa Shafiyyah | 103012580018 |
| Moh Fadly Ahmad Sehabudin   | 103012430069 |
| Fathan Akbar Nashrulah      | 103012400002 |
| Haikal Zaki Avansyah        | 103012580059 |
| Andre Fransiscus Masalle    | 103012580019 |

## Dataset
Dataset yang digunakan adalah **Steam Dataset 2025** yang terdiri dari beberapa file utama:
- `reviews.csv`: Data ulasan pengguna terhadap game (interaksi user-item).
- `applications.csv`: Data detail game (nama, deskripsi, dll).
- `genres.csv` dan `application_genres.csv`: Data genre game (fitur konten).

## Algoritma yang Digunakan
Proyek ini mengimplementasikan beberapa pendekatan algoritma:
1. **Memory-Based Collaborative Filtering**: User-Based KNN
2. **Model-Based Collaborative Filtering**: SVD++
3. **Content-Based Filtering**: Latent Dirichlet Allocation (LDA) pada teks deskripsi game.
4. **Hybrid Recommender System**: Menggabungkan ketiga model di atas menggunakan desain *Pipelined* dengan strategi *Weighted*.

## Struktur Direktori

```text
Tugas-Akhir-Sistem-Rekomendasi/
│
├── DataPrep/
│   ├── steam_dataset_2025/     # Folder dataset mentah
│   ├── dataprep.py             # Script untuk preprocessing data
│   └── processed_data/         # Hasil preprocessing (dibuat otomatis)
│       ├── CF/                 # Data untuk model CF
│       └── CBF/                # Data untuk model CBF
│
├── 1.MemoryBasedCF/
│   └── userbaseKNN.ipynb       # Implementasi User-Based KNN
│
├── 2.ModelBasedCF/
│   └── SVD++.ipynb             # Implementasi SVD++
│
├── 3.CBF/
│   └── LDA_CBF.ipynb           # Implementasi Content-Based Filtering (LDA)
│
├── 4.Hybrid/
│   └── hybrid_pipeline.ipynb   # Implementasi sistem rekomendasi Hybrid
│
├── .gitignore
├── README.md
└── Ketentuan Tubes RecSys RSM 2627-1.pdf