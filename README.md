# Dataset-Skincare

**Dataset Skincare Indonesia** merupakan aplikasi berbasis web yang dikembangkan menggunakan Python dan Flask untuk mengelola, menampilkan, mencari, dan menganalisis data produk skincare di Indonesia.

Aplikasi ini menyediakan fitur pengelolaan dataset dalam format CSV, pencarian data produk, statistik dataset, serta rekomendasi produk berdasarkan rating apabila kolom rating tersedia.

## ✨ Fitur Utama

- **Dashboard Dataset** – Menampilkan data produk skincare yang tersedia.
- **Upload Dataset** – Mengunggah dataset baru dengan format CSV.
- **Pencarian Data** – Memudahkan pengguna mencari informasi berdasarkan isi dataset.
- **Pagination** – Menampilkan data dalam beberapa halaman agar lebih terorganisir.
- **Statistik Dataset** – Menampilkan jumlah produk, jumlah kolom, daftar brand, kategori, dan rata-rata rating jika tersedia.
- **Rekomendasi Produk** – Menampilkan hingga enam produk berdasarkan rating tertinggi apabila dataset memiliki kolom rating.

## 🛠️ Teknologi yang Digunakan

| Teknologi | Kegunaan |
|---|---|
| Python | Bahasa pemrograman utama |
| Flask | Framework pengembangan web |
| Pandas | Pengolahan dan analisis dataset |
| HTML | Struktur halaman web |
| CSS | Tampilan dan desain website |
| JavaScript | Interaksi pada halaman web |
| CSV | Format penyimpanan dataset |

## 📂 Struktur Folder

```text
Dataset-Skincare/
│
├── app.py
├── requirements.txt
├── skincare_indonesia.csv
│
└── template/
    └── index.html
```

## 📊 Dataset

Dataset utama yang digunakan dalam aplikasi ini adalah `skincare_indonesia.csv`.

Dataset berisi informasi produk skincare dengan atribut sebagai berikut:

| Kolom | Keterangan |
|---|---|
| nama | Nama atau brand produk |
| bahan | Kandungan atau bahan skincare |
| min_umur | Batas minimum usia pengguna |
| max_umur | Batas maksimum usia pengguna |
| kategori | Kategori produk skincare |
| peminat | Informasi jumlah atau tingkat peminat |

## 🚀 Instalasi dan Menjalankan Project

Ikuti langkah-langkah berikut untuk menjalankan aplikasi secara lokal.

### 1. Clone Repository

```bash
git clone https://github.com/nuraeniyusup24-dev/Dataset-Skincare.git
```

### 2. Masuk ke Folder Project

```bash
cd Dataset-Skincare
```

### 3. Buat Virtual Environment

```bash
python -m venv venv
```

Aktifkan virtual environment:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux / macOS:**
```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Jalankan Aplikasi

```bash
python app.py
```

### 6. Buka Website

Buka browser dan akses alamat berikut:

```text
http://127.0.0.1:5000
```

## 📦 Dependencies

Library yang digunakan dalam project ini:

```text
Flask==3.0.0
pandas==2.1.4
```

## 🎯 Tujuan Project

Project ini bertujuan untuk mempermudah pengelolaan dan eksplorasi dataset skincare Indonesia melalui aplikasi berbasis web. Dengan adanya fitur pencarian, statistik, dan rekomendasi, pengguna dapat memperoleh informasi mengenai data produk skincare secara lebih praktis dan terstruktur.

## 👩‍💻 Developer

**Nuraeni Yusuf**

GitHub: [@nuraeniyusup24-dev](https://github.com/nuraeniyusup24-dev)

---

⭐ Terima kasih telah mengunjungi repository **Dataset-Skincare**!
