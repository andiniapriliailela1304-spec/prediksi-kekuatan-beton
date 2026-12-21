
import streamlit as st
import pandas as pd
import joblib
import os

# ==========================================
# 1. KONFIGURASI HALAMAN
# ==========================================

st.set_page_config(
    page_title="Prediksi Kekuatan Beton",
    page_icon="🏗️",
    layout="wide"
)

# ==========================================
# 2. KONFIGURASI FILE
# ==========================================

MODEL_PATH = "model/random_forest_model.pkl"
EVALUASI_PATH = "hasil_evaluasi.csv"

# ==========================================
# 3. MEMUAT MODEL DENGAN CACHING
# ==========================================

@st.cache_resource
def load_model():
    if not os.path.exists(MODEL_PATH):
        raise FileNotFoundError(
            f"File model tidak ditemukan: {MODEL_PATH}"
        )

    return joblib.load(MODEL_PATH)


try:
    model = load_model()

except Exception as e:
    st.error("Gagal memuat model!")
    st.error(f"Detail error: {e}")
    st.stop()


# ==========================================
# 4. MEMUAT HASIL EVALUASI
# ==========================================

@st.cache_data
def load_evaluation():
    if os.path.exists(EVALUASI_PATH):
        return pd.read_csv(EVALUASI_PATH)

    return None


# ==========================================
# 5. JUDUL APLIKASI
# ==========================================

st.title("🏗️ Aplikasi Prediksi Kekuatan Tekan Beton")

st.write(
    """
    Aplikasi ini digunakan untuk memprediksi kekuatan
    tekan beton berdasarkan komposisi material
    menggunakan algoritma **Random Forest Regression**.
    """
)

st.divider()


# ==========================================
# 6. INPUT KOMPOSISI BETON
# ==========================================

st.subheader("🧱 Masukkan Komposisi Beton")

st.caption(
    "Masukkan jumlah setiap material sesuai satuan dataset."
)

col1, col2 = st.columns(2)

with col1:

    cement = st.number_input(
        "Cement",
        min_value=0.0,
        value=300.0,
        step=1.0
    )

    slag = st.number_input(
        "Blast Furnace Slag",
        min_value=0.0,
        value=100.0,
        step=1.0
    )

    fly_ash = st.number_input(
        "Fly Ash",
        min_value=0.0,
        value=50.0,
        step=1.0
    )

    water = st.number_input(
        "Water",
        min_value=0.0,
        value=180.0,
        step=1.0
    )


with col2:

    superplasticizer = st.number_input(
        "Superplasticizer",
        min_value=0.0,
        value=5.0,
        step=0.5
    )

    coarse = st.number_input(
        "Coarse Aggregate",
        min_value=0.0,
        value=1000.0,
        step=1.0
    )

    fine = st.number_input(
        "Fine Aggregate",
        min_value=0.0,
        value=700.0,
        step=1.0
    )

    age = st.number_input(
        "Age (Days)",
        min_value=1,
        value=28,
        step=1
    )


st.divider()


# ==========================================
# 7. VALIDASI DAN PREDIKSI
# ==========================================

if st.button(
    "🔍 Prediksi Kekuatan Beton",
    type="primary",
    use_container_width=True
):

    # Memastikan komposisi material tidak semuanya nol
    total_material = (
        cement + slag + fly_ash + water +
        superplasticizer + coarse + fine
    )

    if total_material <= 0:

        st.warning(
            "Masukkan komposisi material beton terlebih dahulu!"
        )

    else:

        try:

            # Membuat DataFrame input
            input_data = pd.DataFrame([{
                "cement": cement,
                "blast_furnace_slag": slag,
                "fly_ash": fly_ash,
                "water": water,
                "superplasticizer": superplasticizer,
                "coarse_aggregate": coarse,
                "fine_aggregate": fine,
                "age": age
            }])

            # Memastikan urutan atribut sesuai model
            if hasattr(model, "feature_names_in_"):
                input_data = input_data[
                    list(model.feature_names_in_)
                ]

            # Melakukan prediksi
            prediction = model.predict(input_data)[0]

            if not pd.notna(prediction) or prediction <= 0:

                st.error(
                    "Model menghasilkan nilai prediksi yang tidak valid."
                )

            else:

                st.success("Prediksi berhasil dilakukan!")

                st.subheader("📊 Hasil Prediksi")

                st.metric(
                    label="Prediksi Kekuatan Tekan Beton",
                    value=f"{prediction:.2f} MPa"
                )

                st.info(
                    "Nilai tersebut merupakan estimasi kekuatan "
                    "tekan beton berdasarkan komposisi material "
                    "yang dimasukkan."
                )
        except Exception as e:

            st.error(
                "Terjadi kesalahan saat melakukan prediksi."
            )

            st.warning(f"Detail error: {e}")


# ==========================================
# 8. INFORMASI EVALUASI MODEL
# ==========================================

st.divider()

st.subheader("📈 Evaluasi Model")

try:

    evaluasi = load_evaluation()

    if evaluasi is not None:

        # Mengambil nilai metrik
        nilai_r2 = evaluasi.loc[
            evaluasi["Metrik"] == "R2 Score", "Nilai"
        ]

        nilai_mae = evaluasi.loc[
            evaluasi["Metrik"] == "MAE", "Nilai"
        ]

        nilai_rmse = evaluasi.loc[
            evaluasi["Metrik"] == "RMSE", "Nilai"
        ]

        if len(nilai_r2) and len(nilai_mae) and len(nilai_rmse):

            c1, c2, c3 = st.columns(3)

            c1.metric(
                "R² Score",
                f"{nilai_r2.iloc[0]:.4f}"
            )

            c2.metric(
                "MAE",
                f"{nilai_mae.iloc[0]:.4f}"
            )

            c3.metric(
                "RMSE",
                f"{nilai_rmse.iloc[0]:.4f}"
            )

            st.caption(
                "Metrik evaluasi dihitung menggunakan data testing."
            )

        else:

            st.warning(
                "Format hasil evaluasi tidak sesuai."
            )

    else:

        st.warning(
            "File hasil_evaluasi.csv tidak ditemukan."
        )

except Exception as e:

    st.error(f"Gagal membaca evaluasi model: {e}")


# ==========================================
# 9. VISUALISASI FEATURE IMPORTANCE
# ==========================================

st.divider()

st.subheader("📊 Visualisasi Feature Importance")

try:
    # Mengambil model Random Forest dari pipeline
    random_forest = model.named_steps["regressor"]

    # Mengambil tingkat kepentingan atribut
    importance = random_forest.feature_importances_

    # Mengambil nama atribut
    feature_names = list(model.feature_names_in_)

    # Membuat DataFrame
    feature_df = pd.DataFrame({
        "Atribut": feature_names,
        "Importance": importance
    })

    # Mengurutkan dari terbesar
    feature_df = feature_df.sort_values(
        by="Importance",
        ascending=False
    )

    # Menampilkan grafik
    st.bar_chart(
        feature_df.set_index("Atribut"),
        horizontal=True
    )

    # Menampilkan tabel
    with st.expander("Lihat nilai feature importance"):
        st.dataframe(
            feature_df,
            use_container_width=True,
            hide_index=True
        )

    st.caption(
        "Feature importance menunjukkan kontribusi relatif "
        "setiap atribut dalam proses prediksi Random Forest. "
        "Nilai ini bukan hubungan sebab-akibat."
    )

except Exception as e:
    st.warning(f"Visualisasi tidak dapat ditampilkan: {e}")

# ==========================================
# 9. INFORMASI MODEL
# ==========================================

st.divider()

st.subheader("ℹ️ Informasi Model")

info1, info2 = st.columns(2)

with info1:

    st.write("**Algoritma:** Random Forest Regression")
    st.write("**Dataset:** Concrete Compressive Strength")
    st.write("**Jumlah atribut input:** 8")

with info2:

    st.write("**Jenis pembelajaran:** Supervised Learning")
    st.write("**Jenis masalah:** Regresi")
    st.write("**Target:** Concrete Compressive Strength")

st.divider()

st.caption(
    "Aplikasi Prediksi Kekuatan Tekan Beton | Praktikum 10.6"
)
