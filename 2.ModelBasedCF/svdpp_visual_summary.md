# Visualisasi & Ringkasan Hasil Model SVD++

Seluruh grafik dan tabel di bawah ini diambil langsung dari hasil eksekusi [SVD++.ipynb](SVD++.ipynb) pada dataset CF Steam (`124.976` baris train, `31.245` baris test, `18.091` user, `22.517` game).

## 1. Exploratory Data Analysis (EDA)

- Kepadatan matriks (train): `0.0307%` (Sparsity: `99.9693%`)
- Proporsi `rating = 1`: `76.71%` (train) / `76.34%` (test)
- Cold-start di test: `182` user (`270` baris), `690` item (`858` baris)

![Grafik EDA Dataset CF](artifacts/svdpp_eda.png)

## 2. Hasil Hyperparameter Tuning (Validation Split 10%)

| `n_factors` | `lr` | `reg` | `reg_bias` | `best_epoch` | `val_rmse` | `val_mae` | `train_time_s` |
|---:|---:|---:|---:|---:|---:|---:|---:|
| **32** | **0.010** | **0.08** | **0.025** | **25** | **0.372724** | **0.286759** | **44.80** |
| 64 | 0.010 | 0.10 | 0.030 | 25 | 0.373513 | 0.287914 | 47.02 |
| 32 | 0.007 | 0.06 | 0.020 | 25 | 0.377610 | 0.297305 | 38.56 |
| 32 | 0.007 | 0.03 | 0.015 | 25 | 0.377622 | 0.297228 | 84.46 |
| 64 | 0.007 | 0.08 | 0.025 | 25 | 0.378484 | 0.298250 | 35.22 |
| 64 | 0.007 | 0.05 | 0.020 | 25 | 0.378533 | 0.298205 | 46.25 |

## 3. Kurva Konvergensi Training vs Validation

![Kurva Konvergensi RMSE dan MAE](artifacts/svdpp_convergence.png)

## 4. Evaluasi pada Test Set (`cf_test.csv`)

| Model | RMSE | MAE | ROC-AUC | Accuracy@0.5 | F1@0.5 |
|:---|---:|---:|---:|---:|---:|
| Global Mean Baseline | 0.4250 | 0.3593 | 0.5000 | 0.7634 | 0.8658 |
| User+Item Bias Baseline | 0.3686 | 0.2863 | 0.8288 | 0.8012 | 0.8826 |
| **SVD++ (Final)** | **0.3731** | **0.2870** | **0.8096** | **0.7989** | **0.8806** |

### Evaluasi Ranking Top-K (10.638 User Uji)

| K | Precision@K | Recall@K | NDCG@K | MAP@K | HitRate@K |
|---:|---:|---:|---:|---:|---:|
| 5 | 0.00032 | 0.00076 | 0.00051 | 0.00030 | 0.00160 |
| 10 | 0.00036 | 0.00180 | 0.00088 | 0.00042 | 0.00357 |

![Perbandingan RMSE dan Distribusi Skor Prediksi](artifacts/svdpp_evaluation.png)

## 5. File Artefak Tersedia

- Model terlatih: [svdpp_model.npz](artifacts/svdpp_model.npz)
- Prediksi pada `cf_test.csv`: [svdpp_test_predictions.csv](artifacts/svdpp_test_predictions.csv)
- Ringkasan metrik JSON: [svdpp_metrics.json](artifacts/svdpp_metrics.json)
