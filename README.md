# 🏗️ Aplikasi Prediksi Kekuatan Tekan Beton

## 1. Deskripsi Proyek

Aplikasi Prediksi Kekuatan Tekan Beton merupakan aplikasi berbasis web yang dikembangkan menggunakan **Streamlit** dan teknologi Machine Learning.

Aplikasi ini bertujuan untuk memprediksi kekuatan tekan beton (*Concrete Compressive Strength*) berdasarkan komposisi material penyusun beton dan umur beton.

Model prediksi yang digunakan adalah **Random Forest Regression**. Pengguna dapat memasukkan komposisi material beton melalui aplikasi, kemudian sistem akan menghasilkan estimasi kekuatan tekan beton dalam satuan Megapascal (MPa).

Proyek ini dibuat untuk memenuhi Tugas Praktikum 10.6.

## 2. Dataset

Dataset yang digunakan adalah **Concrete Compressive Strength Dataset** dengan 1.030 data dan 9 atribut.

Dataset terdiri dari 8 atribut input dan 1 atribut target.

### Atribut Input

| No. | Atribut | Keterangan |
|---|---|---|
| 1 | Cement | Jumlah semen |
| 2 | Blast Furnace Slag | Jumlah terak tanur tinggi |
| 3 | Fly Ash | Jumlah abu terbang |
| 4 | Water | Jumlah air |
| 5 | Superplasticizer | Jumlah bahan tambahan beton |
| 6 | Coarse Aggregate | Jumlah agregat kasar |
| 7 | Fine Aggregate | Jumlah agregat halus |
| 8 | Age | Umur beton dalam hari |

**Atribut Target:** Concrete Compressive Strength (kekuatan tekan beton).

## 3. Keterangan Model

Model Machine Learning dikembangkan menggunakan algoritma **Random Forest Regression**.

Tahapan pemodelan meliputi:
1. Memuat dan memeriksa dataset.
2. Menentukan atribut input (X) dan target (Y).
3. Membagi dataset menjadi 80% data training dan 20% data testing.
4. Melakukan preprocessing menggunakan SimpleImputer dengan strategi median.
5. Melatih model Random Forest Regression.
6. Mengevaluasi model menggunakan R² Score, Mean Absolute Error (MAE), dan Root Mean Squared Error (RMSE).
7. Menyimpan model beserta preprocessing dalam satu pipeline menggunakan Joblib.

### Parameter Model

- Algoritma: Random Forest Regression
- Jumlah estimator: 100
- Random State: 42
- Pembagian data: 80% training dan 20% testing
- Preprocessing: SimpleImputer (median)
- Serialisasi: Joblib

### Hasil Evaluasi Model

| Metrik | Hasil |
|---|---:|
| R² Score | 0.8841 |
| MAE | 3.7363 |
| RMSE | 5.4639 |

Nilai evaluasi menunjukkan bahwa model mampu menjelaskan sekitar 88,41% variasi nilai kekuatan tekan beton pada data testing.

## 4. Fitur Aplikasi

Aplikasi memiliki beberapa fitur utama:

- Input delapan atribut komposisi beton.
- Prediksi kekuatan tekan beton dalam satuan MPa.
- Validasi input komposisi material.
- Penanganan error apabila model tidak ditemukan atau prediksi gagal.
- Caching model menggunakan Streamlit.
- Informasi algoritma dan dataset.
- Menampilkan metrik evaluasi model.

## 5. Struktur Folder Proyek

```text
Prediksi Beton/
│
├── app.py
├── concrete_data.csv
├── hasil_evaluasi.csv
├── hasil_prediksi.csv
├── requirements.txt
├── README.md
│
└── model/
    └── random_forest_model.pkl
```

## 6. Library yang Digunakan

Proyek ini menggunakan beberapa library Python:

| Library | Kegunaan |
|---|---|
| Streamlit | Membuat aplikasi web |
| Pandas | Mengolah dataset |
| NumPy | Operasi numerik |
| Scikit-learn | Pemodelan Machine Learning |
| Joblib | Menyimpan dan memuat model |
| Matplotlib | Visualisasi evaluasi model |

Versi Scikit-learn yang digunakan adalah **1.6.1**, sesuai dengan versi saat model dilatih di Google Colab.

## 7. Cara Menjalankan Aplikasi

### A. Persiapan

Pastikan Python sudah terinstal di komputer dan proyek sudah diunduh atau di-clone dari GitHub.

### B. Clone Repository

Jalankan perintah berikut pada terminal:

```bash
git clone https://github.com/USERNAME/prediksi-kekuatan-beton.git
```

Ganti USERNAME dengan username GitHub pemilik repository.

Masuk ke folder proyek:

```bash
cd prediksi-kekuatan-beton
```

### C. Membuat Virtual Environment (Opsional)

```bash
python -m venv venv
```

Aktifkan virtual environment di Windows:

```bash
venv\Scripts\activate
```

### D. Instalasi Library

Jalankan perintah:

```bash
pip install -r requirements.txt
```

### E. Menjalankan Aplikasi

Setelah semua library berhasil diinstal, jalankan:

```bash
streamlit run app.py
```

Aplikasi akan terbuka melalui browser pada alamat:

```text
http://localhost:8501
```

## 8. Cara Menggunakan Aplikasi

1. Buka aplikasi Prediksi Kekuatan Tekan Beton.
2. Masukkan komposisi material beton pada delapan kolom input.
3. Masukkan umur beton dalam satuan hari.
4. Klik tombol **Prediksi Kekuatan Beton**.
5. Sistem akan menampilkan estimasi kekuatan tekan beton dalam MPa.
6. Pengguna dapat melihat informasi evaluasi model berupa R² Score, MAE, dan RMSE.

## 9. Deployment

Aplikasi ini dapat diakses secara online melalui **Streamlit Community Cloud** dengan menghubungkan repository GitHub.

Setelah proses deployment berhasil, aplikasi dapat diakses melalui URL Streamlit yang diberikan.

## 10. Teknologi yang Digunakan

- Python
- Google Colab
- Visual Studio Code
- Pandas
- Scikit-learn
- Joblib
- Streamlit
- GitHub
- Streamlit Community Cloud

---

**Proyek Praktikum 10.6 – Prediksi Kekuatan Tekan Beton**

Algoritma: Random Forest Regression

Dataset: Concrete Compressive Strength
