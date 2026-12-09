# Sistem Kampus – Django

Aplikasi web sederhana untuk mengelola data mahasiswa menggunakan framework Django. Project ini dikembangkan sebagai bagian dari Praktikum Pemrograman I, Modul 6.

## Deskripsi Project

Sistem Kampus merupakan aplikasi akademik sederhana yang memungkinkan pengelolaan data mahasiswa melalui Django Admin serta menampilkan daftar mahasiswa pada halaman web.

## Teknologi yang Digunakan

- Python
- Django 6.1.2
- SQLite3
- HTML
- Django Template Language (DTL)

## Fitur Utama

1. Pengelolaan data mahasiswa melalui Django Admin.
2. Penyimpanan NIM, nama, program studi, dan angkatan.
3. Pengaturan status aktif mahasiswa.
4. Tampilan daftar mahasiswa pada halaman web.
5. Menampilkan status mahasiswa menggunakan percabangan Django Template Language.

## Struktur Project

```text
project/
├── akademik/
│   ├── migrations/
│   ├── templates/
│   │   └── akademik/
│   │       └── daftar_mahasiswa.html
│   ├── admin.py
│   ├── models.py
│   └── views.py
├── sistem_kampus/
│   ├── settings.py
│   └── urls.py
├── db.sqlite3
└── manage.py
```

## Cara Menjalankan Project

### 1. Clone Repository

```bash
git clone https://github.com/neng-rena18/sistem-kampus-django.git
cd sistem-kampus-django
```

### 2. Buat Virtual Environment

```bash
python -m venv .venv
```

Aktifkan virtual environment pada Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install Django

```bash
pip install Django==6.1.2
```

### 4. Jalankan Migrasi

```bash
python manage.py migrate
```

### 5. Jalankan Server

```bash
python manage.py runserver
```

## Akses Aplikasi

- Halaman daftar mahasiswa: http://127.0.0.1:8000/mahasiswa/
- Halaman administrasi: http://127.0.0.1:8000/admin/

## Pengembangan

Project ini merupakan implementasi pembelajaran Django yang dapat dikembangkan lebih lanjut melalui penambahan fitur CRUD, pengelolaan mata kuliah, dan fitur akademik lainnya.

---

**Author:** Rena Ismi  
**Project:** Praktikum Pemrograman I – Modul 6  
**Institution:** Universitas Logistik dan Bisnis Internasional (ULBI)