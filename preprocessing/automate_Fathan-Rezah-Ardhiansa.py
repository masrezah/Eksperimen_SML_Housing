import pandas as pd
import numpy as np
import os

def load_data(path):
    """Fungsi untuk memuat data dari file CSV."""
    if not os.path.exists(path):
        raise FileNotFoundError(f"File tidak ditemukan di: {path}")
    print(f"Memuat data dari {path}...")
    return pd.read_csv(path)

def preprocess_data(df):
    """
    Fungsi Preprocessing:
    - Mengisi nilai kosong (NaN) dengan rata-rata (Mean) kolom tersebut.
    """
    print("Sedang melakukan preprocessing...")
    df_clean = df.copy()
    
    # Ambil hanya kolom numerik (untuk keamanan)
    numeric_cols = df_clean.select_dtypes(include=[np.number]).columns
    
    for col in numeric_cols:
        if df_clean[col].isnull().sum() > 0:
            mean_val = df_clean[col].mean()
            df_clean[col] = df_clean[col].fillna(mean_val)
            
    return df_clean

def save_data(df, output_path):
    """Fungsi untuk menyimpan data bersih ke file CSV."""
    # Buat folder jika belum ada
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    df.to_csv(output_path, index=False)
    print(f"Data bersih berhasil disimpan di: {output_path}")

def main():
    # Mengatur path relatif agar aman dijalankan di mana saja
    base_dir = os.path.dirname(os.path.abspath(__file__))
    
    # Path Input (Dataset mentah)
    raw_data_path = os.path.join(base_dir, '..', 'housing_raw', 'HousingData.csv')
    
    # Path Output (Dataset bersih)
    output_path = os.path.join(base_dir, 'housing_preprocessing', 'clean_housing_data.csv')
    
    # Eksekusi Tahapan
    try:
        df = load_data(raw_data_path)
        df_clean = preprocess_data(df)
        save_data(df_clean, output_path)
        print("Proses Automasi Selesai!")
    except Exception as e:
        print(f"Terjadi Error: {e}")

if __name__ == "__main__":
    main()