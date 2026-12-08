<div align="center">

# 🔐 Aplikasi Steganografi Citra Digital — Metode LSB
### *Sisipkan & Ekstrak Pesan Rahasia ke dalam Citra Digital Secara Lossless*

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-Web_App-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://aplikasi-steganografi-lsb.streamlit.app)
[![Tkinter](https://img.shields.io/badge/Tkinter-Desktop_GUI-2C3E50?style=for-the-badge&logo=python&logoColor=white)](#)
[![Pillow](https://img.shields.io/badge/Pillow-Image_Processing-8CA1AF?style=for-the-badge)](#)

**[🌐 Buka Demo Aplikasi Online (Live Web)](https://aplikasi-steganografi-lsb.streamlit.app)**

</div>

---

## 📌 Deskripsi Proyek
**Aplikasi Steganografi Metode LSB** adalah perangkat lunak keamanan informasi berbasis Python yang dirancang untuk menyembunyikan pesan teks rahasia ke dalam gambar digital menggunakan teknik **Least Significant Bit (LSB)**. 

Dengan memodifikasi **1 bit paling kanan (bit paling tidak berarti)** pada setiap saluran warna piksel (Red, Green, Blue), perubahan intensitas warna hanya sebesar ± 1 tingkat sehingga citra hasil (*stego-image*) tetap terlihat **100% identik secara visual** dengan gambar aslinya.

---

## ✨ Fitur Utama
* **Dual Platform (Web & Desktop):** Tersedia dalam versi Web Modern (Neobrutalisme UI) berbasis Streamlit (`app.py`) dan versi Desktop Offline berbasis Tkinter (`main.py`).
* **Kalkulator Kapasitas Otomatis:** Menghitung kapasitas maksimal karakter secara *real-time* berdasarkan resolusi piksel gambar.
* **Penyimpanan Lossless (`.PNG`):** Mengonversi dan menyimpan hasil gambar dalam format *lossless* agar bit pesan tidak rusak terkompresi.
* **Deteksi Penanda Akhir (`#####`):** Menggunakan karakter *delimiter* khusus agar proses pembacaan berhenti tepat di akhir pesan.
* **Validasi Kapasitas:** Mencegah *error* apabila teks melebihi batas tampung piksel gambar.

---

## 📂 Struktur Direktori
```text
steganografi-lsb/
├── app.py              # Aplikasi Web (Streamlit + Neobrutalisme UI)
├── main.py             # Aplikasi Desktop (Tkinter GUI)
├── requirements.txt    # Daftar dependensi library Python
└── README.md           # Dokumentasi proyek
```

---

## 🚀 Cara Menjalankan di Komputer Lokal
1. **Clone repository ini:**
   ```bash
   git clone [https://github.com/Kizozo77/steganografi-lsb.git](https://github.com/Kizozo77/steganografi-lsb.git)
   cd steganografi-lsb
   ```

2. **Instal library yang dibutuhkan:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Jalankan aplikasi:**
   * **Versi Web (Streamlit):**
     ```bash
     streamlit run app.py
     ```
   * **Versi Desktop (Tkinter):**
     ```bash
     python main.py
     ```

---

## 👥 Tim Penyusun — Kelompok 3

| No | Nama Lengkap | NIM |
| :-: | :--- | :---: |
| 1 | **Muhammad Rizki Aulia** | `240170096` |
| 2 | **Ivanly Juan Felix Limbong** | `240170189` |
| 3 | **Rofli** | `240170112` |
| 4 | **Muhammad Fadhil Hasibuan** | `240170215` |
| 5 | **Muhammad Al Idrisi** | `240170178` |

---

<div align="center">
  <sub>Dibuat untuk memenuhi Tugas Mata Kuliah Kriptografi & Steganografi — 2026</sub>
</div>
